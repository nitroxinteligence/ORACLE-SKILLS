"""Project existing editorial cards into source-scoped Q&A; no new source reading."""
import json
import re
from collections import Counter
from pathlib import Path
from .common import clock, digest_text, note, read_json, sha256, slug, wiki, write_json

METHOD = 'editorial_card_to_source_qa_no_new_transcript_reading'
OUTPUT = Path('Q&A/por-fonte')
MANIFEST = Path('etl/qa-por-fonte.json')


def present(value):
    return value is not None and value != '' and value != [] and value != {}


def render(value):
    if isinstance(value, list):
        return '\n'.join('- ' + render(item).replace('\n', '\n  ') for item in value)
    if isinstance(value, dict):
        return '\n'.join(f'- {key}: {render(item)}' for key, item in value.items())
    return str(value)


def reading_mode(card, catalog):
    if present(card.get('reading_mode')):
        return card['reading_mode'], 'ficha'
    inherited = catalog.get('editorial_notes', {}).get('reading_mode')
    if present(inherited):
        return inherited, 'catalogo.editorial_notes'
    return 'nao_documentado_na_ficha_nem_no_catalogo', 'not_documented'


def time_refs(card, source_id):
    refs = []
    for entry in card.get('timestamp_ranges', card.get('timestamps', [])):
        if isinstance(entry, dict):
            start = entry.get('start', entry.get('start_seconds', entry.get('seconds')))
            end = entry.get('end')
            label = entry.get('label', entry.get('scope', entry.get('topic', 'Trecho documentado')))
            url = entry.get('url')
        else:
            start, end = entry
            label, url = 'Intervalo documentado', None
        if start is None:
            raise ValueError(f'Timestamp sem início: {source_id}: {entry!r}')
        time = clock(start) + (' a ' + clock(end) if end is not None else '')
        if url is None and source_id.startswith('yt:'):
            url = card['url'] + '&t=' + str(int(start))
        ref = f'[{time}]({url})' if url else f'{time} ([publicação]({card["url"]}))'
        refs.append(f'- {label}: {ref}.')
    return '\n'.join(refs)


def make_body(card, catalog, source_id, reading, origin):
    parts = [
        'Transformação da ficha editorial existente em perguntas e respostas. Esta etapa não leu novamente transcrições nem realizou revisão humana de áudio ou vídeo. O alcance da leitura anterior é o registrado abaixo; a transformação não amplia esse alcance.',
        f'Fonte local: {wiki(catalog["note_path"], "transcrição e proveniência")}. Publicação: [{card["title"]}]({card["url"]}). Navegação: {wiki("Q&A/indice", "Q&A temático")} e {wiki("Q&A/por-fonte/indice", "Q&A por fonte")}.',
    ]
    questions, fields = 0, []
    if present(card.get('summary')) or present(card.get('concepts')):
        questions += 1
        answer = []
        if present(card.get('summary')):
            answer.append(card['summary'])
            fields.append('summary')
        if present(card.get('concepts')):
            answer.append('Conceitos nomeados na ficha: ' + '; '.join(card['concepts']) + '.')
            fields.append('concepts')
        parts.append(f'## {questions}. Que entendimento a ficha registra sobre «{card["title"]}»?\n\n' + '\n\n'.join(answer))
    distinctions = []
    for key, label in [('distinctions', 'Distinções registradas'), ('claims', 'Alegações e qualificações registradas')]:
        if present(card.get(key)):
            distinctions.append(label + ':\n\n' + render(card[key]))
            fields.append(key)
    if distinctions:
        questions += 1
        parts.append(f'## {questions}. Que distinções e qualificações delimitam esse entendimento?\n\n' + '\n\n'.join(distinctions))
    caveats = []
    for key in ('transcription_caveats', 'caveats'):
        if present(card.get(key)):
            caveats.append(render(card[key]))
            fields.append(key)
    if caveats:
        questions += 1
        parts.append(f'## {questions}. Que ressalvas da ficha condicionam o uso desta fonte?\n\n' + '\n\n'.join(caveats))
    context = ['## Contexto e alcance documentados',
               'Data da publicação: ' + str(card.get('publication_date', card.get('date', catalog.get('date')))) + '.',
               f'Modo de leitura anterior (origem: {origin}):\n\n' + render(reading)]
    if origin == 'not_documented':
        context.append('A ficha não permite afirmar leitura integral ou determinar a extensão efetivamente lida. Os tempos abaixo são referências editoriais, não prova de cobertura integral.')
    for key in ('reading_ranges_seconds', 'speaker_attribution', 'status', 'analysis_status', 'knowledge_status', 'confidence', 'provenance', 'channel', 'upload_date'):
        if present(card.get(key)):
            context.append(key + ':\n\n' + render(card[key]))
    context.append('Qualidade no catálogo:\n\n' + render({key: catalog.get(key) for key in ('search_status', 'transcript_status', 'quality_flags', 'speaker_attribution', 'review_status', 'human_audio_review', 'extraction_method')}))
    if present(card.get('transcription_quality_flags')):
        context.append('transcription_quality_flags:\n\n' + render(card['transcription_quality_flags']))
    parts.append('\n\n'.join(context))
    refs = time_refs(card, source_id)
    if refs:
        parts.append('## Tempos documentados na ficha\n\nÂncoras da ficha para consulta; não foi inferida correspondência exata de cada frase com cada intervalo.\n\n' + refs)
    return '\n\n'.join(parts), questions, fields


def run(root):
    root = Path(root)
    catalog_path = root / 'referencias/catalogo-fontes.json'
    catalog = {entry['id']: entry for entry in read_json(catalog_path)}
    previous = read_json(root / MANIFEST, {})
    covered, excluded, inputs, seen = [], [], {}, set()
    modes, field_counts = Counter(), Counter()
    for filename, prefix in [('reels.json', 'ig'), ('youtube.json', 'yt')]:
        relative = 'tratados/fichas/' + filename
        inputs[relative] = sha256(root / relative)
        for card in read_json(root / relative):
            raw_id = card['source_id']
            source_id = raw_id if raw_id.startswith(prefix + ':') else prefix + ':' + raw_id
            if source_id in seen:
                raise ValueError('Ficha duplicada: ' + source_id)
            seen.add(source_id)
            source = catalog[source_id]
            reading, origin = reading_mode(card, source)
            record_hash = digest_text(json.dumps(card, ensure_ascii=False, sort_keys=True))
            if source['search_status'] in ('quarantined', 'no_text'):
                excluded.append({'source_id': source_id, 'reason': source['search_status'], 'quality_flags': source['quality_flags'], 'ficha_path': relative, 'ficha_record_sha256': record_hash, 'reading_mode': reading})
                continue
            if not (root / source['note_path']).is_file():
                raise ValueError('Transcrição local ausente: ' + source['note_path'])
            path = OUTPUT / (slug(source_id) + '.md')
            body, count, fields = make_body(card, source, source_id, reading, origin)
            flags = list(dict.fromkeys(source['quality_flags'] + card.get('transcription_quality_flags', [])))
            extra = {'source_id': source_id, 'quality_flags': flags, 'scope': 'single_source_existing_editorial_card', 'method': METHOD, 'reading_mode': reading, 'reading_mode_origin': origin, 'human_audiovisual_review': False, 'new_transcript_reading': False, 'ficha_path': relative, 'ficha_record_sha256': record_hash}
            output_path = note(root, path, card['title'], body, sources=[wiki(source['note_path'])], extra=extra)
            mode_key = reading.get('type', 'structured') if isinstance(reading, dict) else reading
            modes[mode_key] += 1
            field_counts.update(fields)
            covered.append({'source_id': source_id, 'path': str(path), 'sha256': sha256(output_path), 'question_count': count, 'word_count': len(re.findall(r'\S+', output_path.read_text(encoding='utf-8'))), 'reading_mode': reading, 'reading_mode_origin': origin, 'transformed_fields': fields, 'ficha_path': relative, 'ficha_record_sha256': record_hash, 'transcript_path': source['note_path'], 'transcript_sha256': sha256(root / source['note_path'])})
    expected = {entry['path'] for entry in covered}
    for old in previous.get('covered', []):
        path = Path(old['path'])
        if path.parent == OUTPUT and str(path) not in expected:
            (root / path).unlink(missing_ok=True)
    index_body = ('Q&A derivados exclusivamente de fichas editoriais já existentes. Nenhuma nova leitura de transcrição ou revisão audiovisual nesta etapa. O modo de leitura anterior e suas lacunas constam em cada nota.\n\n'
                  f'{len(covered)} fontes cobertas; {len(excluded)} fichas excluídas por quarentena ou ausência de texto. Esta contagem cobre fichas, não todas as fontes do catálogo.\n\n'
                  + wiki('Q&A/indice', 'Índice temático') + '\n\n'
                  + '\n'.join('- ' + wiki(entry['path'], entry['source_id']) for entry in covered))
    index = note(root, OUTPUT / 'indice.md', 'Q&A por fonte', index_body, sources=[wiki('Q&A/indice')], extra={'scope': 'editorial_cards_only', 'method': METHOD})
    manifest = {'schema_version': 1, 'method': METHOD, 'new_transcript_reading': False, 'human_audiovisual_review': False,
                'input_sha256': {**inputs, 'referencias/catalogo-fontes.json': sha256(catalog_path)},
                'input_card_count': len(seen), 'covered_count': len(covered), 'excluded_count': len(excluded),
                'question_count': sum(x['question_count'] for x in covered), 'word_count': sum(x['word_count'] for x in covered),
                'word_count_scope': 'whitespace_tokens_in_complete_notes_including_frontmatter',
                'transformed_field_counts': dict(field_counts), 'reading_mode_counts': dict(modes),
                'covered_ids': [x['source_id'] for x in covered], 'excluded_ids': [x['source_id'] for x in excluded],
                'covered': covered, 'excluded': excluded, 'index': {'path': str(OUTPUT / 'indice.md'), 'sha256': sha256(index)}}
    write_json(root / MANIFEST, manifest)
    return manifest


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    result = run(args.root)
    print(json.dumps({key: result[key] for key in ('input_card_count', 'covered_count', 'excluded_count', 'question_count', 'word_count', 'transformed_field_counts')}, ensure_ascii=False, indent=2))

#!/usr/bin/env python3
"""Pesquisa somente leitura no acervo canônico, com resultados por camada."""
import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import unicodedata

DEFAULT_VAULT = Path('SISTEMA/skills/sistemas/tom-youngs/tom-youngs')
EXTENSIONS = {'.md', '.txt', '.vtt', '.srt', '.jsonl', '.json'}
STOPWORDS = {'a', 'o', 'e', 'de', 'da', 'do', 'em', 'um', 'uma', 'como', 'para', 'por', 'the', 'and', 'to', 'of', 'in', 'how', 'what', 'is'}
REQUIRED_QNA_NOTES = [('tratado/qna/qna-001-100.md', 100), ('tratado/qna/qna-101-200.md', 100), ('tratado/qna/qna-201-282.md', 82)]


def words(text):
    value = ''.join(c for c in unicodedata.normalize('NFKD', text.lower()) if not unicodedata.combining(c))
    return [t for t in re.findall(r'[a-z0-9_]+', value) if t not in STOPWORDS and len(t) > 1]


def is_evidence_file(path):
    if path.suffix.lower() in {'.txt', '.vtt', '.srt'}:
        return True
    if path.suffix.lower() == '.md':
        return path.stem.lower() not in {'index', 'indice', 'catalogo'}
    # OCR boxes/text are primary capture data even without a TXT rendering.
    if path.suffix.lower() == '.json' and 'ocr' in path.parts and 'results' in path.parts:
        return True
    if path.suffix.lower() == '.jsonl' and 'asr' in path.parts and 'normalized' in path.parts:
        return True
    return False


def scan_required_qna(root, terms):
    consulted = []
    for relative, expected_count in REQUIRED_QNA_NOTES:
        path = root / relative
        if not path.is_file():
            raise ValueError('Nota de Q&A obrigatória ausente: ' + relative)
        data = path.read_bytes()
        text = data.decode('utf-8')
        count = len(re.findall(r'^## TOM-\d{4}\b', text, re.MULTILINE))
        if count != expected_count:
            raise ValueError(f'Nota de Q&A incompleta: {relative}, esperados {expected_count}, encontrados {count}')
        counts = collections.Counter(words(text))
        consulted.append({'path': str(path), 'relative_path': relative, 'qna_count': count,
                          'sha256': hashlib.sha256(data).hexdigest(),
                          'matched_terms': [term for term in terms if counts[term]]})
    return consulted


def search_layer(root, layer, terms, limit):
    directory = root / layer
    results = []
    if not directory.is_dir():
        return results
    paths = [path for path in sorted(directory.rglob('*')) if not path.is_symlink() and path.is_file() and path.suffix.lower() in EXTENSIONS]
    if layer == 'tratado':
        canonical = [path for path in paths if path.relative_to(directory).parts[0] in {'qna', 'analise'}]
        for tier in ([path for path in canonical if is_evidence_file(path)], [path for path in canonical if not is_evidence_file(path)]):
            results = search_files(root, layer, tier, terms, limit)
            if results:
                return results
        paths = [path for path in paths if path not in canonical]
    # Search narrative evidence first; bulk inventory JSON must not displace
    # the actual transcript/caption/OCR just because it repeats the same words.
    primary = [path for path in paths if is_evidence_file(path)]
    fallback = [path for path in paths if not is_evidence_file(path)]
    for tier in (primary, fallback):
        results = search_files(root, layer, tier, terms, limit)
        if results:
            return results
    return []


def search_files(root, layer, paths, terms, limit):
    results = []
    for file in paths:
        lines = file.read_text(encoding='utf-8', errors='replace').split('\n')
        candidates = []
        # Overlap retains matches straddling a block boundary.
        for start in range(0, len(lines), 12):
            block = '\n'.join(lines[max(0, start - 2):start + 16])
            counts = collections.Counter(words(block))
            matched = [t for t in terms if counts[t]]
            if not matched:
                continue
            score = len(matched) * 10 + sum(min(counts[t], 3) for t in matched)
            candidates.append((score, max(0, start - 2), block))
        if not candidates:
            continue
        score, start, block = max(candidates, key=lambda row: row[0])
        offset = 0
        if len(block) > 7000:
            hits = [block.lower().find(term) for term in terms if block.lower().find(term) >= 0]
            if hits:
                offset = max(0, min(hits) - 1500)
        state = 'source_capture' if layer == 'bruto' else ('draft_pending_review' if 'rascunhos' in file.relative_to(root).parts else 'canonical_layer')
        results.append({'layer': layer, 'review_state': state, 'path': str(file), 'relative_path': str(file.relative_to(root)), 'line': start + 1 + block[:offset].count('\n'), 'score': score, 'excerpt': block[offset:offset + 7000]})
    return sorted(results, key=lambda row: (-row['score'], row['relative_path']))[:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query')
    parser.add_argument('--vault', type=Path, default=DEFAULT_VAULT)
    parser.add_argument('--limite', type=int, default=8, help='Máximo por camada')
    args = parser.parse_args()
    if not args.vault.is_dir():
        parser.exit(2, 'Acervo canônico ausente. A skill não contém cópia substituta do conhecimento.\n')
    terms = sorted(set(words(args.query)))
    if not terms or args.limite < 1 or args.limite > 30:
        parser.error('Forneça termos de busca e limite entre 1 e 30.')
    coverage_path = args.vault / 'controle' / 'cobertura.json'
    coverage = json.loads(coverage_path.read_text()) if coverage_path.is_file() else {'status': 'cobertura_nao_registrada'}
    try:
        qna_notes_consulted = scan_required_qna(args.vault, terms)
    except (ValueError, UnicodeError, OSError) as exc:
        parser.exit(2, 'Consulta incompleta: ' + str(exc) + '\n')
    results = {layer: search_layer(args.vault, layer, terms, args.limite) for layer in ('tratado', 'bruto')}
    print(json.dumps({'query': args.query, 'coverage': coverage, 'qna_notes_consulted': qna_notes_consulted,
                      'results': results}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

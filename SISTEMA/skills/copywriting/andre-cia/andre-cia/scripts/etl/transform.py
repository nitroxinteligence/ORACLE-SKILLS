"""Converte curadoria contextual em notas com proveniência; não inventa Q&A."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import shutil
import unicodedata

PREFIX='SISTEMA/skills/copywriting/andre-cia/andre-cia/'
DATE='2026-10-27'

def clean(value):
    if isinstance(value,str):return value.replace('\u2014',':')
    if isinstance(value,list):return [clean(x) for x in value]
    if isinstance(value,dict):return {k:clean(v) for k,v in value.items()}
    return value

def slug(text):
    text=''.join(c for c in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+','-',text).strip('-')

def header(note_id,which='output',sources=None,extra=None):
    data={'id':note_id,'type':which,'status':'active','area':'sistema','created':DATE,'updated':DATE,'sensitivity':'internal','sources':sources or [],'confidence':'medium','review_after':None}
    data.update(extra or {})
    return '---\n'+'\n'.join(f'{key}: '+json.dumps(value,ensure_ascii=False) for key,value in data.items())+'\n---\n'

def write_note(root,path,note_id,body,which='output',sources=None,extra=None):
    dest=root/path
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(header(note_id,which,sources,extra)+clean(body),encoding='utf-8')

def timestamp(seconds):
    seconds=int(seconds)
    return f'{seconds//3600:02d}:{seconds%3600//60:02d}:{seconds%60:02d}'

def navigation_groups(topics):
    normalized=[slug(t) for t in topics]
    rules=[
        ('ia-e-processos','IA e processos',['ia','inteligencia-artificial','prompt','automacao']),
        ('publico-e-pesquisa','Público e pesquisa',['pesquisa','avatar','publico','concorrencia','segmentacao','comportamento','apc']),
        ('oferta-promessa-e-valor','Oferta, promessa e valor',['oferta','promessa','valor','produto','bonus','utilidade','preco']),
        ('vsl-e-webinarios','VSLs e webinários',['vsl','video','webinario','roteiro','retencao','gravacao']),
        ('emails-e-relacionamento','E-mails e relacionamento',['email','lista','relacionamento','ps','pos-venda']),
        ('paginas-e-captura','Páginas e captura',['pagina','captura','recompensa','headline','titulo']),
        ('anuncios-e-criativos','Anúncios e criativos',['anuncio','criativo','gancho','campanha','trafego']),
        ('prova-objecoes-e-cta','Prova, objeções e CTA',['prova','objec','cta','garantia','seguranca']),
        ('gatilhos-e-persuasao','Gatilhos e persuasão',['gatilho','autoridade','escassez','coerencia','reciprocidade','urgencia']),
        ('narrativa-e-linguagem','Narrativa e linguagem',['storytelling','narrativa','historia','linguagem','argumento','vocabulario','emocao','clareza','tom-de-voz']),
        ('testes-e-metricas','Testes e métricas',['teste','metrica','revisao','feedback','iteracao']),
        ('carreira-e-operacao','Carreira e operação',['prospeccao','contrato','escopo','carreira','precificacao','produtiv','treino','equipe','copywriter','motivacao']),
    ]
    matches=[]
    for key,label,keywords in rules:
        if any(any((term==word if len(word)<=3 else word in term) for word in keywords) for term in normalized):matches.append((key,label))
    return matches[:2] or [('criterios-gerais','Critérios gerais')]

def render_topics(root,questions):
    tags={}
    for question in questions:
        for key,label in navigation_groups(question['topics']):
            entry=tags.setdefault(key,{'label':label,'qa':[]})
            entry['qa'].append(question)
    body=f"# Navegação por temas\n\n[[{PREFIX}q-a/indice|Todas as perguntas]] e [[{PREFIX}indice|biblioteca]].\n\n"
    for tag,entry in sorted(tags.items()):
        body+=f"- [[{PREFIX}q-a/temas/{tag}|{entry['label']}]]: {len(entry['qa'])} perguntas.\n"
        text=f"# {entry['label']}\n\n[[{PREFIX}q-a/temas|Temas]] e [[{PREFIX}q-a/indice|Todas as perguntas]].\n\n"
        text+='\n'.join(f"- [[{PREFIX+q['path'][:-3]}|{q['id'].upper()}: {q['question']}]]" for q in entry['qa'])+'\n'
        write_note(root,f'q-a/temas/{tag}.md','andre-cia-tema-'+tag,text,'index')
    write_note(root,'q-a/temas.md','andre-cia-temas',body,'index')

def make_corpus(root,raw_dir,text_dir,curation_paths,web_path):
    selection=json.loads((root/'etl/selecionados-youtube.json').read_text())
    states={s['source_id']:s for s in json.loads((root/'etl/extracao-youtube.json').read_text())}
    curations={}
    questions=[]
    for path in curation_paths:
        data=clean(json.loads(path.read_text()))
        for source in data['sources']:
            if source['source_id'] in curations:raise ValueError('Curadoria duplicada: '+source['source_id'])
            curations[source['source_id']]=source
        questions.extend(data['qa'])
    sources=[]
    for record in selection:
        record=clean({**record,**states.get(record['source_id'],{})})
        text_path=text_dir/(record['video_id']+'.json')
        text=json.loads(text_path.read_text()) if text_path.exists() else {}
        record['platform']='YouTube'
        record['curation']=curations.get(record['source_id'])
        record['caption_sha256']=text.get('raw_sha256')
        record['transcript_word_count']=text.get('words',0)
        record['raw_path']='brutos/fontes/'+slug(record['source_id'])+'.md'
        record['treated_path']='tratados/fontes/'+slug(record['source_id'])+'.md' if record['curation'] else None
        record['metadata_path']='brutos/metadados/'+slug(record['source_id'])+'.json'
        sources.append(record)
    web=clean(json.loads(web_path.read_text()))
    for record in web['records']:
        source_id=record['id'].lower()
        sources.append({'source_id':source_id,'url':record['canonical_url'],'title':record['title'],'author':record['author'],'platform':record['platform'],'status':record['access_level'],'captured_at':record['retrieved_date'],'published_date':record['publication_date'],'access_summary':record['content_effectively_accessed'],'locator':record['locator'],'limits':record['extraction_limit'],'identity_evidence':record['identity_authorship_evidence'],'curation':None,'raw_path':'brutos/fontes/'+slug(source_id)+'.md','metadata_path':'brutos/metadados/'+slug(source_id)+'.json','content_use':'bibliografia-ou-evidencia-textual-limitada-sem-QA-neste-lote'})
    qa=[]
    for i,question in enumerate(questions,1):
        question['curation_id']=question['id']
        question['id']=f'qa-{i:03d}'
        question['path']='q-a/'+question['id']+'.md'
        qa.append(question)
    return {'schema_version':'1.0','research_date':DATE,'sources':sources,'qa':qa,'raw_hashes':{},'notes':'Q&A do lote derivado das legendas YouTube. Textos web preservados como evidências limitadas e bibliografia; Instagram e livros integrais não acessados.'}

def render(root,corpus,text_dir):
    source_map={s['source_id']:s for s in corpus['sources']}
    for source in corpus['sources']:
        sid=source['source_id']
        related=[q for q in corpus['qa'] if any(ref['source_id']==sid for ref in q['sources'])]
        excerpt=''
        start=None
        if source.get('video_id') and related:
            text=json.loads((text_dir/(source['video_id']+'.json')).read_text())
            reference=next(ref for ref in related[0]['sources'] if ref['source_id']==sid)
            start=reference['start_seconds']
            parts=[seg['text'] for seg in text['segments'] if start<=seg['start']<=reference['end_seconds']]
            excerpt=' '.join(' '.join(parts).split()[:18])
        metadata={k:v for k,v in source.items() if k not in ['curation','access_summary','limits','identity_evidence']}
        metadata['capture_note']='Metadados sanitizados; URLs de mídia assinadas, cookies e cabeçalhos privados não preservados.'
        path=root/source['metadata_path']
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+'\n')
        body=f"# Evidência: {source['title']}\n\n- ID: `{sid}`\n- Fonte: [{source['platform']}]({source['url']})\n- Situação de acesso: `{source['status']}`\n- Data da publicação: {source.get('published_date') or 'não confirmada'}\n- Captura: {source.get('captured_at',DATE)}\n"
        if source.get('caption_sha256'):
            body+=f"- SHA-256 da legenda de trabalho: `{source['caption_sha256']}`\n"
        if source.get('curation'):
            body+=f"- Escopo de leitura: `{source['curation']['reading_scope']}`\n"
        if excerpt:
            body+=f"\n## Excerto curto da legenda automática\n\n[Localizador {timestamp(start)}]({source['url']}&t={int(start)}s). Sem revisão de áudio.\n\n> {excerpt}\n"
        if source.get('access_summary'):
            body+='\n## Conteúdo efetivamente acessado\n\n'+source['access_summary']+'\n\nLocalizador: '+source['locator']+'\n\nLimite: '+source['limits']+'\n'
        if source.get('treated_path'):
            body+=f"\n[[{PREFIX+source['treated_path'][:-3]}|Ficha tratada e localizadores]]\n"
        body+=f"\n[[{PREFIX}q-a/indice|Q&A]] e [[{PREFIX}pesquisas/inventario|inventário]].\n"
        body=clean(body)
        write_note(root,source['raw_path'],'andre-cia-fonte-'+slug(sid),body,'source',[source['url']],{'source_kind':'transcript' if source.get('video_id') else 'web','source_url':source['url'],'source_path':source['metadata_path'],'captured_at':source.get('captured_at',DATE),'sha256':hashlib.sha256(body.encode()).hexdigest(),'trust_status':'unreviewed'})
        if source.get('curation'):
            c=source['curation']
            body=f"# {source['title']}\n\n{c['summary']}\n\n## Cobertura\n\n- Leitura: `{c['reading_scope']}`.\n- Temas: {', '.join(c['topics'])}.\n"
            if c.get('reading_ranges_seconds'):
                intervals=[timestamp(interval[0])+' a '+timestamp(interval[1]) for interval in c['reading_ranges_seconds']]
                body+='- Intervalos lidos: '+', '.join(intervals)+'.\n'
            body+='\n## Perguntas e evidências\n\n'
            for question in related:
                for ref in question['sources']:
                    if ref['source_id']!=sid:continue
                    interval=timestamp(ref['start_seconds'])+' a '+timestamp(ref['end_seconds'])
                    body+=f"- [[{PREFIX+question['path'][:-3]}|{question['id'].upper()}]]: [{interval}]({source['url']}&t={int(ref['start_seconds'])}s). {ref['evidence_paraphrase']}\n"
            body+='\n## Limites\n\n'+'\n'.join('- '+limit for limit in c.get('limitations',[]))
            body+=f"\n\n[[{PREFIX+source['raw_path'][:-3]}|Evidência preservada]] e [[{PREFIX}q-a/indice|Q&A]].\n"
            write_note(root,source['treated_path'],'andre-cia-tratado-'+slug(sid),body,'concept',['[['+PREFIX+source['raw_path'][:-3]+']]'])
    for question in corpus['qa']:
        body=f"# {question['id'].upper()}: {question['question']}\n\n{question['answer']}\n\n## Evidência\n\n"
        for ref in question['sources']:
            source=source_map[ref['source_id']]
            interval=timestamp(ref['start_seconds'])+' a '+timestamp(ref['end_seconds'])
            body+=f"- [[{PREFIX+source['treated_path'][:-3]}|{source['title']}]], [{interval}]({source['url']}&t={int(ref['start_seconds'])}s). {ref['evidence_paraphrase']}\n"
        body+=f"\n## Qualificação\n\n- Natureza: `{question['kind']}`.\n- Confiança: `{question['confidence']}`.\n- Temas: {', '.join(question['topics'])}.\n- Limites: {question['limits']}\n\n[[{PREFIX}q-a/indice|Índice do Q&A]] e [[{PREFIX}indice|biblioteca]].\n"
        write_note(root,question['path'],'andre-cia-'+question['id'],body,'concept',['[['+PREFIX+source_map[ref['source_id']]['raw_path'][:-3]+']]' for ref in question['sources']])
    questions=corpus['qa']
    body=f"# Q&A de André Cia\n\n{len(questions)} perguntas e respostas derivadas de fontes com conteúdo acessado. [[{PREFIX}q-a/temas|Navegar por tema]] e [[{PREFIX}indice|biblioteca]].\n\n"
    for q in questions:body+=f"- [[{PREFIX+q['path'][:-3]}|{q['id'].upper()}: {q['question']}]]\n"
    write_note(root,'q-a/indice.md','andre-cia-qa-indice',body,'index')
    render_topics(root,questions)
    body=f"# Inventário de fontes\n\n{len(corpus['sources'])} registros selecionados ou bibliográficos. A listagem não significa acesso integral. [[{PREFIX}pesquisas/limites|Limites]] e [[{PREFIX}q-a/indice|Q&A]].\n\n"
    for s in corpus['sources']:body+=f"- [[{PREFIX+s['raw_path'][:-3]}|{s['source_id']}: {s['title']}]]: `{s['status']}`.\n"
    write_note(root,'pesquisas/inventario.md','andre-cia-inventario',body,'index')
    raw_paths=[p for p in (root/'brutos').rglob('*') if p.is_file()]
    corpus['raw_hashes']={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in raw_paths}
    (root/'etl/corpus.json').write_text(json.dumps(corpus,ensure_ascii=False,indent=2)+'\n')
    return corpus

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,required=True)
    parser.add_argument('--raw-dir',type=Path,required=True)
    parser.add_argument('--text-dir',type=Path,required=True)
    parser.add_argument('--web-inventory',type=Path,required=True)
    parser.add_argument('--curation',type=Path,nargs='+',required=True)
    args=parser.parse_args()
    corpus=make_corpus(args.root,args.raw_dir,args.text_dir,args.curation,args.web_inventory)
    render(args.root,corpus,args.text_dir)
    print(json.dumps({'qa':len(corpus['qa']),'sources':len(corpus['sources']),'curated':sum(bool(s.get('curation')) for s in corpus['sources'])},ensure_ascii=False))

if __name__=='__main__':main()

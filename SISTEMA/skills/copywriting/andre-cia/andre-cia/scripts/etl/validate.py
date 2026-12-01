"""Verifica invariantes de proveniência, contagem, links e integridade."""
import hashlib
import json
from pathlib import Path
import re
from concurrent.futures import ThreadPoolExecutor

def validate(root):
    errors=[]
    data=json.loads((root/'etl/corpus.json').read_text())
    config=json.loads((root/'etl/configuracao.json').read_text())
    local_paths={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
    source_ids={s['source_id'] for s in data['sources']}
    source_map={s['source_id']:s for s in data['sources']}
    if len(source_ids)!=len(data['sources']):errors.append('IDs duplicados de fontes')
    if not 50<=len(data['qa'])<=200:errors.append('Quantidade de Q&A fora de 50 a 200')
    questions=set()
    for qa in data['qa']:
        if qa['question'].strip().lower() in questions:errors.append('Pergunta duplicada: '+qa['question'])
        questions.add(qa['question'].strip().lower())
        if not qa.get('sources'):errors.append('Q&A sem fonte: '+qa['id'])
        for source in qa.get('sources',[]):
            if source['source_id'] not in source_ids:errors.append('Fonte ausente: '+source['source_id'])
            if source.get('start_seconds',0)<0 or source.get('end_seconds',0)<source.get('start_seconds',0):errors.append('Intervalo inválido: '+qa['id'])
            duration=source_map.get(source['source_id'],{}).get('duration_seconds')
            if duration and source.get('end_seconds',0)>duration+5:errors.append('Intervalo ultrapassa duração: '+qa['id'])
    notes=list(root.rglob('*.md'))
    with ThreadPoolExecutor(max_workers=8) as pool:
        note_bodies=list(pool.map(lambda path:(path,path.read_text()),notes))
    for path,body in note_bodies:
        if '\u2014' in body:errors.append('Travessão: '+str(path.relative_to(root)))
        for link in re.findall(r'\[\[([^\]|#]+)(?:[^\]]*)\]\]',body):
            base_prefix='SISTEMA/skills/copywriting/andre-cia/andre-cia/'
            if link.startswith(base_prefix):relative=link[len(base_prefix):]
            elif not link.startswith('SISTEMA/'):relative=link
            else:
                dest=Path(config['vault'])/link
                if not dest.with_suffix('.md').exists() and not dest.exists():errors.append('Wikilink externo ausente: '+link)
                continue
            if relative not in local_paths and relative+'.md' not in local_paths:errors.append('Wikilink ausente: '+link+' em '+str(path.relative_to(root)))
    def raw_check(item):
        relative,expected=item
        path=root/relative
        return relative if not path.exists() or hashlib.sha256(path.read_bytes()).hexdigest()!=expected else None
    with ThreadPoolExecutor(max_workers=8) as pool:
        divergences=list(pool.map(raw_check,data.get('raw_hashes',{}).items()))
    errors.extend('Hash divergente: '+relative for relative in divergences if relative)
    return {'passed':not errors,'errors':errors,'qa_count':len(data['qa']),'sources':len(data['sources']),'youtube_captions':sum(s.get('status')=='legenda-extraida' for s in data['sources']),'curated_sources':sum(bool(s.get('curation')) for s in data['sources'])}

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('root',type=Path)
    root=parser.parse_args().root
    result=validate(root)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result['passed'] else 1)

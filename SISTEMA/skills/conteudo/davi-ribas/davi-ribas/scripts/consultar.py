"""Search the canonical vault, refreshing derived indexes when its notes change."""
import argparse
import fcntl
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import unicodedata

ROOT=Path(__file__).resolve().parents[1]
STOP=set('a o as os de da do das dos e em um uma uns umas para por com que qual quais como quando onde sobre eu voce voces seu sua seus suas no na nos nas ao aos pelo pela ou se ser esta esse essa isso isto mais muito nao davi ribas explique explicar quero preciso crie criar favor consulte consultar base acervo skill diga mostre segundo'.split())
ALIASES={'mrd':['mito','rito','doutrina'],'cnp':['crença','narrativa','promessa'],'lider':['líder','liderança'],'heroi':['herói','jornada'],'ia':['inteligência artificial','automação','IA'],'qa':['pergunta','resposta']}


def plain(text):
    return ''.join(c for c in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(c))


def body(text):
    return text.split('\n---',1)[1].lstrip('\n') if text.startswith('---\n') and '\n---' in text else text


def paths(root):
    for folder,kind in [('Q&A','qa'),('tratados/transcricoes','transcript'),('pesquisa','research'),('referencias/livros','bibliography'),('referencias/revistas','bibliography')]:
        for path in sorted((root/folder).rglob('*.md')):
            if path.stem!='indice': yield path,('qa_source' if folder=='Q&A' and path.parent!=root/folder else kind)
    for folder in ['brutos/pesquisa/reddit-agent','brutos/pesquisa/x-agent','brutos/pesquisa/video_texts','brutos/pesquisa/raw']:
        for path in sorted((root/folder).glob('*')):
            if path.suffix in {'.md','.txt','.json'}: yield path,'research_raw'


def json_text(value):
    if isinstance(value,dict):
        for key,item in value.items():
            if key.lower() in {'text','markdown','content','transcript'} and isinstance(item,str): yield item
            elif isinstance(item,(list,dict)): yield from json_text(item)
    elif isinstance(value,list):
        for item in value: yield from json_text(item)


def time_seconds(value):
    result=0
    for part in value.split(':'): result=result*60+float(part)
    return result


def paragraph_chunks(text,target=230):
    group=[]
    count=0
    for paragraph in re.split(r'\n\s*\n',text):
        if not paragraph.strip(): continue
        group.append(paragraph)
        count+=len(paragraph.split())
        if count>=target:
            yield '\n\n'.join(group)
            group=[]
            count=0
    if group: yield '\n\n'.join(group)


def passages(text,kind):
    if kind=='transcript':
        if '<!-- TRANSCRIPT-BEGIN -->' not in text: return
        section=text.split('<!-- TRANSCRIPT-BEGIN -->',1)[1].split('<!-- TRANSCRIPT-END -->',1)[0]
        group=[]
        start=None
        last=0
        count=0
        for line in section.splitlines():
            match=re.match(r'- \*\*([0-9:.]+)\*\* (.*)',line)
            if not match: continue
            position=time_seconds(match.group(1))
            if start is None: start=position
            last=position
            group.append(match.group(2))
            count+=len(match.group(2).split())
            if count>=220:
                yield 'Passagem da transcrição',' '.join(group),start,last
                group=[]
                start=None
                count=0
        if group: yield 'Passagem da transcrição',' '.join(group),start,last
    elif kind in {'qa','qa_source'}:
        content=body(text)
        sections=re.split(r'(?m)^##\s+',content)
        for section in sections[1:]:
            heading,_,answer=section.partition('\n')
            if '?' in heading and answer.strip(): yield heading,heading+'\n'+answer.strip(),None,None
    else:
        for paragraph in paragraph_chunks(body(text)):
            yield 'Trecho de pesquisa ou referência',paragraph,None,None


def load_registry(root):
    path=root/'referencias/catalogo-fontes.json'
    data=json.loads(path.read_text())
    return {x['note_path']:x for x in data}


def ensure_index(root):
    directory=root/'indices'
    directory.mkdir(exist_ok=True)
    database=directory/'conhecimento.sqlite'
    with (directory/'indexacao.lock').open('a+') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        files=list(paths(root))
        catalog=root/'referencias/catalogo-fontes.json'
        fingerprint=[(str(p.relative_to(root)),k,p.stat().st_size,p.stat().st_mtime_ns) for p,k in files]
        fingerprint.append(('canonical_root',str(root)))
        fingerprint.append(('catalog','metadata',catalog.stat().st_size,catalog.stat().st_mtime_ns))
        signature=hashlib.sha256(json.dumps(fingerprint,ensure_ascii=False).encode()).hexdigest()
        state_path=directory/'estado.json'
        state=json.loads(state_path.read_text()) if state_path.exists() else {}
        if database.exists() and state.get('signature')==signature: return database,False,state
        registry=load_registry(root)
        by_id={item['id']:item for item in registry.values()}
        staging=directory/'conhecimento.next.sqlite'
        connection=sqlite3.connect(staging)
        connection.executescript('DROP TABLE IF EXISTS passages; DROP TABLE IF EXISTS documents; CREATE TABLE documents(id TEXT PRIMARY KEY,kind TEXT NOT NULL,metadata TEXT NOT NULL); CREATE VIRTUAL TABLE passages USING fts5(doc_id UNINDEXED,heading,text,start UNINDEXED,end UNINDEXED,tokenize="unicode61 remove_diacritics 2");')
        count=0
        document_count=0
        for path,kind in files:
            relative=str(path.relative_to(root))
            source=registry.get(relative,{})
            text=path.read_text(encoding='utf-8')
            if kind=='qa_source':
                identifier=re.search(r'^source_id:\s*(.+)$',text,re.M)
                if identifier:
                    try: source=by_id.get(json.loads(identifier.group(1)),{})
                    except json.JSONDecodeError: source=by_id.get(identifier.group(1).strip('\"\''),{})
            if source.get('search_status') in {'quarantined','no_text'}: continue
            if kind=='research_raw' and path.suffix=='.json':
                try: text='\n\n'.join(dict.fromkeys(json_text(json.loads(text))))
                except json.JSONDecodeError: continue
            if not text.strip(): continue
            heading=re.search(r'(?m)^# (.+)$',text)
            title=heading.group(1) if heading else path.stem
            doc_id=relative
            authority='derived_synthesis' if kind in {'qa','qa_source'} else ('public_source_not_diarized' if kind=='transcript' else 'external_research_or_metadata')
            if kind=='qa' and path.stem in {'construcao-de-clone-digital','memoria-rag-e-avaliacao'}: authority='external_research_synthesis'
            metadata={'path':relative,'kind':kind,'title':title,'source_id':source.get('id'),'source_url':source.get('url'),'source_date':source.get('date'),'quality_flags':source.get('quality_flags',[]),'review_status':source.get('review_status'),'search_status':source.get('search_status'),'editorial_notes':source.get('editorial_notes',{}),'authority':authority}
            connection.execute('INSERT INTO documents VALUES (?,?,?)',(doc_id,kind,json.dumps(metadata,ensure_ascii=False)))
            document_count+=1
            for question,fragment,start,end in passages(text,kind):
                connection.execute('INSERT INTO passages VALUES (?,?,?,?,?)',(doc_id,question,fragment,start,end))
                count+=1
        connection.commit()
        connection.close()
        staging.replace(database)
        state={'signature':signature,'documents':document_count,'passages':count,'indexed_files':len(files),'canonical_root':str(root),'method':'SQLite FTS5 lexical search; no embeddings'}
        state_path.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
        return database,True,state


def search(connection,root,query,kinds,limit,per_document):
    sql='SELECT p.doc_id,p.heading,p.text,p.start,p.end,d.metadata FROM passages AS p JOIN documents AS d ON d.id=p.doc_id WHERE passages MATCH ? AND d.kind IN ('+','.join('?' for _ in kinds)+') ORDER BY bm25(passages,0,0.4,1,0,0) LIMIT ?'
    rows=connection.execute(sql,[query]+kinds+[max(100,limit*10)])
    output=[]
    seen={}
    for doc_id,heading,text,start,end,raw in rows:
        if seen.get(doc_id,0)>=per_document: continue
        seen[doc_id]=seen.get(doc_id,0)+1
        metadata=json.loads(raw)
        url=metadata.get('source_url')
        if url and (metadata.get('source_id') or '').startswith('yt:') and start is not None: url+='&t='+str(int(start))+'s'
        output.append({**metadata,'absolute_path':str(root/doc_id),'heading':heading,'start_seconds':start,'end_seconds':end,'url_with_time':url,'evidence':text})
        if len(output)>=limit: break
    return output


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('consulta',nargs='?')
    parser.add_argument('--raiz',type=Path,default=ROOT)
    parser.add_argument('--camada',choices=['todas','qa','transcricoes','pesquisa','bibliografia'],default='todas')
    parser.add_argument('--limite',type=int,default=8)
    parser.add_argument('--status',action='store_true')
    args=parser.parse_args()
    root=args.raiz.resolve()
    if not (root/'Q&A').is_dir() or not (root/'referencias/catalogo-fontes.json').is_file():
        raise SystemExit('Base do Obsidian ausente ou incompleta: '+str(root))
    database,reindexed,state=ensure_index(root)
    if args.status or not args.consulta:
        print(json.dumps({'root':str(root),'database':str(database),'reindexed':reindexed,'index':state,'qa':json.loads((root/'etl/tratamento-qa.json').read_text())},ensure_ascii=False,indent=2))
        return
    terms=[]
    for word in re.findall(r'\w+',args.consulta):
        term=plain(word)
        if (len(term)>2 or term=='ia') and term not in STOP: terms.extend(ALIASES.get(term,[word.lower()]))
    terms=list(dict.fromkeys(terms))
    if not terms:
        print(json.dumps({'root':str(root),'results':[],'reason':'no_searchable_terms'},ensure_ascii=False)); return
    match='text : ('+' OR '.join('"'+t.replace('"','""')+'"*' for t in terms)+')'
    connection=sqlite3.connect('file:'+str(database)+'?mode=ro',uri=True)
    limit=max(1,args.limite)
    if args.camada=='todas':
        results=search(connection,root,match,['qa'],max(1,(limit+1)//2),1)
        results+=search(connection,root,match,['transcript'],max(1,limit-len(results)),2)
        if len(results)<limit: results+=search(connection,root,match,['research','research_raw','bibliography'],limit-len(results),1)
        results=results[:limit]
    else:
        layers={'qa':['qa','qa_source'],'transcricoes':['transcript'],'pesquisa':['research','research_raw'],'bibliografia':['bibliography']}
        results=search(connection,root,match,layers[args.camada],limit,2)
    connection.close()
    print(json.dumps({'root':str(root),'query':args.consulta,'search_terms':terms,'layer':args.camada,'reindexed':reindexed,'results':results,'note':'Q&A is derived; verify cited original passages for attribution. Raw research is not Davi teaching.'},ensure_ascii=False,indent=2))


if __name__=='__main__': main()

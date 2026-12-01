#!/usr/bin/env python3
"""Busca local, reconstruível e com proveniência no acervo e no vault."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import subprocess
import unicodedata
from concurrent.futures import ThreadPoolExecutor

BASE = Path(__file__).resolve().parents[1]
STOP = {'a','o','as','os','de','da','do','das','dos','e','em','um','uma','com','para','por','que','como','qual','quais','ao','no','na','nos','nas','se','sua','seu','suas','seus','mais','andre','cia','copywriting','use','criar'}

def tokens(text):
    text = ''.join(c for c in unicodedata.normalize('NFKD',text.lower()) if not unicodedata.combining(c))
    return [t for t in re.findall(r'[a-z0-9]+',text) if len(t)>1 and t not in STOP]

def layer(path):
    first=path.relative_to(BASE).parts[0]
    return first if first in ['q-a','brutos','tratados','pesquisas'] else 'referencias'

def files():
    return sorted(p for directory in ['q-a','brutos/fontes','tratados/fontes','pesquisas'] for p in (BASE/directory).rglob('*.md') if p.is_file() and p.name!='indice.md' and not str(p.relative_to(BASE)).startswith('q-a/temas'))

def build_index():
    paths=files()
    fingerprint=hashlib.sha256('\n'.join(f'{p.relative_to(BASE)}:{p.stat().st_mtime_ns}:{p.stat().st_size}' for p in paths).encode()).hexdigest()
    cache=BASE/'etl/cache-busca.sqlite'
    cache.parent.mkdir(parents=True,exist_ok=True)
    db=sqlite3.connect(cache)
    db.execute('CREATE TABLE IF NOT EXISTS settings (key TEXT PRIMARY KEY,value TEXT)')
    old=db.execute("SELECT value FROM settings WHERE key='fingerprint'").fetchone()
    if old and old[0]==fingerprint: return db
    db.execute('DROP TABLE IF EXISTS chunks')
    db.execute("CREATE VIRTUAL TABLE chunks USING fts5(path UNINDEXED,layer UNINDEXED,title,body,tokenize='unicode61 remove_diacritics 2')")
    with ThreadPoolExecutor(max_workers=8) as pool:
        bodies=list(pool.map(lambda path:(path,path.read_text(encoding='utf-8')),paths))
    for path,body in bodies:
        heading=next((line[2:] for line in body.splitlines() if line.startswith('# ')),path.stem)
        body=re.sub(r'^---\n.*?\n---\n','',body,flags=re.S)
        words=body.split()
        for start in range(0,len(words),155):
            db.execute('INSERT INTO chunks(path,layer,title,body) VALUES (?,?,?,?)',(str(path),layer(path),heading,' '.join(words[start:start+195])))
    db.execute("INSERT OR REPLACE INTO settings VALUES ('fingerprint',?)",(fingerprint,))
    db.commit()
    return db

def search(query,selected_layer,limit):
    terms=tokens(query)
    if not terms: terms=[t.lower() for t in re.findall(r'\w+',query) if len(t)>2][:8]
    if not terms: return []
    match=' OR '.join('"'+t.replace('"','')+'"' for t in dict.fromkeys(terms))
    db=build_index()
    params=[match]
    clause=''
    if selected_layer!='todas': clause=' AND layer=?';params.append(selected_layer)
    params.append(limit*4)
    rows=db.execute('SELECT path,layer,title,body,bm25(chunks,0,0,4,1) FROM chunks WHERE chunks MATCH ?'+clause+' ORDER BY bm25(chunks,0,0,4,1) LIMIT ?',params).fetchall()
    results=[]
    seen=set()
    for path,which,title,body,score in rows:
        if path in seen: continue
        seen.add(path)
        results.append({'path':path,'camada':which,'title':title,'excerpt':body,'score':score,'scope':'acervo-andre-cia'})
        if len(results)>=limit:break
    db.close()
    return results

def vault_search(vault,query,limit):
    terms=tokens(query)
    found=[]
    if not terms:return {'status':'sem-termos-especificos','results':found}
    try:
        process=subprocess.run(['rg','-l','-i','--max-filesize','2M','--glob','*.md','andr[eé]\\s+(luiz\\s+)?cia|ciaandre|copyhacks|copyu',str(vault)],capture_output=True,text=True,timeout=45)
        paths=[Path(line) for line in process.stdout.splitlines()]
        status='completed' if process.returncode in [0,1] else 'erro-rg'
    except subprocess.TimeoutExpired as exc:
        partial=exc.stdout or ''
        if isinstance(partial,bytes):partial=partial.decode('utf-8','replace')
        paths=[Path(line) for line in partial.splitlines()]
        status='parcial-por-tempo-limite'
    except FileNotFoundError:
        return {'status':'rg-nao-disponivel','results':found}
    for path in paths:
        if BASE==path or BASE in path.parents:continue
        if path.stat().st_size>2_000_000:continue
        try:body=path.read_text(encoding='utf-8')
        except (OSError,UnicodeError):continue
        norm=set(tokens(body))
        identity=bool(re.search(r'andr[eé]\s+(?:luiz\s+)?cia|ciaandre|copyhacks|copyu',body,re.I))
        hits=sum(1 for term in set(terms) if term in norm)
        if identity and hits:
            lines=body.splitlines()
            line_no=next((i for i,line in enumerate(lines) if any(t in ' '.join(tokens(line)) for t in terms)),0)
            found.append({'path':str(path),'camada':'vault','title':path.stem,'excerpt':'\n'.join(lines[max(0,line_no-1):line_no+5]),'score':hits,'scope':'contexto-externo-conferir-autoria'})
    return {'status':status,'results':sorted(found,key=lambda item:item['score'],reverse=True)[:limit]}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query')
    parser.add_argument('--camada',choices=['todas','q-a','brutos','tratados','pesquisas'],default='todas')
    parser.add_argument('--limite',type=int,default=8)
    parser.add_argument('--vault-todo',action='store_true')
    args=parser.parse_args()
    if not (BASE/'etl/configuracao.json').is_file():raise SystemExit('Base canônica ausente ou configuração não encontrada.')
    config=json.loads((BASE/'etl/configuracao.json').read_text())
    results=search(args.query,args.camada,args.limite)
    external=vault_search(Path(config['vault']),args.query,args.limite) if args.vault_todo else {'status':'nao-solicitado','results':[]}
    print(json.dumps({'query':args.query,'base':str(BASE),'results':results,'vault_results':external['results'],'vault_search_status':external['status'],'notes':'Resultados são passagens para conferência. Abra as notas e seus localizadores antes de atribuir ensinamentos.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

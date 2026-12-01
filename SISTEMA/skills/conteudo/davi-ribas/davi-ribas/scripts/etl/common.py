"""Paths, provenance and note serialization shared by the ETL phases."""
import datetime as dt
import hashlib
import json
from pathlib import Path
import re
from zoneinfo import ZoneInfo

DATE='2026-10-21'
PREFIX='SISTEMA/skills/conteudo/davi-ribas/davi-ribas'
VAULT=Path('~/Documents/Obsidian Vault/OS')


def sha256(path):
    digest=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1024*1024),b''): digest.update(block)
    return digest.hexdigest()


def digest_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def read_json(path,default=None):
    path=Path(path)
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else default


def write_json(path,data):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_suffix(path.suffix+'.tmp')
    temp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    temp.replace(path)


def slug(source_id):
    return source_id.replace(':','-').lower().replace('_','-')


def wiki(relative,label=None):
    relative=str(relative)
    if relative.endswith('.md'): relative=relative[:-3]
    return '[['+PREFIX+'/'+relative+('|'+label if label else '')+']]'


def frontmatter(metadata):
    return '---\n'+'\n'.join(k+': '+json.dumps(v,ensure_ascii=False) for k,v in metadata.items())+'\n---\n'


def note(root,relative,title,body,note_type='concept',sources=None,extra=None,confidence='medium'):
    relative=Path(relative)
    metadata={'id':'dr-'+re.sub(r'[^a-z0-9-]+','-',str(relative.with_suffix('')).lower()).strip('-'),'type':note_type,'status':'active','area':'marca','created':DATE,'updated':DATE,'sensitivity':'internal','sources':sources or [],'confidence':confidence,'review_after':None}
    body=('# '+title+'\n\n'+body.strip()+'\n').replace(chr(0x2014),';')
    if note_type=='source':
        metadata.update({'source_kind':'file','source_url':None,'source_path':None,'captured_at':dt.datetime.now(ZoneInfo('America/Recife')).isoformat(timespec='seconds'),'sha256':digest_text(body),'trust_status':'unreviewed'})
    if extra: metadata.update(extra)
    path=Path(root)/relative
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(frontmatter(metadata)+body,encoding='utf-8')
    return path


def markdown_body(text):
    if text.startswith('---\n'):
        parts=text.split('\n---',1)
        if len(parts)==2: return parts[1].lstrip('\n')
    return text


def clock(seconds):
    seconds=max(0,float(seconds))
    hours=int(seconds)//3600
    minute=(int(seconds)%3600)//60
    sec=seconds%60
    return (f'{hours:02d}:' if hours else '')+f'{minute:02d}:{sec:05.2f}'

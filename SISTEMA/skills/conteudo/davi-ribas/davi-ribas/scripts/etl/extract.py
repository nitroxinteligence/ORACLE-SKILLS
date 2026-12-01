"""Preserve the completed collection, tracking exact copies and transport redactions."""
import json
from pathlib import Path
import re
import shutil
from concurrent.futures import ThreadPoolExecutor,as_completed
from .common import sha256,write_json

SECRET_KEYS={'authorization','cookie','cookies','password','passwd','api_key','apikey','access_token','refresh_token','client_secret','http_headers','webhooklead','webhookeventos'}
TRANSPORT_KEYS={'formats','requested_formats','requested_downloads','automatic_captions','subtitles'}
SECRET_PATTERN=re.compile(r'\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{30,}|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_[A-Za-z0-9]{30,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----')


def sanitized(value,removed,path='',transport=False):
    if isinstance(value,dict):
        result={}
        for key,item in value.items():
            marker=(path+'.'+key).lstrip('.')
            if key.lower() in SECRET_KEYS or (transport and key in TRANSPORT_KEYS):
                removed.append(marker)
                continue
            result[key]=sanitized(item,removed,marker,transport)
        return result
    if isinstance(value,list): return [sanitized(item,removed,path,transport) for item in value]
    if isinstance(value,str):
        # Download signatures/IPs are transport state, not the audiovisual evidence.
        clean=re.sub(r'([?&](?:sig|lsig|signature|token|access_token|ip|pot|po_token)=)[^&\s"<>]+',r'\1[redacted]',value,flags=re.IGNORECASE)
        clean=SECRET_PATTERN.sub('[redacted-credential]',clean)
        if clean!=value: removed.append(path+':transport_or_credential')
        return clean
    return value


def copy_capture(source,target,root):
    target.parent.mkdir(parents=True,exist_ok=True)
    source_hash=sha256(source)
    removed=[]
    method='byte_identical_copy'
    if source.suffix=='.json':
        try:
            original=json.loads(source.read_text(encoding='utf-8'))
            data=sanitized(original,removed,transport=source.name.endswith('.info.json'))
            if removed:
                target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
                method='snapshot_with_transport_or_secret_fields_removed'
            else: shutil.copy2(source,target)
        except (UnicodeDecodeError,json.JSONDecodeError): shutil.copy2(source,target)
    elif source.suffix.lower() in {'.md','.txt','.html','.log','.jsonl','.csv','.py'}:
        try:
            original=source.read_text(encoding='utf-8',errors='strict')
        except UnicodeDecodeError:
            # Some HTTP captures keep a text suffix while the body remains gzip-compressed.
            # Preserve the response bytes instead of guessing or silently rewriting its encoding.
            shutil.copy2(source,target)
        else:
            clean=SECRET_PATTERN.sub('[redacted-credential]',original)
            if clean!=original:
                removed.append('credential_pattern')
                target.write_text(clean,encoding='utf-8')
                method='snapshot_with_credential_redaction'
            else: shutil.copy2(source,target)
    else: shutil.copy2(source,target)
    return {'origin':str(source),'destination':str(target.relative_to(root)),'source_sha256':source_hash,'loaded_sha256':sha256(target),'bytes':target.stat().st_size,'method':method,'removed_fields':sorted(set(removed))}


def run(workspace,root):
    workspace=Path(workspace)
    root=Path(root)
    entries=[]
    jobs=[]
    mapping=[(workspace/'work/davi','brutos/davi'),(workspace/'work/research','brutos/pesquisa'),(workspace/'outputs/agente-davi-ribas','brutos/entrega-original')]
    for origin,destination in mapping:
        for source in sorted(origin.rglob('*')):
            if not source.is_file() or source.is_symlink(): continue
            relative=source.relative_to(origin)
            if any(x in {'models','__pycache__','asr_chunks'} for x in relative.parts): continue
            if source.name.endswith(('.part','.tmp','.pyc')): continue
            jobs.append((source,root/destination/relative))
    # Files are independent. Eight bounded workers hide filesystem latency without loading media into memory.
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures=[pool.submit(copy_capture,source,target,root) for source,target in jobs]
        for future in as_completed(futures):
            entries.append(future.result())
            if len(entries)%100==0: print(json.dumps({'phase':'extract','files':len(entries),'expected':len(jobs)}),flush=True)
    entries.sort(key=lambda x:x['destination'])
    write_json(root/'etl/manifesto-extracao.json',{'phase':'extract','source_workspace':str(workspace),'files':entries,'model_weights_included':False,'partial_downloads_included':False})
    print(json.dumps({'phase':'extract','complete':True,'files':len(entries),'bytes':sum(x['bytes'] for x in entries)}),flush=True)
    return entries

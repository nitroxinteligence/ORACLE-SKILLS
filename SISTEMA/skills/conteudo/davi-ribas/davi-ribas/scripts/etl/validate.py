"""Validate data lineage, source coverage, Q&A citations and local links."""
import collections
import json
from pathlib import Path
import re
import os
from concurrent.futures import ThreadPoolExecutor
from .common import PREFIX,digest_text,markdown_body,read_json,sha256,write_json


def resolve(root,target,available):
    target=target.split('|',1)[0].split('#',1)[0].strip()
    if target.startswith(PREFIX+'/'): target=target[len(PREFIX)+1:]
    if target in available: return root/target
    if target+'.md' in available: return root/(target+'.md')
    return None


def run(root,verify_hashes=True):
    root=Path(root)
    records=read_json(root/'referencias/catalogo-fontes.json',[])
    if len(records)!=290 or len({r['id'] for r in records})!=290: raise RuntimeError('Source catalog mismatch')
    raw=read_json(root/'etl/manifesto-extracao.json',{})
    errors=[]
    available={str((Path(directory)/name).relative_to(root)) for directory,folders,files in os.walk(root) for name in files}
    if verify_hashes:
        def check(entry):
            path=root/entry['destination']
            if entry['destination'] not in available or sha256(path)!=entry['loaded_sha256']: return {'kind':'raw_hash','path':entry['destination']}
        with ThreadPoolExecutor(max_workers=8) as pool:
            errors.extend(item for item in pool.map(check,raw.get('files',[])) if item)
    notes=[p for p in (root/'Q&A').glob('*.md') if p.stem!='indice']
    if len(notes)!=36: errors.append({'kind':'qa_count','actual':len(notes)})
    questions=0
    source_ids=set()
    per_note=[]
    time_checks=0
    lookup={r['id']:r for r in records}
    for record in records:
        path=root/record['note_path']
        if not path.is_file() or sha256(path)!=record['note_sha256']:
            errors.append({'kind':'treated_source_hash','path':record['note_path']})
    for path in notes:
        text=path.read_text()
        sections=re.split(r'(?m)^##\s+',markdown_body(text))[1:]
        answers=[s for s in sections if '?' in s.split('\n',1)[0]]
        questions+=len(answers)
        if len(answers)<8: errors.append({'kind':'qa_density','path':str(path.relative_to(root)),'questions':len(answers)})
        for answer in answers:
            if '[[' not in answer or 'http' not in answer: errors.append({'kind':'missing_answer_reference','path':str(path.relative_to(root)),'question':answer.splitlines()[0]})
        for match in re.finditer(r'https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})(?:&amp;|&)t=(\d+)',text):
            source_id='yt:'+match.group(1)
            source_ids.add(source_id)
            source=lookup.get(source_id)
            if source and source.get('search_status') in {'quarantined','no_text'}: errors.append({'kind':'unusable_source_in_qa','path':str(path.relative_to(root)),'source_id':source_id})
            if not source or float(match.group(2))>(source.get('duration_seconds') or 0)+2: errors.append({'kind':'source_time','path':str(path.relative_to(root)),'source_id':source_id,'seconds':match.group(2)})
            else: time_checks+=1
        for match in re.finditer(r'https://www\.instagram\.com/(?:soudaviribas/)?reel/([A-Za-z0-9_-]+)/',text):
            source_id='ig:'+match.group(1)
            source_ids.add(source_id)
            if source_id not in lookup: errors.append({'kind':'unknown_instagram','id':source_id})
            elif lookup[source_id].get('search_status') in {'quarantined','no_text'}: errors.append({'kind':'unusable_source_in_qa','path':str(path.relative_to(root)),'source_id':source_id})
        per_note.append({'path':str(path.relative_to(root)),'questions':len(answers),'words':len(markdown_body(text).split())})
    link_count=0
    frontmatter_count=0
    for path in root.rglob('*.md'):
        relative=path.relative_to(root)
        if relative.parts[0]=='brutos': continue
        text=path.read_text()
        if chr(0x2014) in text: errors.append({'kind':'punctuation','path':str(relative)})
        if path.name not in ['SKILL.md','AGENTS.md','CLAUDE.md']:
            if not text.startswith('---\n'): errors.append({'kind':'frontmatter_missing','path':str(relative)})
            else:
                frontmatter_count+=1
                header=text.split('\n---',1)[0]
                for field in ['id','type','status','area','created','updated','sensitivity','sources','confidence','review_after']:
                    if not re.search(r'^'+field+r':',header,re.M): errors.append({'kind':'frontmatter_field','path':str(relative),'field':field})
                if re.search(r'^type:\s*[\"\']?source[\"\']?\s*$',header,re.M):
                    for field in ['source_kind','source_url','source_path','captured_at','sha256','trust_status']:
                        if not re.search(r'^'+field+r':',header,re.M): errors.append({'kind':'source_field','path':str(relative),'field':field})
                    declared=re.search(r'^sha256:\s*\"?([a-f0-9]{64})\"?\s*$',header,re.M)
                    if not declared or declared.group(1)!=digest_text(markdown_body(text)): errors.append({'kind':'source_body_hash','path':str(relative)})
        for target in re.findall(r'\[\[([^\]]+)\]\]',re.sub(r'`[^`\n]*`','',text)):
            # Nested numeric arrays are provenance fields, not Obsidian note references.
            if re.fullmatch(r'[0-9., +\-]+',target): continue
            link_count+=1
            if resolve(root,target,available) is None: errors.append({'kind':'wikilink','path':str(relative),'target':target})
    annex=read_json(root/'etl/qa-por-fonte.json',{})
    annex_files=[p for p in (root/'Q&A/por-fonte').glob('*.md') if p.stem!='indice']
    annex_questions=sum(len(re.findall(r'^##\s+.*\?',p.read_text(),re.M)) for p in annex_files)
    if not annex or not annex_files: errors.append({'kind':'source_qa_missing'})
    if len(annex_files)!=annex.get('covered_count') or annex_questions!=annex.get('question_count'): errors.append({'kind':'source_qa_count_mismatch'})
    for relative,expected in annex.get('input_sha256',{}).items():
        if sha256(root/relative)!=expected: errors.append({'kind':'source_qa_input_hash','path':relative})
    for entry in annex.get('covered',[]):
        path=root/entry['path']
        if not path.is_file() or sha256(path)!=entry['sha256']: errors.append({'kind':'source_qa_hash','path':entry['path']})
        source=lookup.get(entry['source_id'],{})
        if not source or source.get('search_status') in {'quarantined','no_text'}: errors.append({'kind':'source_qa_unusable','id':entry['source_id']})
        for match in re.finditer(r'https://www\.youtube\.com/watch\?v=([A-Za-z0-9_-]{11})(?:&amp;|&)t=(\d+)',path.read_text()):
            cited=lookup.get('yt:'+match.group(1))
            if not cited or float(match.group(2))>(cited.get('duration_seconds') or 0)+2: errors.append({'kind':'source_qa_time','path':entry['path'],'seconds':match.group(2)})
            else: time_checks+=1
    result={'status':'passed' if not errors else 'failed','source_records':len(records),'raw_files':len(raw.get('files',[])),'byte_identical_copies':sum(x['method']=='byte_identical_copy' for x in raw.get('files',[])),'sanitized_snapshots':sum(x['method']!='byte_identical_copy' for x in raw.get('files',[])),'qa_notes':len(notes),'qa_questions':questions,'qa_body_words':sum(x['words'] for x in per_note),'qa_source_notes':len(annex_files),'qa_source_questions':annex_questions,'qa_distinct_audiovisual_sources':len(source_ids),'youtube_time_links_checked':time_checks,'wikilinks_checked':link_count,'notes_with_schema':frontmatter_count,'raw_hashes_verified':verify_hashes,'per_note':per_note,'errors':errors,'human_audio_review':False,'person_fidelity_evaluation':False}
    write_json(root/'etl/validacao.json',result)
    print(json.dumps({k:v for k,v in result.items() if k not in ['per_note']},ensure_ascii=False),flush=True)
    if errors: raise RuntimeError(f'Validation failed with {len(errors)} issues; inspect etl/validacao.json')
    return result

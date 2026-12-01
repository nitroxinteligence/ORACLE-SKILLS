"""Normaliza legendas JSON3 em intermediários textuais com tempos."""
import argparse
import hashlib
import json
from pathlib import Path
import re

def normalize(source,raw_dir,output_dir):
    video_id=source['video_id']
    raw=raw_dir/f'{video_id}.pt-orig.json3'
    if not raw.exists():return None
    events=json.loads(raw.read_text()).get('events',[])
    segments=[]
    previous=''
    for event in events:
        text=re.sub(r'\s+',' ',''.join(s.get('utf8','') for s in event.get('segs',[]))).strip()
        if not text or text==previous:continue
        if previous and text.startswith(previous):text=text[len(previous):].strip()
        if not text:continue
        previous=text
        start=event.get('tStartMs',0)/1000
        segments.append({'start':start,'end':start+event.get('dDurationMs',0)/1000,'text':text})
    meta=raw_dir/f'{video_id}.info.json'
    info=json.loads(meta.read_text()) if meta.exists() else {}
    doc={**source,'title':info.get('title',source['title']),'published_date':info.get('upload_date'),'segments':segments,'raw_sha256':hashlib.sha256(raw.read_bytes()).hexdigest(),'words':sum(len(s['text'].split()) for s in segments)}
    (output_dir/f'{video_id}.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
    blocks=[]
    group=[]
    group_start=0
    for seg in segments:
        if not group:group_start=seg['start']
        group.append(seg['text'])
        if seg['end']-group_start>=28:
            blocks.append(f'[{int(group_start)//60:02d}:{int(group_start)%60:02d}] '+' '.join(group))
            group=[]
    if group:blocks.append(f'[{int(group_start)//60:02d}:{int(group_start)%60:02d}] '+' '.join(group))
    (output_dir/f'{video_id}.txt').write_text(f"{video_id} | {doc['title']} | {doc['url']}\nLegenda automática pública, sem diarização ou revisão humana integral.\n\n"+'\n\n'.join(blocks)+'\n')
    return {'source_id':source['source_id'],'words':doc['words'],'caption_sha256':doc['raw_sha256']}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--raw-dir',type=Path,required=True)
    parser.add_argument('--output-dir',type=Path,required=True)
    parser.add_argument('--limit',type=int)
    args=parser.parse_args()
    args.output_dir.mkdir(parents=True,exist_ok=True)
    selection=json.loads((args.root/'etl/selecionados-youtube.json').read_text())
    results=[]
    for source in selection[:args.limit]:
        result=normalize(source,args.raw_dir,args.output_dir)
        if result:results.append(result)
    print(json.dumps({'normalized':len(results),'results':results},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

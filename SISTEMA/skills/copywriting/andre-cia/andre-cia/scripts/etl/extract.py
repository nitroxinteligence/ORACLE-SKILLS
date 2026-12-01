"""Coleta pública pelo backend yt-dlp documentado no Agent Reach."""
import argparse
import concurrent.futures
import json
from pathlib import Path
import subprocess
import time

def collect(record, root, raw):
    vid = record['video_id']
    log_path = raw / f'{vid}.log'
    files = list(raw.glob(f'{vid}.*.json3'))
    meta = raw / f'{vid}.info.json'
    if not files or not meta.exists():
        cmd = ['yt-dlp','--ignore-errors','--no-warnings','--no-progress','--socket-timeout','25','--retries','1','--write-sub','--write-auto-sub','--sub-langs','pt-orig','--sub-format','json3','--skip-download','--write-info-json','--no-playlist','-o',str(raw/'%(id)s'),record['url']]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=160)
            log_path.write_text(result.stdout+result.stderr)
        except subprocess.TimeoutExpired:
            log_path.write_text('Tempo limite de coleta: 160 segundos.\n')
        files = list(raw.glob(f'{vid}.*.json3'))
    status = 'legenda-extraida' if files else 'sem-legenda-extraida'
    if meta.exists():
        info = json.loads(meta.read_text())
        record.update({'published_date':info.get('upload_date'),'duration_seconds':info.get('duration') or record.get('duration_seconds'),'title':info.get('title') or record['title'],'channel':info.get('channel') or record['channel']})
    result = {**record, 'status':status, 'caption_files':[p.name for p in files], 'metadata_acquired':meta.exists(), 'captured_at':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())}
    (root/'etl'/'estados'/f'{vid}.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'id':vid,'status':status,'title':record['title']},ensure_ascii=False),flush=True)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--raw-dir',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=2)
    parser.add_argument('--limit',type=int)
    args=parser.parse_args()
    args.raw_dir.mkdir(parents=True,exist_ok=True)
    (args.root/'etl'/'estados').mkdir(parents=True,exist_ok=True)
    records=json.loads((args.root/'etl'/'selecionados-youtube.json').read_text())
    if args.limit: records=records[:args.limit]
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        results=list(pool.map(lambda r:collect(r,args.root,args.raw_dir),records))
    (args.root/'etl'/'extracao-youtube.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'total':len(results),'captions':sum(r['status']=='legenda-extraida' for r in results)},ensure_ascii=False),flush=True)

if __name__=='__main__': main()

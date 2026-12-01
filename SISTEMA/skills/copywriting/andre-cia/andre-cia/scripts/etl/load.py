"""Carga inicial validada, sem sobrescrever biblioteca existente."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
from validate import validate

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2])
    parser.add_argument('--destination',type=Path,required=True)
    args=parser.parse_args()
    result=validate(args.root)
    if not result['passed']:raise SystemExit(json.dumps(result,ensure_ascii=False))
    if args.destination.exists():raise SystemExit('Destino já existe. Esta carga inicial não sobrescreve acervos; use manutenção com nova captura.')
    args.destination.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.andre-cia-carga-',dir=args.destination.parent) as temporary:
        staging=Path(temporary)/'andre-cia'
        shutil.copytree(args.root,staging,ignore=shutil.ignore_patterns('__pycache__','*.sqlite','*.sqlite-*'))
        check=validate(staging)
        if not check['passed']:raise SystemExit(json.dumps(check,ensure_ascii=False))
        staging.rename(args.destination)
    files=[p for p in args.destination.rglob('*') if p.is_file()]
    with ThreadPoolExecutor(max_workers=8) as pool:
        hashes=dict(pool.map(lambda p:(str(p.relative_to(args.destination)),hashlib.sha256(p.read_bytes()).hexdigest()),files))
    receipt={'loaded_at_utc':datetime.now(timezone.utc).isoformat(),'source_root':str(args.root.resolve()),'destination':str(args.destination),'validation':result,'file_count_before_receipt':len(hashes),'sha256':hashes,'mode':'carga-inicial-sem-sobrescrita'}
    (args.destination/'etl/recibo-carga.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'destination':str(args.destination),'files':len(hashes)+1,'qa':result['qa_count'],'sources':result['sources']},ensure_ascii=False))

if __name__=='__main__':main()

"""Explicit ETL phases; importing this module does not fetch or modify sources."""
import argparse
import json
from pathlib import Path
from etl import extract,transform,source_qa,validate,load


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('fase',choices=['extrair','tratar-fontes','tratar-qa','validar','carregar'])
    parser.add_argument('--workspace',type=Path)
    parser.add_argument('--biblioteca',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--qa',type=Path,nargs='*',default=[])
    parser.add_argument('--destino',type=Path)
    parser.add_argument('--skill',type=Path)
    args=parser.parse_args()
    if args.fase in ['extrair','tratar-fontes'] and not args.workspace: parser.error('--workspace is required for this phase')
    if args.fase=='extrair': result=extract.run(args.workspace,args.biblioteca)
    elif args.fase=='tratar-fontes': result=transform.run_sources(args.workspace,args.biblioteca)
    elif args.fase=='tratar-qa':
        result=transform.load_qa(args.biblioteca,args.qa)
        annex=source_qa.run(args.biblioteca)
        result['source_qa']={key:annex[key] for key in ['covered_count','excluded_count','question_count']}
        transform.write_indexes(args.biblioteca)
    elif args.fase=='validar': result=validate.run(args.biblioteca)
    else:
        if not args.destino or not args.skill: parser.error('--destino and --skill are required for loading')
        result=load.run(args.biblioteca,args.destino,args.skill)
    print(json.dumps({'fase':args.fase,'result':result if isinstance(result,dict) else {'records':len(result)}},ensure_ascii=False),flush=True)


if __name__=='__main__': main()

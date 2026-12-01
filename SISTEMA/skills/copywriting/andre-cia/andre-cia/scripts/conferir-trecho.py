#!/usr/bin/env python3
"""Recupera uma passagem curta de legenda pública para conferência."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import tempfile

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source_id')
    parser.add_argument('--inicio',type=float,required=True)
    parser.add_argument('--fim',type=float,required=True)
    parser.add_argument('--max-palavras',type=int,default=120)
    args=parser.parse_args()
    base=Path(__file__).resolve().parents[1]
    sources=json.loads((base/'etl/corpus.json').read_text())['sources']
    source=next((s for s in sources if s['source_id']==args.source_id),None)
    if not source or not source.get('video_id'):raise SystemExit('Fonte de vídeo não encontrada no manifesto.')
    if args.inicio<0 or args.fim<=args.inicio or args.fim-args.inicio>300:raise SystemExit('Selecione um intervalo de até 300 segundos, com fim posterior ao início.')
    with tempfile.TemporaryDirectory(prefix='andre-cia-conferencia-') as directory:
        cmd=['yt-dlp','--no-warnings','--no-progress','--write-sub','--write-auto-sub','--sub-langs','pt-orig','--sub-format','json3','--skip-download','--no-playlist','-o',str(Path(directory)/'%(id)s'),source['url']]
        result=subprocess.run(cmd,capture_output=True,text=True,timeout=160)
        paths=list(Path(directory).glob('*.json3'))
        if not paths:raise SystemExit('Legenda não recuperada. Confira o acesso pela cadeia de alternativas documentada no Agent Reach.\n'+result.stderr[-900:])
        events=json.loads(paths[0].read_text()).get('events',[])
        parts=[]
        for event in events:
            start=event.get('tStartMs',0)/1000
            if args.inicio<=start<=args.fim:
                text=re.sub(r'\s+',' ',''.join(s.get('utf8','') for s in event.get('segs',[]))).strip()
                if text and (not parts or text!=parts[-1]):parts.append(text)
        text=' '.join(parts)
        limit=max(1,min(args.max_palavras,120))
        print(json.dumps({'source_id':source['source_id'],'url':source['url']+'&t='+str(int(args.inicio)),'intervalo':[args.inicio,args.fim],'trecho':' '.join(text.split()[:limit]),'truncated':len(text.split())>limit,'limit':'Legenda automática para conferência interna; atribuição contextual, sem revisão de áudio.'},ensure_ascii=False,indent=2))

if __name__=='__main__':main()

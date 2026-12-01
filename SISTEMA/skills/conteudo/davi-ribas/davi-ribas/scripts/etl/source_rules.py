"""Conservative search cleanup; original captures remain unchanged."""
from collections import Counter
import re


def clean_segments(segments,duration,local_asr):
    output=[]
    previous=''
    repeated=0
    changes=[]
    for segment in segments:
        text=segment.get('text','').strip()
        if local_asr:
            normalized=re.sub(r'\s+',' ',text.lower())
            repeated=repeated+1 if normalized==previous else 1
            previous=normalized
            if repeated>=4:
                changes.append('consecutive_asr_repeat_removed')
                continue
            tokens=re.findall(r'\w+',text.lower())
            if len(tokens)>=30 and Counter(tokens).most_common(1)[0][1]/len(tokens)>.65:
                changes.append('dominant_repeated_token_segment_removed')
                continue
            patterns=[r'\b(\w+)(?:[\s,.;:!?]+\1){7,}\b',r'\b((?:\w+[ \t]+){1,4}\w+)(?:[\s,.;:!?]+\1){5,}\b']
            matches=[m for pattern in patterns if (m:=re.search(pattern,text,re.IGNORECASE))]
            if matches:
                text=text[:min(m.start() for m in matches)].strip()
                changes.append('obvious_asr_loop_suffix_removed')
        start=max(0,float(segment.get('start',0)))
        end=float(segment.get('end',start+segment.get('duration',0)))
        if not text or (duration and start>=duration): continue
        output.append({'start':start,'end':min(end,duration) if duration else end,'text':re.sub(r'\s+',' ',text).strip()})
    return output,sorted(set(changes))

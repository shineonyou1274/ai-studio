#!/usr/bin/env python3
"""Check SRT line length, timing overlaps, and likely Korean phrase breaks."""
import argparse,csv,re,sys
from pathlib import Path
TIME=re.compile(r'(?P<a>\d{2}:\d{2}:\d{2}[,.]\d{3})\s*-->\s*(?P<b>\d{2}:\d{2}:\d{2}[,.]\d{3})')
JOSA_END=('은','는','이','가','을','를','에','에서','에게','한테','으로','로','와','과','도','만','의','부터','까지','처럼','보다')
DETERMINERS={'이','그','저','내','네','제','우리','저희','새','헌','온갖','모든','어떤','무슨','한','두','세','네','몇','각','온'}
def sec(s):
 h,m,tail=s.replace(',', '.').split(':'); return int(h)*3600+int(m)*60+float(tail)
def parse(path):
 text=path.read_text(encoding='utf-8-sig',errors='replace'); blocks=re.split(r'\r?\n\s*\r?\n',text.strip()); cues=[]
 for block in blocks:
  ls=block.splitlines(); ix=next((i for i,x in enumerate(ls) if TIME.search(x)),None)
  if ix is None: continue
  m=TIME.search(ls[ix]); cues.append({'id':ls[0].strip() if ix else str(len(cues)+1),'start':sec(m['a']),'end':sec(m['b']),'lines':ls[ix+1:]})
 return cues
def issues(cues,max_chars,max_cps):
 out=[]
 for i,c in enumerate(cues):
  duration=c['end']-c['start']; text=''.join(c['lines']); cps=len(text)/duration if duration>0 else float('inf')
  for n,line in enumerate(c['lines'],1):
   if len(line)>max_chars: out.append((c['id'],f'line {n} length',f'{len(line)} chars > {max_chars}',line))
  if duration<=0: out.append((c['id'],'invalid timing','end must be after start',text))
  elif duration<1 or duration>6: out.append((c['id'],'duration',f'{duration:.2f}s outside 1–6s',text))
  if duration>0 and cps>max_cps: out.append((c['id'],'reading speed',f'{cps:.1f} chars/s > {max_cps}',text))
  if len(c['lines'])>2: out.append((c['id'],'line count',f'{len(c["lines"])} lines > 2',text))
  for j,line in enumerate(c['lines'][:-1]):
   left=line.strip().split(); right=c['lines'][j+1].strip().split()
   if not left or not right: continue
   last=left[-1]; first=right[0]
   # Flag dangling Korean determiners and noun particles stranded at line ends.
   if last in DETERMINERS or re.search(r'(?:'+ '|'.join(JOSA_END) + r')$',last):
    out.append((c['id'],'possible phrase break',f'line {j+1} ends in a determiner/particle before next line',f'{line} / {c["lines"][j+1]}'))
  if i+1<len(cues) and c['end']>cues[i+1]['start']:
   out.append((c['id'],'overlap',f'overlaps cue {cues[i+1]["id"]} by {c["end"]-cues[i+1]["start"]:.3f}s',text))
 return out
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument('srt',type=Path); p.add_argument('--output',type=Path); p.add_argument('--max-chars',type=int,default=14); p.add_argument('--max-cps',type=float,default=12)
 a=p.parse_args(); cues=parse(a.srt); found=issues(cues,a.max_chars,a.max_cps)
 rows=[['cue','issue','detail','text']]+[list(x) for x in found]
 if a.output:
  a.output.parent.mkdir(parents=True,exist_ok=True)
  with a.output.open('w',encoding='utf-8',newline='') as f: csv.writer(f).writerows(rows)
 else:
  w=csv.writer(sys.stdout,lineterminator='\n'); w.writerows(rows)
 print(f'cues={len(cues)} issues={len(found)}',file=sys.stderr)
 print(f'EXIT {1 if found else 0}',file=sys.stderr)
 return 1 if found else 0
if __name__=='__main__': raise SystemExit(main())

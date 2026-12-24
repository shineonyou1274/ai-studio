#!/usr/bin/env python3
"""Mix a silent edit, looping BGM, dialogue, and timed SFX with automatic music ducking."""
import argparse,csv,math,os,re,shutil,subprocess,sys
from pathlib import Path
import cv2

def ffmpeg():
 exe=os.environ.get('FFMPEG') or shutil.which('ffmpeg')
 if exe: return exe
 try:
  import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
 except ImportError: raise RuntimeError('ffmpeg not found; install ffmpeg or imageio-ffmpeg')
def dialogue_ranges(ff,path,duration,threshold):
 cmd=[ff,'-hide_banner','-i',str(path),'-af',f'silencedetect=noise={threshold}dB:d=0.08','-f','null','-']
 r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding='utf-8',errors='replace')
 if r.returncode: raise RuntimeError('could not analyze dialogue: '+r.stderr[-800:])
 starts=[float(x) for x in re.findall(r'silence_start:\s*([\d.]+)',r.stderr)]
 ends=[float(x) for x in re.findall(r'silence_end:\s*([\d.]+)',r.stderr)]
 ranges=[]; cursor=0.0
 for idx,s in enumerate(starts):
  s=min(duration,max(0,s))
  if s>cursor: ranges.append((cursor,s))
  if idx<len(ends): cursor=min(duration,max(s,ends[idx]))
  else: cursor=duration
 if cursor<duration: ranges.append((cursor,duration))
 return [(s,e) for s,e in ranges if e-s>.02]
def expr_quote(s): return s.replace("'","\\'")
def duck_expr(events,ramp=.06):
 env=[]
 for start,end,db in events:
  amp=10**(-db/20)
  s=max(0,start); e=max(s,end); r=min(ramp,max(.005,(e-s)/2))
  env.append(f"if(lt(t,{s+r:.4f}),1-(1-{amp:.6f})*(t-{s:.4f})/{r:.4f},if(lt(t,{e:.4f}),{amp:.6f},if(lt(t,{e+r:.4f}),{amp:.6f}+(1-{amp:.6f})*(t-{e:.4f})/{r:.4f},1)))")
 if not env: return '1'
 result=env[0]
 for item in env[1:]: result=f'min({result},{item})'
 return result
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('video',type=Path); p.add_argument('bgm',type=Path); p.add_argument('output',type=Path)
 p.add_argument('--dub',type=Path); p.add_argument('--sfx-csv',type=Path,help='columns: file,start_sec,volume_db[,duration_sec]')
 p.add_argument('--duck-dialogue-db',type=float,default=10); p.add_argument('--duck-sfx-db',type=float,default=8); p.add_argument('--silence-db',type=float,default=-42); p.add_argument('--bgm-db',type=float,default=0)
 a=p.parse_args(); ff=ffmpeg()
 cap=cv2.VideoCapture(str(a.video));
 if not cap.isOpened(): p.error(f'cannot open video {a.video}')
 fps=cap.get(cv2.CAP_PROP_FPS) or 24; duration=(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)/fps; cap.release()
 if duration<=0: p.error('video duration could not be read')
 inputs=[a.video,a.bgm]; audio_refs=[]; duck_events=[]
 if a.dub:
  inputs.append(a.dub); audio_refs.append(f'[{len(inputs)-1}:a]aresample=48000[dub]');
  duck_events.extend((s,e,a.duck_dialogue_db) for s,e in dialogue_ranges(ff,a.dub,duration,a.silence_db))
 sfx=[]
 if a.sfx_csv:
  with a.sfx_csv.open('r',encoding='utf-8-sig',newline='') as f:
   for row in csv.DictReader(f):
    file=Path(row['file']); file=file if file.is_absolute() else a.sfx_csv.parent/file
    start=float(row['start_sec']); vol=float(row['volume_db']); leng=float(row.get('duration_sec') or .5)
    if start<0 or leng<=0: raise ValueError(f'invalid SFX timing in row {row}')
    inputs.append(file); idx=len(inputs)-1; delay=round(start*1000)
    audio_refs.append(f'[{idx}:a]aresample=48000,adelay={delay}|{delay},volume={vol:.2f}dB[sfx{len(sfx)}]')
    sfx.append((idx,start,vol,leng)); duck_events.append((start,start+leng,a.duck_sfx_db))
 graph=[]
 # BGM envelope is expressed in ffmpeg's volume expression language; escape separators for filtergraph parsing.
 graph.append(f"[1:a]aresample=48000,volume='{expr_quote(duck_expr(duck_events))}',volume={a.bgm_db:.2f}dB[bgm]")
 graph.extend(audio_refs)
 mix_inputs=['[bgm]']+(['[dub]'] if a.dub else [])+[f'[sfx{i}]' for i in range(len(sfx))]
 graph.append(''.join(mix_inputs)+f'amix=inputs={len(mix_inputs)}:duration=longest:normalize=0,alimiter=limit=0.95[aout]')
 args=[ff,'-hide_banner','-y','-i',str(a.video),'-stream_loop','-1','-i',str(a.bgm)]
 if a.dub: args+=['-i',str(a.dub)]
 for idx,start,vol,leng in sfx: args+=['-i',str(inputs[idx])]
 args+=['-filter_complex',';'.join(graph),'-map','0:v:0','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-t',f'{duration:.3f}','-movflags','+faststart',str(a.output)]
 a.output.parent.mkdir(parents=True,exist_ok=True)
 r=subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.PIPE,encoding='utf-8',errors='replace')
 print(r.stdout,end='')
 print(r.stderr[-3000:],end='',file=sys.stderr)
 if r.returncode:
  print(f'EXIT {r.returncode}')
  return r.returncode
 print(f'output={a.output} duration={duration:.2f}s dialogue_duck_ranges={len(dialogue_ranges(ff,a.dub,duration,a.silence_db)) if a.dub else 0} sfx={len(sfx)}')
 print('EXIT 0')
 return 0
if __name__=='__main__':
 try: raise SystemExit(main())
 except Exception as e: print(f'ERROR: {e}',file=sys.stderr); raise SystemExit(1)

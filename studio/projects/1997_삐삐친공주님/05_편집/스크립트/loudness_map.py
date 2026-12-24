#!/usr/bin/env python3
"""Export half-second EBU R128 momentary loudness and sample peak rows to CSV."""
import argparse, csv, math, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path
import numpy as np

def ffmpeg_path():
    exe=os.environ.get('FFMPEG') or shutil.which('ffmpeg')
    if exe: return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError: raise RuntimeError('ffmpeg not found (install ffmpeg or imageio-ffmpeg)')

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('output',type=Path); p.add_argument('audio',nargs='+',type=Path); p.add_argument('--interval',type=float,default=.5); p.add_argument('--silence-db',type=float,default=-60)
    a=p.parse_args()
    if a.interval<=0: p.error('interval must be positive')
    ff=ffmpeg_path(); rows=[]; rate=48000; channels=2; samples_per=round(rate*a.interval)*channels
    for path in a.audio:
        cmd=[ff,'-hide_banner','-loglevel','verbose','-nostats','-i',str(path),'-vn','-af','ebur128=framelog=verbose','-f','f32le','-acodec','pcm_f32le','-ar',str(rate),'-ac',str(channels)]
        with tempfile.NamedTemporaryFile(suffix='.f32',delete=False) as raw:
            raw_path=Path(raw.name)
        raw_path.unlink(missing_ok=True)  # ffmpeg needs a non-existing destination unless -y is passed.
        try:
            r=subprocess.run(cmd+[str(raw_path)],stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,encoding='utf-8',errors='replace')
            log=r.stderr
            data=np.fromfile(raw_path,dtype='<f4')
        finally:
            raw_path.unlink(missing_ok=True)
        if r.returncode: raise RuntimeError(f"ffmpeg failed for {path}: {log[-1200:]}")
        chunks=math.ceil(len(data)/samples_per)
        measured=[]
        # ebur128's 100 ms frame log includes momentary loudness (M); map nearest point into each half-second bin.
        for line in log.splitlines():
            m=re.search(r't:\s*([\d.]+).*?\bM:\s*(-?inf|-?[\d.]+)',line,re.I)
            if m:
                try: measured.append((float(m.group(1)),float(m.group(2))))
                except ValueError: measured.append((float(m.group(1)),-120.0))
        for i in range(chunks):
            block=data[i*samples_per:(i+1)*samples_per]; start=i*a.interval; end=start+len(block)/(rate*channels)
            peak=float(np.max(np.abs(block))) if len(block) else 0.0
            peak_db=20*math.log10(peak) if peak>0 else -120.0
            center=(start+end)/2
            near=min(measured,key=lambda q:abs(q[0]-center))[1] if measured else -120.0
            silent=peak_db<a.silence_db or near<=-70
            rows.append([str(path),f'{start:.3f}',f'{end:.3f}',f'{near:.1f}',f'{peak_db:.1f}',str(silent).lower()])
        print(f"{path}: intervals={chunks} silent={sum(x[5]=='true' for x in rows if x[0]==str(path))}")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    with a.output.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f); w.writerow(['file','start_sec','end_sec','momentary_lufs','sample_peak_dbfs','silent']); w.writerows(rows)
    print(f'CSV {a.output} rows={len(rows)}')
    print('EXIT 0')
    return 0
if __name__=='__main__':
    try: raise SystemExit(main())
    except Exception as e: print(f'ERROR: {e}',file=sys.stderr); print('EXIT 1'); raise SystemExit(1)

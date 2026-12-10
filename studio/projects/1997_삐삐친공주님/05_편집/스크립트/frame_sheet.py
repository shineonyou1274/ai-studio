#!/usr/bin/env python3
"""Make a timestamped thumbnail grid from a video."""
import argparse
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('video',type=Path); p.add_argument('output',type=Path)
    p.add_argument('--interval',type=float,default=.5); p.add_argument('--thumb-width',type=int,default=240)
    p.add_argument('--columns',type=int,default=4); p.add_argument('--quality',type=int,default=82)
    a=p.parse_args()
    if a.interval<=0 or a.columns<=0: p.error('interval and columns must be positive')
    cap=cv2.VideoCapture(str(a.video))
    if not cap.isOpened(): p.error(f'cannot open video: {a.video}')
    fps=cap.get(cv2.CAP_PROP_FPS) or 24; count=cap.get(cv2.CAP_PROP_FRAME_COUNT); duration=count/fps if count else 0
    items=[]; t=0.0
    while t<duration:
        cap.set(cv2.CAP_PROP_POS_MSEC,t*1000); ok,frame=cap.read()
        if ok:
            h,w=frame.shape[:2]; tw=a.thumb_width; th=max(1,round(h*tw/w))
            rgb=cv2.cvtColor(cv2.resize(frame,(tw,th),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)
            items.append((t,Image.fromarray(rgb)))
        t+=a.interval
    cap.release()
    if not items: p.error('no frames decoded')
    font=ImageFont.load_default(); pad=8; label_h=24; cell_w=a.thumb_width+2*pad; cell_h=items[0][1].height+label_h+2*pad
    rows=(len(items)+a.columns-1)//a.columns
    sheet=Image.new('RGB',(a.columns*cell_w,rows*cell_h),(28,28,28)); d=ImageDraw.Draw(sheet)
    for i,(sec,img) in enumerate(items):
        x=(i%a.columns)*cell_w+pad; y=(i//a.columns)*cell_h+pad
        sheet.paste(img,(x,y)); d.text((x,y+img.height+3),f'{sec:.2f}s',font=font,fill='white')
    a.output.parent.mkdir(parents=True,exist_ok=True); sheet.save(a.output,'JPEG',quality=a.quality,optimize=True)
    print(f'frames={len(items)} grid={a.columns}x{rows} size={a.output.stat().st_size} bytes')
    print('EXIT 0')
    return 0
if __name__=='__main__': raise SystemExit(main())

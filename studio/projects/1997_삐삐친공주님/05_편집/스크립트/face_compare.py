#!/usr/bin/env python3
"""Compare a registered face with sampled video faces in a compact JPG sheet."""
from __future__ import annotations
import argparse
import sys
from pathlib import Path
import cv2
import numpy as np

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("reference", type=Path, help="registered face image")
    ap.add_argument("video", type=Path)
    ap.add_argument("output", type=Path, help="temporary JPG path")
    ap.add_argument("--interval", type=float, default=.5)
    ap.add_argument("--times", type=float, nargs="*", help="explicit sample seconds")
    ap.add_argument("--max-kb", type=int, default=500)
    ap.add_argument("--fallback", choices=["center", "error"], default="center")
    a = ap.parse_args()
    raw = np.fromfile(a.reference, dtype=np.uint8)
    ref = cv2.imdecode(raw, cv2.IMREAD_COLOR) if raw.size else None
    cap = cv2.VideoCapture(str(a.video))
    if ref is None or not cap.isOpened():
        ap.error("cannot open reference image or video")
    h0, w0 = ref.shape[:2]
    detector_cls = getattr(cv2, "CascadeClassifier", None)
    cascade = detector_cls(str(Path(cv2.data.haarcascades) / "haarcascade_frontalface_default.xml")) if detector_cls and hasattr(cv2, "data") else None
    faces = cascade.detectMultiScale(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), 1.1, 5, minSize=(24,24)) if cascade is not None and not cascade.empty() else []
    if len(faces):
        x,y,w,h=max(faces,key=lambda r:r[2]*r[3]); ref=ref[y:y+h,x:x+w]
    else:
        side=min(h0,w0); x=(w0-side)//2; y=(h0-side)//2; ref=ref[y:y+side,x:x+side]
    rh,rw=ref.shape[:2]
    fps=cap.get(cv2.CAP_PROP_FPS) or 24; n=cap.get(cv2.CAP_PROP_FRAME_COUNT); duration=n/fps if n else 0
    times=a.times if a.times else np.arange(0, duration, a.interval).tolist()
    if not times: ap.error("video has no sampleable frames")
    detector=cascade
    rows=[]
    for sec in times:
        cap.set(cv2.CAP_PROP_POS_MSEC, max(0,sec)*1000); ok,frame=cap.read()
        if not ok: continue
        boxes=detector.detectMultiScale(cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY),1.1,5,minSize=(24,24)) if detector is not None and not detector.empty() else []
        if len(boxes):
            x,y,w,h=max(boxes,key=lambda r:r[2]*r[3]); crop=frame[y:y+h,x:x+w]
        elif a.fallback=="center":
            fh,fw=frame.shape[:2]; side=min(fh,fw); x=(fw-side)//2; y=(fh-side)//2; crop=frame[y:y+side,x:x+side]
        else: continue
        crop=cv2.resize(crop,(rw,rh),interpolation=cv2.INTER_AREA)
        pair=np.hstack((ref,crop))
        cv2.putText(pair,f"{sec:.2f}s",(6,rh-8),cv2.FONT_HERSHEY_SIMPLEX,max(.4,rw/300),(255,255,255),1,cv2.LINE_AA)
        rows.append(pair)
    cap.release()
    if not rows: ap.error("no frames sampled; check timestamps or fallback setting")
    a.output.parent.mkdir(parents=True,exist_ok=True)
    # Reduce image dimensions and JPEG quality until within requested byte limit.
    max_bytes=a.max_kb*1024; scale=1.0; quality=88
    while True:
        sheet=np.vstack([cv2.resize(r,None,fx=scale,fy=scale,interpolation=cv2.INTER_AREA) for r in rows])
        ok,data=cv2.imencode('.jpg',sheet,[cv2.IMWRITE_JPEG_QUALITY,quality])
        if ok and len(data)<=max_bytes: a.output.write_bytes(data.tobytes()); break
        if quality>35: quality-=8
        elif scale>.18: scale*=.82; quality=72
        else: a.error(f"cannot fit sheet under {a.max_kb} KB")
    print(f"frames={len(rows)} size={a.output.stat().st_size} bytes mode={'detected' if len(faces) else 'fixed center crop'}")
    print('EXIT 0')
    return 0
if __name__=="__main__":
    try: sys.exit(main())
    except Exception as e: print(f"ERROR: {e}",file=sys.stderr); print('EXIT 1'); sys.exit(1)

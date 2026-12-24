import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    segs,info=m.transcribe(a,beam_size=5,vad_filter=True)
    print(f.split('/')[-1],info.language,round(info.language_probability,2),' | '.join(f"{s.start:.1f} {s.text.strip()}" for s in segs),flush=True)

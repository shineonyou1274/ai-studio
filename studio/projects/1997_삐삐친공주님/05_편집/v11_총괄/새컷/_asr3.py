import subprocess,os
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
out=open("받아쓰기_N6t2t3.txt","w",encoding="utf-8")
for n in ["N6_도현찹쌀떡_t2","N6_도현찹쌀떡_t3"]:
    subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp4","-vn","-ar","16000","-ac","1","_t3.wav"],check=True)
    s,info=m.transcribe("_t3.wav",language="ko",word_timestamps=True)
    out.write(n+" "+" ".join("%s[%s-%s]"%(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words)+"\n"); out.flush()
os.remove("_t3.wav")

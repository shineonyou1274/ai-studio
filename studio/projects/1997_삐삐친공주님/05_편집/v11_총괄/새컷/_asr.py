import subprocess,os,sys
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
out=open("받아쓰기_N1N3.txt","w",encoding="utf-8")
for n in ["N1_유진빵떡_t1","N2_유진왕관_t1","N3_세라그래서왜_t1","우유붓기_t1","우유붓기_t2"]:
    subprocess.run(["ffmpeg","-v","error","-y","-i",n+".mp4","-vn","-ar","16000","-ac","1","_t.wav"],check=True)
    s,info=m.transcribe("_t.wav",word_timestamps=True)
    w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words]
    out.write("%s lang=%s p=%.2f %s\n"%(n,info.language,info.language_probability,w))
    out.flush()
os.remove("_t.wav")

import re,json,subprocess,sys
T=json.load(open('times.json'))
ev=[]
for l in open('subs.ass'):
    m=re.match(r'Dialogue: \d,(\S+),(\S+),(DO|KO),',l)
    if m:
        f=lambda x:(lambda h,mi,s:int(h)*3600+int(mi)*60+float(s))(*x.split(':'))
        ev.append((f(m[1])-0.15,f(m[2])+0.1))
duck='+'.join(f"between(t,{a:.2f},{b:.2f})" for a,b in ev)
total=T['23_hand'][1]
a0=T['01_boys'][0]; a1=T['12_stomp'][0]+0.25
b0=T['16_taeo'][0]-0.15; b1=total
GA,DA=float(sys.argv[1]),float(sys.argv[2]); GB,DB=float(sys.argv[3]),float(sys.argv[4])
fc=(f"[1:a]atrim=0:{a1-a0},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,equalizer=f=3000:width_type=o:w=1.5:g=-4,"
    f"afade=t=in:d=0.3,afade=t=out:st={a1-a0-0.08}:d=0.08,adelay={int(a0*1000)}|{int(a0*1000)},apad=whole_dur={total},"
    f"volume='if({duck},{DA},{GA})':eval=frame[ma];"
    f"[2:a]atrim=0:{b1-b0},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,"
    f"afade=t=in:d=0.6,afade=t=out:st={min(b1-b0,22.0)-1.2}:d=1.2,adelay={int(b0*1000)}|{int(b0*1000)},apad=whole_dur={total},"
    f"volume='if({duck},{DB},{GB})':eval=frame[mb];"
    f"[0:a]aresample=48000[d];[d][ma][mb]amix=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','list.txt','-i','mA.mp3','-i','mB.mp3',
 '-filter_complex',fc+";[0:v]scale=1080:1920:flags=lanczos,subtitles=subs.ass:fontsdir=/root/.fonts[v]",'-map','[v]','-map','[a]',
 '-c:v','libx264','-crf','19','-c:a','aac','-b:a','160k','-movflags','+faststart','-t',str(total),__import__('os').environ.get('OUT','v12.mp4')],check=True)
print(a0,a1,b0,b1,len(ev))

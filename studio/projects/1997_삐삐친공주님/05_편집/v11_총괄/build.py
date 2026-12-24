import subprocess, os, json
A = '../all/'
# (name, src, vin, vout, audio, extra, subs[(style, rel_start, rel_end, text)])
T='Default'
SEG = [
 ('01_stomp','1535767d',7.50,9.20,('file','thud.wav',0.0),{},[('Title',0,1.7,'전학 첫날,\\N엄마 손수건이 밟혔다')]),
 ('02_eye','73979891',1.20,2.20,'native',{},[]),
 ('03_boys','good_chorus',0.30,3.15,'native',{},[('Rec',0,2.85,'{\\c&H0000FF&}●{\\c&HFFFFFF&} REC   1997, 서울 방배동'),(T,0,2.75,'어, 은성여고다!')]),
 ('05_sera_walk','good_chorus',4.40,5.60,'native',{},[]),
 ('06_boys_bboo','good_chorus',7.80,9.80,('src','good_chorus',7.80),{'alen':2.00},[(T,0.05,1.95,'뭐야, 저게 은성여고라고?')]),
 ('07_card0','c62a285d',1.50,2.20,('src','good_chorus',10.00),{'afade':0.08,'zoom':1},[(T,0,0.7,'빵점!')]),
 ('08_hairtie','f24aa08c',1.50,3.30,'native',{},[]),
 ('08b_sera_roast','n_sera',1.30,4.20,'native',{},[(T,1.25,2.6,'…거울부터 보고 와.')]),
 ('09_yujin_in','good_yujin_ppang',0.30,1.20,'native',{'crop':0.80},[]),
 ('10_yujin','good_yujin_ppang',3.70,6.30,'native',{'crop':0.80},[(T,0.15,2.6,'어머, 이 빵떡은 뭐니?')]),
 ('11_sera_wae','7ec824ec',0.00,3.35,'native',{'over':('good_yujin_ppang',6.30,1.45)},[(T,0.0,1.45,'격 떨어지게.'),(T,1.6,3.35,'그래서 왜?')]),
 ('12_yank','1395259b',0.70,2.00,'native',{},[]),
 ('13_bagfall','077d4ed6',4.05,5.30,'native',{},[]),
 ('14_lift','1535767d',3.60,4.60,('src','1535767d',4.85),{'alen':1.00},[(T,0.15,1.0,'어머.')]),
 ('15_stomp','1535767d',6.90,9.10,('src','1535767d',6.55),{'alen':1.95,'thud':1},[(T,0.1,2.0,'메주가 손수건도 있네?')]),
 ('16_balchi','73979891',2.30,4.60,'native',{},[(T,0.2,2.3,'…발 치워.')]),
 ('17_mwo','good_mwo',1.60,2.70,'native',{'crop':0.80},[(T,0.25,1.1,'뭐?')]),
 ('18_oppas','0832d778',1.75,4.10,'native',{},[(T,0.2,2.35,'잠깐, 세라야!')]),
 ('19_taeo','n_taeo',0.30,4.60,'native',{},[('Name',1.4,4.3,'{\\an2\\pos(240,640)\\fs30}강태오')]),
 ('20_taeo_oppa','bdd9e654',0.75,2.75,'native',{},[(T,0.1,2.0,'…태오 오빠?')]),
 ('21_sera_end','6f09f846',2.95,5.04,'native',{},[(T,0.15,2.09,'…귀찮게 됐네.')]),
 ('21b_night','n_night',0.30,4.30,'tone',{'vol0':1},[]),
 ('22_preview','41487e64',1.20,4.55,'native',{},[('Next',0,3.35,'다음 화'),(T,1.76,3.35,'…우유는 마시는 거야.')]),
 ('23_endcard','41487e64',5.20,6.60,'native',{'pad':1.0},[('End',0,2.4,'{\\an2\\pos(240,700)}2화 「오빠들」\\N일요일 저녁 8시')]),
]
os.makedirs('seg', exist_ok=True)
lst=[]; t=0.0; times={}; ev=[]
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60; return f"{h}:{m:02d}:{s:05.2f}"
for name,src,vi,vo,au,ex,subs in SEG:
    d=vo-vi; pad=ex.get('pad',0); D=round(d+pad,3)
    vf=[f"trim={vi}:{vo}","setpts=PTS-STARTPTS"]
    z=ex.get('crop')
    if z: vf.append(f"crop=iw*{z}:ih*{z}:(iw-iw*{z})/2:0")
    vf+=["scale=480:854","fps=24","setsar=1"]
    if pad: vf.append(f"tpad=stop_mode=clone:stop_duration={pad}")
    if ex.get('zoom'):
        vf.append(f"zoompan=z='1+0.07*on/({D}*24)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=480x854:fps=24")
    vchain="[0:v]"+','.join(vf)
    if ex.get('glow'):
        vchain+=(",split[va][vb];[vb]gblur=sigma=22,colorchannelmixer=rr=1.25:gg=1.1:bb=0.8,eq=brightness=0.38,format=yuva420p,"
                 "fade=t=out:st=0.15:d=1.2:alpha=1[vg];[va]zoompan=z='1.10-0.10*on/("+str(D)+"*24)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=480x854:fps=24[vz];[vz][vg]overlay,format=yuv420p")
    vchain+="[v]"
    cmd=['ffmpeg','-v','error','-y','-i',A+src+'.mp4']
    def nin(): return len([c for c in cmd if c=='-i'])-1
    if au=='native': af=f"[0:a]atrim={vi}:{vo},asetpts=PTS-STARTPTS"
    elif au=='tone': cmd+=['-i','tone.wav']; af=f"[1:a]atrim=0:{D},asetpts=PTS-STARTPTS,volume={0.0 if ex.get('vol0') else 0.6}"
    elif au[0]=='file': cmd+=['-i',au[1]]; af=f"[1:a]atrim={au[2]}:{au[2]+D},asetpts=PTS-STARTPTS"
    else:
        cmd+=['-i',A+au[1]+'.mp4']; al=ex.get('alen',D)
        af=f"[1:a]atrim={au[2]}:{au[2]+al},asetpts=PTS-STARTPTS"
    norm="aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    af+=f",{norm},apad=whole_dur={D},atrim=0:{D}"
    if ex.get('over'):
        o=ex['over']; cmd+=['-i',A+o[0]+'.mp4']; n=nin()
        af+=f"[m0];[{n}:a]atrim={o[1]}:{o[1]+o[2]},asetpts=PTS-STARTPTS,{norm},afade=t=out:st={o[2]-0.06}:d=0.06,apad=whole_dur={D}[o];[m0][o]amix=2:normalize=0"
    if ex.get('thud'):
        cmd+=['-i','thud.wav']; n=nin()
        af+=f"[m2];[{n}:a]{norm},atrim=0:1.2,adelay=150|150,apad=whole_dur={D}[th];[m2][th]amix=2:normalize=0"
    fd=ex.get('afade',0.012)
    af+=f",afade=t=in:d=0.012,afade=t=out:st={max(0,D-fd)}:d={fd}[a]"
    out=f"seg/{name}.mp4"
    subprocess.run(cmd+['-filter_complex',f"{vchain};{af}",'-map','[v]','-map','[a]','-t',f"{D}",
        '-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p','-c:a','pcm_s16le',out],check=True)
    for st,a,b,txt in subs: ev.append((st,t+a,t+b,txt))
    times[name]=(round(t,3),round(t+D,3)); t+=D; lst.append(f"file '{out}'")
open('list.txt','w').write('\n'.join(lst)+'\n')
json.dump(times,open('times.json','w'),ensure_ascii=False,indent=0)
hdr=open('../v10/subs.ass').read().split('[Events]')[0]
hdr=hdr.replace('Style: End,','Style: Next,Noto Sans KR,22,&H0066E6FF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,3,1,8,20,20,60,1\nStyle: End,')
with open('subs.ass','w') as f:
    f.write(hdr+'[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n')
    for st,a,b,txt in ev: f.write(f"Dialogue: 0,{ts(a)},{ts(b)},{st},,0,0,0,,{txt}\n")
print(round(t,2)); print(times)

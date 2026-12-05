import subprocess, os, json
A='../all/'
# subs: (kind, rel_start, rel_end, text) kind: D dialogue, K key line, X explain, N name tag
SEG=[
 ('01_boys','good_chorus',0.30,3.15,'native',{},[('X',0,2.85,"1997년 방배동 여고 하굣길,\\N남학생들의 '얼굴 점수' 매기기"),('D',0.1,2.75,'어, 은성여고다!')]),
 ('02_sera_walk','good_chorus',4.40,5.60,'native',{},[('N',0,1.2,'한세라 · 전학 첫날')]),
 ('03_boys_bboo','good_chorus',7.80,9.80,('src','good_chorus',7.80),{'alen':2.0},[('D',0.1,1.95,'뭐야, 저게\\N은성여고라고?')]),
 ('04_card0','c62a285d',1.50,2.20,('src','good_chorus',10.00),{'afade':0.08,'zoom':1},[('K',0,0.85,'빵점!')]),
 ('05_hairtie','f24aa08c',1.50,3.30,'native',{},[]),
 ('06_n1a','n1b',0.30,2.70,'native',{'crop':0.78,'cx':0.0},[('N',0,1.3,'차유진 · 은성여고 퀸카'),('D',0.1,2.35,'어머, 이 빵떡은 뭐니?')]),
 ('07_n3a','n3',0.30,1.10,'native',{'crop':0.72,'cx':0.0},[]),
 ('08_n1b','n1b',3.30,4.50,'native',{'crop':0.78,'cx':0.0},[('D',0.1,1.2,'격 떨어지게.')]),
 ('08_n3b','n3',1.25,3.00,'native',{'crop':0.72,'cx':0.0},[('D',0.1,1.45,'그래서 왜?')]),
 ('09_knock','n4b',0.50,1.90,'native',{},[]),
 ('10_bagfall','077d4ed6',4.05,5.30,'native',{},[]),
 ('11_n2','n2w',1.55,4.45,'native',{},[('D',0.25,2.0,'메주가 웬 왕관?')]),
 ('12_stomp','n7',1.40,3.95,('file','shoe5.wav',0.0),{'spd':1.5},[]),
 ('13_balchi','73979891',2.30,4.60,'native',{'crop':0.86,'cy':0.14},[('K',1.0,2.3,'…발 치워.')]),
 ('14_mwo','good_mwo',1.60,2.70,'native',{'crop':0.72,'cx':0.04},[('D',0.25,1.1,'뭐?')]),
 ('15_oppas','0832d778',1.75,3.95,'native',{'vol':1.6},[('D',0.85,2.2,'세라야~!')]),
 ('16_taeo','n_taeo',1.20,3.50,'native',{},[('N',0.3,2.2,'강태오')]),
 ('17_taeo_oppa','bdd9e654',0.75,2.75,'native',{},[('D',0.1,2.0,'…태오 오빠?')]),
 ('18_dohyun','n6bs',0.30,4.85,'native',{},[('N',0,2.0,'윤도현'),('D',0.3,2.75,'어이구 우리 막내~\\N누가 빵떡이래?'),('D',3.15,4.55,'내 눈엔\\N백설기인데!')]),
 ('18b_yujin','bdd9e654',2.72,3.28,'tone',{'zoom':1,'tvol':0},[]),
 ('19_sera_end','6f09f846',2.95,5.04,'native',{},[('D',0.15,2.09,'…귀찮게 됐네.')]),
 ('20_pager','pager486b',0.00,1.20,'native',{},[]),
 ('21_sera_q','cc209504',0.15,0.85,'tone',{},[]),
 ('23_hand','hand486',0.20,3.00,'tone',{'pad':0.3},[('P',0.15,1.6,'486 = 사랑해'),('E',1.6,3.1,'2화 「오빠들」\\N일요일 저녁 8시')]),
]
if os.environ.get('HOOK'):
    SEG=[('00a_hook','1535767d',7.25,8.25,('file','shoe2.wav',0.0),{'adel':0.67},[]),
         ('00b_hook','73979891',3.15,4.45,'native',{},[('K',0.1,1.25,'…발 치워.')])]+SEG
os.makedirs('seg',exist_ok=True); lst=[]; t=0.0; times={}; ev=[]
def ts(x): return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
for name,src,vi,vo,au,ex,subs in SEG:
    sp=ex.get('spd',1); d=round((vo-vi)/sp,3); pad=ex.get('pad',0); D=round(d+pad,3)
    vf=[f"trim={vi}:{vo}",f"setpts=(PTS-STARTPTS)/{sp}"]
    z=ex.get('crop')
    if z: vf.append(f"crop=iw*{z}:ih*{z}:"+(f"iw*{ex['cx']}" if 'cx' in ex else f"(iw-iw*{z})/2")+f":ih*{ex.get('cy',0)}")
    vf+=["scale=480:854","fps=24","setsar=1"]
    if pad: vf.append(f"tpad=stop_mode=clone:stop_duration={pad}")
    if ex.get('zoom'): vf.append(f"zoompan=z='1+0.07*on/({D}*24)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=480x854:fps=24")
    cmd=['ffmpeg','-v','error','-y','-i',A+src+'.mp4']
    if au=='native': af=f"[0:a]atrim={vi}:{vo},asetpts=PTS-STARTPTS"
    elif au=='tone': cmd+=['-i','tone.wav']; af=f"[1:a]atrim=0:{D},asetpts=PTS-STARTPTS,volume={ex.get('tvol',0.5)}"
    elif au[0]=='file': cmd+=['-i',au[1]]; dl=int(ex.get('adel',0)*1000); af=f"[1:a]atrim={au[2]}:{au[2]+D},asetpts=PTS-STARTPTS,adelay={dl}|{dl}"
    else: cmd+=['-i',A+au[1]+'.mp4']; al=ex.get('alen',D); af=f"[1:a]atrim={au[2]}:{au[2]+al},asetpts=PTS-STARTPTS"
    fd=ex.get('afade',0.012)
    af+=f",volume={ex.get('vol',1)},aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,apad=whole_dur={D},atrim=0:{D},afade=t=in:d=0.012,afade=t=out:st={max(0,D-fd)}:d={fd}[a]"
    out=f"seg/{name}.mp4"
    subprocess.run(cmd+['-filter_complex',f"[0:v]{','.join(vf)}[v];{af}",'-map','[v]','-map','[a]','-t',f"{D}",'-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','pcm_s16le',out],check=True)
    for k,a,b,txt in subs: ev.append((k,t+a,t+b,txt))
    times[name]=(round(t,3),round(t+D,3)); t+=D; lst.append(f"file '{out}'")
open('list.txt','w').write('\n'.join(lst)+'\n'); json.dump(times,open('times.json','w'),indent=0)
H='''[Script Info]
ScriptType: v4.00+
PlayResX: 480
PlayResY: 854
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: DO,BM DoHyeon,40,&H004DE1FF,&H00FFFFFF,&H0012243A,&H80000000,0,0,0,0,100,100,0,0,1,4,1.5,2,40,40,222,1
Style: DF,BM DoHyeon,40,&H004DE1FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,2,40,40,222,1
Style: KB,BM YEONSUNG,48,&H00E3F6FF,&H00FFFFFF,&H50203040,&H00000000,0,0,0,0,100,100,2,0,3,14,0,2,0,0,216,1
Style: KO,BM YEONSUNG,52,&H00E3F6FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,2,0,1,4.5,1.5,2,40,40,222,1
Style: KF,BM YEONSUNG,52,&H00E3F6FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,2,0,1,0,0,2,40,40,222,1
Style: XO,BM DoHyeon,28,&H00E3F6FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,0,0,1,3,1,8,30,30,470,1
Style: XF,BM DoHyeon,28,&H00E3F6FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,0,0,1,0,0,8,30,30,470,1
Style: NB,BM DoHyeon,24,&H00E3F6FF,&H00FFFFFF,&H90101820,&H00000000,0,0,0,0,100,100,1,0,3,6,0,4,24,20,0,1
Style: EO,BM YEONSUNG,36,&H00E3F6FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,2,0,1,3,1,5,20,20,0,1
Style: PO,BM DoHyeon,40,&H004DE1FF,&H00FFFFFF,&H0012243A,&H00000000,0,0,0,0,100,100,0,0,1,4,1.5,5,10,10,0,1
Style: Rec,DungGeunMo,30,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,1.5,0,7,24,20,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
L=[]
rec_end=times['01_boys'][1]
L.append(f"Dialogue: 0,{ts(times['01_boys'][0])},{ts(rec_end)},Rec,,0,0,0,,{{\\fad(150,350)\\c&H2020FF&}}●{{\\c&HFFFFFF&}} REC   1997.10.30  PM 4:12")
for k,a,b,x in ev:
    A_,B_=ts(a),ts(b)
    if k=='D': L+= [f"Dialogue: 0,{A_},{B_},DO,,0,0,0,,{x}",f"Dialogue: 1,{A_},{B_},DF,,0,0,0,,{x}"]
    if k=='KL': L+= [f"Dialogue: 1,{A_},{B_},KO,,0,0,0,,{{\\an2\\pos(240,815)}}{x}",f"Dialogue: 2,{A_},{B_},KF,,0,0,0,,{{\\an2\\pos(240,815)}}{x}"]
    if k=='K': L+= [f"Dialogue: 1,{A_},{B_},KO,,0,0,0,,{x}",f"Dialogue: 2,{A_},{B_},KF,,0,0,0,,{x}"]
    if k=='X': L+= [f"Dialogue: 0,{A_},{B_},XO,,0,0,0,,{x}",f"Dialogue: 1,{A_},{B_},XF,,0,0,0,,{x}"]
    if k=='NR': L+= [f"Dialogue: 0,{A_},{B_},NB,,0,0,0,,{{\\an9\\pos(456,420)}}{x}"]
    if k=='N': L+= [f"Dialogue: 0,{A_},{B_},NB,,0,0,0,,{{\\pos(24,500)}}{x}"]
    if k=='E': L+= [f"Dialogue: 0,{A_},{B_},EO,,0,0,0,,{{\\pos(155,410)}}{x}"]
    if k=='P': L+= [f"Dialogue: 0,{A_},{B_},PO,,0,0,0,,{{\\pos(150,410)}}{x}"]
open('subs.ass','w').write(H+'\n'.join(L)+'\n')
print(round(t,2)); print(times)

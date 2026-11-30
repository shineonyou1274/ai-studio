import subprocess,os,sys,numpy as np,wave
from PIL import Image,ImageDraw,ImageFont,ImageFilter
VER=sys.argv[1]
H='/home/user/silent-aria/hook/';S='/tmp/claude-0/-home-user/c27354b7-6bb1-5b24-9e42-1df9ddf96cb2/scratchpad/fin/b19/';N26=H+'v26/';N27=H+'v27/';N28=H+'v28/'   # v19: 중간 파일은 b19/
os.makedirs(S,exist_ok=True)
V=H+'v21/';O1=H+'owner_clips/';O2=H+'owner_clips2/';SD=H+'sound_owner2/'
W,HH=1080,1920
BASE=f"fps=24,scale={W}:{HH}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{HH},setsar=1"
WARM="eq=saturation=0.94"
PUR="colorbalance=rs=0.03:bs=0.10:rm=0.0:bm=0.06,eq=saturation=0.85:brightness=-0.03"
A1G='colorbalance=rm=-0.02:bm=0.05:rh=-0.03:bh=0.06,eq=saturation=0.9'
E5G="selectivecolor=yellows='0 0.05 -0.8 -0.1':reds='0 0 -0.3 0',huesaturation=saturation=-0.6:colors=y:strength=2,"+A1G   # e5 셔츠 노랑 → 크림
WHT='0xFFF6E8'   # 따뜻한 흰빛
# 가로 모션블러 '휩': 컷 직전 2프레임 / 직후 2프레임 (avgblur 타임라인)
WHIP_IN="avgblur=sizeX=60:sizeY=1:enable='eq(n\\,0)',avgblur=sizeX=28:sizeY=1:enable='eq(n\\,1)'"
def WHIP_OUT(k): return f"avgblur=sizeX=28:sizeY=1:enable='eq(n\\,{k-2})',avgblur=sizeX=60:sizeY=1:enable='eq(n\\,{k-1})'"
def shake(ax,ay,s):   # 핸드헬드 흔들림: 살짝 확대 후 사인 합성 크롭 이동 (1080 기준 ±ax px)
    w2,h2=round(1080*s/2)*2,round(1920*s/2)*2;mx,my=(w2-1080)//2,(h2-1920)//2
    return (f"scale={w2}:{h2}:flags=lanczos,crop=1080:1920:x='{mx}+{ax*0.65:.1f}*sin(2*PI*t*6.1)+{ax*0.35:.1f}*sin(2*PI*t*13.3+0.7)'"
            f":y='{my}+{ay*0.65:.1f}*sin(2*PI*t*5.3+1.9)+{ay*0.35:.1f}*sin(2*PI*t*11.7)'")
K9G=E5G+',huesaturation=saturation=-0.45:colors=r:strength=1.5,eq=brightness=-0.04:saturation=0.85:gamma=0.95,colorbalance=bs=0.04:bm=0.04'   # k9: 눈가·목 빨강, 소매 노랑 낮추고 어둡고 보라로
PRE={'g2':'crop=264:470:113:384'}   # BASE 스케일 전에 적용 (9:16, c06a 480x854에서 장미 쥔 손)
HUG=[f for f in os.listdir(O1) if f.startswith('caf6') and f.endswith('.mp4')][0]
# name, src, ss, dur, speed, extra filter
OC=H+'owner_clips3/';Q=H+'v22/'
C=[
('g1',OC+'n_5kd6_도입부.mp4',0.5,1.6,1,''),
('i2',OC+'n_7ayo_도입부2.mp4',0.1,1.2,1,''),
('i3',OC+'n_7ayo_도입부2.mp4',1.6,0.9,1,''),
('i4',OC+'n_7ayo_도입부2.mp4',3.4,1.5,1,''),
('q1',OC+'n_WJoD.mp4',0.2,1.9,1,''),
('q2',N27+'t10_가슴에손.mp4',0.6,65/24,1.4,"colorbalance=rs=0.05:gs=0.01:bs=-0.06:rm=0.05:gm=0.01:bm=-0.06:rh=0.04:bh=-0.05,eq=gamma=0.97,"+f'fade=t=out:start_frame={65-4}:nb_frames=4:color={WHT}'),   # 원본 0.6~4.39: 그의 가슴에 손 → 그가 손을 덮음. 화로 쪽 따뜻한 호박색 보정, 끝에서 흰빛
('c04',OC+'s2_AQ7w.mp4',2.1,1.0,1,f'fade=t=in:start_frame=0:nb_frames=4:color={WHT}'),   # 화로 불빛 → 무대 조명
('c04c',OC+'s3_fkaR.mp4',3.9,1.0,1,''),   # c04b 삭제(1.0초 → s1, z3)
('d1',H+'v11/w02_draft.mp4',0.0,0.4583,1,''),
('d2',V+'c06a_draft.mp4',1.5,0.4583,1,''),
('d3',H+'v24/e4_객석세레나_옆.mp4',0.6,1.4583,1,'colorbalance=rs=0.04:rm=0.06:bm=-0.05:bh=-0.04,eq=saturation=0.95:brightness=-0.02'),
('s1',H+'v24/e2_무대가창.mp4',0.4,41/24,1,''),   # +0.5
('g2',V+'c06a_draft.mp4',2.2,1.2,1,''),   # PRE['g2']: 장미 쥔 손 인서트
('g3',OC+'s2_AQ7w.mp4',3.6,1.2,1,''),
('g4',H+'v24/e4_객석세레나_옆.mp4',2.6,12/24,1,'colorbalance=rs=0.04:rm=0.06:bm=-0.05:bh=-0.04,eq=saturation=0.95:brightness=-0.02'),   # 0.9→0.5
('g5',V+'c05_draft.mp4',0.2,46/24,1,''),   # 0.2~2.12 (v18: c08에서 +7프레임)
('z3',H+'v14shots/z03_draft.mp4',0.6,41/24,1,''),   # +0.5
('col',O2+'3cad1e2a.mp4',0.55,58/24,1,''),   # 0.55~2.97 (v18: c08에서 +10프레임, 마녀가 걸어오는 깨끗한 구간)
('c08',V+'c08_draft.mp4',0.6,36/24,1,''),   # v18: 1.5초로 (0.6~2.1), 빠진 17프레임 → col +10, g5 +7
('r5a',H+'v8/r05_draft.mp4',0.0,48/24,1,''),
('r5',H+'v8/r05_draft.mp4',2.0,48/24,1,''),   # r5a와 이어지는 같은 컷 (0.0~4.0)
('v6',H+'v10/v06_draft.mp4',0.5,31/24,1,''),
('v4',H+'v10/v04_draft.mp4',2.6,26/24,1,''),   # 2.6~3.68: 가로등이 보라로 변하기 시작
('p8a',N26+'p8_마녀시점공격.mp4',2.15,7/24,1,''),   # 2.15~2.44 손을 내미는 움직임만 (2.5~3.6 멈춘 손바닥은 쓰지 않음)
('p8b',N26+'p8_마녀시점공격.mp4',3.95,12/24,1,WHIP_OUT(12)),   # 3.95~4.45 연기·꽃잎이 렌즈를 삼킴 (3.6~3.92는 송곳니+멈춘 손바닥이 보여서 뺐다)
('e5a',N26+'e5_엘리안반응.mp4',0.0,14/24,1.15,E5G+','+WHIP_IN),   # 0.0~0.67 걷다 돌아봄
('e5b',N26+'e5_엘리안반응.mp4',1.35,12/24,1,E5G),   # 1.35~1.85 머리·재킷 날림 (1.9 이후 사용 금지)
('a1a',H+'v25/a1_연기도달.mp4',1.95-31/24,19/24,1,A1G),   # v19: a1 0.658~1.45 (v18c와 같은 시작점, 19프레임)
('k11',N28+'k11_목조임_카드.mp4',1.40,29/24,1.25,A1G),   # v19: k11 1.40~2.91, 흔들림 없음. 저주 지점(35.92)이 이 컷 안에 들어간다
('c11k',H+'v25/a1_연기도달.mp4',4.3,17/24,1,A1G+','+shake(6,5,1.02)),   # 4.3~5.0 같은 a1 타이트 클로즈업: 연기 띠 밑으로 손가락을 건다 (k9는 쓰지 않음)
('c11c',H+'v25/b1_입에서목걸이.mp4',0.0,1.7,1.2,''),
('pend',H+'v25/w1_마녀펜던트.mp4',0.2,76/24,1.5,''),   # 0.2~4.95
('blk',None,0,0.15,1,''),
('run',OC+'n_MoOg.mp4',2.3,31/24,1.25,''),   # 2.3~3.91
('c13',H+'v23/r1_draft.mp4',2.4,26/24,1.25,''),   # 2.4~3.75
('hug',H+'v25/n1_노노노.mp4',3.6,32/24,1,PUR),   # 3.6~4.93
('c14',H+'v24/e1_엔딩절규.mp4',0.1,3.2,1.5,''),
]
TITLE_HOLD=2.0
def run(c,**k): subprocess.run(c,check=True,**k)
def nf(f): return int(subprocess.run(['ffprobe','-v','0','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout)
ENC=['-r','24','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p']
T={};t=0;lst=[]
# 저주 지점 = c04 시작 + 26.1초가 되도록 a1a 길이를 맞춘다 (끝점 1.95초 고정, 시작점 자동)
names=[c[0] for c in C];pre=sum(round(c[3]*24) for c in C[names.index('c04'):names.index('a1a')])
PX=26.1
print('a1a frames (auto)',round(PX*24)-pre)
for n,src,ss,d,sp,x in C:
    T[n]=t
    out=f'{S}{n}.mp4'
    k=round(d*24)   # v19: a1a 자동 길이 없음
    if isinstance(ss,str):
        ss=float(ss[4:])-k*sp/24;print(f'a1a auto length {k} frames = {k/24:.3f}s, source {ss:.3f}-{ss+k*sp/24:.3f}');assert 0.8<=k/24<=1.5,k
    vf=(f"setpts=PTS/{sp}," if sp!=1 else '')+(PRE[n]+',' if n in PRE else '')+BASE+(','+x if x else '')
    if src is None: cmd=['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s={W}x{HH}:r=24','-frames:v',str(k)]
    elif src.startswith('still:'):
        z0,z1=ss,sp
        cmd=['ffmpeg','-v','error','-y','-loop','1','-i',src[6:],'-vf',f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{k}':x='iw/2-(iw/zoom/2)':y='ih*0.46-(ih/zoom*0.46)':d={k+2}:s={W}x{HH}:fps=24,setsar=1"+(','+x if x else ''),'-frames:v',str(k)]
    elif n=='c11b':
        k2=round(1.3*24);xo=k/24-0.3
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-ss','3.05','-i',H+'v10/v05_draft.mp4','-filter_complex',
             f"[0:v]{vf},trim=end_frame={k},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS*1.6,{BASE},trim=end_frame={k2+8},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset={xo:.3f}[v]",'-map','[v]']
        k=None
    elif n=='c14':
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-f','lavfi','-i',f'color=black:s={W}x{HH}:r=24','-filter_complex',
             f"[0:v]{vf},trim=end_frame={k},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={TITLE_HOLD}[a];[1:v]format=rgba,colorchannelmixer=aa=0.62,fade=t=in:st={d-1.2}:d=1.8:alpha=1[k];[a][k]overlay=shortest=1,trim=duration={d+TITLE_HOLD}[v]",'-map','[v]']
        k=None
    else: cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-an','-vf',vf,'-frames:v',str(k)]
    if not os.environ.get('SKIP'): run(cmd+ENC+[out])
    t+=nf(out)/24;lst.append(f"file '{out}'")
T['CURSE']=T['a1a']+31/24   # v19: 저주 지점은 v18c와 같은 값(= v18c의 a1a 31프레임 끝, c04+626프레임). 컷 경계가 아니라 k11 안에 들어간다
assert round((T['CURSE']-T['c04'])*24)==round(PX*24)
D=t;open(S+'list.txt','w').write('\n'.join(lst))
os.environ.get('SKIP') or run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+'list.txt','-c','copy',S+'cat.mp4'])
X=T['c04'];P=T['CURSE'];S0=98.54-(T['d1']-X);TS=T['c14']+3.2-0.9   # 제목 시작
print({k:round(v,2) for k,v in T.items()},'D',round(D,2),'P-X',round(P-X,3),'band',round(X+100.95-S0,2),'g1',round(T['g1'],2))
# ---------- 소리 ----------
sr=44100;N=int(D*sr);i=lambda x:int(x*sr)
def dec(f,ss=None,dur=None):
    c=['ffmpeg','-v','error']+(['-ss',str(ss),'-t',str(dur)] if ss is not None else [])+['-i',f]
    return np.frombuffer(subprocess.run(c+['-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,dtype=np.float32).reshape(-1,2).copy()
mus=np.zeros((N,2),np.float32)
def lay(buf,a,at,gain=1.0):
    k=i(at)
    if k<0:a=a[-k:];k=0
    n=min(len(a),N-k)
    if n>0:buf[k:k+n]+=a[:n]*gain
XF=1.0
SIL0=2.8;SILF=2.0
C0=T['g1']-0.25;XF=X-C0
L=D-X+XF
vo=dec('/home/user/silent-aria/전곡_보컬만.mp3',S0-XF,L);ins=dec('/home/user/silent-aria/전곡_반주만.mp3',S0-XF,L);m=min(len(vo),len(ins));vo=vo[:m];ins=ins[:m]
tb=np.arange(m)/sr-XF
vf_=np.clip((P-X-tb)/0.3,0,1)*np.clip(tb/0.15,0,1);fin=np.clip((tb+XF)/0.8,0,1);end=np.clip((D-X-tb)/2.5,0,1)
# 저주 뒤 침묵: 반주는 0.35초에 걸쳐 빠지고(잔향이 남는다), 2.8초 뒤부터 2초에 걸쳐 돌아온다
rel=tb-(P-X);sil=np.where(rel<0,1,np.where(rel<SIL0,np.clip(1-rel/0.35,0,1),np.clip((rel-SIL0)/SILF,0,1)**1.5))
st_=S0+tb;vin=0.85*np.clip((tb+XF)/0.3,0,1)*np.clip((89.05-st_)/0.4,0,1)   # 도입: 곡 원래의 무반주 목소리(85.9~89.0초), 반주 진입에서 빠진다
vf_=np.maximum(vf_,vin)
intro_=1+0.7*np.clip((-1.0-tb)/2.0,0,1)
full=(vo*vf_[:,None]+ins*intro_[:,None])
intro=1+0.7*np.clip((-1.0-tb)/2.0,0,1);hi=1-0.14*np.clip(np.minimum((tb+0.2)/0.3,(3.2-tb)/0.6),0,1)
fin=np.clip((tb+XF)/0.3,0,1)
lay(mus,full*(fin*end*sil*hi)[:,None],X-XF,1.0)
# 곡의 이 지점(85.5~89.0초)은 반주가 원래 비어 있다. 같은 곡의 52박 앞 구간을 깔아 0초부터 음악이 들리게 하고, 89.0초 진입에서 겹쳐 넘긴다.
from scipy.signal import fftconvolve
rng=np.random.default_rng(3);tt_=np.arange(int(2.2*sr))/sr;ir=rng.standard_normal((len(tt_),2))*np.exp(-tt_/0.5)[:,None]
k=np.ones(40)/40;ir=np.stack([np.convolve(ir[:,c],k,'same') for c in (0,1)],1)
a0=int((P-X+XF-0.7)*sr);seg=full[a0:a0+int(1.0*sr)].copy();seg*=np.hanning(len(seg)*2)[:len(seg)][:,None]**0.5*np.linspace(1,0,len(seg))[:,None]**0.3
tail=np.stack([fftconvolve(seg[:,c],ir[:,c]) for c in (0,1)],1);tail*=0.5*np.sqrt((seg**2).mean())/np.sqrt((tail[:sr]**2).mean())
lay(mus,tail.astype(np.float32),P-0.7,1.0)
VO=dec(H+'voice_v6/'+os.environ.get('VOICE','사장님_1_Archie_쉼단축.mp3'));VT=T['q1']-0.8
blk_=np.sqrt((VO[:len(VO)//2205*2205].reshape(-1,2205,2)**2).mean((1,2))+1e-12);VO*=10**(-17/20)/np.sort(blk_)[int(len(blk_)*0.6):].mean()
tt=np.arange(N)/sr;duck=1-0.3*np.clip(np.minimum((tt-(VT-0.4))/0.4,(VT+len(VO)/sr+0.5-tt)/0.5),0,1);mus*=duck[:,None]
fx=np.zeros((N,2),np.float32);LOG=[];lay(fx,VO,VT,1.0)
def rms(a): return np.sqrt((a**2).mean()+1e-12)
def sfx(name,at,rel,ss=0,dur=None,fi=0.03,fo=0.3,peak_at=None,absdb=None):
    a=dec(SD+name+'.mp3')
    if peak_at is not None:
        env=np.abs(a).mean(1);pk=np.argmax(np.convolve(env,np.ones(2205)/2205,'same'))/sr;ss=max(0,pk-peak_at);at=at-(pk-ss)
    a=a[i(ss):]
    if dur:a=a[:i(dur)]
    a=a.copy();f=min(len(a),i(fo));a[-f:]*=np.linspace(1,0,f)[:,None];g=min(len(a),i(fi));a[:g]*=np.linspace(0,1,g)[:,None]
    seg=mus[max(0,i(at)):i(at)+len(a)];mr=max(rms(seg),10**(-26/20))
    # 효과음의 '큰 부분'(상위 30% 구간) 음량을 기준으로 삼는다
    blk=np.sqrt((a[:len(a)//2205*2205].reshape(-1,2205,2)**2).mean((1,2))+1e-12);ar=np.sort(blk)[int(len(blk)*0.7):].mean() if len(blk)>3 else rms(a)
    tgt=10**(absdb/20) if absdb is not None else mr*10**(rel/20)
    gain=min(tgt/ar,0.55/np.abs(a).max());lay(fx,a,at,gain);LOG.append((name,round(at,2),round(20*np.log10(mr),1),round(20*np.log10(tgt),1)))
sfx('2_furnace',T['q1']-0.2,-16,ss=2,dur=2.3,fi=0.5,fo=1.0)
sfx('1b_applause_large',T['d1']-0.1,-9,ss=10,dur=1.2,fo=0.5)
sfx('1b_applause_large',T['g5']-0.3,-5,ss=20,dur=T['col']-T['g5']+0.5,fi=0.3,fo=1.4)
sfx('7_running',T['col']-0.1,-5,ss=24,dur=1.5)
sfx('8_soft_impact',T['col']+0.5,-1,peak_at=0.05,dur=0.8)
sfx('3a_ominous_drone',T['r5']+1.5,-9,ss=3,dur=T['p8a']-T['r5']-1.0,fi=0.8,fo=0.8)
sfx('3c_riser',P,-5,peak_at=3.2,dur=3.3,fi=0.6,fo=0.08)
sfx('4c_whoosh_heavy_wind',T['p8a']+0.6,-3,peak_at=0.8,dur=2.2)
sfx('5_boom',P,0,peak_at=0.06,dur=4.5,fo=2.0,absdb=-15)
_a=dec(SD+'10_strangled.mp3')[i(1.1):i(3.1)].copy();_a[-i(0.5):]*=np.linspace(1,0,i(0.5))[:,None];_a[:i(0.03)]*=np.linspace(0,1,i(0.03))[:,None]
_w=np.stack([fftconvolve(_a[:,c],ir[:i(0.9),c]) for c in (0,1)],1);_w*=0.8*np.sqrt((_a**2).mean())/np.sqrt((_w[:len(_a)]**2).mean())
_m=np.zeros((len(_w),2),np.float32);_m[:len(_a)]+=_a;_m+=_w
_b=np.sqrt((_a[:len(_a)//2205*2205].reshape(-1,2205,2)**2).mean((1,2)));lay(fx,_m,P,10**(-28/20)/np.sort(_b)[int(len(_b)*0.7):].mean())
sfx('6a_reverbed_breath',T['c11c']-0.2,0,dur=2.8,fo=0.8,absdb=-20)
sfx('4_whoosh',T['blk']-0.75,-2,peak_at=0.6,dur=1.1,fo=0.15)
sfx('7_running',T['run'],-4,ss=24,dur=3.0)
S3=H+'sound_owner3/'
def own(name,at,ss,dur,db,fi=0.05,fo=0.4):
    a=dec(S3+name+'.mp3')[i(ss):i(ss+dur)].copy();f=i(fo);a[-f:]*=np.linspace(1,0,f)[:,None];g=i(fi);a[:g]*=np.linspace(0,1,g)[:,None]
    b=np.sqrt((a[:len(a)//2205*2205].reshape(-1,2205,2)**2).mean((1,2))+1e-12);lay(fx,a,at,min(10**(db/20)/np.sort(b)[int(len(b)*0.6):].mean(),0.6/np.abs(a).max()))
own('scream_horror',T['c14']-0.15,0.55,4.2,-17,fi=0.1,fo=2.5)
hb=dec(SD+'11_heartbeat.mp3')
for k in range(3):lay(fx,hb,P+0.75+k*0.95,min(10**(-22/20)/rms(hb),0.22/np.abs(hb).max()))
for k in range(7):
    at=T['c14']+1.2+k*1.128
    if P+SIL0+0.5<at and at+1.2<D:
        seg=mus[i(at):i(at)+len(hb)];g=max(rms(seg)*10**(-4/20),10**(-22/20))/rms(hb);lay(fx,hb,at,g)
for l in LOG:print(l)
mix=mus+fx;pk=np.abs(mix).max();print('peak',pk);mix=np.tanh(mix*0.95)
w=wave.open(S+'mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
# ---------- 글자 ----------
FB='/usr/share/fonts/truetype/nanum/NanumMyeongjoBold.ttf';FR='/usr/share/fonts/truetype/nanum/NanumMyeongjo.ttf';FE='/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf';FEr='/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'
def spaced(d,xy,txt,font,fill,sp):
    x,y=xy
    for ch in txt:
        d.text((x,y),ch,font=font,fill=fill);x+=d.textlength(ch,font=font)+sp
def width(d,txt,font,sp): return sum(d.textlength(ch,font=font)+sp for ch in txt)-sp
def card(lines,fn,glow=None,thick=False):
    im=Image.new('RGBA',(W,HH),(0,0,0,0));d=ImageDraw.Draw(im)
    for txt,font,size,y,col,sp in lines:
        f=ImageFont.truetype(font,size);spaced(d,((W-width(d,txt,f,sp))/2,y),txt,f,col,sp)
    a=im.split()[3]
    sh=Image.new('RGBA',(W,HH),(0,0,0,0));sh.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v:min(255,int(v*(3.0 if thick else 2.2)))))
    a2=a.filter(ImageFilter.MaxFilter(3)) if thick else a   # 작은 글자: 그림자/외곽을 조금 두껍게
    sh2=Image.new('RGBA',(W,HH),(0,0,0,0));sh2.putalpha(a2.filter(ImageFilter.GaussianBlur(2.5 if thick else 3)).point(lambda v:min(255,int(v*(2.2 if thick else 1.6)))))
    out=Image.alpha_composite(sh,sh2)
    if glow:
        g=Image.new('RGBA',(W,HH),glow+(0,));g.putalpha(a.filter(ImageFilter.GaussianBlur(28)).point(lambda v:min(255,int(v*1.5))));out=Image.alpha_composite(Image.new('RGBA',(W,HH),(0,0,0,0)),g)
    Image.alpha_composite(out,im).save(S+fn)
IV=(238,232,220,255);EN=(214,208,198,255)
card([('아름답지만, 들을 수 없는 그녀.',FB,52,1160,IV,3),('세레나',FB,60,1242,IV,10)],'t0.png',thick=True)
_t=Image.open(S+'t0.png');_s=Image.new('L',(W,HH),0);ImageDraw.Draw(_s).rectangle([0,1110,W,1350],fill=150);_s=_s.filter(ImageFilter.GaussianBlur(60));_bk=Image.new('RGBA',(W,HH),(0,0,0,0));_bk.putalpha(_s);Image.alpha_composite(_bk,_t).save(S+'t0.png')
card([('세레나,',FB,60,1130,IV,2),('너만이 진정한 날 들을 수 있어.',FB,60,1216,IV,2),('Serena, only you can truly hear me.',FE,40,1310,EN,1)],'t1.png')
card([('그 목소리,',FB,60,1130,IV,2),('내 것이 아니면 침묵하게 해주지.',FB,60,1216,IV,2),('If that voice is not mine, I will silence it.',FE,40,1310,EN,1)],'t2b.png',thick=True)
_t=Image.open(S+'t2b.png');_s=Image.new('L',(W,HH),0);ImageDraw.Draw(_s).rectangle([0,1085,W,1380],fill=150);_s=_s.filter(ImageFilter.GaussianBlur(60));_bk=Image.new('RGBA',(W,HH),(0,0,0,0));_bk.putalpha(_s);Image.alpha_composite(_bk,_t).save(S+'t2b.png')   # t0과 같은 부드러운 어두운 띠
card([('침묵의 아리아',FB,124,560,(234,231,224,255),14),('—',FR,40,725,(190,186,178,255),0),('YOU LOVED MY SILENCE',FEr,50,790,(214,211,204,255),10)],'t3.png',glow=(170,140,90))
ov=[('t1.png',T['q2']+0.1,T['c04']-0.07,0.3),('t0.png',T['q1']+0.1,T['q1']+1.45,0.25),('t2b.png',T['r5']+0.15,T['v6']+1.0,0.3),('t3.png',TS,D+1,1.2)]
LY=[(100.2,100.95,'세레나','Serena'),(101.4,104.9,'넌 내 침묵을 사랑했어','You loved my silence'),(105.7,109.7,'모든 노래가 사라져도 너는 남았지','When every song was gone, you stayed'),(110.4,114.1,'듣지 못해도 괜찮아','You can’t hear me, that’s okay'),(115.2,117.3,'손끝으로 느껴 봐','Feel it in your fingertips'),(117.4,120.3,'이 떨림이 내 목소리야','This trembling is my voice'),(120.4,121.75,'그 첫마디가…','And the first thing it says…')]
LC=(226,214,188,255)
WS=T['r5']+0.0-(X-S0)*0;ws=T['r5']-0.1;we=T['v6']+1.2
for q,(a,b,ko,en) in enumerate(LY):
    ta,tb_=X+a-S0,X+b-S0
    if ta<we and tb_>ws:
        if ta<ws-0.8: tb_=ws-0.1
        elif tb_>we+0.8: ta=we+0.1
        else: continue
    card([('♪ '+ko,FR,44,1500,LC,1),(en,FE,32,1562,(200,192,176,255),1)],f'ly{q}.png',thick=True)
    for ta2,tb2 in ((ta,min(tb_,T['p8a']-0.05)),(max(ta,P+0.1),tb_)):   # 공격 구간(p8a~저주)에는 가사를 숨긴다
        if tb2-ta2>=0.6: ov.append((f'ly{q}.png',ta2,tb2,0.2));print('lyric',q,ko,round(ta2,2),round(tb2,2))
fc=f"[0:v]unsharp=5:5:0.5,curves=m='0/0 0.25/0.22 0.75/0.78 1/1',colorbalance=rs=-0.02:bs=0.035:rh=0.015:bh=-0.02,vignette=PI/5,noise=alls=5:allf=t[b0]"
inp=[]
for k,(fn,a,b,fd) in enumerate(ov):
    inp+=['-loop','1','-t',str(D),'-r','24','-i',S+fn]
    fo=f",fade=t=out:st={b-fd:.2f}:d={fd}:alpha=1" if b<D else ''
    fc+=f";[{k+2}:v]format=rgba,fade=t=in:st={a:.2f}:d={fd}:alpha=1{fo}[o{k}];[b{k}][o{k}]overlay=enable='between(t,{a:.2f},{b:.2f})'[b{k+1}]"
fc+=f";[b{len(ov)}]fade=t=out:st={D-0.8:.2f}:d=0.8[v]"
out=H+f'rough/침묵의아리아_훅_완성_{VER}.mp4'
if os.environ.get('SKIP'):
    run(['ffmpeg','-v','error','-y','-i',out,'-i',S+'mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-movflags','+faststart',S+'remux.mp4']);print('remux');sys.exit()
assert not os.path.exists(out)
run(['ffmpeg','-v','error','-y','-i',S+'cat.mp4','-i',S+'mix.wav']+inp+['-filter_complex',fc,'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',f'{D:.3f}','-movflags','+faststart',out])
import json;json.dump({'T':T,'D':D,'P':P,'X':X,'TS':TS},open(S+'T.json','w'))
print('done',out,round(D,2))

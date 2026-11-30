import subprocess,os,sys,numpy as np,wave
from PIL import Image,ImageDraw,ImageFont,ImageFilter
VER=sys.argv[1]
H='/home/user/silent-aria/hook/';S='/tmp/claude-0/-home-user/c27354b7-6bb1-5b24-9e42-1df9ddf96cb2/scratchpad/fin/';N15=S+'../n15/'
V=H+'v21/';O1=H+'owner_clips/';O2=H+'owner_clips2/';SD=H+'sound_owner2/'
W,HH=1080,1920
BASE=f"fps=24,scale={W}:{HH}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{HH},setsar=1"
WARM="eq=saturation=0.94"
PUR="colorbalance=rs=0.03:bs=0.10:rm=0.0:bm=0.06,eq=saturation=0.85:brightness=-0.03"
HUG=[f for f in os.listdir(O1) if f.startswith('caf6') and f.endswith('.mp4')][0]
# name, src, ss, dur, speed, extra filter
C=[
('c01',V+'c01_draft.mp4',0.3,3.0,1,''),
('c02a',V+'c02a_draft.mp4',0.2,1.45,1.3,''),
('c02b','still:'+H+'v18/n2b_serena_owner_tone.png',1.00,2.0,1.07,"eq=brightness='0.018*sin(2*PI*t*2.7)+0.012*sin(2*PI*t*6.1)':eval=frame,colorbalance=rm=0.05:rh=0.04:bm=-0.04"),
('c03',V+'c03_draft.mp4',0.3,4.0,1,''),
('c04',V+'c04_draft.mp4',0.0,4.5,1,''),
('d1',H+'v11/w02_draft.mp4',0.0,0.4583,1,''),
('d2',V+'c06a_draft.mp4',1.5,0.4583,1,''),
('d3','still:'+H+'v17/hs_owner_tone70.png',1.00,1.4583,1.05,''),
('g1',H+'v8/r02_draft.mp4',0.5,1.5,1,''),
('g2',V+'c06a_draft.mp4',2.2,1.2,1,''),
('g4','still:'+H+'v17/hs_owner_tone70.png',1.10,1.2,1.16,''),
('g5',V+'c05_draft.mp4',0.2,1.2,1,''),
('z3',H+'v14shots/z03_draft.mp4',0.3,1.5,1,''),
('col',O2+'3cad1e2a.mp4',0.55,2.1,1,''),
('c08',V+'c08_draft.mp4',0.6,2.4,1,''),
('r5',H+'v8/r05_draft.mp4',0.4,3.0,1,''),
('y2',H+'v12shots/y02_draft.mp4',0.7,2.7,1,''),
('v4',H+'v10/v04_draft.mp4',2.4,1.8,1,''),
('c10',V+'c10_draft.mp4',0.3,None,1.6,''),
('CURSE',None,0,0,1,''),
('c11a',S+'c11_fx.mp4',0.0,1.25,1.6,''),
('c11b',S+'c11_fx.mp4',2.0,2.55,0.9,''),   # + pendant xfade
('blk',None,0,0.3,1,''),
('c13',V+'c13_draft.mp4',0.0,1.25,1,''),
('hug',O1+HUG,1.0,1.1,1,PUR),
('no',O2+'de7708cd.mp4',0.7,1.25,1,PUR),
('c14',V+'c14_draft.mp4',0.3,3.7,1,''),   # + frozen title bed
]
TITLE_HOLD=3.3
def run(c,**k): subprocess.run(c,check=True,**k)
def nf(f): return int(subprocess.run(['ffprobe','-v','0','-count_frames','-select_streams','v','-show_entries','stream=nb_read_frames','-of','csv=p=0',f],capture_output=True,text=True).stdout)
ENC=['-r','24','-c:v','libx264','-preset','fast','-crf','14','-pix_fmt','yuv420p']
T={};t=0;lst=[]
# 저주 지점 = c04 시작 + 27.6초가 되도록 c10 길이를 맞춘다
pre=sum(round(d*24) for n,s,ss,d,sp,x in C[4:18])
c10n=round(27.6*24)-pre;print('c10 frames',c10n)
for n,src,ss,d,sp,x in C:
    T[n]=t
    if n=='CURSE':continue
    out=f'{S}{n}.mp4'
    k=c10n if n=='c10' else round(d*24)
    vf=(f"setpts=PTS/{sp}," if sp!=1 else '')+BASE+(','+x if x else '')
    if src is None: cmd=['ffmpeg','-v','error','-y','-f','lavfi','-i',f'color=black:s={W}x{HH}:r=24','-frames:v',str(k)]
    elif src.startswith('still:'):
        z0,z1=ss,sp
        cmd=['ffmpeg','-v','error','-y','-loop','1','-i',src[6:],'-vf',f"scale=2160:3840:force_original_aspect_ratio=increase:flags=lanczos,crop=2160:3840,zoompan=z='{z0}+({z1}-{z0})*on/{k}':x='iw/2-(iw/zoom/2)':y='ih*0.46-(ih/zoom*0.46)':d={k+2}:s={W}x{HH}:fps=24,setsar=1"+(','+x if x else ''),'-frames:v',str(k)]
    elif n=='c11b':
        k2=round(0.85*24);xo=k/24-0.3
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-ss','3.05','-i',H+'v10/v05_draft.mp4','-filter_complex',
             f"[0:v]{vf},trim=end_frame={k},setpts=PTS-STARTPTS[a];[1:v]{BASE},trim=end_frame={k2+8},setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset={xo:.3f}[v]",'-map','[v]']
        k=None
    elif n=='c14':
        cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-f','lavfi','-i',f'color=black:s={W}x{HH}:r=24','-filter_complex',
             f"[0:v]{vf},trim=end_frame={k},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={TITLE_HOLD}[a];[1:v]format=rgba,colorchannelmixer=aa=0.62,fade=t=in:st={d-1.0}:d=2.2:alpha=1[k];[a][k]overlay=shortest=1,trim=duration={d+TITLE_HOLD}[v]",'-map','[v]']
        k=None
    else: cmd=['ffmpeg','-v','error','-y','-ss',str(ss),'-i',src,'-an','-vf',vf,'-frames:v',str(k)]
    if k is None: run(cmd+ENC+[out])
    else: run(cmd+ENC+[out])
    t+=nf(out)/24;lst.append(f"file '{out}'")
D=t;open(S+'list.txt','w').write('\n'.join(lst))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',S+'list.txt','-c','copy',S+'cat.mp4'])
X=T['c04'];P=T['CURSE'];S0=98.54-(T['d1']-X);TS=T['c14']+3.7-0.6   # 제목 시작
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
ce=dec(H+'music_v10/첼로_Fading_Cello_Note.mp3',0.35,X+XF);e=np.ones(len(ce));f=i(XF);e[-f:]=np.linspace(1,0,f);e[:i(0.05)]=np.linspace(0,1,i(0.05));lay(mus,ce*e[:,None],0,0.9)
L=D-X+XF
vo=dec('/home/user/silent-aria/전곡_보컬만.mp3',S0-XF,L);ins=dec('/home/user/silent-aria/전곡_반주만.mp3',S0-XF,L);m=min(len(vo),len(ins));vo=vo[:m];ins=ins[:m]
tb=np.arange(m)/sr-XF
vf_=np.clip((P-X-tb)/0.3,0,1);fin=np.clip(tb/XF+1,0,1);end=np.clip((D-X-tb)/3.0,0,1)
lay(mus,(vo*vf_[:,None]+ins)*(fin*end)[:,None],X-XF,1.0)
fx=np.zeros((N,2),np.float32);LOG=[]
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
sfx('2_furnace',T['c02a']-0.15,-5,ss=2,dur=T['c03']-T['c02a']+0.3,fi=0.15,fo=1.2)
sfx('1b_applause_large',T['d1']-0.1,-9,ss=10,dur=1.2,fo=0.5)
sfx('1b_applause_large',T['g5']-0.3,-5,ss=20,dur=T['col']-T['g5']+0.5,fi=0.3,fo=1.4)
sfx('7_running',T['col']-0.1,-5,ss=24,dur=1.5)
sfx('8_soft_impact',T['col']+0.5,-1,peak_at=0.05,dur=0.8)
sfx('3a_ominous_drone',T['y2'],-9,ss=3,dur=T['c10']-T['y2']+0.5,fi=0.8,fo=0.8)
sfx('3c_riser',P,-5,peak_at=3.2,dur=3.3,fi=0.6,fo=0.08)
sfx('4c_whoosh_heavy_wind',T['c10']+0.6,-3,peak_at=0.8,dur=2.2)
sfx('5_boom',P,0,peak_at=0.06,dur=4.5,fo=2.0,absdb=-15)
sfx('10_strangled',P+0.15,0,dur=2.2,absdb=-20,fo=0.5)
sfx('6a_reverbed_breath',T['c11b']-0.2,-4,dur=2.6,fo=0.8)
sfx('4_whoosh',T['blk']-0.75,-2,peak_at=0.6,dur=1.1,fo=0.15)
sfx('7_running',T['c13'],-4,ss=24,dur=1.3)
hb=dec(SD+'11_heartbeat.mp3')
for k in range(7):
    at=T['c14']+1.2+k*1.128
    if at+1.2<D:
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
def card(lines,fn,glow=None):
    im=Image.new('RGBA',(W,HH),(0,0,0,0));d=ImageDraw.Draw(im)
    for txt,font,size,y,col,sp in lines:
        f=ImageFont.truetype(font,size);spaced(d,((W-width(d,txt,f,sp))/2,y),txt,f,col,sp)
    a=im.split()[3]
    sh=Image.new('RGBA',(W,HH),(0,0,0,0));sh.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v:min(255,int(v*2.2))))
    sh2=Image.new('RGBA',(W,HH),(0,0,0,0));sh2.putalpha(a.filter(ImageFilter.GaussianBlur(3)).point(lambda v:min(255,int(v*1.6))))
    out=Image.alpha_composite(sh,sh2)
    if glow:
        g=Image.new('RGBA',(W,HH),glow+(0,));g.putalpha(a.filter(ImageFilter.GaussianBlur(28)).point(lambda v:min(255,int(v*1.5))));out=Image.alpha_composite(Image.new('RGBA',(W,HH),(0,0,0,0)),g)
    Image.alpha_composite(out,im).save(S+fn)
IV=(238,232,220,255);EN=(214,208,198,255)
card([('세레나,',FB,60,1150,IV,2),('너만이 진정한 날 들을 수 있어.',FB,60,1236,IV,2),('Serena, only you can truly hear me.',FE,40,1330,EN,1)],'t1.png')
card([('내가 가질 수 없다면',FB,60,1150,IV,2),('아무도 못 가져.',FB,60,1236,IV,2),('If I can’t have you, no one will.',FE,40,1330,EN,1)],'t2.png')
card([('침묵의 아리아',FB,124,560,(236,214,160,255),14),('—',FR,40,725,(200,170,110,255),0),('YOU LOVED MY SILENCE',FEr,50,790,(224,210,180,255),10)],'t3.png',glow=(210,160,70))
ov=[('t1.png',T['c03']+1.1,T['c03']+3.9,0.35),('t2.png',T['y2']+0.3,T['y2']+2.6,0.3),('t3.png',TS,D+1,1.6)]
fc=f"[0:v]unsharp=5:5:0.5,curves=m='0/0 0.25/0.22 0.75/0.78 1/1',colorbalance=rs=-0.02:bs=0.035:rh=0.015:bh=-0.02,vignette=PI/5,noise=alls=5:allf=t[b0]"
inp=[]
for k,(fn,a,b,fd) in enumerate(ov):
    inp+=['-loop','1','-t',str(D),'-r','24','-i',S+fn]
    fo=f",fade=t=out:st={b-fd:.2f}:d={fd}:alpha=1" if b<D else ''
    fc+=f";[{k+2}:v]format=rgba,fade=t=in:st={a:.2f}:d={fd}:alpha=1{fo}[o{k}];[b{k}][o{k}]overlay=enable='between(t,{a:.2f},{b:.2f})'[b{k+1}]"
fc+=f";[b{len(ov)}]fade=t=out:st={D-0.8:.2f}:d=0.8[v]"
out=H+f'rough/침묵의아리아_훅_완성_{VER}.mp4';assert not os.path.exists(out)
run(['ffmpeg','-v','error','-y','-i',S+'cat.mp4','-i',S+'mix.wav']+inp+['-filter_complex',fc,'-map','[v]','-map','1:a','-c:v','libx264','-preset','medium','-crf','20','-maxrate','14M','-bufsize','28M','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-t',f'{D:.3f}','-movflags','+faststart',out])
import json;json.dump({'T':T,'D':D,'P':P,'X':X,'TS':TS},open(S+'T.json','w'))
print('done',out,round(D,2))

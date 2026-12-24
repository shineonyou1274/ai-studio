# 2화 러프컷 v1 조립 스크립트 (Higgsfield 샌드박스 ~/ep2 에서 실행: python3 edit/build.py)
# 결과 뒤처리: volume=2.9dB, alimiter=limit=0.85 → -14.7 LUFS (README 참고)
import subprocess, json, os
os.chdir(os.path.expanduser('~/ep2'))
N='new/'; S='src/'
# (컷, 파일, 시작, 끝, 아래 자르기 비율, 자막[(컷 안 시작, 끝, 글)])
E=[
('2-01',N+'2-01_66fcf9f3.mp4',2.4,3.8,0,[]),
('2-02',N+'2-02_f7d5eab3.mp4',0.0,3.3,0,[(0.1,2.9,'…우유는… 마시는 거야.')]),
('2-03',N+'2-03_303827bf.mp4',0.3,1.8,0,[]),
('2-04',N+'2-04_bab638d2.mp4',0.2,2.0,0,[]),
('2-05',S+'875ed644.mp4',0.0,4.4,0.21,[(0.0,2.5,'어이구 우리 막내~ 누가 빵떡이래?'),(2.7,4.2,'내 눈엔 백설기인데!')]),
('2-06',N+'2-06_38688ec3.mp4',0.5,2.3,0,[]),
('2-07',N+'2-07_0710d499.mp4',0.0,3.6,0,[(0.2,3.4,'이거, 소중한 거지?')]),
('2-08',N+'2-08_c2092a50.mp4',1.0,4.0,0,[]),
('2-09',S+'225d7d37.mp4',0.8,4.7,0,[(0.9,3.8,'오빠들~ 안녕하세요?')]),
('2-10',N+'2-10_66f2544e.mp4',0.0,1.8,0.15,[(1.2,1.8,'야, 이거 아직도 갖고 다니냐?')]),
('2-11',N+'2-11_55352144.mp4',0.0,3.6,0,[(0.0,1.4,'야, 이거 아직도 갖고 다니냐?'),(1.7,3.0,'이리 내놔.')]),
('2-12','PHOTO',0,3.0,0,[(0.1,3.0,'엄마들끼리 친구. 세라는 얼짱 셋의 막내였다.')]),
('2-13',S+'0bd6865d.mp4',0.5,5.0,0,[(0.5,1.3,'배고프지?'),(2.2,4.4,'우리 막내 전학 기념, 순대 쏜다!')]),
('2-14',S+'b8963b94.mp4',0.0,5.0,0,[(1.6,3.9,'와, 이거 진짜 얼마만이야.'),(4.0,5.0,'그리웠다.')]),
('2-15',N+'2-15_ffb02e66.mp4',0.2,1.6,0,[]),
('2-16',N+'2-16_573ba657.mp4',1.6,3.2,0,[]),
('2-17',N+'2-17_13f512f3.mp4',0.3,1.8,0,[]),
('2-18',S+'9f3976b1.mp4',0.9,4.0,0,[(0.3,1.8,'오빠들 왜 자꾸 따라와.'),(2.3,3.1,'귀찮게.')]),
('2-19',N+'2-19_d1c1af16.mp4',0.5,1.7,0,[]),
('2-20',N+'2-20_d0bcd2eb.mp4',0.0,2.6,0,[]),
('2-21a',N+'2-21a_a547b3ab.mp4',0.6,2.4,0,[]),
('2-21',N+'2-21_476c8979.mp4',0.0,1.6,0,[]),
('2-22',N+'2-22_b521250c.mp4',0.3,4.0,0,[]),
('2-23',S+'796dbeb0.mp4',0.5,4.0,0,[(0.5,2.8,'아줌마, 여기 순대 간 많이요!')]),
('2-24',S+'8d169af2.mp4',0.8,4.9,0,[(1.4,4.0,'빵떡 주제에… 감히 오빠들을.')]),
('2-24b',S+'8d169af2.mp4',6.9,10.0,0,[(0.3,2.9,'도둑은… 학교에 못 다니지?')]),
('2-25',S+'93629d8d.mp4',0.0,4.2,0,[]),
('2-26a',S+'32939bd3.mp4',0.3,3.6,0,[]),
('2-26b',S+'32939bd3.mp4',4.3,8.0,0,[]),  # 끝에 1초 정지
('꼬리1',N+'t1_73b647f6.mp4',0.0,2.0,0,[]),
('꼬리3',N+'t3_ae467c52.mp4',0.3,2.8,0,[]),
('꼬리4',N+'t4_36b65ac7.mp4',0.0,3.0,0,[]),
]
os.makedirs('edit/seg',exist_ok=True)
VF='scale=480:854:force_original_aspect_ratio=increase,crop=480:854,setsar=1,fps=24,format=yuv420p'
AF='aresample=48000,aformat=channel_layouts=stereo'
segs=[]
for i,(lab,f,s,e,cb,subs) in enumerate(E):
    out=f'edit/seg/{i:02d}.mp4'; d=round(e-s,3)
    if f=='PHOTO':
        cmd=['ffmpeg','-y','-loglevel','error','-loop','1','-i','new/photo.png','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(d),
          '-filter_complex',"[0]scale=960:-1,zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=960x724:fps=24,scale=460:-1,pad=480:854:(ow-iw)/2:(oh-ih)/2-40:color=0x111111,setsar=1,format=yuv420p[v]",
          '-map','[v]','-map','1:a','-c:v','libx264','-crf','20','-c:a','aac','-shortest',out]
    else:
        vf=(f'crop=iw:ih*{1-cb}:0:0,' if cb else '')+VF
        af=AF
        if lab=='2-24':  # 창문 뒤 아이 얼굴 블러
            vf=("split=3[m][l][r];[l]crop=iw*0.22:ih*0.36:0:ih*0.08,boxblur=14[lb];[r]crop=iw*0.30:ih*0.40:iw*0.70:ih*0.06,boxblur=14[rb];"
                "[m][lb]overlay=0:H*0.08[t];[t][rb]overlay=W*0.70:H*0.06,"+VF)
        if lab=='2-26b':
            vf+=',tpad=stop_mode=clone:stop_duration=1.0'; af+=',apad=pad_dur=1.0'
        cmd=['ffmpeg','-y','-loglevel','error','-ss',str(s),'-t',str(d),'-i',f,'-vf',vf,'-af',af,'-c:v','libx264','-crf','20','-c:a','aac','-ar','48000',out]
    if lab=='2-26b': cmd[-1:-1]=['-t',str(round(d+1.0,3))]
    subprocess.run(cmd,check=True)
    if lab=='2-26b': d=round(d+1.0,3)
    segs.append((lab,out,d,subs))
open('edit/list.txt','w').write(''.join(f"file 'seg/{i:02d}.mp4'\n" for i in range(len(segs))))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','edit/list.txt','-c','copy','edit/cat.mp4'],check=True)
t=0; ass=[]; marks=[]
def ts(x):
    h=int(x//3600); m=int(x%3600//60); s=x%60
    return f'{h}:{m:02d}:{s:05.2f}'
for lab,out,d,subs in segs:
    marks.append((lab,round(t,2),d))
    for a,b,txt in subs:
        ass.append(f'Dialogue: 0,{ts(t+a)},{ts(t+min(b,d))},Sub,,0,0,0,,{txt}')
    ass.append(f'Dialogue: 0,{ts(t)},{ts(t+0.6)},Lab,,0,0,0,,{lab}')
    t+=d
hdr='''[Script Info]
ScriptType: v4.00+
PlayResX: 480
PlayResY: 854

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,WenQuanYi Zen Hei,28,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,2,1,2,30,30,150,1
Style: Lab,WenQuanYi Zen Hei,14,&H80FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,1,0,7,12,12,12,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
open('edit/subs.ass','w').write(hdr+'\n'.join(ass)+'\n')
json.dump(marks,open('edit/marks.json','w'),ensure_ascii=False)
# 도현 화면 밖 대사 J컷: 2-11 시작 0.6초 앞(2-10 끝)에서 시작
st=[m for m in marks if m[0]=='2-11'][0][1]-0.6
total=t
fc=(f"[1:a]adelay={int(st*1000)}|{int(st*1000)},volume=1.4[dh];"
    f"[0:a][dh]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.84:level=false,afade=t=out:st={total-1.0}:d=1.0[a];"
    f"[0:v]ass=edit/subs.ass,fade=t=out:st={total-0.6}:d=0.6[v]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','edit/cat.mp4','-i','new/dohyun_7292785b.wav','-filter_complex',fc,'-map','[v]','-map','[a]',
  '-c:v','libx264','-crf','21','-preset','veryfast','-c:a','aac','-b:a','160k','-movflags','+faststart','edit/ep2_rough_v1.mp4'],check=True)
print('total',round(total,2)); print(marks)

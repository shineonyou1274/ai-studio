# 훅 판(층이 쌓인 백화점) — canvas/확정/Hook.dc.html 을 만든다
import os
HERE=os.path.dirname(os.path.abspath(__file__))
FLO=['바이브코딩','방탈출','재테크','건강','교사 마음건강','교과별 학교급별']   # 아래층 → 위층
PAL={'red':('#B23A42','#8C2630','#7A1B25','#EFD3D2','#FBF4F1'),'blue':('#3E7F9C','#235A75','#1C4A62','#CFE3EB','#F4F9FB')}
BG0,BG1,DEEP,ICE,W=PAL[os.environ.get('TONE','red')]; RED=DEEP
BH="'Black Han Sans'"
def R(n,x,y,w,h,st): return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; {st}"></div>'
def T(n,x,y,w,t,size,color,lh,st='',ff=BH,fw=400): return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-family: {ff}; font-size: {size}px; font-weight: {fw}; line-height: {lh}px; text-align: center; color: {color}; {st}">{t}</div>'
els=[T('없는 게',110,312,340,'없는 게',104,W,120),T('없는',470,312,300,'없는',104,W,120),
     R('간판',150,452,640,176,f'background: {W}; border-radius: 22px'),T('간판 글',150,452,640,'교실백점',140,RED,176,'letter-spacing: -2px',"'Pretendard'",700)]
for i,f in enumerate(FLO):
    y=1290-i*130; c=W if i%2==0 else ICE
    els+=[R(f'층 {i+1}',110,y,720,120,f'background: {c}; border-radius: 14px'),T(f'층 글 {i+1}',110,y,720,f,68,DEEP,120,'',"'Pretendard'",700)]
els.append(R('바닥',60,1412,820,18,f'background: {W}; border-radius: 9px; opacity: 0.9'))
html=f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>훅 — 층이 쌓여 백화점</title><script src="./support.js"></script></head>
<body><x-dc><helmet><style>
body{{margin:0}}
@font-face{{font-family:'Pretendard';font-weight:700;src:url(/_blob/92aa3b49c8206eeac70b24e3b724181a)}}
@font-face{{font-family:'Black Han Sans';font-weight:400;src:url(/_blob/4a3cb637af87f8c87c87694f226db641)}}
</style></helmet>
<div data-name="바탕" style="position: relative; width: 1080px; height: 1920px; overflow: hidden; background: linear-gradient(180deg, {BG0} 0%, {BG1} 100%)">
{chr(10).join(els)}
</div></x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1920}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script></body></html>'''
open(os.path.join(HERE,'확정','Hook.dc.html'),'w').write(html)

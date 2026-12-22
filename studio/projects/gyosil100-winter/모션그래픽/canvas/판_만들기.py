# 여섯 판(크리스마스 룩) — canvas/확정/S1~S6.dc.html
import os
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'확정'); os.makedirs(OUT,exist_ok=True)
RED='#C4202C'; RED2='#A3151F'; GREEN='#0E6B4B'; GREEN2='#0A5239'; DG='#0A4A35'; W='#FFFFFF'; GOLD='#F2C14E'; SNOW='#F4F8F5'
BH="'Black Han Sans'"; PT="'Pretendard'"
def R(n,x,y,w,h,st): return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; {st}"></div>'
def T(n,x,y,w,t,size,color,lh,ff=PT,fw=700,al='center',st=''):
    return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-family: {ff}; font-size: {size}px; font-weight: {fw}; line-height: {lh}px; text-align: {al}; color: {color}; {st}">{t}</div>'
def deco(hill,tree):
    t=lambda n,x,y,s:f'<svg data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {int(120*s)}px; height: {int(190*s)}px" viewBox="0 0 120 190"><path d="M60 0 L96 56 L78 56 L108 108 L86 108 L120 164 L70 164 L70 190 L50 190 L50 164 L0 164 L34 108 L12 108 L42 56 L24 56 Z" fill="{tree}"/></svg>'
    return [t('나무 1',70,1420,1.25),t('나무 2',880,1470,1.0),t('나무 3',760,1530,0.7),R('눈 언덕',-220,1600,1520,760,f'background: {hill}; border-radius: 760px')]
def page(fn,title,bg,els):
    light=bg.startswith('#F'); els=deco('#DDEBE4' if light else '#FFFFFF', '#0E6B4B' if (light or 'D02A35' in bg) else '#0A4A35')+els
    open(os.path.join(OUT,fn),'w').write(f'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><title>{title}</title><script src="./support.js"></script></head>
<body><x-dc><helmet><style>
body{{margin:0}}
@font-face{{font-family:'Pretendard';font-weight:700;src:url(/_blob/92aa3b49c8206eeac70b24e3b724181a)}}
@font-face{{font-family:'Black Han Sans';font-weight:400;src:url(/_blob/4a3cb637af87f8c87c87694f226db641)}}
</style></helmet>
<div data-name="바탕" style="position: relative; width: 1080px; height: 1920px; overflow: hidden; background: {bg}">
{chr(10).join(els)}
</div></x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1920}}}}'>
class Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}
</script></body></html>''')
BGR=f'linear-gradient(180deg, #D02A35 0%, {RED} 50%, {RED2} 100%)'; BGG=f'linear-gradient(180deg, #12805A 0%, {GREEN} 50%, {GREEN2} 100%)'
# S1 훅 — 선물 상자 층이 쌓여 트리 모양 백화점
FLO=['교과별 수업 꿀팁','특별한 학급경영 노하우','AI 디지털 활용 능력','각종 연구대회 준비','몸건강 · 마음건강','자산 관리 · 재테크']   # 1F → 6F · 교실 일에서 나를 돌보는 것으로
e=[T('질문',60,300,820,'겨울방학,<br>뭐 하며 보내실 거예요?',76,W,94,BH,400),
   T('없는 게',150,304,330,'없는 게',92,W,104,BH,400),T('없는',480,304,250,'없는',92,W,104,BH,400),
   '<svg data-name="별" style="position: absolute; left: 425px; top: 412px; width: 90px; height: 86px" viewBox="0 0 90 86"><path d="M45 2 L57 31 L88 33 L64 53 L72 84 L45 67 L18 84 L26 53 L2 33 L33 31 Z" fill="#F2C14E"/></svg>',
   R('간판',190,500,560,150,f'background: {W}; border-radius: 20px'),T('간판 글',190,500,560,'교실백점',124,RED,150,st='letter-spacing: -2px')]
for i,f in enumerate(FLO):
    w=780-36*i; x=470-w//2; y=1228-i*112; g=i%2==1
    e+=[R(f'층 {i+1}',x,y,w,104,f'background: {GREEN if g else W}; border-radius: 12px'),
        R(f'층 띠 {i+1}',x+30,y,22,104,f'background: {GOLD}'),
        T(f'층 번글 {i+1}',x+58,y,96,f'{i+1}F',44,GOLD if g else RED,104),
        T(f'층 글 {i+1}',x+150,y,w-170,f,50,W if g else DG,104)]
e+=[R('바닥',60,1336,820,14,f'background: {W}; border-radius: 7px'),T('부제',60,1362,820,'교사를 위한 연수 백화점',56,W,70)]
page('S1.dc.html','1 훅',BGR,e)
# S2 걱정
W6=['복귀 걱정','AI 수업','새로운 시도','내 건강','내 자산','잘할 수 있을까']
e=[T('윗줄',60,316,820,'새 학년 준비 걱정은',84,W,100,BH,400)]
for i,t in enumerate(W6):
    e.append(T(f'걱정 {i+1}',70+(i%2)*410,480+(i//2)*120,380,t,46,DG,96,st=f'height: 96px; border-radius: 48px; background: {W}'))
e+=[R('선물 뚜껑',250,900,440,70,f'background: {RED2}; border-radius: 16px'),R('선물 상자',270,960,400,290,f'background: {RED}; border-radius: 20px'),
    R('선물 띠',445,900,50,350,f'background: {GOLD}'),T('상자 글',270,1050,400,'교실백점',80,W,110),
    T('아랫줄',60,1300,820,'교실백점에 다 주세요',88,W,110,BH,400)]
page('S2.dc.html','2 걱정',BGG,e)
# S3 강좌 112개
CATS=[('AI·에듀테크',38),('자기계발',27),('수업·교육과정',18),('학급경영',12),('생활지도·교권',12),('업무',5)]
e=[T('강좌',70,310,200,'강좌',48,RED,84,st=f'height: 84px; border-radius: 42px; background: {W}'),
   T('숫자',56,392,640,'112',360,W,370,al='left',st='letter-spacing: -8px'),T('개',680,600,160,'개',120,GOLD,140,al='left')]
for i,(c,n) in enumerate(CATS):
    y=820+i*98; w=round(n/38*320)
    e+=[T(f'분야 {i+1}',70,y,350,c,44,W,64,al='left'),R(f'막대 {i+1}',430,y+8,w,48,f'border-radius: 24px; background: {GOLD if i==0 else W}'),
        T(f'개수 {i+1}',430+w+18,y,110,str(n),48,GOLD if i==0 else W,64,al='left')]
page('S3.dc.html','3 강좌 112개',BGR,e)
# S4 부담은 내려놓고
e=[T('윗말',250,400,440,'부담은 내려놓고',48,W,92,st=f'height: 92px; border-radius: 46px; background: {GREEN}'),
   T('큰말 1',60,560,820,'다 듣지 않아도',112,GREEN,130),T('큰말 2',60,700,820,'괜찮아요',170,RED,190,BH,400),
   T('아랫말',60,980,820,f'<span style="background: {GOLD}; padding: 0px 10px">몇 개만</span> 골라 들어보셔도<br>충분해요',58,DG,84)]
page('S4.dc.html','4 부담은 내려놓고',SNOW,e)
# S5 집에서 · 기간
e=[T('집 줄 1',60,316,820,'선생님은 집에서 편히',62,W,78),T('집 줄 2',60,400,820,'접속만 하시면 됩니다',86,W,104,BH,400),
   T('기간 제목',60,760,820,'방학 내내 이어지는 연수',52,GOLD,68),
   R('기간 줄',120,930,700,12,f'background: {W}; border-radius: 6px'),R('점 1',100,911,50,50,f'background: {GOLD}; border-radius: 25px'),R('점 2',790,911,50,50,f'background: {GOLD}; border-radius: 25px'),
   T('날짜 1',70,1000,400,'1월 15일',92,W,108,BH,400,'left'),T('개강',70,1112,400,'개강',56,GOLD,70,al='left'),
   T('날짜 2',470,1000,400,'2월 28일',92,W,108,BH,400,'right'),T('마무리',470,1112,400,'마무리',56,GOLD,70,al='right')]
page('S5.dc.html','5 집에서 · 기간',BGG,e)
# S6 끝 화면(갈아 끼우는 판 셋) — 예고(~12/20) · 모집(12/21 ~ 1/14) · 진행(1/15 ~ 2/28) · 글은 받은 자료에 있는 사실만
ENDS={'':('12월 21일(월)','등록 오픈',f'그날 <span style="color: {GOLD}">30% 할인코드</span>도 공개돼요!'),
      '_모집':('1월 15일 개강','등록 중',f'강좌 <span style="color: {GOLD}">112개</span>, 몇 개만 골라 들어도 충분해요'),
      '_진행':('2월 28일까지','진행 중',f'<span style="color: {GOLD}">방학 내내</span> 이어지는 연수')}
for k,(d,g,h) in ENDS.items():
    e=[R('딱지 판',150,340,640,330,f'border-radius: 28px; background: {W}'),T('딱지 날짜',150,376,640,d,58,GREEN,76),T('딱지 글',150,470,640,g,128,RED,150,BH,400),
       T('할인',60,730,820,h,46 if k=='_모집' else 52,W,70),
       T('응원',60,1040,820,'선생님의 방학을 응원해요',60,W,76),T('끝 이름',60,1130,820,'교실백점',190,W,210),T('끝 꼬리',60,1356,820,'2026 겨울방학',46,GOLD,60)]
    page(f'S6{k}.dc.html','6 끝'+(k.replace('_',' · ') or ' · 예고'),BGR,e)

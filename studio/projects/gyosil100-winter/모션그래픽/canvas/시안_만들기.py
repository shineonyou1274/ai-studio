import os, json, random
ROOT='/tmp/claude-0/s/833314368024/scratchpad/ms/root/project'
os.makedirs(ROOT,exist_ok=True)
F={'Pretendard':('92aa3b49c8206eeac70b24e3b724181a',700),'PretendardR':('fd9acb5a86659e0907634220ee88d348',400),
   'Black Han Sans':('4a3cb637af87f8c87c87694f226db641',400),'Jua':('d604a1259742f74bb43039d3484b03cc',400),
   'Gowun Batang':('15a3d0d70e487d57b7e2afb509869b49',700),'Nanum Pen':('07303850470d199d8d280fe18ee49b35',400)}
def faces(names):
    s=''
    for n in names:
        if n=='Pretendard':
            s+="@font-face{font-family:'Pretendard';font-weight:700;src:url(/_blob/%s)}\n@font-face{font-family:'Pretendard';font-weight:400;src:url(/_blob/%s)}\n"%(F['Pretendard'][0],F['PretendardR'][0])
        else: s+="@font-face{font-family:'%s';font-weight:%d;src:url(/_blob/%s)}\n"%(n,F[n][1],F[n][0])
    return s
def page(title,bg,fonts,els):
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>
body{{margin:0}}
{faces(fonts)}</style>
</helmet>
<div data-name="바탕" style="position: relative; width: 1080px; height: 1920px; overflow: hidden; background: {bg}">
{chr(10).join(els)}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1080,"height":1920}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def R(n,x,y,w,h,st=''):
    return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; {st}"></div>'
def T(n,x,y,w,txt,size,color,font,weight=400,lh=None,align='left',st=''):
    lh=lh or round(size*1.2)
    return f'<div data-name="{n}" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; font-family: \'{font}\'; font-size: {size}px; font-weight: {weight}; line-height: {lh}px; text-align: {align}; color: {color}; {st}">{txt}</div>'
CATS=[('AI·에듀테크',38),('자기계발',27),('수업·교육과정',18),('학급경영',12),('생활지도·교권',12),('업무',5)]
FLO=['바이브코딩','방탈출','재테크','건강','교사 마음건강','교과별·학교급별']
P='Pretendard'
# ---------- A
INK='#1C2433'; RED='#C8323C'
a1=[R('둥근 장식',740,-160,480,480,'border-radius: 240px; background: #E4DDCC'),
 T('꼬리표',80,320,360,'2026 겨울방학',40,'#FFFFFF',P,700,76,'center',f'height: 76px; border-radius: 38px; background: {INK}'),
 T('제목 윗줄',80,430,800,'없는 게 없는',120,INK,P,700,140),
 T('제목 교실백점',76,566,810,'교실백점',200,RED,P,700,224,'left','letter-spacing: -4px'),
 T('부제',80,810,800,'교사를 위한 연수 백화점',58,INK,P,400,72),
 R('층 안내 판',80,930,800,500,'border-radius: 44px; background: #FFFFFF; box-shadow: 0px 24px 60px 0px rgba(28,36,51,0.14)'),
 T('판 제목',124,958,300,'층 안내',42,INK,P,700,60),
 T('층 표시창',680,956,160,'6F',42,'#FFD66B',P,700,64,'center',f'height: 64px; border-radius: 16px; background: {INK}')]
for i,f in enumerate(FLO):
    x=120+(i%2)*370; y=1050+(i//2)*124
    on=i==0
    a1.append(T(f'층 단추 {i+1}',x,y,350,f,40,'#FFFFFF' if on else INK,P,700,104,'center',f'height: 104px; border-radius: 52px; background: {RED if on else "#F1EEE6"}'))
a1.append(f'<svg data-name="커서" style="position: absolute; left: 408px; top: 1126px; width: 72px; height: 84px" viewBox="0 0 72 84"><path d="M8 6 L8 66 L24 52 L36 78 L48 72 L36 47 L58 47 Z" fill="{INK}" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/></svg>')
a2=[R('둥근 장식',-200,1500,560,560,'border-radius: 280px; background: #E4DDCC'),
 T('꼬리표',80,320,200,'강좌',40,'#FFFFFF',P,700,76,'center',f'height: 76px; border-radius: 38px; background: {INK}'),
 T('숫자 112',70,400,680,'112',360,RED,P,700,380,'left','letter-spacing: -8px'),
 T('개',624,610,150,'개',120,INK,P,700,140),
 T('한 마디',80,800,800,'다 듣지 않아도 괜찮아요',62,INK,P,700,78)]
for i,(c,n) in enumerate(CATS):
    y=930+i*82; w=round(n/38*330)
    a2+= [T(f'분야 {i+1}',80,y,330,c,40,INK,P,400,60),
          R(f'막대 {i+1}',420,y+12,w,36,f'border-radius: 18px; background: {RED if i==0 else INK}'),
          T(f'개수 {i+1}',420+w+18,y,120,str(n),44,RED if i==0 else INK,P,700,60)]
# ---------- B
BGB='linear-gradient(180deg, #0F2A26 0%, #16342C 60%, #0C1F1C 100%)'
GOLD='#E9B44C'; CR='#F6E9CF'; BUR='#8E1F2B'; BH='Black Han Sans'; GB='Gowun Batang'
random.seed(7)
def snow(k,ymax=1880):
    out=[]
    for i in range(k):
        s=random.choice([8,10,12,16,20]); out.append(R(f'눈 {i+1}',random.randint(10,1050),random.randint(20,ymax),s,s,f'border-radius: {s//2}px; background: #FFFFFF; opacity: {random.choice([0.5,0.7,0.9])}'))
    return out
b1=snow(16)+[R('눈 언덕',-140,1500,1360,700,'border-radius: 680px; background: #EEF3F4'),
 R('간판',70,330,810,600,f'border-radius: 48px; background: {BUR}; border: 8px solid {GOLD}; box-sizing: border-box; box-shadow: 0px 0px 80px 10px rgba(233,180,76,0.30)')]
k=0
def bulb(x,y):
    global k; k+=1
    return R(f'전구 {k}',x-11,y-11,22,22,'border-radius: 11px; background: #FFF1C2; box-shadow: 0px 0px 18px 6px rgba(255,214,120,0.60)')
for i in range(12): 
    x=118+i*(714/11); b1+=[bulb(round(x),374),bulb(round(x),886)]
for j in range(1,7): 
    y=374+j*(512/7); b1+=[bulb(118,round(y)),bulb(832,round(y))]
b1+=[T('간판 윗줄',70,430,810,'없는 게 없는',64,CR,GB,700,80,'center'),
 T('간판 교실백점',70,520,810,'교실백점',200,'#FFF3D6',BH,400,230,'center','text-shadow: 0px 8px 0px #5E1019'),
 T('간판 아랫줄',70,770,810,'교사를 위한 연수 백화점',52,GOLD,GB,700,68,'center')]
for i in range(9):
    c=CR if i%2==0 else '#B5303C'
    b1+=[R(f'차양 {i+1}',70+i*90,990,90,70,f'background: {c}'),R(f'차양 끝 {i+1}',70+i*90,1015,90,90,f'border-radius: 45px; background: {c}')]
for i in range(3):
    x=100+i*260
    b1+=[R(f'창 {i+1}',x,1160,230,280,'border-radius: 24px; background: linear-gradient(180deg, #FFDF9A 0%, #F2A950 100%); box-shadow: 0px 0px 50px 0px rgba(255,200,110,0.45)'),
         R(f'오리 자리 몸 {i+1}',x+55,1320,120,120,'border-radius: 60px; background: #7A4A1E; opacity: 0.32'),
         R(f'오리 자리 머리 {i+1}',x+80,1250,80,80,'border-radius: 40px; background: #7A4A1E; opacity: 0.32')]
b2=snow(12)+[T('안내판 제목',80,310,800,'층별 안내',110,GOLD,BH,400,130),
 T('안내판 부제',80,446,800,'2026 겨울방학 교실백점',44,CR,GB,700,56),
 R('안내판',70,530,810,640,f'border-radius: 28px; background: #0A1B18; border: 4px solid {GOLD}; box-sizing: border-box'),
 R('지금 층 띠',88,558,774,84,f'border-radius: 16px; background: {BUR}')]
for i,(c,n) in enumerate(CATS):
    y=550+i*100
    b2+=[T(f'층 {i+1}',112,y,110,f'{6-i}F',56,GOLD,BH,400,100),
         T(f'분야 {i+1}',240,y,440,c,46,CR,GB,700,100),
         T(f'개수 {i+1}',700,y,140,str(n),60,'#FFF3D6',BH,400,100,'right')]
    if i<5: b2.append(R(f'줄 {i+1}',112,y+99,728,2,f'background: {GOLD}; opacity: 0.35'))
b2+=[T('숫자 112',80,1176,380,'112',200,'#FFF3D6',BH,400,200,'left','text-shadow: 0px 6px 0px #5E1019'),
 T('개 강좌',476,1250,400,'개 강좌',84,GOLD,BH,400,100),
 T('한 마디',80,1374,800,'다 듣지 않아도 괜찮아요',48,CR,GB,700,62)]
# ---------- C
PAPER='#F5ECD9'; BR='#3A2E25'; CRD='#D8473A'; TEAL='#2F7F93'; NP='Nanum Pen'
c1=[R('종이 얼룩',640,60,520,520,'border-radius: 260px; background: #EFE2C6'),
 T('손글씨 윗줄',84,306,600,'2026 겨울방학',76,TEAL,NP,400,84,'left','transform: rotate(-3deg)'),
 T('제목 윗줄',80,400,800,'없는 게 없는',110,BR,'Jua',400,130),
 T('제목 교실백점',72,516,810,'교실백점',210,CRD,'Jua',400,232),
 '<svg data-name="손 밑줄" data-hand style="position: absolute; left: 76px; top: 742px; width: 780px; height: 40px" viewBox="0 0 780 40"><path d="M8 22 C 140 6, 260 34, 400 18 S 660 8, 772 24" fill="none" stroke="#FFC94A" stroke-width="14" stroke-linecap="round"/></svg>',
 T('손글씨 부제',84,790,800,'교사를 위한 연수 백화점',88,BR,NP,400,96),
 f'<svg data-name="가방 손잡이" style="position: absolute; left: 350px; top: 1070px; width: 260px; height: 130px" viewBox="0 0 260 130"><path d="M20 126 C 20 10, 240 10, 240 126" fill="none" stroke="{BR}" stroke-width="14" stroke-linecap="round"/></svg>',
 T('쪽지 1',64,905,370,'오랜만에 복귀라<br>걱정된다',66,BR,NP,400,68,'center','height: 190px; padding: 26px 12px; box-sizing: border-box; background: #FFDF7E; box-shadow: 0px 10px 18px 0px rgba(58,46,37,0.18); transform: rotate(-6deg)'),
 T('쪽지 2',510,900,370,'나도 AI로 수업<br>해보고 싶은데...',66,BR,NP,400,68,'center','height: 190px; padding: 26px 12px; box-sizing: border-box; background: #CFE8EE; box-shadow: 0px 10px 18px 0px rgba(58,46,37,0.18); transform: rotate(5deg)'),
 T('쪽지 3',300,1082,360,'잘할 수 있을까...',66,BR,NP,400,70,'center','height: 130px; padding: 22px 12px; box-sizing: border-box; background: #F8CFC4; box-shadow: 0px 10px 18px 0px rgba(58,46,37,0.18); transform: rotate(-4deg)'),
 R('쇼핑 가방',240,1190,480,290,f'border-radius: 18px; background: {CRD}; box-shadow: 0px 18px 30px 0px rgba(58,46,37,0.22)'),
 T('가방 글자',240,1300,480,'걱정은 다 주세요',58,'#FFF6E4','Jua',400,72,'center')]
c2=[R('종이 얼룩',-160,1400,560,560,'border-radius: 280px; background: #EFE2C6'),
 T('제목',80,312,800,'없는 게 없어요',100,BR,'Jua',400,120),
 R('영수증',110,460,720,950,'background: #FFFDF7; box-shadow: 0px 18px 40px 0px rgba(58,46,37,0.20)'),
 T('영수증 제목',110,490,720,'교실백점 영수증',60,BR,'Jua',400,76,'center'),
 R('윗줄',150,588,640,4,f'background: {BR}')]
for i,(c,n) in enumerate(CATS):
    y=606+i*86
    c2+=[T(f'분야 {i+1}',150,y,440,c,42,BR,P,400,86),T(f'개수 {i+1}',650,y,140,str(n),56,BR,'Jua',400,86,'right')]
c2+=[R('아랫줄',150,1132,640,4,f'background: {BR}'),
 T('합계',150,1156,200,'합계',60,BR,'Jua',400,110),
 T('합계 112개',370,1146,390,'112개',116,CRD,'Jua',400,130,'right'),
 '<svg data-name="손 동그라미" data-hand style="position: absolute; left: 400px; top: 1122px; width: 420px; height: 180px" viewBox="0 0 420 180"><path d="M30 95 C 20 12, 395 0, 404 88 C 410 174, 50 180, 22 108" fill="none" stroke="#2F7F93" stroke-width="7" stroke-linecap="round"/></svg>',
 T('손글씨 한 마디',150,1296,640,'다 듣지 않아도 괜찮아요',76,TEAL,NP,400,84,'left','transform: rotate(-2deg)')]
boards=[('Main','A1 — 훅 · 층 안내 화면','linear-gradient(180deg, #F6F3EC 0%, #EDE8DD 100%)',[P],a1),
 ('A2','A2 — 본문 · 강좌 112개','linear-gradient(180deg, #F6F3EC 0%, #EDE8DD 100%)',[P],a2),
 ('B1','B1 — 훅 · 전구 간판',BGB,[BH,GB],b1),('B2','B2 — 본문 · 층별 안내판',BGB,[BH,GB],b2),
 ('C1','C1 — 훅 · 걱정 쪽지와 쇼핑 가방',PAPER,['Jua',NP,P],c1),('C2','C2 — 본문 · 영수증',PAPER,['Jua',NP,P],c2)]
cj={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-16T08:00:00Z"},"title":"2026 겨울방학 교실백점 모션그래픽","launch":{"view":"canvas"},"pages":[],"boards":{},"order":[],"notes":{},"designSystems":[]}
for i,(fn,t,bg,fo,els) in enumerate(boards):
    open(f'{ROOT}/{fn}.dc.html','w').write(page(t,bg,fo,els))
    cj['boards'][f'{fn}.dc.html']={"x":i*1160+(i//2)*240,"y":0,"w":1080,"h":1920,"title":t}; cj['order'].append(f'{fn}.dc.html')
def note(i,x,text,fill): cj['notes'][i]={"x":x,"y":-980,"w":700,"text":text,"fill":fill,"size":"l"}
note('pick',-900,'고르는 법\n\n시안 중에 골라 주세요 · 섞어도 돼요(“A 움직임에 B 색”) · 판을 직접 고쳐도 돼요.\n\n여기 없으면 원하는 스타일 · 참조 이미지 · 넣고 싶은 움직임을 알려 주세요 — 영상 · 이미지 첨부나 말로.\n\n그림을 만들어 주시면 그걸 써요 · 그림까지 넣은 시안을 지금 보고 싶으면 말씀해 주세요 — 그림 프롬프트를 드려요.','gray')
note('A',0,'시안 A — 층 안내 화면 (정석)\n\n엘리베이터 단추를 누르면 화면이 다음 층으로 바뀌어요. 지딜한마당 영상의 결을 잇되 깊이와 카메라를 더한 깔끔한 화면.\n룩: 눈빛 흰 바탕 · 남색 글자 · 겨울 빨강 하나.\n맞는 영상: 정보가 또렷해야 하는 안내 · 모집.\n\n(참고) 움직임 — 커서 누름 · 단추가 숫자로 모핑 · 막대 자람 · 숫자 올라감','blue')
note('B',2560,'시안 B — 전구 간판과 층별 안내판 (MotionStudio Style)\n\n겨울밤 백화점 앞에 서서 간판에 불이 켜지는 것을 올려다봐요. 창 안의 오리 선생님 자리는 애니메이션 캐릭터를 넣을 수 있어요.\n룩: 짙은 초록 밤 · 와인색 간판 · 금빛 전구 · 눈.\n맞는 영상: 방학 내내 거는 분위기 있는 홍보 · 애니메이션과 한 세트.\n\n(참고) 움직임 — 전구 차례로 켜짐 · 아래에서 위로 올려 찍기 · 안내판 층 띠 내려감 · 눈 내림','orange')
note('C',5120,'시안 C — 걱정 쪽지와 영수증 (MotionStudio Style)\n\n걱정 쪽지가 쇼핑 가방에 쏙 들어가고, 강좌 수는 영수증 합계로 찍혀 나와요. 손글씨가 선생님께 말을 거는 느낌.\n룩: 크림 종이 · 손글씨 · 빨강 가방 · 청록 펜.\n맞는 영상: 친근하고 따뜻한 말 걸기 · 공감이 먼저인 홍보.\n\n(참고) 움직임 — 쪽지 떨어짐 · 손글씨 써짐 · 영수증 뽑혀 나옴 · 펜 동그라미','green')
json.dump(cj,open(f'{ROOT}/canvas.json','w'),ensure_ascii=False,indent=1)

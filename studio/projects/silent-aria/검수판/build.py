import os, html, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from cuts import S
from why import ARC, W
from review import R, PLAN
from acting import BODY, CHAR, RULES
D=os.path.dirname(os.path.abspath(__file__))
E=html.escape
ERA={"past":("과거","past"),"curse":("저주","curse"),"now":("현재","now"),"dark":("어둠","dark")}
total=sum(len(s["cuts"]) for s in S)
groups=sorted({c[9] for s in S for c in s["cuts"] if c[9].startswith("G")}, key=lambda g:int(g[1:]))
first=[c[0] for s in S for c in s["cuts"] if "먼저" in c[8]]
imgs=[]
QUICK=['좋아요','더 아프게','덜 과하게','표정 더 작게','더 짧게','빼도 될 듯','순서 바꾸기','다른 앵글로']
out=[]
w=out.append
w('''<title>침묵의 아리아 1탄 컷 검수판</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Noto+Sans+KR:wght@400;500;700&display=swap">
<style>
/* 레이아웃: 곡 구간별 섹션 → 컷 카드(왼쪽 9:16 프레임, 오른쪽 연출, 아래 요청 칸). 휴대폰에서는 한 줄로 쌓임 */
:root{
 --bg:#f3f2f6; --panel:#ffffff; --ink:#1d1a26; --mute:#5f5a6e; --line:#dcd8e4; --accent:#5b3d8f;
 --past:#b06a12; --past-bg:#fbefdd; --curse:#6b3fa0; --curse-bg:#efe7f8; --now:#1f7a82; --now-bg:#e0f1f2; --dark:#3a3742; --dark-bg:#e6e5ea;
 --ok:#2f7d4a; --fix:#b23a3a; --hold:#8a6d1d; --frame:#1b1822; --frame-ink:#a7a1b8;
 --f-disp:"Gowun Batang","Noto Serif KR",serif; --f-body:"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
 --bg:#141219; --panel:#1d1a24; --ink:#ece9f3; --mute:#a39db2; --line:#332e3d; --accent:#b99bf0;
 --past:#f0b25a; --past-bg:#3a2a14; --curse:#c4a0f5; --curse-bg:#2e2240; --now:#6fd0d6; --now-bg:#143436; --dark:#c9c5d3; --dark-bg:#2a2731;
 --ok:#6fcf8f; --fix:#f08a8a; --hold:#e2c060; --frame:#0c0b10; --frame-ink:#7d778c; color-scheme:dark}}
:root[data-theme="dark"]{
 --bg:#141219; --panel:#1d1a24; --ink:#ece9f3; --mute:#a39db2; --line:#332e3d; --accent:#b99bf0;
 --past:#f0b25a; --past-bg:#3a2a14; --curse:#c4a0f5; --curse-bg:#2e2240; --now:#6fd0d6; --now-bg:#143436; --dark:#c9c5d3; --dark-bg:#2a2731;
 --ok:#6fcf8f; --fix:#f08a8a; --hold:#e2c060; --frame:#0c0b10; --frame-ink:#7d778c; color-scheme:dark}
body{background:var(--bg);color:var(--ink);font-family:var(--f-body);font-size:15px;line-height:1.6}
.wrap{max-width:980px;margin:0 auto;padding-block:28px 64px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));display:flex;flex-direction:column;gap:28px}
h1,h2{font-family:var(--f-disp);font-weight:700;text-wrap:balance;margin:0}
h1{font-size:1.9rem;line-height:1.25}
h2{font-size:1.35rem}
.sub{color:var(--mute);margin:6px 0 0}
.summary{display:flex;flex-wrap:wrap;gap:10px 22px;color:var(--mute);font-size:.9rem}
.summary b{color:var(--ink);font-variant-numeric:tabular-nums}
.legend{display:flex;flex-wrap:wrap;gap:8px;font-size:.82rem}
.chip{display:inline-flex;align-items:center;gap:4px;padding:2px 9px;border-radius:999px;font-size:.78rem;font-weight:500;letter-spacing:.02em;white-space:nowrap}
.e-past{background:var(--past-bg);color:var(--past)} .e-curse{background:var(--curse-bg);color:var(--curse)} .e-now{background:var(--now-bg);color:var(--now)} .e-dark{background:var(--dark-bg);color:var(--dark)}
.tag{border:1px solid var(--line);color:var(--mute)}
.tag.t-핵심,.tag.t-먼저{border-color:var(--accent);color:var(--accent)}
.tag.t-위험{border-color:var(--fix);color:var(--fix)}
.tag.t-수정{border-color:var(--hold);color:var(--hold)}
.filters{display:flex;flex-wrap:wrap;gap:8px;position:sticky;top:env(safe-area-inset-top,0px);background:var(--bg);padding-block:8px;z-index:5}
.filters button{font:inherit;font-size:.85rem;padding:5px 12px;border-radius:999px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.filters button[aria-pressed="true"]{background:var(--accent);border-color:var(--accent);color:var(--bg)}
section.part{display:flex;flex-direction:column;gap:14px}
.parthead{border-top:2px solid var(--ink);padding-top:12px;display:flex;flex-direction:column;gap:4px}
.ptime{font-variant-numeric:tabular-nums;color:var(--mute);font-size:.85rem;letter-spacing:.04em}
.lyric{font-family:var(--f-disp);font-style:italic;color:var(--mute);font-size:.95rem}
.cut{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:14px;display:grid;grid-template-columns:120px minmax(0,1fr);gap:14px}
.cut.first{border-color:var(--accent);box-shadow:inset 4px 0 0 var(--accent)}
.frame{aspect-ratio:9/16;max-width:100%;background:var(--frame);border-radius:6px;display:flex;align-items:center;justify-content:center;text-align:center;color:var(--frame-ink);font-size:.75rem;padding:6px;overflow:hidden}
.frame img{width:100%;height:100%;object-fit:cover;border-radius:6px}
.bible{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 16px}
.bible summary{cursor:pointer;font-weight:700}
.bible h3{margin:14px 0 4px;font-size:1rem}
.bible p,.bible li{line-height:1.6;font-size:.92rem}
.bible ul,.bible ol{padding-left:1.2em;margin:4px 0}
.bible .ban{color:var(--mute)}
.vids{display:flex;flex-wrap:wrap;gap:12px;margin-top:4px}
.vids figure{margin:0;width:200px;max-width:100%}
.vids video{width:100%;aspect-ratio:9/16;background:#000;border-radius:6px;display:block}
.vids figcaption{font-size:.8rem;color:var(--mute);margin-top:4px;line-height:1.45}
.vids figcaption b{color:var(--ink);display:block}
.info{min-width:0;display:flex;flex-direction:column;gap:6px}
.top{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 10px}
.num{font-family:var(--f-disp);font-size:1.35rem;font-weight:700;font-variant-numeric:tabular-nums}
.time{color:var(--mute);font-size:.85rem;font-variant-numeric:tabular-nums}
.act{margin:0;font-size:1rem}
dl{display:grid;grid-template-columns:auto minmax(0,1fr);gap:2px 10px;margin:0;font-size:.85rem}
dt{color:var(--mute);letter-spacing:.03em} dd{margin:0}
.arc{margin:6px 0 0;font-size:.92rem;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:8px 12px}
.arc b,.why b,.emo b{display:block;font-size:.78rem;letter-spacing:.06em;color:var(--accent);margin-bottom:2px}
.why,.emo{font-size:.92rem}.why p,.emo p{margin:0}
.emo{background:var(--bg);border-radius:8px;padding:6px 10px}
.quick{display:flex;flex-wrap:wrap;gap:6px}
.quick button{font:inherit;font-size:.8rem;padding:4px 10px;border-radius:999px;border:1px dashed var(--line);background:transparent;color:var(--mute);cursor:pointer}
.note{font-size:.85rem;background:var(--bg);border-left:3px solid var(--hold);padding:4px 10px;border-radius:0 6px 6px 0}
.req{grid-column:1/-1;display:flex;flex-direction:column;gap:8px;border-top:1px dashed var(--line);padding-top:10px}
.req label{font-size:.85rem;color:var(--mute)}
.req textarea{font:inherit;font-size:.95rem;width:100%;box-sizing:border-box;min-height:60px;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);resize:vertical}
.row{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.row button{font:inherit;font-size:.85rem;padding:5px 12px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
.row button.v[aria-pressed="true"][data-v="ok"]{background:var(--ok);border-color:var(--ok);color:var(--bg)}
.row button.v[aria-pressed="true"][data-v="fix"]{background:var(--fix);border-color:var(--fix);color:var(--bg)}
.row button.v[aria-pressed="true"][data-v="hold"]{background:var(--hold);border-color:var(--hold);color:var(--bg)}
.row button.save{background:var(--accent);border-color:var(--accent);color:var(--bg);margin-left:auto}
.row button:disabled{opacity:.5;cursor:default}
.status{font-size:.8rem;color:var(--mute)}
button:focus-visible,textarea:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.banner{font-size:.85rem;padding:8px 12px;border-radius:8px;background:var(--panel);border:1px solid var(--line);color:var(--mute)}
@media (max-width:560px){.cut{grid-template-columns:88px minmax(0,1fr);gap:10px;padding:12px}.num{font-size:1.15rem}h1{font-size:1.55rem}}
</style>
<div class="wrap">
<header>
<h1>침묵의 아리아 1탄 — 컷 검수판</h1>
<p class="sub">제미나이 장면표 67컷에 확정 사항을 반영했습니다. 컷마다 '왜 이 컷인가'와 '표정·감정선'을 적었습니다. 의견은 아래 짧은 버튼을 눌러 고르거나 직접 적고, 저장을 누르면 제가 읽어 반영합니다. 시안을 뽑으면 왼쪽 칸에 프레임이 들어갑니다.</p>
</header>
''')
newcount=sum(1 for s in S for c in s["cuts"] if "신규" in c[8])
w(f'<div class="summary"><span>전체 <b>{total}</b>컷</span><span>새로 뽑을 컷 <b>{newcount}</b></span><span>생성 묶음 <b>{len(groups)}</b>회(5초 시안)</span><span>먼저 뽑을 컷 <b>{"·".join(first)}</b></span><span>원곡 2:38</span></div>')
w('<div class="legend"><span class="chip e-past">과거 · 2700K 호박빛</span><span class="chip e-curse">저주 · 금빛 안개, 강한 명암</span><span class="chip e-now">현재 · 6500K 청회색</span><span class="chip e-dark">어둠</span></div>')
w('<p class="banner" id="dbstate">요청 저장 칸을 연결하는 중입니다. 연결되지 않으면 이 페이지의 댓글로 남겨 주셔도 됩니다.</p>')
bib=['<details class="bible" open><summary>인물 연기 사전 · 프롬프트 규칙</summary>','<h3>몸</h3><ul>']
bib+= [f'<li><b>{E(a)}</b> {E(b)}</li>' for a,b in BODY]+['</ul>']
for n,role,core,items,ban in CHAR:
    bib+= [f'<h3>{E(n)} <span class="ban">· {E(role)}</span></h3><p>{E(core)}</p><ul>']+[f'<li>{E(x)}</li>' for x in items]+[f'<li class="ban">금지: {E(ban)}</li></ul>']
bib+= ['<h3>프롬프트 규칙 (내가 지킬 것)</h3><ol>']+[f'<li><b>{E(a)}</b> {E(b)}</li>' for a,b in RULES]+['</ol></details>']
w(''.join(bib))
w('<nav class="filters" aria-label="컷 거르기"><button type="button" data-f="all" aria-pressed="true">전체</button><button type="button" data-f="먼저" aria-pressed="false">먼저 뽑을 컷</button><button type="button" data-f="핵심" aria-pressed="false">핵심 연기</button><button type="button" data-f="위험" aria-pressed="false">위험</button><button type="button" data-f="수정" aria-pressed="false">원안 수정</button><button type="button" data-f="req" aria-pressed="false">요청 있는 컷</button></nav>')
for s in S:
    w(f'<section class="part"><div class="parthead"><span class="ptime">{E(s["time"])}</span><h2>{E(s["title"])}</h2><span class="lyric">{E(s["lyric"])}</span><span class="sub">{E(s["desc"])}</span><p class="arc"><b>감정의 흐름</b> {E(ARC[s["time"]])}</p></div>')
    for (cid,t,era,place,shot,light,act,tech,tags,grp,note) in s["cuts"]:
        en,ec=ERA[era]
        ip=os.path.join(D,"img",f"c{cid}.jpg")
        if os.path.exists(ip):
            imgs.append(f"img/c{cid}.jpg")
            frame=f'<img src="img/c{cid}.jpg" alt="{cid}번 시안 프레임" loading="lazy">'
        else:
            frame="시안 전" if tags and tags[0] not in ("기존","재사용","편집") else ("기존 컷" if "기존" in tags else ("재사용" if "재사용" in tags else "편집"))
        vids=''.join(f'<figure><video src="{v}" poster="{v[:-4]}.jpg" controls muted loop playsinline preload="metadata"></video><figcaption><b>{E(lb)} · {E(vd)}</b>{E(m)}</figcaption></figure>' for (lb,v,vd,m) in R.get(cid,[]))
        if vids: vids=f'<div class="vids"><b>시안 영상 (480p, 소리 없음)</b>{vids}</div>'
        if cid in PLAN: vids+=f'<div class="why"><b>2차 수정안 (생성 전)</b><p>{E(PLAN[cid])}</p></div>'
        cls="cut first" if "먼저" in tags else "cut"
        tg="".join(f'<span class="chip tag t-{E(x)}">{E(x)}</span>' for x in tags)
        nt=f'<div class="note">{E(note)}</div>' if note else ""
        w(f'''<article class="{cls}" id="c{cid}" data-tags="{E(' '.join(tags))}">
<div class="frame">{frame}</div>
<div class="info"><div class="top"><span class="num">{cid}</span><span class="time">{E(t)}</span><span class="chip e-{ec}">{en} · {E(place)}</span>{tg}</div>
<p class="act">{E(act)}</p>
<div class="why"><b>왜 이 컷인가</b><p>{E(W[cid][0])}</p></div>
<div class="emo"><b>표정·감정선</b><p>{E(W[cid][1])}</p></div>
{vids}<dl><dt>샷</dt><dd>{E(shot)}</dd><dt>빛</dt><dd>{E(light)}</dd><dt>기법</dt><dd>{E(tech)}</dd><dt>묶음</dt><dd>{E(grp)}</dd></dl>{nt}</div>
<div class="req"><label for="t{cid}">{cid}번 요청사항</label><textarea id="t{cid}" data-cut="c{cid}" placeholder="이 컷에 바라는 것, 고칠 것"></textarea>
<div class="quick" aria-label="빠른 의견">{''.join(f'<button type="button" class="q">{q}</button>' for q in QUICK)}</div>
<div class="row"><button type="button" class="v" data-v="ok" aria-pressed="false">좋음</button><button type="button" class="v" data-v="fix" aria-pressed="false">수정</button><button type="button" class="v" data-v="hold" aria-pressed="false">보류</button><span class="status" aria-live="polite"></span><button type="button" class="save" disabled>저장</button></div></div>
</article>''')
    w('</section>')
w('</div>')
w('''<script>
(function(){
 var cards=[].slice.call(document.querySelectorAll('article.cut'));
 var state={};
 function hasReq(id){var s=state[id];return !!(s&&((s.text||'').trim()||s.verdict));}
 var fb=[].slice.call(document.querySelectorAll('.filters button'));
 var cur='all';
 function applyFilter(){cards.forEach(function(c){var t=c.getAttribute('data-tags')||'';var show=cur==='all'||(cur==='req'?hasReq(c.id):t.split(' ').indexOf(cur)>=0);c.hidden=!show;});
  document.querySelectorAll('section.part').forEach(function(sec){sec.hidden=![].slice.call(sec.querySelectorAll('article.cut')).some(function(c){return !c.hidden;});});}
 fb.forEach(function(b){b.addEventListener('click',function(){cur=b.getAttribute('data-f');fb.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});applyFilter();});});
 var banner=document.getElementById('dbstate');
 var db=null, me=null;
 function setVerdictUI(card,v){card.querySelectorAll('button.v').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-v')===v?'true':'false');});}
 cards.forEach(function(card){
  var ta=card.querySelector('textarea'),save=card.querySelector('button.save'),st=card.querySelector('.status');
  card._verdict='';
  function dirty(){save.disabled=!db;st.textContent=db?'저장 안 됨':'';}
  ta.addEventListener('input',dirty);
  card.querySelectorAll('button.q').forEach(function(b){b.addEventListener('click',function(){var t=b.textContent;var v=ta.value.trim();ta.value=v?v+' / '+t:t;dirty();});});
  card.querySelectorAll('button.v').forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-v');card._verdict=(card._verdict===v)?'':v;setVerdictUI(card,card._verdict);dirty();});});
  save.addEventListener('click',function(){
   if(!db)return;save.disabled=true;st.textContent='저장 중…';
   var data={cut:card.id,text:ta.value,verdict:card._verdict,at:new Date().toISOString()};if(me)data.by=me;
   db.doc('requests/'+card.id).set(data).then(function(){st.textContent='저장됨';}).catch(function(e){st.textContent='저장 못 함: '+((e&&e.code)||'오류')+' — 다시 눌러 주세요';save.disabled=false;});
  });
 });
 if(!window.claude||!window.claude.use){banner.textContent='이 화면에서는 요청 저장 칸이 동작하지 않습니다. 페이지 댓글로 남겨 주세요.';return;}
 var timer=setTimeout(function(){banner.textContent='요청 저장 칸 연결이 늦습니다. 잠시 뒤 다시 열거나 페이지 댓글로 남겨 주세요.';},10000);
 Promise.all([window.claude.use('db'),window.claude.use('user')]).then(function(r){
  db=r[0];var user=r[1];
  if(!db){clearTimeout(timer);banner.textContent='로그인한 화면에서만 요청을 저장할 수 있습니다. 페이지 댓글로 남겨 주셔도 됩니다.';return;}
  if(user&&user.id){user.id().then(function(id){me=id;}).catch(function(){});}
  db.collection('requests').onSnapshot(function(snap){
   clearTimeout(timer);banner.textContent='요청 저장 칸이 연결됐습니다. 적고 판정을 누른 뒤 저장을 눌러 주세요.';
   snap.docs.forEach(function(d){var v=d.data()||{};state[d.id]=v;var card=document.getElementById(d.id);if(!card)return;
    var ta=card.querySelector('textarea');if(document.activeElement!==ta)ta.value=String(v.text||'');
    card._verdict=String(v.verdict||'');setVerdictUI(card,card._verdict);card.querySelector('.status').textContent=(v.text||v.verdict)?'저장됨':'';});
   if(cur==='req')applyFilter();
  },function(e){clearTimeout(timer);banner.textContent='요청을 불러오지 못했습니다('+((e&&e.code)||'오류')+'). 페이지를 다시 열어 주세요.';});
 }).catch(function(){clearTimeout(timer);banner.textContent='요청 저장 칸을 연결하지 못했습니다. 페이지 댓글로 남겨 주세요.';});
})();
</script>''')
open(os.path.join(D,"index.html"),"w").write("\n".join(out))
json.dump(imgs,open(os.path.join(D,"imgs.json"),"w"))
print(total,newcount,len(groups),first,len(imgs))

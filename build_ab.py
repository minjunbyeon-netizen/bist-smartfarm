# 2개 학과 랜딩 시안 A·B 생성기 — docs/a/index.html · docs/b/index.html
# 온라인 광고는 스마트팜만 하므로 랜딩도 스마트팜치유산업과만 보인다 (2026-12-15). SHOW 에 "ai" 를 더하면 학과 탭 2개(#farm · #ai)가 생긴다.
# 그림은 서면 스크린도어 시안 생성기(build_sheet_2612_ab.py)의 접수칩 없는 판 → docs/ab/img/
import os

APPLY = "https://ipsi.bist.ac.kr/ipsi/sub11/sub01.php?menu=451&amp;child=456"
GUIDE = "https://ipsi.bist.ac.kr/ipsi/contents/guideLine.php?menu=451&amp;type=82&amp;child=455"
DEPT = {
    "farm": dict(name="스마트팜치유산업과", intro="https://early.bist.ac.kr/?startscene=scene_013",
                 profs=[("박미정 교수", "010-9768-4499")]),
    "ai": dict(name="AI캐릭터디자인과", intro="https://early.bist.ac.kr/?startscene=scene_006",
               profs=[("이종훈 교수", "010-9904-5429"), ("이근우 교수", "010-4596-7617")]),
}
SHOW = ["farm"]
STYLE = {
    "a": dict(eyebrow="2027학년도 조기취업형 계약학과", hero_h=1712, overlap="-24%", cd_k="정시 원서접수 2027. 1. 4. ~ 1. 20.", cd_s="마감까지",
              alt="입학이 곧 취업. 1학년 등록금 0원, 입학과 동시에 취업 확정, 취·창업지원금 학기당 200만원(희망사다리 Ⅰ유형 수혜 시)."),
    "b2": dict(cls="b", eyebrow="학생증이랑 사원증, 같이 받자", hero_h=1440, overlap="0", cd_k="원서접수 마감까지", cd_s="",
               alt="학생증이랑 사원증, 같이 받자. 입학은 곧 입사. 정시 원서접수 2027. 1. 4. ~ 1. 20., 1학년 등록금 0원, 취·창업지원금 학기당 200만원(희망사다리 Ⅰ유형 수혜 시)."),
    "b": dict(eyebrow="학생증이랑 사원증, 같이 받자", hero_h=1440, overlap="0", cd_k="원서접수 마감까지", cd_s="",
              alt="학생증이랑 사원증, 같이 받자. 입학은 곧 입사. 1학년 등록금 0원, 전형방법 면접 100%, 취·창업지원금 학기당 200만원(희망사다리 Ⅰ유형 수혜 시)."),
}

CSS = """
:root{
  --bg:#ffffff; --fg:#0b1220; --muted:#5b6472; --border:#dbe0e8;
  --farm:#0c803e; --ai:#0045c0; --accent:var(--farm); --accent-2:#ffd23f;
  --font:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,sans-serif;
  --fs-56:56px; --fs-40:40px; --fs-28:28px; --fs-20:20px; --fs-18:18px; --fs-15:15px; --fs-13:13px; --fs-11:11px;
  --sp-1:8px; --sp-2:16px; --sp-3:24px; --sp-4:32px; --sp-5:48px; --sp-6:64px;
  --r-sm:8px; --r-md:12px; --r-lg:16px;
  --line-on-accent:rgba(255,255,255,.32); --shadow:0 12px 32px rgba(0,0,0,.10);
}
:root[data-dept=ai]{--accent:var(--ai)}
:root[data-dept=farm] .is-ai,:root[data-dept=ai] .is-farm{display:none}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--fg);color:var(--fg);font-family:var(--font);letter-spacing:-0.02em;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
img{display:block;max-width:100%}

.page{max-width:560px;margin:0 auto;background:var(--fg)}
.tabs{position:sticky;top:0;z-index:11;display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-1);padding:var(--sp-1);background:var(--bg);border-bottom:1px solid var(--border)}
.tabs button{min-height:48px;padding:0 var(--sp-1);border:1px solid var(--border);border-radius:var(--r-md);background:var(--bg);color:var(--muted);font:inherit;font-size:var(--fs-15);font-weight:800;letter-spacing:-0.02em;cursor:pointer}
.tabs button[aria-selected=true]{border-color:var(--accent);background:var(--accent);color:var(--bg)}
.tabs button:focus-visible{outline:3px solid var(--accent-2);outline-offset:2px}

.hero{position:relative}
.hero img{width:100%;height:auto}
.cd{position:absolute;inset:0;container-type:inline-size;pointer-events:none}
.cd-in{position:absolute;margin:0;left:42.78cqw;top:58.4cqw;display:flex;flex-direction:column;gap:0.64cqw;color:var(--bg);white-space:nowrap}
.cd-k{font-size:max(2.8cqw,var(--fs-11));font-weight:700;line-height:1.2;letter-spacing:-0.02em}
.cd-v{display:flex;align-items:baseline;gap:1.6cqw;font-size:4.92cqw;font-weight:900;line-height:1.1;font-variant-numeric:tabular-nums;letter-spacing:-0.01em}
.cd-d{color:var(--accent-2)}
.cd-s{font-size:max(2.35cqw,var(--fs-11));font-weight:700;letter-spacing:-0.02em}
.is-a .cd-v{font-size:4.6cqw}
.is-b .cd-in{left:20.5cqw;top:125.2cqw;flex-direction:row;align-items:baseline;gap:1.6cqw}
.is-b .cd-v{font-size:3.4cqw}
.is-b .cd-k{font-size:max(2.35cqw,var(--fs-11))}

.panel{position:relative;margin:var(--overlap) 0 0;padding:var(--sp-4) var(--sp-3) var(--sp-5);background:var(--bg);border-radius:var(--r-lg) var(--r-lg) 0 0}
.panel .eyebrow{margin:0 0 var(--sp-1);font-size:var(--fs-15);font-weight:700;color:var(--muted);letter-spacing:-0.02em}
.panel h1{margin:0;font-size:var(--fs-28);font-weight:900;line-height:1.25;color:var(--accent);letter-spacing:-0.02em}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:var(--sp-1);margin:var(--sp-3) 0 0}
.facts div{padding:var(--sp-1) var(--sp-2);border:1px solid var(--border);border-radius:var(--r-md)}
.facts dt{font-size:var(--fs-13);font-weight:700;color:var(--muted);letter-spacing:-0.01em}
.facts dd{margin:2px 0 0;font-size:var(--fs-18);font-weight:900;font-variant-numeric:tabular-nums;letter-spacing:-0.02em}
.facts .is-key{grid-column:1 / -1;display:flex;align-items:baseline;justify-content:space-between;gap:var(--sp-2);border-color:var(--fg);background:var(--fg);color:var(--bg)}
.facts .is-key dt{color:var(--accent-2)}
.facts .is-key dd{margin:0;font-size:var(--fs-20)}

.links{display:grid;gap:var(--sp-1);margin:var(--sp-3) 0 0;padding:0;list-style:none}
.links a{display:flex;align-items:center;justify-content:space-between;gap:var(--sp-2);min-height:56px;padding:var(--sp-2) var(--sp-3);border:1px solid var(--border);border-radius:var(--r-md);background:var(--bg);font-size:var(--fs-18);font-weight:800;letter-spacing:-0.02em;transition:border-color .15s,transform .15s}
.links a small{display:block;margin-top:2px;font-size:var(--fs-13);font-weight:400;color:var(--muted);letter-spacing:-0.01em}
.links a .ar{flex:none;font-size:var(--fs-20);font-weight:700;color:var(--accent);transition:transform .15s}
.links a.is-primary{border-color:var(--accent-2);background:var(--accent-2)}
.links a.is-primary .ar{color:var(--fg)}
.links a:hover{border-color:var(--accent);transform:translateY(-1px)}
.links a:hover .ar{transform:translateX(4px)}
.links a:active{transform:translateY(0)}
.links a.is-primary:hover{border-color:var(--fg)}
.links a:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.links a,.links a .ar,.dock{transition:none}}

.contact{margin:var(--sp-3) 0 0;padding:var(--sp-3) 0 0;border-top:1px solid var(--border)}
.contact h2{margin:0 0 var(--sp-1);font-size:var(--fs-15);font-weight:700;color:var(--muted);letter-spacing:-0.02em}
.contact dl{display:grid;grid-template-columns:1fr;gap:var(--sp-2);margin:0}
.contact dt{font-size:var(--fs-15);font-weight:700;letter-spacing:-0.02em}
.contact dd{margin:4px 0 0;white-space:nowrap;font-size:var(--fs-28);font-weight:900;color:var(--accent);font-variant-numeric:tabular-nums;letter-spacing:-0.01em}
.contact dd a{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}

.foot{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:var(--sp-2);padding:var(--sp-4) var(--sp-3) calc(var(--sp-5) + 88px + env(safe-area-inset-bottom));color:var(--bg);font-size:var(--fs-13);font-weight:700;letter-spacing:-0.02em}
.foot .org{display:flex;align-items:center;gap:var(--sp-2)}
.foot .org img{height:24px;width:auto}

.dock{position:fixed;left:0;right:0;bottom:0;z-index:10;display:grid;grid-template-columns:1fr auto;gap:var(--sp-1);max-width:560px;margin:0 auto;padding:var(--sp-1) var(--sp-2) calc(var(--sp-1) + env(safe-area-inset-bottom));background:var(--bg);border-top:1px solid var(--border);transition:transform .2s}
.dock a{display:flex;align-items:center;justify-content:center;min-height:56px;padding:0 var(--sp-3);border-radius:var(--r-md);font-size:var(--fs-18);font-weight:800;letter-spacing:-0.02em}
.dock .go{background:var(--accent-2);color:var(--fg)}
.dock .call{border:1px solid var(--border);color:var(--accent)}
.dock.is-hidden{transform:translateY(110%)}
@media (max-width:379px){
  .contact dd{font-size:var(--fs-20)}
  .tabs button{font-size:var(--fs-13)}
}
@media (min-width:1024px){
  :root{--card-h:clamp(600px,calc(100vh - 248px),840px)}
  body{background:var(--accent)}
  .page{display:grid;grid-template-columns:auto 520px;align-content:center;justify-content:center;column-gap:var(--sp-5);row-gap:var(--sp-3);max-width:none;min-height:100vh;padding:var(--sp-4) var(--sp-5) 0;background:var(--accent)}
  .tabs{position:static;grid-column:1 / -1;justify-self:center;width:560px;border:0;border-radius:var(--r-lg);box-shadow:var(--shadow)}
  .hero{height:var(--card-h);aspect-ratio:935/1785;border-radius:var(--r-lg);overflow:hidden;outline:1px solid var(--line-on-accent);box-shadow:var(--shadow)}
  .hero picture,.hero img{display:block;width:100%;height:100%}
  .panel{display:flex;flex-direction:column;height:var(--card-h);margin:0;padding:var(--sp-5);border-radius:var(--r-lg);outline:1px solid var(--line-on-accent);box-shadow:var(--shadow)}
  .panel h1{font-size:var(--fs-40)}
  .contact dl{grid-template-columns:auto auto;justify-content:space-between;column-gap:var(--sp-3)}
  .contact dd{font-size:var(--fs-20)}
  .contact{margin-top:auto}
  .foot{grid-column:1 / -1;padding:var(--sp-1) 0 var(--sp-4)}
  .dock{display:none}
}
@media (min-width:1024px) and (max-height:900px){
  .panel{padding:var(--sp-4) var(--sp-5)}
  .panel h1{font-size:var(--fs-28)}
  .facts{margin-top:var(--sp-2)}
  .links{margin-top:var(--sp-2)}
  .links a{min-height:0;padding:var(--sp-1) var(--sp-3)}
  .contact{padding-top:var(--sp-2)}
  .contact dl{row-gap:var(--sp-1)}
}
@media (min-width:1024px) and (max-height:760px){
  .links a small{display:none}
}
@media (min-width:600px) and (max-width:1023px){
  body,.page{background:var(--accent)}
  .page{padding-top:var(--sp-4)}
  .tabs{border-radius:var(--r-lg) var(--r-lg) 0 0}
  .foot{background:var(--fg)}
}
"""

JS = """
(()=>{const root=document.documentElement,tabs=[...document.querySelectorAll('.tabs button')],meta=document.querySelector('meta[name=theme-color]');
const set=(d,push)=>{root.dataset.dept=d;tabs.forEach(b=>b.setAttribute('aria-selected',String(b.dataset.d===d)));
 if(push)history.replaceState(null,'','#'+d);meta.content=getComputedStyle(root).getPropertyValue('--'+d).trim()};
tabs.forEach(b=>b.addEventListener('click',()=>set(b.dataset.d,true)));
set(location.hash==='#ai'?'ai':'farm',false)})();
(()=>{const END=Date.parse('2027-01-20T23:59:59+09:00'),ks=document.querySelectorAll('.cd-k'),ds=document.querySelectorAll('.cd-d'),ts=document.querySelectorAll('.cd-t');
let off=0,id;const p=n=>String(n).padStart(2,'0'),put=(l,v)=>l.forEach(e=>e.textContent=v);
const tick=()=>{const r=Math.floor((END-(Date.now()+off))/1000);
 if(r<0){put(ks,'정시 원서접수');put(document.querySelectorAll('.cd-s'),'');put(ds,'마감되었습니다');put(ts,'');clearInterval(id);return}
 const D=Math.floor(r/86400);put(ds,D?'D-'+D:'D-DAY');put(ts,p(Math.floor(r%86400/3600))+':'+p(Math.floor(r%3600/60))+':'+p(r%60))};
tick();id=setInterval(tick,1000);
const t0=Date.now();fetch(location.href,{method:'HEAD',cache:'no-store'}).then(res=>{const sd=Date.parse(res.headers.get('Date'));if(sd)off=sd+500-(t0+Date.now())/2;tick()},()=>{})})();
(()=>{const d=document.querySelector('.dock'),l=document.querySelectorAll('.links');
if(d&&l.length&&'IntersectionObserver' in window){const o=new IntersectionObserver(es=>{es.forEach(e=>{if(e.target.offsetParent)d.classList.toggle('is-hidden',e.isIntersecting)})},{threshold:.25});l.forEach(x=>o.observe(x))}})();
"""

def picture(st, dept):
    s = STYLE[st]; i = f"../ab/img/{st}_{dept}"
    first = dept == "farm"
    return f"""    <picture class="is-{dept}">
      <source media="(min-width:1024px)" srcset="{i}_poster.webp 935w, {i}_poster@2x.webp 1870w" sizes="440px" width="935" height="1785">
      <img {'fetchpriority="high"' if first else 'loading="lazy"'} src="{i}_hero.webp" srcset="{i}_hero.webp 935w, {i}_hero@2x.webp 1870w" sizes="(min-width:560px) 560px, 100vw" width="935" height="{s['hero_h']}"
        alt="부산과학기술대학교 2027학년도 정원외 특별전형 {DEPT[dept]['name']} 신입생 모집. {s['alt']}">
    </picture>"""

def dept_block(dept):
    d = DEPT[dept]
    return f"""    <div class="is-{dept}">
      <h1>{d['name']}<br>신입생 모집</h1>
    </div>"""

def contact_rows(dept):
    rows = "".join(f"""
        <div class="is-{dept}"><dt>학과 상담 · {who}</dt>
        <dd><a href="tel:{tel.replace('-', '')}">{tel}</a></dd></div>""" for who, tel in DEPT[dept]["profs"])
    return rows

def intro_link(dept):
    return f"""      <li class="is-{dept}"><a href="{DEPT[dept]['intro']}" target="_blank" rel="noopener">
        <span>학과 소개 보기<small>사업단 홈페이지에서 {DEPT[dept]['name']}를 봅니다</small></span><span class="ar" aria-hidden="true">→</span></a></li>"""

def tabs():
    if len(SHOW) < 2:
        return ""
    return """  <div class="tabs" role="tablist" aria-label="모집학과">
    <button type="button" role="tab" data-d="farm" aria-selected="true">스마트팜치유산업과</button>
    <button type="button" role="tab" data-d="ai" aria-selected="false">AI캐릭터디자인과</button>
  </div>"""

def page(st):
    s = STYLE[st]
    NAMES = " · ".join(DEPT[d]["name"] for d in SHOW)
    TITLE = (DEPT["farm"]["name"] + " 신입생 모집" if SHOW == ["farm"] else "조기취업형 계약학과 신입생 모집") + " · 부산과학기술대학교"
    return f"""<!doctype html>
<html lang="ko" data-dept="farm">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{TITLE}</title>
<meta name="robots" content="noindex">
<meta name="description" content="2027학년도 부산과학기술대학교 조기취업형 계약학과 {NAMES} 신입생을 모집합니다. 정시 원서접수 2027. 1. 4. ~ 1. 20.">
<meta property="og:title" content="입학이 곧 취업 · {TITLE.split(' · ')[0]}">
<meta property="og:image" content="https://minjunbyeon-netizen.github.io/bist-smartfarm/img/og.jpg">
<meta name="theme-color" content="#0c803e">
<link rel="icon" href="../img/favicon.png">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<style>{CSS.replace("var(--overlap)", s["overlap"]).replace("calc(100vh - 248px)", "calc(100vh - 248px)" if len(SHOW) > 1 else "calc(100vh - 176px)")}</style>
<script src="../track.js" defer></script>
</head>
<body>
<main class="page">
{tabs()}
  <div class="hero is-{s.get('cls', st)}">
{picture(st, "farm")}
{"" if "ai" not in SHOW else picture(st, "ai")}
    <div class="cd"><p class="cd-in" role="timer"><span class="cd-k">{s['cd_k']}</span><span class="cd-v">{'<span class="cd-s">' + s['cd_s'] + '</span>' if s['cd_s'] else ''}<b class="cd-d">D-</b><span class="cd-t">00:00:00</span></span></p></div>
  </div>

  <section class="panel">
    <p class="eyebrow">{s['eyebrow']}</p>
{dept_block("farm")}
{"" if "ai" not in SHOW else dept_block("ai")}
    <dl class="facts">
      <div class="is-key"><dt>정시 원서접수</dt><dd>2027. 1. 4. ~ 1. 20.</dd></div>
      <div><dt>지원자격</dt><dd>고졸 이상</dd></div>
      <div><dt>전형방법</dt><dd>면접 100%</dd></div>
    </dl>

    <ul class="links">
      <li><a class="is-primary" href="{APPLY}" target="_blank" rel="noopener">
        <span>인터넷 원서접수<small>입학 홈페이지에서 바로 접수합니다</small></span><span class="ar" aria-hidden="true">→</span></a></li>
      <li><a href="{GUIDE}" target="_blank" rel="noopener">
        <span>모집요강 보기<small>전형 일정과 제출 서류를 확인합니다</small></span><span class="ar" aria-hidden="true">→</span></a></li>
{intro_link("farm")}
{"" if "ai" not in SHOW else intro_link("ai")}
    </ul>

    <div class="contact">
      <h2>궁금한 점은 전화로 물어봐 주세요</h2>
      <dl>
        <div><dt>문의 사업단</dt>
        <dd><a href="tel:0513307179">051-330-7179</a> / <a href="tel:0513307174">7174</a></dd></div>{contact_rows("farm")}{contact_rows("ai") if "ai" in SHOW else ""}
      </dl>
    </div>
  </section>

  <footer class="foot">
    <span>전문대학 조기취업형계약학과 선도대학 육성지원사업</span>
    <span class="org">주관기관 <img src="../img/logo_moe_white.png" alt="교육부"> 부산앵커센터</span>
  </footer>
  <nav class="dock" aria-label="바로가기">
    <a class="go" href="{APPLY}" target="_blank" rel="noopener">인터넷 원서접수</a>
    <a class="call" href="tel:0513307179">전화 문의</a>
  </nav>
</main>
<script>{JS}</script>
</body>
</html>
"""

# /ab/ — A안·B안 그림이 3초마다 번갈아 나온다 (2026-12-15). 오른쪽(휴대폰은 아래) 안내는 A안 그대로.
ROT_CSS = """
@media (max-width:1023px){
  .hero.is-rot{display:grid;aspect-ratio:935/1488;overflow:hidden}
  .hero.is-rot + .panel{margin-top:-24px}
}
.hero.is-rot{display:grid}
.slide{grid-area:1 / 1;align-self:start;position:relative;opacity:0;transition:opacity .6s ease}
.slide.is-on{opacity:1}
@media (min-width:1024px){.slide{align-self:stretch;height:100%}}
@media (prefers-reduced-motion:reduce){.slide{transition:none}}
"""
ROT_JS = "(()=>{const s=[...document.querySelectorAll('.slide')];if(s.length<2)return;let i=0;setInterval(()=>{if(document.hidden)return;s[i].classList.remove('is-on');s[i].setAttribute('aria-hidden','true');i=(i+1)%s.length;s[i].classList.add('is-on');s[i].removeAttribute('aria-hidden')},3000)})();"

def rot_slide(st, img, hero_h, on):
    s = STYLE[st]; i = f"img/{img}"
    cd = f"""<div class="cd"><p class="cd-in" role="timer"><span class="cd-k">{s['cd_k']}</span><span class="cd-v">{'<span class="cd-s">' + s['cd_s'] + '</span>' if s['cd_s'] else ''}<b class="cd-d">D-</b><span class="cd-t">00:00:00</span></span></p></div>"""
    return f"""    <div class="slide is-{s.get('cls', st)}{' is-on' if on else ''}"{'' if on else ' aria-hidden="true"'}>
      <picture>
        <source media="(min-width:1024px)" srcset="img/{st}_farm_poster.webp 935w, img/{st}_farm_poster@2x.webp 1870w" sizes="440px" width="935" height="1785">
        <img {'fetchpriority="high"' if on else 'decoding="async"'} src="{i}.webp" srcset="{i}.webp 935w, {i}@2x.webp 1870w" sizes="(min-width:560px) 560px, 100vw" width="935" height="{hero_h}"
          alt="부산과학기술대학교 2027학년도 정원외 특별전형 스마트팜치유산업과 신입생 모집. {s['alt']}">
      </picture>
      {cd}
    </div>"""

def page_rot():
    h = page("a").replace("../ab/img/", "img/")
    a, b = h.index('  <div class="hero is-a">'), h.index('  <section class="panel">')
    hero = f"""  <div class="hero is-rot">
{rot_slide("a", "a_farm_hero", 1712, True)}
{rot_slide("b2", "rot_b2_farm_hero", 1488, False)}
  </div>

"""
    h = h[:a] + hero + h[b:]
    h = h.replace("</style>", ROT_CSS + "</style>", 1).replace("<script>", "<script>" + ROT_JS, 1)
    return h

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    for st in STYLE:
        out = os.path.join(here, "docs", st); os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n").write(page(st))
        print("wrote", st)
    open(os.path.join(here, "docs", "ab", "index.html"), "w", encoding="utf-8", newline="\n").write(page_rot())
    print("wrote ab (A·B 번갈아)")

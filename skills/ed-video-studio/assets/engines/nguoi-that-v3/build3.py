# v3: học theo video mẫu — người to toàn khung / người một bên + hình một bên / B-roll toàn khung
# Chuyển động liền mạch: không cắt cảnh, vật vào bằng mờ + trượt nhẹ, thoát êm, chữ gõ dần, nét vẽ dần.
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from media import CUTS, END, M
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PILOT = '--pilot' in sys.argv
STOP = 44.6 if PILOT else END
D = round(M(STOP), 3)
LAG = 0.2  # nhận dạng giọng thường sớm hơn tiếng thật ~0.2–0.4 s

INK = '#1F2433'; OR = '#D9643A'; MINT = '#CFE8DA'; NAVY = '#23314F'; PAPER = '#F5F0E4'; MUTE = '#8A8270'
H = []   # html phần tử
J = []   # js

def el(id, x, y, inner, w=None, cls='el', style=''):
    ws = f'width:{w}px;' if w else ''
    H.append(f'<div id="{id}" class="{cls}" style="left:{x}px;top:{y}px;{ws}{style}">{inner}</div>')
def img(id, src, x, y, h, style=''):
    H.append(f'<img id="{id}" class="el" src="assets/i8/{src}.png" style="left:{x}px;top:{y}px;height:{h}px;{style}">')
def tape(id, x, y, text, bg=NAVY, fg='#fff', fs=26):
    el(id, x, y, f'<span id="{id}-t" class="tt">{text}</span>', cls='el tape', style=f'background:{bg};color:{fg};font-size:{fs}px')
def bubble(id, x, y, text, fs=34, w=None):
    el(id, x, y, f'<span id="{id}-t" class="tt">{text}</span>', w=w, cls='el bub', style=f'font-size:{fs}px')
def js(s): J.append(s)

# ---------------- khung người ----------------
FACE_JS = """
const FM={full:['inset(0px 0px 0px 0px round 0px)',0,-20,1],
 L:['inset(164px 1172px 164px 60px round 26px)',-328,40,.8],
 R:['inset(164px 60px 164px 1172px round 26px)',784,40,.8],
 hideL:['inset(164px 1860px 164px 60px round 26px)',-328,40,.8],
 hideR:['inset(164px 60px 164px 1860px round 26px)',784,40,.8]};
function face(m,at,d){const f=FM[m];tl.to('#fw',{clipPath:f[0],duration:d||1.0,ease:'power3.inOut'},T(at));tl.to('#face',{x:f[1],y:f[2],scale:f[3],duration:d||1.0,ease:'power3.inOut'},T(at));}
function faceJump(m,at){const f=FM[m];tl.set('#fw',{clipPath:f[0]},T(at));tl.set('#face',{x:f[1],y:f[2],scale:f[3]},T(at));}
function faceSet(m){const f=FM[m];gsap.set('#fw',{clipPath:f[0]});gsap.set('#face',{x:f[1],y:f[2],scale:f[3],transformOrigin:'0 0'});}
"""

# ---------------- bản đồ 4 trạm ----------------
SX = [170, 560, 900, 1240, 1580]   # bắt đầu + 4 trạm
LBL = ['Bắt đầu', 'Nhu cầu', 'Lộ trình', 'Thực hành', 'Đánh giá']
ICO = ['',
 '<circle cx="-3" cy="-3" r="8" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M3 3L9 9" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/>',
 '<path d="M-10 6Q-4 -10 2 0T10 -6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/>',
 '<path d="M-8 8L-7 2L5 -10L10 -5L-2 7Z" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linejoin="round"/>',
 '<path d="M-8 0L-2 6L9 -7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>']
def mapsvg():
    s = [f'<svg id="map" class="el" viewBox="0 0 1920 160" style="left:0;top:0;width:1920px;height:160px;opacity:1;overflow:visible">']
    s.append(f'<path d="M{SX[0]} 50H1760" stroke="{INK}" stroke-width="3" fill="none"/><path d="M{SX[0]} 56H1760" stroke="{INK}" stroke-width="1.2" fill="none" opacity=".5"/>')
    s.append(f'<path id="mprog" d="M{SX[0]} 52H1760" stroke="{OR}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    s.append(f'<circle cx="{SX[0]}" cy="52" r="15" fill="{INK}"/><text x="{SX[0]}" y="58" font-size="16" fill="#fff" text-anchor="middle" font-weight="800">A</text>')
    s.append(f'<g transform="translate(1760 52)"><circle r="15" fill="{INK}"/><path d="M-6 2A6 6 0 1 1 2 6" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M-1 7L3 6L2 2" fill="none" stroke="#fff" stroke-width="2"/></g>')
    for i in range(1, 5):
        x = SX[i]
        s.append(f'<g id="st{i}" style="color:{INK}"><g transform="translate({x} 52)"><circle id="stc{i}" r="24" fill="#FFFDF7" stroke="{INK}" stroke-width="2.5"/>{ICO[i]}</g></g>')
        s.append(f'<text id="stl{i}" x="{x}" y="104" font-size="24" font-weight="700" fill="{MUTE}" text-anchor="middle">{LBL[i]}</text>')
        import math
        pts=' '.join(f'{x+(11 if k%2==0 else 4.5)*math.sin(k*math.pi/5):.1f},{6+-(11 if k%2==0 else 4.5)*math.cos(k*math.pi/5):.1f}' for k in range(10))
        s.append(f'<polygon id="star{i}" points="{pts}" fill="{OR}" opacity="0"/>')
    s.append(f'<text x="{SX[0]}" y="104" font-size="22" font-weight="700" fill="{MUTE}" text-anchor="middle">Bắt đầu</text>')
    s.append(f'<path id="mloop" pathLength="1" d="M{SX[4]} 20Q{(SX[4]+SX[1])/2} -150 {SX[1]} 20" stroke="#2B59C3" stroke-width="4" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>')
    s.append(f'<path id="mloopH" d="M{SX[1]+14} 2L{SX[1]} 22L{SX[1]+24} 24" stroke="#2B59C3" stroke-width="4" fill="none" opacity="0"/>')
    s.append('</svg>')
    H.append(''.join(s))

MAP_JS = """
const MX=%s;
function mapTo(y,sc,at,d){tl.to('#map',{y:y,scale:sc,duration:d||1.0,ease:'power3.inOut'},T(at));}
function station(i,at){ /* chạy vạch cam tới trạm i, tô trạm i, sao */
  tl.to('#mprog',{scaleX:(MX[i]-MX[0])/(1760-MX[0]),duration:.9,ease:'power2.inOut'},T(at));
  for(let k=1;k<=4;k++){const on=k==i;
    tl.to('#stc'+k,{attr:{fill:on?'%s':'#FFFDF7',stroke:on?'%s':'%s'},duration:.4},T(at+.6));
    tl.to('#st'+k,{color:on?'#fff':'%s',duration:.4},T(at+.6));
    tl.to('#stl'+k,{attr:{fill:on?'%s':'%s'},duration:.4},T(at+.6));
    tl.to('#star'+k,{opacity:on?1:0,duration:.4},T(at+.6));}
}
""" % (json.dumps(SX), OR, OR, INK, INK, INK, MUTE)

HELP_JS = """
const CUTS=__CUTS__, LAG=__LAG__;
const M=s=>{let d=0;for(const [a,b] of CUTS){if(s>a)d+=Math.min(b,s)-a}return s-d};
const T=s=>+(M(s)+LAG).toFixed(3);
const tl=gsap.timeline({paused:true});
function IN(s,at,o){o=o||{};tl.fromTo(s,{opacity:0,x:o.x||0,y:o.y===undefined?24:o.y,scale:o.s||1},{opacity:1,x:0,y:0,scale:1,duration:o.d||.65,ease:'power3.out'},T(at));}
function OUT(s,at,o){o=o||{};tl.to(s,{opacity:0,x:o.x||0,y:o.y===undefined?-14:o.y,duration:o.d||.45,ease:'power2.in'},T(at));}
function TYPE(s,at,n){n=n||12;tl.fromTo(s,{clipPath:'inset(-20% 100% -20% 0%)'},{clipPath:'inset(-20% 0% -20% 0%)',duration:Math.max(.35,n*.045),ease:'steps('+n+')'},T(at));}
function DRAW(s,at,d){tl.set(s,{opacity:1},T(at));tl.fromTo(s,{strokeDashoffset:1},{strokeDashoffset:0,duration:d||.7,ease:'power2.inOut'},T(at));}
""".replace("__CUTS__",json.dumps(CUTS)).replace("__LAG__",str(LAG))

def card(id, x, y, w, inner, rot=0):
    el(id, x, y, inner, w=w, cls='el card', style=f'rotate:{rot}deg')

# =========================================================
# A. 0–3.4 người toàn khung + thẻ bên trái
card('cA', 70, 70, 380, f'<div class="lab">NGÀY ĐẦU TIÊN</div><div class="row"><img src="assets/i8/newbie.png" style="height:150px"><div class="big">Bạn mới<br>vào nhóm</div></div>')
js("faceSet('full'); IN('#cA',1.6,{x:-30,y:0});")
# B. 3.4–7.8 người bên trái, hình bên phải
img('think', 'think', 1180, 250, 430)
bubble('bq1', 1040, 160, 'Mình sẽ được đào tạo những gì?', fs=34)
bubble('bq2', 1400, 700, 'Bắt đầu từ đâu?', fs=34)
H.append(f'<svg id="ok1" class="el" viewBox="0 0 400 120" style="left:1240px;top:830px;width:400px;height:120px"><text x="10" y="70" class="hw" font-size="60" fill="{OR}">Câu hỏi rất đúng</text><path id="ok1u" pathLength="1" d="M10 92Q200 80 390 95" stroke="{OR}" stroke-width="5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg>')
js("""OUT('#cA',3.2,{x:-30,y:0});
face('L',3.3);
IN('#think',3.8,{x:40,y:0});
IN('#bq1',3.9,{y:16});TYPE('#bq1-t',3.9,30);
IN('#bq2',4.9,{y:16});TYPE('#bq2-t',4.9,16);
OUT('#bq1',6.6);OUT('#bq2',6.6);
IN('#ok1',6.8,{y:10});DRAW('#ok1u',7.3,.5);
OUT(['#think','#ok1'],7.6,{x:30,y:0});""")

# C. 7.8–18 B-roll: hiểu lầm → quy trình
tape('tC', 70, 60, 'HIỂU LẦM THƯỜNG GẶP', bg=NAVY)
el('hC', 70, 120, 'Đào tạo = <u>một khóa học</u>?', cls='el h2')
img('course', 'course', 150, 380, 300)
img('cert', 'cert', 830, 400, 270)
H.append(f'''<svg id="arC" class="el" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;opacity:1">
 <path id="a1" pathLength="1" d="M560 540C620 500 700 500 760 540" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="a2" pathLength="1" d="M1210 540C1270 500 1350 500 1410 540" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="strike" pathLength="1" d="M140 560Q960 520 1760 570" stroke="{OR}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <circle id="loop" pathLength="1" cx="960" cy="590" r="210" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0" transform="rotate(-90 960 590)"/>
</svg>''')
el('stopC', 1440, 470, 'HẾT', cls='el stop')
el('lbC1', 150, 700, 'Đăng ký khóa học', cls='el cap', w=420)
el('lbC2', 830, 700, 'Nhận chứng chỉ', cls='el cap', w=380)
for i, (dx, dy) in enumerate([(0, -210), (210, 0), (0, 210), (-210, 0)]):
    H.append(f'<div id="ld{i}" class="el ldot" style="left:{960+dx-22}px;top:{590+dy-22}px">{i+1}</div>')
el('lbLoop', 760, 560, 'Một quy trình', cls='el h3', w=400, style='text-align:center')
js("""face('hideL',7.7,.9);
IN('#tC',8.0,{x:-20,y:0});IN('#hC',8.2);
IN('#course',9.3);IN('#lbC1',9.6);DRAW('#a1',10.3,.5);
IN('#cert',10.8);IN('#lbC2',11.0);DRAW('#a2',11.3,.4);
IN('#stopC',11.6,{s:.85,y:0});
DRAW('#strike',12.9,.6);
tl.to(['#course','#cert','#lbC1','#lbC2','#stopC','#a1','#a2'],{opacity:.25,duration:.5},T(13.4));
OUT(['#course','#cert','#lbC1','#lbC2','#stopC','#a1','#a2','#strike'],14.6,{y:-30});
tl.to('#hC',{opacity:0,duration:.3},T(14.4));
DRAW('#loop',15.6,1.6);
['#ld0','#ld1','#ld2','#ld3'].forEach((s,i)=>IN(s,16.0+i*.35,{s:.6,y:0,d:.45}));
IN('#lbLoop',17.2,{y:14});
OUT(['#tC'],17.9,{x:-20,y:0});""")

# D. 18–22.6 tiêu đề + bản đồ ở giữa
el('ttl', 0, 270, '<div class="h1">Quy trình <span class="acc">đào tạo</span></div>', w=1920, style='text-align:center;transform-origin:960px 0')
el('ttlS', 70, 44, 'Quy trình <span style="color:#D9643A">đào tạo</span>', cls='el h4')
el('ttlTape', 760, 420, '<span class="tape" style="background:#23314F;color:#fff;font-size:28px"><span id="tp1">3 phút</span><span id="tp2"> · 4 bước</span></span>', w=400, style='text-align:center')
mapsvg()
js(MAP_JS)
js("""OUT(['#loop','#ld0','#ld1','#ld2','#ld3','#lbLoop'],18.0,{y:-20});
gsap.set('#map',{y:540,scale:1,transformOrigin:'960px 52px'});gsap.set('#mprog',{scaleX:0,svgOrigin:'170 52'});
gsap.set(['#map'],{opacity:0});
IN('#ttl',18.4,{y:20});TYPE('#ttl .h1',18.4,17);
IN('#ttlTape',18.9,{y:10});gsap.set('#tp2',{opacity:0});tl.to('#tp2',{opacity:1,duration:.3},T(22.0));
tl.to('#map',{opacity:1,duration:.6},T(20.4));
for(let k=1;k<=4;k++) tl.from('#st'+k,{opacity:0,scale:.4,svgOrigin:MX[k]+' 52',duration:.45,ease:'back.out(1.4)'},T(22.0+k*.13));""")
# E. 22.6–28.5 thu tiêu đề lên góc; ghim Bạn ở đây
el('pin', 533, 362, f'<svg viewBox="-30 -70 60 74" width="54" height="66"><path d="M0 0C-18 -24 -26 -36 -26 -48A26 26 0 0 1 26 -48C26 -36 18 -24 0 0Z" fill="{OR}" stroke="{INK}" stroke-width="2.5"/><circle cx="0" cy="-48" r="9" fill="#fff"/></svg>', cls='el', style='transform-origin:27px 66px')
el('here', 450, 270, 'Bạn ở đây', cls='el hwt')
el('nextA', 585, 345, f'<svg viewBox="0 0 360 80" width="360" height="80"><path id="nxA" pathLength="1" d="M10 60Q180 0 345 55" stroke="{OR}" stroke-width="4" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/><path d="M330 40L347 57L326 64" fill="none" stroke="{OR}" stroke-width="4" opacity="0" id="nxH"/></svg>', cls='el')
el('nextT', 740, 262, 'Bước tiếp theo?', cls='el hwt', style='font-size:44px')
js(f"""tl.to('#ttl',{{x:-560,y:-235,scale:.4,duration:.9,ease:'power3.inOut'}},T(22.7));tl.to('#ttl',{{opacity:0,duration:.35,ease:'power1.in'}},T(23.2));
IN('#ttlS',23.45,{{x:0,y:0,d:.5}});
OUT('#ttlTape',22.7,{{y:-10}});
mapTo(400,1,22.7);
IN('#pin',25.2,{{y:-40,d:.6}});IN('#here',25.4,{{y:10}});
DRAW('#nxA',26.6,.7);tl.to('#nxH',{{opacity:1,duration:.2}},T(27.2));IN('#nextT',26.9,{{y:10}});
OUT(['#here','#nextT','#nextA'],28.4);""")
# ttl at left: the title div is full width centered; compensate by shifting so text lands at left
# F. 28.6–40 bản đồ xuống chân khung, bước 1: đi chợ
tape('t1', 70, 118, '1 · XÁC ĐỊNH NHU CẦU', bg=OR)
img('conf', 'confused', 560, 300, 470)
bubble('bq3', 1080, 330, 'Bạn đang thiếu gì?', fs=40)
img('basket', 'basket', 470, 430, 280)
el('qmk', 790, 360, '?', cls='el qm')
card('list', 1080, 280, 440, '<div class="hwt" style="position:static;font-size:46px">Hôm nay nấu:</div><div class="big" style="margin:4px 0 14px">Canh chua</div>'
     + ''.join(f'<div class="li"><span class="bx"><svg viewBox="0 0 30 30" width="30" height="30"><path id="tk{i}" pathLength="1" d="M5 15L12 22L26 6" fill="none" stroke="{OR}" stroke-width="4" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg></span>{n}</div>' for i, n in enumerate(['Cà chua', 'Me', 'Rau thơm'])), rot=1.5)
img('cholist', 'cho-list', 520, 300, 470)
js(f"""tl.to('#pin',{{x:0,y:480,duration:1.0,ease:'power3.inOut'}},T(28.6));
mapTo(880,1,28.6);
station(1,29.4);
tl.to('#pin',{{opacity:0,duration:.3}},T(29.9));
IN('#t1',30.9,{{x:-20,y:0}});
IN('#conf',32.0,{{x:-30,y:0}});
IN('#bq3',33.6,{{y:14}});TYPE('#bq3-t',33.6,18);
OUT(['#conf','#bq3'],35.0,{{x:-30,y:0}});
IN('#basket',35.5,{{y:20}});IN('#qmk',36.6,{{s:.6,y:0}});
IN('#list',37.6,{{y:30}});
['#tk0','#tk1','#tk2'].forEach((s,i)=>DRAW(s,38.5+i*.35,.3));
OUT(['#basket','#qmk'],39.3,{{y:10}});IN('#cholist',39.4,{{x:-30,y:0}});""")

# G. 40– người bên phải, hình bên trái: đối chiếu
def paper(id, x, y, rot, title, color, rows, gap=False):
    r = ''.join(f'<div class="li"><span class="bx"></span>{t}</div>' for t in rows)
    if gap: r += '<div class="li gap" id="gapA"><span class="bx" style="border-style:dashed"></span><span style="color:#B9B1A0">?</span></div>'
    card(id, x, y, 400, f'<div class="ph" style="background:{color}">{title}</div>{r}', rot=rot)
paper('pA', 110, 250, -3, 'Việc thực tế', '#F7D9A8', ['Làm báo cáo', 'Họp với nhóm', 'Trả lời email'], gap=True)
paper('pB', 470, 300, 3, 'Yêu cầu vị trí', MINT, ['Làm báo cáo', 'Họp với nhóm', 'Trả lời email', 'Thuyết trình'])
H.append(f'<svg id="ring" class="el" viewBox="0 0 440 120" style="left:90px;top:445px;width:440px;height:120px;opacity:1"><ellipse id="rg" pathLength="1" cx="220" cy="60" rx="178" ry="40" stroke="#D2452F" stroke-width="5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0" transform="rotate(-3 220 60)"/></svg>')
el('miss', 160, 640, 'còn thiếu!', cls='el hwt', style='color:#D2452F;font-size:56px')
el('mag', 0, 0, f'<svg viewBox="-60 -60 150 150" width="150" height="150"><circle r="44" fill="rgba(255,255,255,.35)" stroke="{INK}" stroke-width="6"/><path d="M32 32L76 76" stroke="{INK}" stroke-width="11" stroke-linecap="round"/></svg>', cls='el')
tape('tG', 70, 60, 'TRAO ĐỔI VỚI QUẢN LÝ', bg=NAVY)
js("""OUT(['#t1','#list','#cholist'],39.95,{y:-16});
OUT('#ttlS',39.95);
mapTo(1140,1,39.9,.8);
faceJump('hideR',39.95);face('R',40.0);
IN('#tG',40.3,{x:-20,y:0});
IN('#pA',40.9,{x:-40,y:0});IN('#pB',41.3,{x:40,y:0});
gsap.set('#mag',{x:150,y:330,opacity:0});
tl.to('#mag',{opacity:1,duration:.3},T(41.6));
tl.to('#mag',{x:220,y:520,duration:.9,ease:'power2.inOut'},T(41.7));tl.to('#mag',{x:600,y:470,duration:.9,ease:'power2.inOut'},T(42.6));
tl.to('#mag',{opacity:0,duration:.3},T(43.5));
DRAW('#rg',43.4,.6);IN('#miss',43.8,{y:10});""")

exec(open(os.path.join(os.path.dirname(__file__),'rest.py')).read()) if not PILOT else None
# =========================================================
CSS = f"""
@font-face{{font-family:'Mont';font-weight:100 900;src:url('assets/fonts/Montserrat-VariableFont_wght.ttf')}}
@font-face{{font-family:'Hand';font-weight:700;src:url('assets/fonts/DancingScript-Bold.ttf')}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:{PAPER}}}
#root{{position:relative;width:1920px;height:1080px;font-family:'Mont',sans-serif;color:{INK};overflow:hidden}}
.bg{{position:absolute;inset:0;background:{PAPER}}}
#fw{{position:absolute;left:0;top:0;width:1920px;height:1080px;overflow:hidden;z-index:5}}
#face{{position:absolute;left:0;top:0;width:1920px;height:1280px;object-fit:cover}}
#stage{{position:absolute;inset:0;z-index:10}}
.el{{position:absolute;opacity:0}}
.card{{background:#FFFDF7;border:2.5px solid {INK};border-radius:14px;padding:22px 24px;box-shadow:0 10px 0 rgba(31,36,51,.08)}}
.card .lab{{font-family:'JetBrains Mono',monospace;font-size:20px;letter-spacing:.12em;color:{MUTE};margin-bottom:8px}}
.card .row{{display:flex;align-items:center;gap:16px}}
.big{{font-weight:800;font-size:40px;line-height:1.15}}
.tape{{display:inline-block;padding:8px 16px 6px;font-family:'JetBrains Mono',monospace;font-weight:700;letter-spacing:.06em;rotate:-1.2deg;box-shadow:0 3px 0 rgba(0,0,0,.12)}}
.tt{{display:inline-block}}
.bub{{background:#FFFDF7;border:2.5px solid {INK};border-radius:22px;padding:16px 26px;font-weight:700;white-space:nowrap}}
.h1{{font-weight:800;font-size:110px;letter-spacing:-.02em;display:inline-block}}
.h1 .acc{{color:{OR};text-decoration:underline;text-decoration-thickness:7px;text-underline-offset:14px}}
.h2{{font-weight:800;font-size:64px;letter-spacing:-.01em}}
.h2 u{{text-decoration-color:{OR};text-decoration-thickness:6px;text-underline-offset:10px}}
.h3{{font-weight:800;font-size:46px}}
.h4{{font-weight:800;font-size:46px;letter-spacing:-.01em}}
.cap{{font-weight:700;font-size:32px;text-align:center;color:{INK}}}
.stop{{background:{INK};color:#fff;font-weight:900;font-size:64px;padding:26px 44px;border-radius:14px;letter-spacing:.08em}}
.ldot{{width:44px;height:44px;border-radius:50%;background:{OR};color:#fff;font-weight:800;font-size:24px;display:flex;align-items:center;justify-content:center;border:2.5px solid {INK}}}
.hwt{{font-family:'Hand',cursive;font-size:54px;color:#2B59C3}}
.hw{{font-family:'Hand',cursive}}
.qm{{font-weight:900;font-size:120px;color:{OR}}}
.li{{display:flex;align-items:center;gap:14px;font-weight:600;font-size:30px;margin:12px 0}}
.bx{{width:32px;height:32px;border:2.5px solid {INK};border-radius:7px;display:inline-flex;align-items:center;justify-content:center;flex:none}}
.ph{{margin:-22px -24px 14px;padding:14px 24px;border-bottom:2.5px solid {INK};border-radius:12px 12px 0 0;font-weight:800;font-size:32px}}
.num{{font-weight:900;font-size:170px;line-height:1;color:{OR};letter-spacing:-.03em}}
.mk{{position:absolute;left:-8px;right:-8px;bottom:4px;height:28px;background:#F7D9A8;transform-origin:0 50%;border-radius:4px}}
.chip{{background:#FFFDF7;border:2.5px solid {INK};border-radius:14px;padding:18px 20px;font-weight:700;font-size:30px;display:flex;align-items:center;gap:14px;box-shadow:0 6px 0 rgba(31,36,51,.07)}}
.cn{{width:40px;height:40px;border-radius:50%;background:{NAVY};color:#fff;font-size:22px;font-weight:800;display:inline-flex;align-items:center;justify-content:center;flex:none}}
.ln{{height:10px;border-radius:5px;background:#D9D2C2;margin:16px 0}}
.day{{background:#FFFDF7;border:2.5px solid {INK};border-radius:14px;overflow:hidden;text-align:center}}
.dh{{font-family:'JetBrains Mono',monospace;font-weight:700;font-size:24px;padding:8px 0;border-bottom:2.5px solid {INK}}}
.db{{font-weight:800;font-size:32px;padding:26px 0}}
#db0{{background:{NAVY};color:#fff}}
.stamp{{border:4px solid #D2452F;color:#D2452F;font-family:'JetBrains Mono',monospace;font-weight:800;font-size:30px;padding:6px 16px;border-radius:8px;background:rgba(255,253,247,.9)}}
.node{{width:120px;height:120px;border-radius:50%;background:#FFFDF7;border:3px solid {INK};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:34px}}
#ln1{{border-color:#D2452F;color:#D2452F}}
.sm{{font-size:24px;font-weight:600;color:{MUTE};margin-top:6px}}
.dot{{width:12px;height:12px;border-radius:50%;background:{OR};display:inline-block;flex:none}}
#foot{{position:absolute;left:70px;bottom:22px;font-family:'JetBrains Mono',monospace;font-size:18px;letter-spacing:.14em;color:{MUTE};z-index:20}}
#sw{{position:absolute;right:70px;bottom:24px;display:flex;gap:5px;z-index:20}}#sw i{{display:block;width:18px;height:18px;border-radius:3px}}
"""
html = f'''<!doctype html>
<html lang="vi"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="assets/vendor/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1920" data-height="1080">
<div id="bg" class="bg clip" data-start="0" data-duration="{D}" data-track-index="0"></div>
<div id="fw"><video id="face" class="clip" src="assets/media/face-v3.mp4" data-start="0" data-duration="{D}" data-track-index="1" data-has-audio="true"></video></div>
<audio id="music" src="assets/media/theme-v3.wav" data-start="0" data-duration="{D}" data-track-index="9" data-volume="0.12"></audio>
<div id="stage">
{chr(10).join(H)}
</div>
<div id="foot" data-layout-ignore>QUY TRÌNH ĐÀO TẠO · 4 BƯỚC</div>
<div id="sw" data-layout-ignore><i style="background:{OR}"></i><i style="background:{NAVY}"></i><i style="background:{MINT}"></i><i style="background:{INK}"></i></div>
</div>
<script>
{HELP_JS}
{FACE_JS}
{chr(10).join(J)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>
'''
open(P + '/hf/index.html', 'w').write(html)
print('D', D, 'pilot' if PILOT else 'full')

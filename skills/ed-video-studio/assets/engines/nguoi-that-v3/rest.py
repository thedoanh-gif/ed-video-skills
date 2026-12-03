# Phần còn lại sau bản thử (giây gốc 44 → hết). Chạy bằng exec trong build3.py, dùng chung el/img/tape/bubble/card/js.

def chip(id, x, y, w, num, text):
    el(id, x, y, f'<span class="cn">{num}</span>{text}', w=w, cls='el chip')
def lines(n, w=300):
    return ''.join(f'<div class="ln" style="width:{w - i*50}px"></div>' for i in range(n))

# ---------- G2. 44–55 người bên phải: danh sách 3–5, học đúng ----------
skills = ['Giao tiếp', 'Excel', 'Quản lý thời gian', 'Thuyết trình', 'Tiếng Anh']
card('sk', 110, 230, 520, '<div class="lab">DANH SÁCH NGẮN · VÍ DỤ</div>' + ''.join(
    f'<div class="li" id="sk{i}"><span class="bx"><svg viewBox="0 0 30 30" width="30" height="30"><path id="skt{i}" pathLength="1" d="M5 15L12 22L26 6" fill="none" stroke="{OR}" stroke-width="4" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg></span>{n}</div>' for i, n in enumerate(skills)), rot=-1.5)
el('big35', 690, 330, '<div class="num">3–5</div><div class="cap" style="text-align:left">kỹ năng ưu tiên</div>', w=380)
el('hHet', 110, 330, 'Học hết mọi thứ', cls='el h2')
H.append(f'<svg id="hHetX" class="el" viewBox="0 0 560 60" style="left:100px;top:350px;width:560px;height:60px;opacity:1"><path id="hx" pathLength="1" d="M5 35Q280 20 555 30" stroke="#D2452F" stroke-width="7" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg>')
el('hDung', 110, 500, '<span class="mk" id="mkb"></span><span style="position:relative">Học <b style="color:#D9643A">đúng</b> cái cần trước</span>', cls='el h2')
js("""OUT(['#pA','#pB','#ring','#miss'],44.3,{y:-20});
IN('#sk',44.9,{y:30});IN('#big35',46.0,{x:30,y:0});
['#skt0','#skt1','#skt2'].forEach((s,i)=>DRAW(s,47.7+i*.3,.3));
tl.to(['#sk3','#sk4'],{opacity:.3,duration:.4},T(48.7));
OUT(['#sk','#big35','#tG'],50.0,{y:-20});
IN('#hHet',50.3);DRAW('#hx',50.9,.45);tl.to('#hHet',{opacity:.35,duration:.4},T(51.3));
IN('#hDung',51.5);tl.fromTo('#mkb',{scaleX:0},{scaleX:1,duration:.6,ease:'power2.out'},T(52.0));""")

# ---------- H. 55–73.6 B-roll bước 2: lộ trình ----------
tape('t2', 70, 118, '2 · LẬP LỘ TRÌNH', bg=OR)
card('mini', 120, 330, 300, '<div class="lab">DANH SÁCH</div>' + lines(3, 230), rot=-2)
H.append(f'<svg id="arH" class="el" viewBox="0 0 200 80" style="left:440px;top:420px;width:200px;height:80px;opacity:1"><path id="ah" pathLength="1" d="M10 50Q100 0 185 45" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg>')
img('cal', 'calendar', 640, 270, 380)
el('calT', 640, 670, 'Kế hoạch riêng của bạn', cls='el hwt', style='font-size:50px')
Q = [('Học gì, thế nào?', 60.2), ('Khi nào?', 62.4), ('Hình thức nào?', 63.4), ('Ở đâu?', 64.8), ('Ai hướng dẫn?', 66.1), ('Hỏi bằng công cụ gì?', 69.6)]
for i, (q, _) in enumerate(Q):
    chip(f'q{i}', 1140 + (i % 2) * 340, 270 + (i // 2) * 130, 320, i + 1, q)
js("""face('hideR',54.7,.9);
IN('#ttlS',55.2,{y:0});mapTo(880,1,54.8);station(2,55.0);
IN('#t2',56.0,{x:-20,y:0});
OUT(['#hHet','#hDung','#hHetX'],54.8,{y:-20});
IN('#mini',57.0,{x:-30,y:0});DRAW('#ah',57.6,.5);
IN('#cal',58.2,{y:24});IN('#calT',58.9,{y:10});
""" + ''.join(f"IN('#q{i}',{t},{{x:30,y:0}});" for i, (_, t) in enumerate(Q)))

# ---------- I. 73.6–82.2 người toàn khung, 4 thẻ hai bên ----------
def side(id, x, y, tag, title, pic, ph=130):
    card(id, x, y, 370, f'<div class="lab">{tag}</div><div class="row"><img src="assets/i8/{pic}.png" style="height:{ph}px"><div class="big" style="font-size:34px">{title}</div></div>')
side('sLMS', 70, 70, 'HỌC ONLINE', 'Khóa học<br>trên LMS', 'course', 110)
side('sWS', 1480, 70, 'TRỰC TIẾP', 'Buổi<br>workshop', 'classroom')
side('sKC', 70, 430, 'NGƯỜI KÈM', 'Sếp<br>kèm cặp', 'tutor')
side('sDN', 1480, 430, 'BÊN CẠNH BẠN', 'Đồng nghiệp<br>hỗ trợ', 'discuss', 100)
js("""OUT(['#t2','#mini','#arH','#cal','#calT','#q0','#q1','#q2','#q3','#q4','#q5','#ttlS'],73.1,{y:-16});
mapTo(1140,1,73.1,.8);
faceJump('hideR',73.3);face('full',73.4);
IN('#sLMS',75.0,{x:-30,y:0});IN('#sWS',76.2,{x:30,y:0});IN('#sKC',77.8,{x:-30,y:0});IN('#sDN',81.0,{x:30,y:0});""")

# ---------- J. 82.2–94 người bên trái: dùng ngay trong tuần ----------
tape('tJ', 830, 200, 'NGUYÊN TẮC', bg=NAVY)
el('hJ', 830, 260, 'Học xong là <span style="color:#D9643A">dùng ngay</span><br>trong tuần', cls='el h2', style='font-size:58px;line-height:1.2')
days = ['T2', 'T3', 'T4', 'T5', 'T6']
for i, d in enumerate(days):
    lab = 'Học' if i == 0 else 'Dùng'
    el(f'd{i}', 830 + i * 200, 470, f'<div class="dh">{d}</div><div class="db" id="db{i}">{lab}</div>', cls='el day', w=180)
img('tired', 'tired', 1330, 630, 280)
el('forget', 860, 690, 'Không dùng →<br>vài hôm là quên', cls='el hwt', style='font-size:50px;color:#D2452F')
js("""OUT(['#sLMS','#sWS','#sKC','#sDN'],82.0,{y:-16});
face('L',82.1);
IN('#tJ',82.6,{x:-20,y:0});IN('#hJ',82.9,{y:20});
[0,1,2,3,4].forEach(i=>IN('#d'+i,i==0?83.4:84.0+i*.2,{y:20,d:.5}));
tl.to(['#db1','#db2','#db3','#db4'],{backgroundColor:'%s',color:'#fff',duration:.3,stagger:.15},T(85.9));
IN('#tired',90.4,{x:30,y:0});IN('#forget',91.9,{y:10});
tl.to(['#db1','#db2','#db3','#db4'],{opacity:.25,duration:.5},T(93.0));""" % OR)

# ---------- K. 103–118 B-roll bước 3 ----------
tape('t3', 70, 118, '3 · HỌC ĐI ĐÔI VỚI HÀNH', bg=OR)
card('task', 140, 300, 420, '<div class="lab">BÀI TẬP NHỎ</div><div class="big" style="font-size:34px;margin-bottom:10px">Viết lại báo cáo tuần</div>' + lines(3, 320)
     + f'<svg viewBox="0 0 80 60" width="80" height="60" style="position:absolute;right:20px;bottom:14px"><path id="tkT" pathLength="1" d="M8 30L28 50L72 8" fill="none" stroke="#2E8B57" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg>', rot=-2)
el('real', 400, 268, 'VIỆC THẬT', cls='el stamp')
img('lap', 'laptop', 640, 300, 360)
img('chq', 'chatq', 1360, 230, 210)
for i, (t, at) in enumerate([('Hỏi người kèm cặp', 114.7), ('Hỏi đồng nghiệp', 115.8), ('Hỏi quản lý', 116.6)]):
    bubble(f'ask{i}', 1230, 470 + i * 100, t, fs=32)
js("""OUT(['#tJ','#hJ','#d0','#d1','#d2','#d3','#d4','#tired','#forget'],93.75,{y:-16});
face('hideL',93.8,.9);
IN('#ttlS',103.1,{y:0});mapTo(880,1,102.9);station(3,103.0);
IN('#t3',103.6,{x:-20,y:0});
IN('#task',105.6,{y:30});tl.fromTo('#real',{opacity:0,scale:1.8,rotation:-14},{opacity:1,scale:1,rotation:-8,duration:.35,ease:'power3.in'},T(107.9));
IN('#lap',109.6,{x:30,y:0});DRAW('#tkT',112.0,.45);
IN('#chq',113.4,{y:20});
[0,1,2].forEach(i=>{IN('#ask'+i,[114.6,115.6,116.4][i],{x:30,y:0});TYPE('#ask'+i+'-t',[114.6,115.6,116.4][i],16);});""")

# ---------- L. 118–132.5 người bên phải: sân tập, thử-sai-sửa, rẻ/đắt ----------
tape('tL', 70, 200, 'SÂN TẬP', bg=NAVY)
el('hL', 70, 260, 'Sai ở đây thì <span style="color:#2E8B57">không sao cả</span>', cls='el h2', style='font-size:54px')
LC = (560, 560)
nodes = [('Thử', 0, -170), ('Sai', 150, 90), ('Sửa', -150, 90)]
H.append(f'''<div id="loopG" class="el" style="left:0;top:0;width:1920px;height:1080px;opacity:1;transform-origin:{LC[0]}px {LC[1]}px">
<svg viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px">
 <path id="la0" pathLength="1" d="M{LC[0]+60} {LC[1]-150}Q{LC[0]+170} {LC[1]-110} {LC[0]+165} {LC[1]+20}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="la1" pathLength="1" d="M{LC[0]+90} {LC[1]+140}Q{LC[0]} {LC[1]+190} {LC[0]-90} {LC[1]+140}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="la2" pathLength="1" d="M{LC[0]-165} {LC[1]+20}Q{LC[0]-170} {LC[1]-110} {LC[0]-60} {LC[1]-150}" stroke="{INK}" stroke-width="3.5" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
</svg>''' + ''.join(f'<div id="ln{i}" class="el node" style="left:{LC[0]+dx-60}px;top:{LC[1]+dy-60}px">{t}</div>' for i, (t, dx, dy) in enumerate(nodes)) + '</div>')
card('cheap', 90, 600, 420, '<div class="lab">SAI KHI LUYỆN TẬP</div><div class="big" style="color:#2E8B57">Rẻ</div><div class="sm">sửa ngay, không ai bị ảnh hưởng</div>', rot=-1.5)
card('cost', 560, 560, 480, '<div class="lab">SAI TRƯỚC KHÁCH HÀNG</div><img src="assets/i8/badrate.png" style="height:90px;display:block;margin:6px 0"><div class="big" style="color:#D2452F">Đắt hơn rất nhiều</div>', rot=1.5)
js("""OUT(['#t3','#task','#real','#lap','#chq','#ask0','#ask1','#ask2','#ttlS'],117.6,{y:-16});
mapTo(1140,1,117.6,.8);
faceJump('hideR',117.7);face('R',117.8);
IN('#tL',118.1,{x:-20,y:0});IN('#hL',118.4,{y:16});
IN('#ln0',121.4,{s:.6,y:0,d:.45});DRAW('#la0',121.7,.4);IN('#ln1',122.0,{s:.6,y:0,d:.45});DRAW('#la1',122.4,.4);IN('#ln2',122.9,{s:.6,y:0,d:.45});DRAW('#la2',123.3,.4);
tl.to('#loopG',{transformOrigin:'560px 560px',scale:.55,x:-300,y:-170,duration:.9,ease:'power3.inOut'},T(125.4));
OUT('#hL',125.4,{y:-10});
IN('#cheap',126.9,{y:30});IN('#cost',129.1,{y:30});""")

# ---------- M. 140.8–164.3 B-roll bước 4 + vòng xoáy ----------
tape('t4', 70, 118, '4 · ĐÁNH GIÁ & PHẢN HỒI', bg=OR)
el('w4', 140, 250, 'SAU 4 TUẦN', cls='el tape', style='background:#2B59C3;color:#fff;font-size:26px')
img('talk', 'discuss', 140, 330, 360)
card('qa1', 980, 270, 560, '<div class="ph" style="background:#CFE8DA">Làm được gì mới?</div>' + ''.join(
    f'<div class="li"><span class="bx"><svg viewBox="0 0 30 30" width="30" height="30"><path id="qt{i}" pathLength="1" d="M5 15L12 22L26 6" fill="none" stroke="#2E8B57" stroke-width="4" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg></span><span class="ln" style="width:{320 - i*60}px;display:inline-block"></span></div>' for i in range(2)), rot=-1)
card('qa2', 980, 520, 560, '<div class="ph" style="background:#F7D9A8">Còn thiếu gì?</div>' + ''.join(
    f'<div class="li"><span class="bx" style="border-style:dashed;border-color:#D2452F"></span><span class="ln" style="width:{300 - i*70}px;display:inline-block"></span></div>' for i in range(2)), rot=1)
H.append(f'''<svg id="spi" class="el" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;opacity:1">
 <circle cx="330" cy="560" r="16" fill="{INK}" id="pA0" opacity="0"/><circle cx="830" cy="560" r="16" fill="{INK}" id="pB0" opacity="0"/>
 <text x="330" y="620" font-size="34" font-weight="800" text-anchor="middle" fill="{INK}" id="tA0" opacity="0">A</text><text x="830" y="620" font-size="34" font-weight="800" text-anchor="middle" fill="{INK}" id="tB0" opacity="0">B</text>
 <path id="ab" pathLength="1" d="M350 560H810" stroke="{INK}" stroke-width="4" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="abx1" pathLength="1" d="M530 500L630 620" stroke="#D2452F" stroke-width="9" stroke-linecap="round" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="abx2" pathLength="1" d="M630 500L530 620" stroke="#D2452F" stroke-width="9" stroke-linecap="round" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <path id="sp" pathLength="1" d="SPIRAL" stroke="{OR}" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/>
 <circle id="spd" r="14" fill="{INK}" opacity="0"/>
</svg>''')
import math
pts = []
for k in range(0, 121):
    th = k / 120 * 6 * math.pi
    pts.append((1280 + 210 * math.cos(th + math.pi), 760 - th * 22 + 55 * math.sin(th + math.pi)))
H[-1] = H[-1].replace('SPIRAL', 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts))
el('lvl', 1560, 300, 'nâng cấp<br>kỹ năng ↑', cls='el hwt', style='font-size:50px')
img('flag', 'stepflag', 1530, 420, 300)
js("""OUT(['#tL','#loopG','#cheap','#cost'],132.2,{y:-16});
face('hideR',132.2,.9);
IN('#ttlS',140.9,{y:0});mapTo(880,1,140.8);station(4,140.8);
IN('#t4',141.8,{x:-20,y:0});
IN('#w4',144.1,{x:-20,y:0});IN('#talk',144.8,{x:-30,y:0});
IN('#qa1',147.2,{x:30,y:0});[0,1].forEach(i=>DRAW('#qt'+i,148.1+i*.35,.3));
IN('#qa2',149.4,{x:30,y:0});
tl.to('#qa2',{x:-420,y:410,scale:.18,opacity:0,duration:1.0,ease:'power2.in'},T(151.8));
DRAW('#mloop',152.4,.9);tl.to('#mloopH',{opacity:1,duration:.2},T(153.2));
OUT(['#w4','#talk','#qa1'],153.8,{y:-16});
tl.to(['#pA0','#pB0','#tA0','#tB0'],{opacity:1,duration:.4},T(155.4));DRAW('#ab',155.6,.6);
DRAW('#abx1',156.7,.25);DRAW('#abx2',156.95,.25);tl.to(['#ab','#pA0','#pB0','#tA0','#tB0'],{opacity:.3,duration:.4},T(157.3));
DRAW('#sp',157.9,1.8);
{const sp=document.getElementById('sp'),L=sp.getTotalLength(),pr={p:0};tl.set('#spd',{opacity:1},T(159.7));
 tl.to(pr,{p:1,duration:3.6,ease:'power1.inOut',onUpdate:()=>{const q=sp.getPointAtLength(pr.p*L);gsap.set('#spd',{attr:{cx:q.x,cy:q.y}})}},T(159.7));}
IN('#lvl',161.6,{y:10});IN('#flag',162.4,{x:20,y:0});""")

# ---------- N. 165.4–202.2 người toàn khung: ai làm gì; rồi người bên trái: ba bên ----------
def role(id, x, y, tag, pic, items, ids):
    rows = ''.join(f'<div class="li" id="{ids}{k}" style="font-size:28px;margin:8px 0"><span class="dot"></span>{t}</div>' for k, t in enumerate(items))
    card(id, x, y, 380, f'<div class="lab">{tag}</div><div class="row" style="align-items:flex-start"><img src="assets/i8/{pic}.png" style="height:120px"><div>{rows}</div></div>')
role('rB', 70, 70, 'BẠN', 'walker', ['Chủ động nói', 'mình cần học gì'], 'rb')
role('rQ', 1470, 70, 'QUẢN LÝ', 'tutor', ['Đồng hành', 'Giao việc', 'Phản hồi thẳng thắn'], 'rq')
role('rD', 70, 470, 'BỘ PHẬN ĐÀO TẠO', 'clipwave', ['Nội dung', 'Lịch học', 'Theo dõi tiến độ'], 'rd')
img('teamI', 'team', 1180, 330, 380)
for i, (t, x, y) in enumerate([('Bạn', 1090, 250), ('Quản lý', 900, 760), ('Đào tạo', 1560, 760)]):
    el(f'tri{i}', x, y, t, cls='el tape', style=f'background:{[OR, NAVY, "#2E8B57"][i]};color:#fff;font-size:28px')
H.append(f'<svg id="triS" class="el" viewBox="0 0 1920 1080" style="left:0;top:0;width:1920px;height:1080px;opacity:1"><path id="trp" pathLength="1" d="M1160 300C1500 280 1680 560 1640 750C1400 860 1150 860 960 770C880 560 960 330 1160 300Z" stroke="{OR}" stroke-width="4" fill="none" stroke-dasharray="1 1" stroke-dashoffset="1" opacity="0"/></svg>')
el('alone1', 860, 140, 'Không ai phải tự lo một mình', cls='el hwt', style='font-size:48px')
el('alone2', 860, 880, 'Không ai bị bỏ quên giữa chừng', cls='el hwt', style='font-size:48px')
js("""OUT(['#t4','#spi','#lvl','#flag','#ttlS'],163.9,{y:-16});
tl.to(['#mloop','#mloopH'],{opacity:0,duration:.3},T(163.9));
mapTo(1140,1,163.9,.8);
faceJump('hideR',164.0);face('full',164.05,1.0);
IN('#rB',167.8,{x:-30,y:0});
IN('#rQ',170.1,{x:30,y:0});
[['#rq0',170.8],['#rq1',171.3],['#rq2',173.5]].forEach(([s,t])=>IN(s,t,{x:16,y:0,d:.4}));
IN('#rD',186.6,{x:-30,y:0});
[['#rd0',187.8],['#rd1',188.6],['#rd2',189.7]].forEach(([s,t])=>IN(s,t,{x:16,y:0,d:.4}));
OUT(['#rB','#rQ','#rD'],191.1,{y:-16});
face('L',191.2);
IN('#teamI',191.8,{y:20});
[0,1,2].forEach(i=>IN('#tri'+i,192.0+i*.25,{s:.7,y:0,d:.45}));
DRAW('#trp',192.4,1.2);
IN('#alone1',194.4,{y:10});IN('#alone2',199.4,{y:10});""")
# rq/rd rows start hidden as part of the card: they are children; set opacity 0 initially
js("gsap.set(['#rq0','#rq1','#rq2','#rd0','#rd1','#rd2'],{opacity:0});")

# ---------- O. 202.2–216.7 B-roll tóm lại + việc hôm nay ----------
tape('tO', 70, 118, 'TÓM LẠI', bg=NAVY)
el('cyc', 880, 225, 'lặp lại mỗi kỳ', cls='el hwt', style='color:#2B59C3;font-size:52px')
img('cc', 'clockcal', 170, 300, 340)
el('hO', 760, 300, 'Hẹn quản lý <span style="color:#D9643A">15 phút</span>', cls='el h2', style='font-size:66px')
card('lst', 760, 430, 600, '<div class="lab">CHỐT DANH SÁCH KỸ NĂNG ƯU TIÊN</div>' + ''.join(
    f'<div class="li"><span class="bx"></span><span class="ln" style="width:{380 - i*70}px;display:inline-block"></span></div>' for i in range(3)), rot=-1)
el('today', 760, 230, 'VIỆC CỦA BẠN HÔM NAY', cls='el tape', style='background:#23314F;color:#fff;font-size:24px')
js("""OUT(['#teamI','#tri0','#tri1','#tri2','#triS','#alone1','#alone2'],202.0,{y:-16});
face('hideL',202.1,.9);
IN('#ttlS',202.8,{y:0});IN('#tO',203.0,{x:-20,y:0});
tl.set('#mprog',{scaleX:0},T(202.5));for(let k=1;k<=4;k++){tl.set('#stc'+k,{attr:{fill:'#FFFDF7',stroke:'%s'}},T(202.5));tl.set('#st'+k,{color:'%s'},T(202.5));tl.set('#star'+k,{opacity:0},T(202.5));}
mapTo(400,1,202.4);
station(1,204.2);station(2,205.6);station(3,207.0);station(4,207.7);
DRAW('#mloop',209.0,.9);tl.to('#mloopH',{opacity:1,duration:.2},T(209.8));IN('#cyc',209.4,{y:10});
OUT(['#cyc','#tO'],210.7,{y:-10});tl.to(['#mloop','#mloopH'],{opacity:0,duration:.3},T(210.7));
mapTo(880,1,210.8);station(1,211.0);
IN('#cc',211.2,{x:-30,y:0});IN('#today',211.5,{x:-20,y:0});
IN('#hO',212.9,{y:16});
IN('#lst',214.6,{y:24});""" % (INK, INK))

# ---------- P. 216.7–224.6 người toàn khung: kết ----------
card('endR', 1440, 70, 410, '<div class="lab">LÀM XONG LÀ</div><div class="row"><img src="assets/i8/stepflag.png" style="height:150px"><div class="big" style="font-size:36px">Bạn đã<br>bắt đầu<br>rồi!</div></div>')
card('endL', 70, 70, 380, '<div class="lab">HẸN GẶP Ở</div><div class="big" style="font-size:38px">Bước 2<br><span style="color:#D9643A">Lập lộ trình</span></div>')
js("""OUT(['#cc','#today','#hO','#lst','#ttlS'],216.5,{y:-16});
mapTo(1140,1,216.5,.8);
faceJump('hideL',216.6);face('full',216.65);
IN('#endR',218.0,{x:30,y:0});
IN('#endL',221.0,{x:-30,y:0});""")

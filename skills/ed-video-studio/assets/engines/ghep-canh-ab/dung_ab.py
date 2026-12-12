"""Dựng video ghép cảnh thực tế A-roll + B-roll tròn (chuẩn ED 1.8).

Cách chạy:  python dung_ab.py <thu-muc-du-an> <cau-hinh.json>
Mọi đường dẫn trong cấu hình tính từ thư mục dự án. Xem README.md và mau-bua-an-5-sao.json.
Chuẩn hình: references/ghep-canh-thuc-te.md (khối tròn 600px mở từ tâm, bước bay lên thành chấm,
nhãn trái vàng đồng, nền chuyển tối, phụ đề tự ngắt 2 dòng, cảnh kết sáng không phủ đen).
"""
import json, os, subprocess, sys
from pathlib import Path

W, H = 1920, 1080
GOLD = '0xF2C14E'


def dur(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', f], stdin=subprocess.DEVNULL))


def tim_font(goi_y):
    """Tìm DINRoundOT Bold: đường dẫn trong cấu hình, font của Series Kit, font trong máy."""
    skill = Path(__file__).resolve().parents[2]
    ung_vien = [goi_y] if goi_y else []
    ung_vien += [str(skill / 'series-kits/th-default/fonts/DINROUNDOT-BOLD.otf'),
                 str(Path.home() / 'Library/Fonts/DINROUNDOT-BOLD.otf'),
                 '/Library/Fonts/DINROUNDOT-BOLD.otf',
                 str(Path(os.environ.get('LOCALAPPDATA', '')) / 'Microsoft/Windows/Fonts/DINROUNDOT-BOLD.otf'),
                 'C:/Windows/Fonts/DINROUNDOT-BOLD.otf']
    for f in ung_vien:
        if f and Path(f).is_file():
            return f
    sys.exit('Không thấy font DINRoundOT Bold. Ghi đường dẫn font vào "font" trong cấu hình.')


def esc(s):
    return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", '\u2019').replace(',', '\\,')


def esc_path(p):
    return p.replace('\\', '/').replace(':', '\\:')


def alpha(s, e, f=0.3):
    return (f"if(lt(t,{s}),0,if(lt(t,{s+f}),(t-{s})/{f},"
            f"if(lt(t,{e-f}),1,if(lt(t,{e}),({e}-t)/{f},0))))")


def ngat_dong(txt, gioi_han=52):
    """Câu dài thì ngắt 2 dòng ở dấu phẩy gần giữa, không có thì ở khoảng trắng gần giữa."""
    if len(txt) <= gioi_han:
        return [txt]
    h = len(txt) / 2
    cs = [i for i, c in enumerate(txt) if c == ',' and abs(i - h) < len(txt) * 0.22]
    cs = cs or [i - 1 for i, c in enumerate(txt) if c == ' ']
    m = min(cs, key=lambda i: abs(i - h))
    return [txt[:m + 1].strip(), txt[m + 1:].strip()]


def tao_gradient(path):
    if Path(path).is_file():
        return
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i',
                    f'color=black:s={W}x{H}:d=1,format=rgba', '-vf',
                    "geq=r=0:g=0:b=0:a='255*max(0.78*pow(clip(1-X/1150,0,1),1.4),"
                    "0.85*pow(clip((Y-760)/320,0,1),1.2))'", '-frames:v', '1', path], check=True)


def main():
    du_an, cau_hinh = sys.argv[1], sys.argv[2]
    os.chdir(du_an)
    C = json.load(open(cau_hinh, encoding='utf-8'))
    B = tim_font(C.get('font'))
    FB = esc_path(B)
    tao_gradient(C.get('gradient', 'ab/gradient.png'))

    # --- lịch thời gian theo giọng thật ---
    lines = [l.rstrip('\n').split('|', 1) for l in open(C['script'], encoding='utf-8') if l.strip()]
    t, gap, segs = C.get('start', 0.6), C.get('gap', 0.35), []
    for n, txt in lines:
        d = dur(f"{C['voice_dir']}/{n}.mp3")
        segs.append((t, t + d, n, txt.strip()))
        t += d + gap
    total = float(C.get('total') or round(t + 3.0, 2))
    if t - gap > total - 1.5:
        print(f'CẢNH BÁO: lời đọc kết thúc ở {t-gap:.2f}s, quá sát tổng {total}s. Tăng "total".')
    print('tong', total)

    cfg = C['lines']
    buoc = [n for n, _ in lines if cfg.get(n, {}).get('step')]
    D = C.get('circle', 600); BX, BY = C.get('circle_x', 1080), C.get('circle_y', 195)
    d, GAP, DY = C.get('dot', 120), C.get('dot_gap', 80), C.get('dot_y', 34)
    DX0 = (W - (len(buoc) * d + (len(buoc) - 1) * GAP)) // 2

    inputs = ['-stream_loop', '-1', '-i', C['aroll'], '-loop', '1', '-i', C.get('gradient', 'ab/gradient.png')]
    for n, _ in lines:
        inputs += ['-i', f"{C['voice_dir']}/{n}.mp3"]
    inputs += ['-i', C['end_clip']]
    idx = 3 + len(lines)
    fc = []
    s_end = segs[-1][0]

    # A-roll: zoom chậm, tối nhẹ, nền chuyển tối
    fc.append(f"[0:v]trim=0:{total},setpts=PTS-STARTPTS,scale=2112:1188,"
              f"crop={W}:{H}:x='96+60*sin(t/{total}*3.14)':y='54',eq=brightness=-0.06:saturation=1.05[a00]")
    fc.append("[a00][1:v]overlay=0:0:shortest=1,format=yuv420p[ag]")
    # cảnh kết toàn khung, không làm tối
    fs = s_end - 0.25
    fc.append(f"[{2+len(lines)}:v]tpad=stop_mode=clone:stop_duration=3,trim=0:{total-fs+0.1},"
              f"setpts=PTS-STARTPTS,scale={W}:{H},format=yuva420p,fade=t=in:st=0:d=0.45:alpha=1,setpts=PTS+{fs}/TB[fd]")
    fc.append(f"[ag][fd]overlay=0:0:eof_action=pass:enable='gte(t,{fs})',format=yuv420p[a0]")

    # B-roll tròn
    cur, k, docks = 'a0', 0, []
    R = D / 2 - 2; dd = "hypot(X-W/2,Y-H/2)"
    for s, e, n, txt in segs:
        files = cfg.get(n, {}).get('broll')
        if not files:
            continue
        Lc = e - s + 0.5
        for f in files:
            inputs += ['-i', f]
        parts = ''.join(f'[{idx+i}:v]' for i in range(len(files))); idx += len(files)
        st = s - 0.15
        step = n in buoc
        if step:
            rr = f"({R}*(1-pow(1-clip(T/0.45,0,1),3)))"
        else:
            rr = f"({R}*min(1-pow(1-clip(T/0.45,0,1),3),1-pow(1-clip(({Lc}-T)/0.35,0,1),3)))"
        ring = f"between({dd},{rr}-8,{rr})"
        chain = (f"{parts}concat=n={len(files)}:v=1:a=0,trim=0:{Lc},setpts=PTS-STARTPTS,crop=ih:ih,"
                 f"scale={D}:{D},format=rgba,geq=r='if({ring},255,r(X,Y))':g='if({ring},255,g(X,Y))':"
                 f"b='if({ring},255,b(X,Y))':a='255*clip(({rr}-{dd})/1.5,0,1)'")
        if step:
            i = buoc.index(n); dx = DX0 + i * (d + GAP)
            ad = Lc - 0.3
            E = f"(1-pow(1-clip((t-{ad})/0.65,0,1),3))"
            chain += (f",tpad=stop_mode=clone:stop_duration={total-st-Lc+1},"
                      f"scale=w='2*trunc(({D}+({d}-{D})*{E})/2)':h='2*trunc(({D}+({d}-{D})*{E})/2)':eval=frame,"
                      f"setpts=PTS+{st}/TB[b{k}]")
            Et = f"(1-pow(1-clip((t-{st+ad})/0.65,0,1),3))"
            fc.append(chain)
            fc.append(f"[{cur}][b{k}]overlay=x='{BX}+({dx}-{BX})*{Et}':y='{BY}+({DY}-{BY})*{Et}':"
                      f"eof_action=pass:enable='gte(t,{st})'[o{k}]")
            docks.append((dx, st + ad + 0.55, cfg[n]['label'][1]))
        else:
            fc.append(chain + f",setpts=PTS+{st}/TB[b{k}]")
            fc.append(f"[{cur}][b{k}]overlay=x={BX}:y={BY}:eof_action=pass:enable='between(t,{st},{st+Lc})'[o{k}]")
        cur = f'o{k}'; k += 1

    # chữ
    dt = []
    vien = "borderw=3:bordercolor=black@0.55:shadowcolor=black@0.6:shadowx=2:shadowy=3"
    for s, e, n, txt in segs:
        lab = cfg.get(n, {}).get('label')
        if lab:
            dt.append(f"drawbox=x=96:y=335:w=8:h=170:color={GOLD}:t=fill:enable='between(t,{s},{e})'")
            dt.append(f"drawtext=fontfile='{FB}':text='{esc(lab[0])}':fontsize=64:fontcolor={GOLD}:x=126:y=335:"
                      f"alpha='{alpha(s, e+0.2)}':{vien}")
            dt.append(f"drawtext=fontfile='{FB}':text='{esc(lab[1])}':fontsize=66:fontcolor=white:x=126:y=425:"
                      f"alpha='{alpha(s+0.1, e+0.2)}':{vien}")
        cuoi = n == segs[-1][2]
        rows = ngat_dong(txt)
        top = H - 60 - len(rows) * 52
        if not cuoi:
            dt.append(f"drawbox=x=0:y={top-22}:w=iw:h={H-top+22}:color=black@0.35:t=fill:enable='between(t,{s},{e})'")
        for j, row in enumerate(rows):
            dt.append(f"drawtext=fontfile='{FB}':text='{esc(row)}':fontsize=40:fontcolor=white:"
                      f"borderw={4 if cuoi else 2}:bordercolor=black@{0.85 if cuoi else 0.7}:"
                      f"shadowcolor=black@0.5:shadowx=2:shadowy=3:x=(w-tw)/2:y={top+j*52}:alpha='{alpha(s, e, 0.15)}'")
    for dx, t0, lab in docks:
        dt.append(f"drawtext=fontfile='{FB}':text='{esc(lab)}':fontsize=21:fontcolor=white:borderw=3:"
                  f"bordercolor=black@0.75:x={dx}+{d/2}-tw/2:y={DY+d+10}:alpha='{alpha(t0, total+1)}'")
    if C.get('end_title'):
        dt.append(f"drawtext=fontfile='{FB}':text='{esc(C['end_title'])}':fontsize=84:fontcolor=white:x=(w-tw)/2:y=440:"
                  f"alpha='{alpha(s_end, total+1)}':borderw=4:bordercolor={C.get('end_border', '0x1F3A2A')}@0.75:"
                  f"shadowcolor=black@0.5:shadowx=3:shadowy=4")
    fc.append(f"[{cur}]" + ','.join(dt) + ",fade=t=in:st=0:d=0.4[v]")

    # âm thanh: đặt từng câu vào mốc, chuẩn hóa -16 LUFS
    amix = ''.join(f"[{i+2}:a]adelay={int(segs[i][0]*1000)}|{int(segs[i][0]*1000)},apad[x{i}];" for i in range(len(segs)))
    fc.append(amix + ''.join(f'[x{i}]' for i in range(len(segs))) +
              f"amix=inputs={len(segs)}:normalize=0,atrim=0:{total},loudnorm=I=-16:TP=-1.5[aout]")

    Path('ab').mkdir(exist_ok=True)
    Path('ab/loc.txt').write_text(';\n'.join(fc), encoding='utf-8')
    cmd = (['ffmpeg', '-nostdin', '-v', 'error', '-y'] + inputs +
           ['-filter_complex_script', 'ab/loc.txt', '-map', '[v]', '-map', '[aout]', '-t', str(total),
            '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-r', '30', '-c:a', 'aac', '-b:a', '192k',
            '-movflags', '+faststart', C['out']])
    subprocess.run(cmd, check=True)
    print('xong', C['out'])


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""Ký hiệu dùng chung cho mọi video: mũi tên, khoanh, gạch chân, đúng, sai...
  python3 ky_hieu.py                                  tạo lại ky-hieu.html (bảng xem)
  python3 ky_hieu.py mui-ten-cong ve-tay "#2F5D9F"    in ra SVG để dán vào cảnh
Kiểu nét: gon | ve-tay | khoi. Mỗi video chỉ dùng một kiểu. Nét có pathLength=1 để vẽ dần bằng stroke-dashoffset 1 -> 0."""
import sys
from pathlib import Path
# mã: (tên, dùng khi, các nét)
KY = {
 "mui-ten-thang": ("Mũi tên thẳng", "Sang bước sau", ["M16 60H140", "M112 32L140 60L112 88"]),
 "mui-ten-cong": ("Mũi tên cong", "Chỉ vào một chỗ", ["M20 94C36 34 92 18 134 60", "M136 24L134 60L98 60"]),
 "mui-ten-hai-chieu": ("Hai chiều", "Trao đổi, so sánh", ["M20 60H140", "M46 34L20 60L46 86", "M114 34L140 60L114 86"]),
 "vong-lap": ("Vòng lặp", "Làm lại, cải tiến", ["M118 38A45 45 0 1 0 125 66", "M122 8L119 39L88 36"]),
 "khoanh": ("Khoanh", "Nhìn vào đây", ["M92 16C40 8 12 34 13 62C15 94 58 108 96 102C136 95 152 68 142 44C132 22 98 14 62 22"]),
 "gach-chan": ("Gạch chân", "Từ khóa", ["M14 62C54 54 104 54 146 60", "M36 82C70 76 98 76 124 80"]),
 "gach-bo": ("Gạch bỏ", "Không làm nữa", ["M12 74C54 62 104 54 148 46"]),
 "khung-goc": ("Khung ngắm", "Vùng cần xem", ["M20 44V18H50", "M110 18H140V44", "M140 76V102H110", "M50 102H20V76"]),
 "dung": ("Đúng", "Xong, nên làm", ["M36 62L68 92L126 28"]),
 "sai": ("Sai", "Tránh, chưa đạt", ["M50 30L110 90", "M110 30L50 90"]),
 "hoi": ("Hỏi", "Câu hỏi, chưa rõ", ["M54 40C54 10 106 10 106 40C106 60 80 58 80 80", "M80 102V102.5"]),
 "luu-y": ("Lưu ý", "Cần cẩn thận", ["M80 16V74", "M80 100V100.5"]),
 "gom-nhom": ("Gom nhóm", "Nhiều ý thành một", ["M52 12C82 12 70 32 70 44C70 56 80 60 96 60C80 60 70 64 70 76C70 88 82 108 52 108"]),
 "dong-chu-thich": ("Dòng chú thích", "Gọi tên một phần", ["M26 92V92.5", "M26 92L66 38H142"]),
 "cong": ("Cộng", "Thêm vào", ["M80 24V96", "M44 60H116"]),
 "con-tro": ("Con trỏ", "Bấm vào đây", ["M58 18L112 68L86 70L100 98L86 104L74 76L58 92Z"]),
}
KIEU = {"gon": ("Gọn", 7), "ve-tay": ("Vẽ tay", 6), "khoi": ("Khối", 15)}
LOC = '<filter id="tay" filterUnits="userSpaceOnUse" x="-6" y="-6" width="172" height="132" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".016" numOctaves="1" seed="7"/><feDisplacementMap in="SourceGraphic" scale="26" xChannelSelector="R" yChannelSelector="G"/></filter>'
def svg(ma, kieu="gon", mau="currentColor", loc=True):
    dac = ' fill="currentColor"' if ma == "con-tro" and kieu == "khoi" else ""   # con trỏ kiểu khối tô đặc
    dac = dac.replace("currentColor", mau)
    net = "".join(f'<path pathLength="1" d="{d}"{dac}/>' for d in KY[ma][2])
    f = ' filter="url(#tay)"' if kieu == "ve-tay" else ""
    return (f'<svg viewBox="-6 -6 172 132" xmlns="http://www.w3.org/2000/svg">{LOC if f and loc else ""}'
            f'<g fill="none" stroke="{mau}" stroke-width="{KIEU[kieu][1]}" stroke-linecap="round" stroke-linejoin="round"{f}>{net}</g></svg>')
def bang():
    o = ["""<!DOCTYPE html><html lang=vi><meta charset=utf-8><title>Ký hiệu dùng chung</title><style>body{margin:0;width:1640px;box-sizing:border-box;padding:28px 34px;background:#F7F0E2;color:#27364A;font:17px/1.35 "DINRoundOT",system-ui,Arial,sans-serif}h1{margin:0 0 4px;font-size:30px}p{margin:0 0 20px}main{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}section{background:#fff;border-radius:18px;padding:14px 16px}b{font-size:20px}span{display:block;opacity:.75}.r{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:8px;text-align:center;font-size:14px}.r div:nth-child(1){color:#2F5D9F}.r div:nth-child(2){color:#27364A}.r div:nth-child(3){color:#B88A2D}svg{width:100%;height:84px}
@keyframes ve{0%{stroke-dashoffset:1;opacity:0}1%{opacity:1}100%{stroke-dashoffset:0}}section:hover path{stroke-dasharray:1;animation:ve .6s cubic-bezier(.2,.7,.2,1) both}</style><h1>Ký hiệu dùng chung cho mọi video</h1><p>Mỗi video chọn một kiểu nét: Gọn, Vẽ tay hoặc Khối. Màu theo phong cách của video. Rê chuột vào ô để xem nét vẽ dần.</p><svg style="position:absolute;width:0;height:0">""" + LOC + "</svg><main>"]
    for ma, (ten, khi, _) in KY.items():
        o.append(f"<section><b>{ten}</b><span>{khi}</span><div class=r>" + "".join(f"<div>{svg(ma, k, loc=False)}{t}</div>" for k, (t, _) in KIEU.items()) + "</div></section>")
    return "".join(o) + "</main></html>"
if __name__ == "__main__":
    if len(sys.argv) > 1:
        ma, kieu = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "gon")
        if ma not in KY or kieu not in KIEU:
            sys.exit("Ký hiệu: " + ", ".join(KY) + "\nKiểu: " + ", ".join(KIEU))
        print(svg(ma, kieu, sys.argv[3] if len(sys.argv) > 3 else "currentColor"))
    else:
        p = Path(__file__).with_name("ky-hieu.html"); p.write_text(bang(), encoding="utf-8"); print("Đã tạo", p)

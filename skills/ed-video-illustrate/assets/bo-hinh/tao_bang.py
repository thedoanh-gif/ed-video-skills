# -*- coding: utf-8 -*-
"""Tạo bang-bo-hinh.html: mỗi hàng một bộ hình, cùng sáu ý, để chọn bộ cho video.
Ảnh là bản xem trước tải thẳng từ Icons8 (cần mạng, có thể có dấu chìm). Chỉ để chọn, không đưa vào video.
Thêm bộ: thêm một mục vào BO. Chạy: python3 tao_bang.py [nơi lưu.html]"""
import html, sys
from pathlib import Path
C = "https://ouch-prod-var-cdn.icons8.com/%s/illustrations/previews/%s.webp"
Y = ["Họp", "Đào tạo", "Danh sách việc", "Lịch", "Trò chuyện", "Phát triển"]
BO = [
 ("3d-fluency", "3D Fluency", "Vật 3D bóng, nhiều màu", 2230, [5, 10, 1, 11, 24, 12],
  ["vn/Rb8wCH4O0ZLe0hws", "zy/iYP-cuR13ErBPNdj", "xe/esYR9M2XGK71bP7J", "nm/PDwLt4Z5aBoYPvgE", "gx/T0yUIiM0ijwXfMfD", "od/QS5nkdRgVEDjRZbv"]),
 ("3d-casual-life", "3D Casual life", "Người và vật 3D đời thường", 2653, [49, 20, 2, 13, 46, 24],
  ["qn/SoiF7JLypc61xiap", "lp/zpZVJFAYhJunvs6m", "wl/LMwHhv4bx2qFl75B", "vc/A8o1OHHEWJfaPDMH", "pj/s3ReS6TbCJqpRdmz", "qd/qLR0b_jkLNyYxqM4"]),
 ("3d-business", "3D Business", "Người 3D công sở", 1497, [38, 4, 18, 0, 23, 28],
  ["ed/T8Xxa9XfPCOH0FYh", "rp/iOA2TbrOMFd2uzEj", "kt/ZML-BShzcXIM8UHo", "", "yl/J1qoLW0fd-Oim-WN", "mh/E1vsr7qTDa_c81FW"]),
 ("techny", "Techny", "Khối phẳng, thiên về công nghệ", 502, [2, 2, 2, 8, 11, 9],
  ["fd/SC4P9tVTfLjx8bGL", "dr/M6TZrcyJF59NuAql", "ul/e5L8ZbkZhlVnCNlM", "yb/LCOqsErXD--ltnf-", "ix/bVRqLYh1uWk2sZYN", "lg/p3EWvAQkIB9YAID3"]),
 ("bubble-gum", "Bubble gum", "Phẳng, vui, người và vật", 909, [8, 4, 0, 7, 9, 13],
  ["xq/8zhld2dzAsxwS-me", "io/hGpTUg6g9OuCMmf9", "", "ns/PIcdxa2pxk6zraYU", "ma/JFN8VoFMC9HGT-ZK", "ws/RFHuYNzAziccybAI"]),
 ("clip", "Clip", "Phẳng, cảnh có nền", 2152, [26, 12, 8, 14, 41, 22],
  ["ig/bMfh5nDbdd9fKwbZ", "bn/0i-cXDBcLuiGr2L1", "wi/IRdy450I3yiWLWQs", "pj/1K6Sg4VfrUBmSlLW", "aq/Di7J1wLqwWDB4UpA", "oy/dg0uuQIFdblAyCrt"]),
]
CSS = """body{margin:0;background:#fff;color:#1F2433;font:16px/1.45 "DINRoundOT","Segoe UI",system-ui,Arial,sans-serif;padding:26px 32px}h1{font-size:26px;margin:0 0 4px}p{margin:0 0 18px;color:#5B6F8A}
table{border-collapse:collapse;width:100%;table-layout:fixed}th{font-size:15px;text-align:center;padding:8px;color:#5B6F8A}th:first-child{width:190px}td{border-top:1px solid #D5E3F0;text-align:center;padding:10px;vertical-align:middle}
td:first-child{text-align:left}td:first-child b{font-size:19px;display:block}td:first-child span{color:#5B6F8A;font-size:14px;display:block}img{width:100%;height:150px;object-fit:contain}small{color:#5B6F8A}.x{color:#B4543A}"""
def bang():
    o = [f"<!DOCTYPE html><html lang=vi><meta charset=utf-8><title>Chọn bộ hình</title><style>{CSS}</style><h1>Chọn bộ hình cho video</h1><p>Mỗi hàng một bộ, cùng sáu ý. Số dưới hình là số kết quả tìm được (26/12/2026). Ảnh là kết quả đầu tiên, nên có chỗ sai nghĩa. Có dấu chìm vì là bản xem trước.</p><table><tr><th>Bộ</th>" + "".join(f"<th>{y}</th>" for y in Y) + "</tr>"]
    for ma, ten, ta, n, so, anh in BO:
        o.append(f"<tr><td><b>{html.escape(ten)}</b><span>{html.escape(ta)}</span><span>{n} hình · mã {ma}</span></td>")
        for s, a in zip(so, anh):
            o.append(f"<td><img src='{C % tuple(a.split('/'))}'><small>{s}</small></td>" if a else "<td class=x>không có</td>")
        o.append("</tr>")
    return "".join(o) + "</table></html>"
if __name__ == "__main__":
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("bang-bo-hinh.html")
    p.write_text(bang(), encoding="utf-8"); print("Đã tạo", p)

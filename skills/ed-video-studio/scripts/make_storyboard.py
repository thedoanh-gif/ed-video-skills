# -*- coding: utf-8 -*-
"""Gộp shot-list.md và ảnh từng cảnh thành MỘT file storyboard.html đầy đủ để người duyệt xem.

  py -3 make_storyboard.py <thu-muc-du-an>                 đọc shot-list.md + storyboard/<id>.png|jpg
  py -3 make_storyboard.py <thu-muc-du-an> --out x.html    đổi tên file ra
  py -3 make_storyboard.py <thu-muc-du-an> --tieu-de "Tên video"

File HTML đứng một mình (ảnh nhúng sẵn), mở bằng trình duyệt, không cần mạng. Cảnh chưa có ảnh vẫn hiện, ghi "chưa có ảnh".
"""
import argparse, base64, html, io, re, sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

SKIP_HEADINGS = ("việc người dùng", "góp ý")
# tên cột (không dấu cách, chữ thường) -> nhãn hiển thị; thứ tự hiển thị trong thẻ
FIELDS = [("lời", "Lời đọc"), ("trên màn hình", "Trên màn hình"), ("motion", "Chuyển động"),
          ("khung", "Khung"), ("loại cảnh", "Loại cảnh"), ("biến", "Biến"), ("âm thanh", "Âm thanh"), ("asset", "Asset")]


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse(md):
    title, meta, chapters, cur, header, started = "Storyboard", [], [], None, None, False
    for raw in md.replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        if line.startswith("# "):
            title = re.sub(r"^SHOT LIST:\s*", "", line[2:].strip(), flags=re.I) or title
        elif line.startswith("## "):
            started = True
            name = line[3:].strip()
            if name.lower().startswith(SKIP_HEADINGS):
                cur, header = None, None
            else:
                cur = {"name": name, "shots": []}
                chapters.append(cur)
                header = None
        elif line.startswith("|") and cur is not None:
            c = cells(line)
            if all(re.fullmatch(r":?-{2,}:?", x) for x in c if x):
                continue
            if header is None:
                header = [x.lower() for x in c]
            else:
                row = dict(zip(header, c))
                if row.get("id"):
                    cur["shots"].append(row)
        elif line and not started and not line.startswith("#") and not line.startswith("|"):
            meta.append(line)
    return title, meta, [c for c in chapters if c["shots"]]


def find(row, key):
    for k, v in row.items():
        if k == key or k.startswith(key):
            return v
    return ""


def timing(row):
    for k, v in row.items():
        if k.startswith("start"):
            return v
    return ""


def image_uri(root, sid):
    for d in ("storyboard", "styleframes", "."):
        for ext in ("png", "jpg", "jpeg", "webp"):
            p = root / d / f"{sid}.{ext}"
            if p.is_file():
                data = p.read_bytes()
                mime = "image/" + ("jpeg" if ext in ("jpg", "jpeg") else ext)
                try:                                  # thu nhỏ để file nhẹ (cần Pillow; không có thì giữ nguyên)
                    from PIL import Image
                    im = Image.open(io.BytesIO(data)).convert("RGB")
                    im.thumbnail((1280, 720))
                    buf = io.BytesIO(); im.save(buf, "JPEG", quality=82)
                    data, mime = buf.getvalue(), "image/jpeg"
                except Exception:
                    pass
                return f"data:{mime};base64," + base64.b64encode(data).decode()
    return None


CSS = """
:root{--navy:#00377B;--gold:#7C5C27;--sky:#EAF5FC;--line:#D5E3F0;--ink2:#5B6F8A}
*{box-sizing:border-box}body{margin:0;background:#F7FAFD;color:var(--navy);font:16px/1.55 "DINRoundOT","Segoe UI",system-ui,Arial,sans-serif}
header{background:var(--navy);color:#fff;padding:28px 6vw}header h1{margin:0 0 6px;font-size:28px}header p{margin:2px 0;color:#CFE6F7}
nav{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:10px 6vw;display:flex;gap:10px;flex-wrap:wrap}
nav a{color:var(--navy);text-decoration:none;border:1px solid var(--line);border-radius:99px;padding:4px 14px;font-size:14px}nav a:hover{background:var(--sky)}
main{padding:12px 6vw 48px}.guide{background:#fff;border:2px solid #88CCF0;border-radius:16px;padding:14px 20px;margin:22px 0}
.guide b{color:var(--gold)}.guide ol{margin:6px 0 0;padding-left:22px}
h2{margin:34px 0 14px;font-size:22px;border-left:6px solid var(--gold);padding-left:12px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 10px 26px rgba(0,55,123,.10);break-inside:avoid}
.card img,.noimg{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:var(--sky)}
.noimg{display:flex;align-items:center;justify-content:center;color:var(--ink2);font-size:15px}
.top{display:flex;justify-content:space-between;align-items:center;padding:10px 16px 0}.id{font-weight:700;font-size:18px}.time{color:var(--ink2);font-size:14px}
dl{margin:0;padding:6px 16px 14px;display:grid;grid-template-columns:110px 1fr;gap:4px 12px;font-size:15px}
dt{color:var(--gold);font-weight:700}dd{margin:0;overflow-wrap:anywhere}
footer{padding:20px 6vw;color:var(--ink2);font-size:13px}
@media print{nav{display:none}.card{box-shadow:none}.grid{grid-template-columns:1fr 1fr}}
"""


def build(root, title, out):
    md = (root / "shot-list.md").read_text(encoding="utf-8-sig")
    t, meta, chapters = parse(md)
    title = title or t
    total = sum(len(c["shots"]) for c in chapters)
    noimg = 0
    parts = [f"<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Storyboard · {html.escape(title)}</title><style>{CSS}</style></head><body>",
             f"<header><h1>Storyboard · {html.escape(title)}</h1><p>{len(chapters)} chương · {total} cảnh</p>"
             + "".join(f"<p>{html.escape(m)}</p>" for m in meta[:3]) + "</header>",
             "<nav>" + "".join(f"<a href='#c{i}'>{html.escape(c['name'])}</a>" for i, c in enumerate(chapters, 1)) + "</nav><main>",
             "<div class='guide'><b>Xem kỹ giúp trước khi dựng thật</b>, vì sửa ở đây rẻ hơn nhiều so với sửa sau. Soát: <ol>"
             "<li>Mỗi cảnh có đúng ý lời đọc không?</li><li>Chữ trên màn hình đúng, đủ, không thừa?</li><li>Số ý và thứ tự đã hợp lý chưa?</li>"
             "<li>Có cảnh nào thiếu, thừa hoặc lặp khung không?</li><li>Số liệu, tên riêng, tên chương trình đã đúng chưa?</li></ol>"
             "Cảnh cần sửa: ghi mã cảnh (ví dụ <b>c02-s05</b>) và nói sửa gì.</div>"]
    for i, c in enumerate(chapters, 1):
        parts.append(f"<h2 id='c{i}'>{html.escape(c['name'])}</h2><div class='grid'>")
        for row in c["shots"]:
            sid = row["id"]
            uri = image_uri(root, sid)
            if uri is None:
                noimg += 1
            img = f"<img src='{uri}' alt='{html.escape(sid)}'>" if uri else "<div class='noimg'>chưa có ảnh</div>"
            dl = "".join(f"<dt>{lab}</dt><dd>{html.escape(find(row, key))}</dd>" for key, lab in FIELDS if find(row, key) not in ("", "—"))
            parts.append(f"<article class='card'>{img}<div class='top'><span class='id'>{html.escape(sid)}</span><span class='time'>{html.escape(timing(row))}</span></div><dl>{dl}</dl></article>")
        parts.append("</div>")
    parts.append(f"</main><footer>Tạo từ shot-list.md bằng make_storyboard.py. {noimg} cảnh chưa có ảnh.</footer></body></html>")
    out.write_text("".join(parts), encoding="utf-8")
    return len(chapters), total, noimg


def main():
    ap = argparse.ArgumentParser(description="Tạo storyboard.html từ shot-list.md")
    ap.add_argument("project", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--tieu-de", default="")
    a = ap.parse_args()
    root = a.project.resolve()
    if not (root / "shot-list.md").is_file():
        sys.exit(f"Không thấy {root / 'shot-list.md'}")
    out = a.out or root / "storyboard.html"
    ch, n, miss = build(root, a.tieu_de, out)
    print(f"Đã tạo {out}: {ch} chương, {n} cảnh, {miss} cảnh chưa có ảnh.")


if __name__ == "__main__":
    main()

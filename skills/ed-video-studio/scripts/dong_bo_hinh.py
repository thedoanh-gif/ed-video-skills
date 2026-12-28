# -*- coding: utf-8 -*-
"""Đồng bộ hình minh họa nét đen: đưa về một màu mực, cắt lề, tính cỡ đặt để nét dày bằng nhau.

  python3 dong_bo_hinh.py <thư mục png> [nét px, mặc định 6] [màu mực, mặc định 1F2433]

Ghi hình mới vào <thư mục>-dong-bo/, giữ nguyên hình gốc. Cần Pillow, numpy. Chỉ hợp với hình nét đen, nền trong.
"""
import glob, os, sys
import numpy as np
from PIL import Image

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
if len(sys.argv) < 2:
    sys.exit(__doc__)
src = os.path.normpath(sys.argv[1])
net = float(sys.argv[2]) if len(sys.argv) > 2 else 6.0
mau = (sys.argv[3] if len(sys.argv) > 3 else "1F2433").lstrip("#")
ink = np.array([int(mau[i:i + 2], 16) for i in (0, 2, 4)], float)
out = src + "-dong-bo"
os.makedirs(out, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, "*.png"))):
    a = np.array(Image.open(f).convert("RGBA")).astype(float)
    ten = os.path.basename(f)
    rgb, al = a[..., :3], a[..., 3]
    thay = al > 128
    if thay.any() and ((rgb.max(2) - rgb.min(2))[thay] > 40).mean() > .05:
        print(f"{ten}: hình nhiều màu, bỏ qua")
        continue
    dark = thay & (rgb.sum(2) < 200)
    r = []
    for m in (dark, dark.T):                      # nét = độ dài đoạn đen hay gặp nhất
        for row in m:
            d = np.diff(np.r_[0, row.astype(int), 0])
            r += list(np.where(d == -1)[0] - np.where(d == 1)[0])
    r = np.array([x for x in r if 1 < x < 40], int)
    if not len(r):
        print(f"{ten}: không thấy nét đen, bỏ qua")
        continue
    t = int(np.bincount(r).argmax())
    ys, xs = np.where(al > 20)
    a[..., :3] = ink + (255 - ink) * rgb / 255
    b = Image.fromarray(a.astype("uint8")).crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))
    b.save(os.path.join(out, ten))
    k = net / t
    print(f"{ten}: nét gốc {t}px, đặt cao {b.size[1] * k:.0f}px, rộng {b.size[0] * k:.0f}px" + (" (phóng hơn 1,5 lần, nên lấy bản lớn hoặc SVG)" if k > 1.5 else ""))

"""Cắt các cảnh đã chọn thành clip 1920×1080, 30 fps, không tiếng (chuẩn ED 1.8).

Cách chạy:  python cat_canh.py <video-goc.mp4> <danh-sach.txt> <thu-muc-ra>
Mỗi dòng danh sách:  ten  giay-dau  giay-cuoi  [cham]
  cham  = hệ số làm chậm (2 = chậm 2 lần). Nguồn 60 fps chậm 2× vẫn mượt; chậm hơn 2× thì tự nội suy khung.
  Dòng bắt đầu bằng # là ghi chú.
Nối nhiều clip thành A-roll:  python cat_canh.py --noi <ra.mp4> <clip1.mp4> <clip2.mp4> ...
Nhớ cắt lùi vào trong cảnh 0,1–0,15 giây mỗi đầu để tránh khung chuyển cảnh.
"""
import subprocess, sys, tempfile
from pathlib import Path


def ff(*a):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)


def noi(ra, clips):
    with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False, encoding='utf-8') as f:
        for c in clips:
            f.write(f"file '{Path(c).resolve().as_posix()}'\n")
    ff('-f', 'concat', '-safe', '0', '-i', f.name, '-c', 'copy', ra)
    print('đã nối', ra)


def main():
    if sys.argv[1] == '--noi':
        return noi(sys.argv[2], sys.argv[3:])
    src, ds, ra = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    ra.mkdir(parents=True, exist_ok=True)
    for dong in open(ds, encoding='utf-8'):
        p = dong.split()
        if not p or p[0].startswith('#'):
            continue
        ten, a, b = p[0], p[1], p[2]
        cham = float(p[3]) if len(p) > 3 else 1.0
        vf = 'fps=30'
        if cham > 2.01:
            vf = f'minterpolate=fps={int(30*cham)}:mi_mode=blend,setpts={cham}*PTS,fps=30'
        elif cham > 1.0:
            vf = f'setpts={cham}*PTS,fps=30'
        ff('-ss', a, '-to', b, '-i', src, '-an', '-vf', f'{vf},scale=1920:1080,format=yuv420p',
           '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', str(ra / f'{ten}.mp4'))
        print('cắt', ten)


if __name__ == '__main__':
    main()

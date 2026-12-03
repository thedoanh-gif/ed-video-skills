#!/usr/bin/env python3
"""Cắt đoạn thừa trong file quay mà KHÔNG rơi chữ.

Mốc từ của nhận dạng giọng lệch 0,2–0,4 giây, cắt theo đó dễ cắt vào giữa từ.
Script đo năng lượng tiếng, dời mỗi điểm cắt vào khoảng lặng gần nhất, chừa hơi ngắt,
rồi cắt hình + tiếng (fade 40ms) và chuẩn hóa âm lượng.

Ví dụ:
  python snap_cuts.py source/quay-goc.mov --cuts "65.5-73.6,93.75-102.8" --end 224.6 \
      --out hf/assets/media/face.mp4 --verify
  (--cuts là các đoạn BỎ, giây gốc, ước lượng là được; --end là giây kết thúc giữ lại)
In ra: điểm cắt đã dời, thời lượng mới, hàm M(t) đổi giây gốc → giây video sau cắt.
--verify: nhận dạng lại ±4 giây quanh mỗi chỗ nối (cần faster-whisper) để soát mất chữ.
--dry: chỉ in điểm cắt đề xuất, không xuất file.
"""
import argparse, subprocess, sys, json
import numpy as np

SR = 16000; HOP = 160  # 10 ms

def load_db(src):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    n = len(a) // HOP
    rms = np.sqrt((a[:n * HOP].reshape(n, HOP) ** 2).mean(1))
    return 20 * np.log10(rms + 1e-6)

def silences(db, thr, min_len=0.18):
    q = db < thr; out = []; i = 0
    while i < len(q):
        if q[i]:
            j = i
            while j < len(q) and q[j]: j += 1
            if (j - i) / 100 >= min_len: out.append((i / 100, j / 100))
            i = j
        else: i += 1
    return out

def snap(t, sil, side, pad, win=1.2):
    """side='start': điểm bắt đầu bỏ → đặt sau tiếng nói kết thúc + pad. side='end': trước tiếng nói tiếp + pad."""
    best = None
    for a, b in sil:
        if b < t - win or a > t + win: continue
        p = min(a + pad, (a + b) / 2) if side == 'start' else max(b - pad, (a + b) / 2)
        if best is None or abs(p - t) < abs(best - t): best = p
    return best

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src'); ap.add_argument('--cuts', required=True); ap.add_argument('--end', type=float, required=True)
    ap.add_argument('--out'); ap.add_argument('--pad', type=float, default=0.25)
    ap.add_argument('--verify', action='store_true'); ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    db = load_db(a.src)
    thr = max(np.percentile(db, 10) + 6, -45)
    sil = silences(db, thr)
    cuts = []
    for part in a.cuts.split(','):
        s, e = map(float, part.split('-'))
        s2, e2 = snap(s, sil, 'start', a.pad), snap(e, sil, 'end', a.pad)
        flag = ''
        if s2 is None or e2 is None:
            flag = '  !! không thấy khoảng lặng gần đó: nên giữ cả câu hoặc dời điểm cắt'
            s2 = s2 or s; e2 = e2 or e
        print(f'cắt {s:.2f}-{e:.2f}  →  {s2:.2f}-{e2:.2f}{flag}')
        if e2 > s2: cuts.append((round(s2, 2), round(e2, 2)))
    M = lambda t: t - sum(min(b, t) - x for x, b in cuts if t > x)
    D = round(M(a.end), 3)
    print('CUTS =', json.dumps(cuts)); print('Thời lượng mới:', D, 'giây')
    print('def M(t): return t-sum(min(b,t)-a for a,b in CUTS if t>a)')
    if a.dry or not a.out: return
    keep = []; p = 0
    for x, b in cuts: keep.append((p, x)); p = b
    keep.append((p, a.end))
    fc = []
    for i, (s, e) in enumerate(keep):
        fc.append(f'[0:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=30[v{i}]')
        fc.append(f'[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={e-s-0.04}:d=0.04[a{i}]')
    fc.append(''.join(f'[v{i}][a{i}]' for i in range(len(keep))) + f'concat=n={len(keep)}:v=1:a=1[v][a0]')
    fc.append('[a0]highpass=f=80,loudnorm=I=-16:TP=-1.5[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', a.src, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '18', '-g', '15', '-pix_fmt', 'yuv420p', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', a.out], check=True)
    print('Đã xuất', a.out)
    if a.verify:
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            print('Chưa có faster-whisper: bỏ qua --verify'); return
        m = WhisperModel('large-v3', device='cpu', compute_type='int8')
        for x, _ in cuts:
            j = M(x)
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(max(0, j - 4)), '-t', '8', '-i', a.out, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'],
                                 capture_output=True).stdout
            segs, _ = m.transcribe(np.frombuffer(raw, np.float32), language='vi')
            print(f'nối @{j:.2f}s |', ' '.join(s.text.strip() for s in segs))

if __name__ == '__main__':
    main()

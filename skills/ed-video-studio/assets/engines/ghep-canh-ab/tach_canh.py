"""Tách cảnh video gốc và làm bảng ảnh để chọn cảnh sạch (chuẩn ED 1.8).

Cách chạy:  python tach_canh.py <video-goc.mp4> <thu-muc-du-an> [--nguong 0.3]
Kết quả trong <thu-muc-du-an>/khung/:
  canh.txt            mỗi dòng: số  giây-đầu  giây-cuối
  bang-XX.jpg         bảng 6×4, mỗi ô có nhãn "#số đầu-cuối s", khung ở 25% thời lượng cảnh
  bang-XX-sau.jpg     cùng bảng, khung ở 75% (chữ chèn, hiệu ứng hay hiện ở nửa sau cảnh)
Xem CẢ HAI bảng trước khi chọn cảnh: references/ghep-canh-thuc-te.md mục 2.
"""
import re, subprocess, sys
from pathlib import Path


def chay(*a):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)


def font_nhan():
    for f in ['/System/Library/Fonts/Supplemental/Arial Bold.ttf', 'C:/Windows/Fonts/arialbd.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        if Path(f).is_file():
            return f.replace(':', '\\:')
    return None


def main():
    src, du_an = sys.argv[1], Path(sys.argv[2])
    nguong = float(sys.argv[sys.argv.index('--nguong') + 1]) if '--nguong' in sys.argv else 0.3
    out = du_an / 'khung'; out.mkdir(parents=True, exist_ok=True)
    tong = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', src], stdin=subprocess.DEVNULL))
    log = subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', src, '-vf',
                          f"select='gt(scene,{nguong})',showinfo", '-an', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    cat = [float(x) for x in re.findall(r'pts_time:([0-9.]+)', log)]
    moc = [0.0] + cat + [tong]
    canh = [(a, b) for a, b in zip(moc, moc[1:]) if b - a > 0.5]
    with open(out / 'canh.txt', 'w', encoding='utf-8') as f:
        for i, (a, b) in enumerate(canh):
            f.write(f'{i} {a:.3f} {b:.3f}\n')
    font = font_nhan()
    for i, (a, b) in enumerate(canh):
        for hau, p in (('', 0.25), ('-sau', 0.75)):
            nhan = (f",drawbox=x=0:y=0:w=190:h=32:color=red:t=fill,drawtext=fontfile='{font}':"
                    f"text='#{i} {a:.0f}-{b:.0f}s':x=6:y=5:fontsize=22:fontcolor=white") if font else ''
            chay('-ss', f'{a+(b-a)*p:.3f}', '-i', src, '-frames:v', '1',
                 '-vf', f'scale=480:270{nhan}', str(out / f'o{i:03d}{hau}.jpg'))
    for hau in ('', '-sau'):
        for g in range((len(canh) + 23) // 24):
            chay('-start_number', str(g * 24), '-i', str(out / f'o%03d{hau}.jpg'), '-frames:v', '1',
                 '-vf', 'tile=6x4', str(out / f'bang-{g:02d}{hau}.jpg'))
    print(f'{len(canh)} cảnh. Bảng ảnh ở {out}')


if __name__ == '__main__':
    main()

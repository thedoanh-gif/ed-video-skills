# Cắt hình + tiếng tại khoảng lặng thật (đo năng lượng), không rơi chữ
import subprocess,json,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUTS=[(73.05,73.95),(94.05,103.05),(132.45,140.8),(164.3,165.45),(174.65,186.6)]
END=224.6
def M(t): return t-sum(min(b,t)-a for a,b in CUTS if t>a)
D=round(M(END),3)
if __name__=='__main__':
    keep=[];p=0
    for a,b in CUTS: keep.append((p,a)); p=b
    keep.append((p,END))
    fc=[]
    for i,(s,e) in enumerate(keep):
        fc.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,fps=30[v{i}]")
        fc.append(f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={e-s-0.04}:d=0.04[a{i}]")
    n=len(keep)
    fc.append("".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a0]")
    fc.append("[a0]highpass=f=80,loudnorm=I=-16:TP=-1.5[a]")
    out=P+'/hf/assets/media/face-v3.mp4'
    subprocess.run(["ffmpeg","-v","error","-y","-i",P+"/source/quay-goc.mov","-filter_complex",";".join(fc),"-map","[v]","-map","[a]",
      "-c:v","libx264","-crf","18","-g","15","-pix_fmt","yuv420p","-ar","48000","-c:a","aac","-b:a","192k",out],check=True)
    subprocess.run(["ffmpeg","-v","error","-y","-i",P+"/hf/assets/media/theme.wav","-t",str(D),"-af",f"afade=t=in:d=1.5,afade=t=out:st={D-4}:d=4",P+"/hf/assets/media/theme-v3.wav"],check=True)
    print('D',D)

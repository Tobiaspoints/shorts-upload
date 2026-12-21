"""Replace frames where Milo's head vanished with the nearest earlier good frame. usage: repair_flicker.py in.mp4 out.mp4"""
import subprocess,sys,numpy as np
src,dst=sys.argv[1:3]; W,H=1080,1920
b=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','scale=108:192','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True,check=True).stdout
a=np.frombuffer(b,np.uint8).reshape(-1,192,108,3).astype(int); z=a[:,140:170,40:108]
r=((z[...,0]>190)&(z[...,1]<110)&(z[...,2]<95)).sum((1,2)); bad=r<np.median(r)*.6
n=len(r); fs=W*H*3//2
d=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-pix_fmt','yuv420p','-f','rawvideo','-'],stdout=subprocess.PIPE)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','yuv420p','-s',f'{W}x{H}','-r','30','-i','-','-i',src,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',dst],stdin=subprocess.PIPE)
last=None; pend=0
for i in range(n):
    f=d.stdout.read(fs)
    if len(f)<fs: break
    if bad[i]:
        if last is None: pend+=1
        else: e.stdin.write(last)
        continue
    for _ in range(pend): e.stdin.write(f)
    pend=0; last=f; e.stdin.write(f)
e.stdin.close(); e.wait(); print(dst,n,int(bad.sum()))

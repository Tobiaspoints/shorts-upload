import subprocess,sys,numpy as np
from concurrent.futures import ThreadPoolExecutor
import glob,os
# count red cap pixels in Milo zone per frame; a chopped head = sudden loss
def run(f):
    w,h=108,192
    b=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf',f'scale={w}:{h}','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,h,w,3).astype(int)
    z=a[:,140:170,40:108]
    r=((z[...,0]>190)&(z[...,1]<110)&(z[...,2]<95)).sum((1,2))
    bad=[i for i in range(len(r)) if r[i]<np.median(r)*.45]
    return os.path.basename(f),len(a),len(bad),[round(i/30,2) for i in bad[:12]]
with ThreadPoolExecutor(3) as e:
    for x in e.map(run,sorted(sys.argv[1:] or glob.glob('videos/e_*.mp4'))): print(*x)

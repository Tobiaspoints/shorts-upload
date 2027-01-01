"""lay patch_<first frame>.mp4 clips over clean.mp4. usage: patch.py <slug dir> <out.mp4>"""
import sys, glob, re, subprocess as sp
d, out = sys.argv[1:]; W, H = 864, 1536; n = W * H * 3 // 2
rd = lambda f: sp.Popen(['ffmpeg', '-v', 'error', '-i', f, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=sp.PIPE).stdout
P = {int(re.findall(r'_(\d+)\.', f)[0]): rd(f) for f in glob.glob(d + '/patch_*.mp4')}
w = sp.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '12', '-pix_fmt', 'yuv420p', out], stdin=sp.PIPE)
c = rd(d + '/clean.mp4'); cur = None; i = 0
while len(b := c.read(n)) == n:
    cur = P.get(i, cur); p = cur.read(n) if cur else b''
    if len(p) < n: cur = None
    w.stdin.write(p if len(p) == n else b); i += 1
w.stdin.close(); w.wait(); print(i)

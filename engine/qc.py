# Quality gate for a finished Short. Exits 1 if any check fails. Writes a contact sheet to inspect.
import sys, json, subprocess, re, numpy as np
from PIL import Image
f=sys.argv[1]; fails=[]; info=[]
def run(a): return subprocess.run(a,capture_output=True,text=True)
p=json.loads(run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',f]).stdout)
v=[s for s in p['streams'] if s['codec_type']=='video'][0]; a=[s for s in p['streams'] if s['codec_type']=='audio']
dur=float(p['format']['duration']); vbr=int(v.get('bit_rate',0))
def chk(ok,msg): (info if ok else fails).append(('OK  ' if ok else 'FAIL ')+msg)
chk(v['width']==1080 and v['height']==1920, f"resolution {v['width']}x{v['height']}")
chk(v['r_frame_rate'] in('30/1','60/1'), f"fps {v['r_frame_rate']}")
chk(v['pix_fmt']=='yuv420p', f"pix_fmt {v['pix_fmt']}")
chk(10<=dur<=60, f"duration {dur:.1f}s")
chk(vbr>=6_000_000, f"video bitrate {vbr/1e6:.1f} Mbps (min 6)")
chk(bool(a), "has audio")
e=run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128','-f','null','-']).stderr
I=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]); chk(-18<=I<=-11, f"loudness {I} LUFS (target -14)")
s=run(['ffmpeg','-hide_banner','-i',f,'-af','silencedetect=n=-45dB:d=1.2','-f','null','-']).stderr
sil=[float(x) for x in re.findall(r'silence_duration: ([\d.]+)',s)]; chk(not sil, f"no silent gaps >1.2s ({len(sil)} found)")
b=run(['ffmpeg','-hide_banner','-i',f,'-vf','blackdetect=d=0.3:pix_th=0.06','-an','-f','null','-']).stderr
chk('black_start' not in b, "no black frames")
# sharpness: Laplacian variance of text/graphics area on sampled frames
sharp=[]; tiles=[]
for i,t in enumerate(np.linspace(1,dur-1,6)):
    run(['ffmpeg','-loglevel','error','-y','-ss',str(t),'-i',f,'-frames:v','1',f'/tmp/qc{i}.png'])
    im=Image.open(f'/tmp/qc{i}.png').convert('L'); g=np.asarray(im,dtype=float)
    lap=g[1:-1,1:-1]*4-g[:-2,1:-1]-g[2:,1:-1]-g[1:-1,:-2]-g[1:-1,2:]; sharp.append(lap.var())
    tiles.append(Image.open(f'/tmp/qc{i}.png').resize((360,640)))
chk(min(sharp)>=80, f"sharpness min {min(sharp):.0f} (min 80), avg {np.mean(sharp):.0f}")
sheet=Image.new('RGB',(360*6,640)); [sheet.paste(t,(i*360,0)) for i,t in enumerate(tiles)]
out=f.rsplit('.',1)[0]+'-qc.jpg'; sheet.save(out,quality=85)
print('\n'.join(info+fails)); print('sheet', out); print('RESULT', 'PASS' if not fails else 'FAIL'); sys.exit(1 if fails else 0)

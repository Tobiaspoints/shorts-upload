"""usage: cut60.py <slug dir> <finished.mp4> <no-music.wav or -> <out.mp4> <line,line,...>   keeps only those script lines (for songs with a 60 s limit)"""
import json,subprocess,sys
d,src,wav,out,keep=sys.argv[1:6]; T=json.load(open(f'{d}/tl.json'))['lines']; r=[]
for i in map(int,keep.split(',')):
    a=round(T[i]['at']*24); b=round((T[i]['at']+T[i]['d'])*24)
    if r and abs(r[-1][1]-a)<2: r[-1][1]=b
    else: r.append([a,b])
A='0:a' if wav=='-' else '1:a'; f=''
for k,(a,b) in enumerate(r): f+=f'[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{k}];[{A}]atrim={a/24}:{b/24},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={(b-a)/24-.03}:d=0.03[a{k}];'
f+=''.join(f'[v{k}][a{k}]' for k in range(len(r)))+f'concat=n={len(r)}:v=1:a=1[v][x];[x]loudnorm=I=-14:TP=-1.2[a]'
subprocess.run(['ffmpeg','-v','error','-y','-i',src]+([] if wav=='-' else ['-i',wav])+['-filter_complex',f,'-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','24','-maxrate','2800k','-bufsize','5600k','-pix_fmt','yuv420p','-ar','48000','-c:a','aac','-b:a','128k','-movflags','+faststart',out],check=True)

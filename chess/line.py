"""One game or opening played move by move, one idea per caption. usage: line.py story.json workdir modeldir fontdir out.mp4 [still times...]"""
from say import say
import sys, json, base64, subprocess, glob, os, asyncio, shutil, numpy as np, soundfile as sf, chess, chess.svg
from kokoro_onnx import Kokoro
from playwright.async_api import async_playwright
q = json.load(open(sys.argv[1])); work, models, fonts, dest = sys.argv[2:6]; stills = [float(x) for x in sys.argv[6:]]
SR, FPS = 24000, 30
grid = lambda b: {chess.square_name(s): p.symbol() for s, p in b.piece_map().items()}
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
def tts(s): a, _ = k.create(say(s), voice=q["voice"], speed=q["speed"], lang="en-gb"); return a / np.abs(a).max() * .85
b = chess.Board(); M = []; caps = []; clips = []; t = .1
A = []; hist = [chess.Board()]
for z in q["beats"]:   # moves are parsed as legal moves, so an illegal line stops the build
    a = tts(z["say"]); d = max(len(a) / SR, z.get("min", 0)); clips.append((t, a)); caps.append([t if caps else 0, z["cap"], z.get("tone", "")])
    if "back_to" in z:   # rewind to the position after this many half-moves
        b = hist[z["back_to"]].copy(); hist = hist[:z["back_to"] + 1]; M.append(dict(at=t, before=grid(b), after=grid(b), frm="", to=""))
    sans = z.get("moves", "").split(); first = z.get("first", .2)
    for i, san in enumerate(sans):
        m = b.parse_san(san); before = grid(b); castle = b.is_castling(m); b.push(m); hist.append(b.copy())
        M.append(dict(at=t + first + i * (z["gap"] if "gap" in z else max(.38, (d - first) / len(sans))), before=before, after=grid(b), frm=m.uci()[:2], to=m.uci()[2:4]))
    s0 = M[-1]["at"] + .4 if sans else t + z.get("arrow_at", .2); assert all(b.piece_at(chess.parse_square(x[0])) for x in z.get("arrows", []))
    t0 = t; t = max(t + d, M[-1]["at"] + .35 if sans else 0) + z.get("pause", .3)
    if "arrows" in z: A.append([s0, t if not z.get("hold") else t + z["hold"], z["arrows"]])
mate = b.is_checkmate(); assert mate or q.get("no_mate"), "story must end in checkmate"
total = t + .7; mix = np.zeros(int((total + 2) * SR))
def tone(fs, d, dec): x = np.arange(int(d * SR)) / SR; return sum(np.sin(2*np.pi*f*x) for f in fs) / len(fs) * np.exp(-x * dec)
def add(at, s, g): i = int(at * SR); mix[i:i+len(s)] += s * g
for at, s in clips: add(at, s, 1)
for m in M:
    if m["frm"]: add(m["at"] + .2, tone([190, 430], .18, 38), .5)
if mate: add(M[-1]["at"] + .3, tone([523, 784, 1047], 1.2, 4), .3)
mix = mix[:int(total * SR)]; os.makedirs(work, exist_ok=True); sf.write(f"{work}/audio.wav", mix * .9 / np.abs(mix).max(), SR)
def font(n, pat, w): return f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(glob.glob(f'{fonts}/{pat}')[0],'rb').read()).decode()})}}"
css = font("Black", "archivo-black/files/*latin-400-normal.woff2", 400) + font("Arch", "archivo/files/archivo-latin-600-normal.woff2", 600)
pieces = {p: f'<svg viewBox="0 0 45 45">{chess.svg.piece(chess.Piece.from_symbol(p)).split(">",1)[1]}' for p in "KQRBNPkqrbnp"}
html = """<style>%s
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#10201c;overflow:hidden;font-family:Arch;color:#f5ecd7}
#h{position:absolute;left:60px;top:170px;width:960px;height:250px;display:flex;flex-direction:column;justify-content:flex-end;gap:12px}#h1{font:400 112px/1 Black;letter-spacing:-3px;color:#ffc93c;white-space:nowrap}#h2{font:600 46px/1.15 Arch}
#b{position:absolute;left:60px;top:450px;width:960px;height:960px}.sq,.p{position:absolute;width:120px;height:120px}.p svg{width:120px;height:120px;filter:drop-shadow(0 5px 3px #0006)}
.c{position:absolute;font:600 24px Arch;opacity:.75}#cap{position:absolute;top:1450px;left:60px;width:960px;text-align:center;font:400 70px/1.12 Black}</style>
<div id=h><div id=h1></div><div id=h2></div></div><div id=b></div><div id=cap></div>
<script>const D=%s,$=i=>document.getElementById(i),E=x=>{x=Math.max(0,Math.min(1,x));return 1-(1-x)**3},xy=s=>[(s.charCodeAt(0)-97)*120,(8-+s[1])*120];
$('h1').textContent=D.title;$('h2').textContent=D.sub;{const r=document.createRange();r.selectNodeContents($('h1'));}
let base='';for(let r=0;r<8;r++)for(let c=0;c<8;c++){const d=(r+c)%%2,k=d?'#efe3c8':'#2d5b4e';base+=`<div class=sq style="left:${c*120}px;top:${r*120}px;background:${d?'#3f7d6b':'#efe3c8'}">`+(c==0?`<span class=c style="left:7px;top:5px;color:${k}">${8-r}</span>`:'')+(r==7?`<span class=c style="right:7px;bottom:4px;color:${k}">${'abcdefgh'[c]}</span>`:'')+'</div>'}
function arrow(a,b,k){if(k<=0)return'';let[x,y]=xy(a),[u,v]=xy(b);x+=60;y+=60;u+=60;v+=60;const L=Math.hypot(u-x,v-y),dx=(u-x)/L,dy=(v-y)/L,l=44+(L-60)*k,ex=x+dx*l,ey=y+dy*l,bx=ex-dx*42,by=ey-dy*42;return`<svg style="position:absolute;inset:0;width:960px;height:960px;z-index:9;opacity:.9"><path d="M${x+dx*30} ${y+dy*30}L${bx} ${by}" stroke="#e5484d" stroke-width=17 /><path d="M${ex} ${ey}L${bx-dy*29} ${by+dx*29}L${bx+dy*29} ${by-dx*29}Z" fill="#e5484d"/></svg>`}
function draw(t){let h=base,pos=D.M[0].before,m=null,k=1;D.M.forEach(x=>{if(t>=x.at)m=x});if(m&&!m.frm){pos=m.after}else if(m){k=E((t-m.at)/.28);pos=k<1?m.before:m.after;for(const[s,c]of[[m.frm,'#ffc93c77'],[m.to,'#ffc93caa']]){const[x,y]=xy(s);h+=`<div class=sq style="left:${x}px;top:${y}px;background:${c}"></div>`}}
 if(D.king&&m==D.M[D.M.length-1]&&k>=1){const[x,y]=xy(D.king);h+=`<div class=sq style="left:${x}px;top:${y}px;background:#e5484dcc"></div>`}
 for(const s in pos){let[x,y]=xy(s),z=1;if(k<1){if(s==m.to&&k>.6)continue;if(s==m.frm){const[u,v]=xy(m.to);x+=(u-x)*k;y+=(v-y)*k;z=5}}h+=`<div class=p style="left:${x}px;top:${y}px;z-index:${z}">${D.pieces[pos[s]]}</div>`}
 D.A.forEach(a=>{if(t>=a[0]&&t<a[1])a[2].forEach(([p,q],i)=>h+=arrow(p,q,E((t-a[0]-i*.25)/.35)))});$('b').innerHTML=h;const c=[...D.caps].reverse().find(c=>t>=c[0]);$('cap').textContent=c[1];$('cap').style.color=c[2]?'#ffc93c':'#f5ecd7'}
function fit(){const r=document.createRange();r.selectNodeContents($('h1'));const w=r.getBoundingClientRect().width;if(w>960)$('h1').style.fontSize=112*960/w+'px'}</script>""" % (css, json.dumps(dict(M=M, A=A, caps=caps, pieces=pieces, king=chess.square_name(b.king(b.turn)) if mate else None, title=q["title"], sub=q["sub"])))
print("total", round(total, 1), "moves at", [round(m["at"], 1) for m in M])
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        async def page():
            g = await br.new_page(viewport=dict(width=1080, height=1920)); await g.set_content(html); await g.evaluate("Promise.all([document.fonts.load('400 50px Black'),document.fonts.load('600 50px Arch')]).then(()=>fit())"); return g
        async def shot(g, t, f, **o): await g.evaluate(f"draw({t})"); await g.screenshot(path=f, **o)
        if stills:
            g = await page()
            for n, t in enumerate(stills): await shot(g, t, f"{work}/still_{n:02d}.png")
            return
        shutil.rmtree(f"{work}/fr", ignore_errors=True); os.makedirs(f"{work}/fr"); N = int(total * FPS)
        async def run(w):
            g = await page()
            for i in range(w, N, 4): await shot(g, i / FPS, f"{work}/fr/{i:05d}.jpg", type="jpeg", quality=95)
        await asyncio.gather(*map(run, range(4)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{work}/fr/%05d.jpg", "-i", f"{work}/audio.wav", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dest], check=True)
asyncio.run(main())

"""Five mate-in-1 puzzles with an Elo bar. usage: quiz.py quiz.json workdir modeldir fontdir out.mp4 [still times...]"""
from say import say
import sys, json, base64, subprocess, glob, os, asyncio, shutil, numpy as np, soundfile as sf, chess, chess.svg
from kokoro_onnx import Kokoro
from playwright.async_api import async_playwright
q = json.load(open(sys.argv[1])); work, models, fonts, dest = sys.argv[2:6]; stills = [float(x) for x in sys.argv[6:]]
SR, FPS = 24000, 30
NAMES = dict(p="Pawn", n="Knight", b="Bishop", r="Rook", q="Queen", k="King")
grid = lambda b: {chess.square_name(s): p.symbol() for s, p in b.piece_map().items()}
P = []
for z in q["puzzles"]:   # refuse any puzzle that does not have exactly one mating move
    b = chess.Board(z["fen"]); opp, sol = z["moves"].split(); b.push_uci(opp); before = grid(b); white = b.turn; mates = []
    for m in list(b.legal_moves):
        b.push(m); mates += [m.uci()] if b.is_checkmate() else []; b.pop()
    assert mates == [sol], (z["id"], mates)
    m = chess.Move.from_uci(sol); san = b.san(m); piece = NAMES[b.piece_at(m.from_square).symbol().lower()]; takes = b.is_capture(m); b.push(m)
    P.append(dict(before=before, after=grid(b), frm=sol[:2], to=sol[2:4], san=san, white=white, king=chess.square_name(b.king(b.turn)), elo=round(z["rating"] / 50) * 50, think=z["think"], say=f"{piece} {'takes ' if takes else ''}{sol[2]}{sol[3]}"))
    print(z["id"], z["rating"], "white" if white else "black", san)
k = Kokoro(f"{models}/kokoro-v1.0.onnx", f"{models}/voices-v1.0.bin")
LET = dict(a="ay", b="bee", c="see", d="dee", e="ee", f="eff", g="gee", h="aitch"); NUM = dict(zip("12345678", "one two three four five six seven eight".split()))
def tts(s): a, _ = k.create(say(s), voice=q["voice"], speed=q["speed"], lang="en-gb"); return a / np.abs(a).max() * .85
sq = lambda s: f"{LET[s[0]]} {NUM[s[1]]}"
clips = []; cues = []; t = .1; a = tts(q["hook"]); clips.append((t, a)); t0 = 0
hookend = t + len(a) / SR + .15
for i, p in enumerate(P):
    p["t"] = t0; p["go"] = hookend if i == 0 else t0 + .15
    clips.append((p["go"], tts("White to play." if p["white"] else "Black to play.")))
    p["solve"] = p["go"] + p["think"]
    cues += [(p["go"] + n, "tick" if n < p["think"] - 3 else "tock") for n in range(p["think"])] + [(p["solve"] + .25, "knock"), (p["solve"] + .5, i)]
    a = tts(" ".join(p["say"].split()[:-1]) + " " + sq(p["to"]) + "."); clips.append((p["solve"] + .15, a)); t0 = p["solve"] + max(1.9, len(a) / SR + .7)
a = tts(q["outro"]); clips.append((t0, a)); total = t0 + len(a) / SR + .9
mix = np.zeros(int((total + 2) * SR)); rng = np.random.default_rng(1)
def tone(fs, d, dec): x = np.arange(int(d * SR)) / SR; return sum(np.sin(2*np.pi*f*x) for f in fs) / len(fs) * np.exp(-x * dec)
def add(at, s, g): i = int(at * SR); mix[i:i+len(s)] += s * g
for at, s in clips: add(at, s, 1)
for at, c in cues:
    if c == "tick": add(at, tone([1000], .08, 60), .16)
    elif c == "tock": add(at, tone([1400], .1, 45), .28)
    elif c == "knock": add(at, tone([190, 430], .18, 38), .8)
    else: r = 2 ** (c * 2 / 12); add(at, tone([523*r, 784*r], .9, 5), .3)   # chime rises with the bar
mix = mix[:int(total * SR)]; os.makedirs(work, exist_ok=True); sf.write(f"{work}/audio.wav", mix * .9 / np.abs(mix).max(), SR)
def font(n, pat, w): return f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(glob.glob(f'{fonts}/{pat}')[0],'rb').read()).decode()})}}"
css = font("Black", "archivo-black/files/*latin-400-normal.woff2", 400) + font("Arch", "archivo/files/archivo-latin-600-normal.woff2", 600)
pieces = {p: f'<svg viewBox="0 0 45 45">{chess.svg.piece(chess.Piece.from_symbol(p)).split(">",1)[1]}' for p in "KQRBNPkqrbnp"}
html = """<style>%s
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#10201c;overflow:hidden;font-family:Arch;color:#f5ecd7}
#lab{position:absolute;left:60px;top:226px;font:600 48px Arch}#num{position:absolute;right:60px;top:168px;font:400 124px/1 Black;color:#ffc93c;letter-spacing:-3px}
.seg{position:absolute;top:312px;width:180px;height:52px;background:#28433b}.fill{height:100%%;background:#ffc93c}.tk{position:absolute;top:374px;width:180px;text-align:right;font:600 32px Arch;color:#9db5ac}
#b{position:absolute;left:60px;top:450px;width:960px;height:960px}.sq,.p{position:absolute;width:120px;height:120px}.p svg{width:120px;height:120px;filter:drop-shadow(0 5px 3px #0006)}
.c{position:absolute;font:600 24px Arch;opacity:.75}#bar{position:absolute;left:60px;top:1410px;height:16px;background:#f5ecd7}
#cap{position:absolute;top:1462px;left:0;width:1080px;text-align:center;font:400 84px/1.1 Black}</style>
<div id=lab>Your Elo</div><div id=num></div><div id=e></div><div id=b></div><div id=bar></div><div id=cap></div>
<script>const D=%s,P=D.P,$=i=>document.getElementById(i),E=x=>{x=Math.max(0,Math.min(1,x));return 1-(1-x)**3};
function draw(t){let n=P.length-1;while(n&&t<P[n].t)n--;const p=P[n],w=p.white,end=t>=D.end;
 const xy=s=>{const c=s.charCodeAt(0)-97,r=8-+s[1];return w?[c*120,r*120]:[(7-c)*120,(7-r)*120]};
 let h='';for(let r=0;r<8;r++)for(let c=0;c<8;c++){const d=(r+c)%%2,k=d?'#efe3c8':'#2d5b4e';h+=`<div class=sq style="left:${c*120}px;top:${r*120}px;background:${d?'#3f7d6b':'#efe3c8'}">`+(c==0?`<span class=c style="left:7px;top:5px;color:${k}">${w?8-r:r+1}</span>`:'')+(r==7?`<span class=c style="right:7px;bottom:4px;color:${k}">${'abcdefgh'[w?c:7-c]}</span>`:'')+'</div>'}
 const hl=(s,c)=>{const[x,y]=xy(s);h+=`<div class=sq style="left:${x}px;top:${y}px;background:${c}"></div>`};
 const k=E((t-p.solve)/.3),mv=k>0&&k<1,done=k>=1;if(k>0){hl(p.frm,'#ffc93c77');hl(p.to,'#ffc93caa')}if(done)hl(p.king,'#e5484dcc');
 const pos=done?p.after:p.before;for(const s in pos){let[x,y]=xy(s),z=1;if(mv){if(s==p.to&&k>.6)continue;if(s==p.frm){const[u,v]=xy(p.to);x+=(u-x)*k;y+=(v-y)*k;z=5}}h+=`<div class=p style="left:${x}px;top:${y}px;z-index:${z}">${D.pieces[pos[s]]}</div>`}
 $('b').innerHTML=h;
 let e='',elo=0;P.forEach((q,i)=>{const f=E((t-q.solve-.45)/.5),x=60+i*195;elo+=(q.elo-(i?P[i-1].elo:0))*f;e+=`<div class=seg style="left:${x}px"><div class=fill style="width:${f*100}%%"></div></div><div class=tk style="left:${x}px;${f>0?'color:#ffc93c':''}">${q.elo}</div>`});
 $('e').innerHTML=e;$('num').textContent=Math.round(elo);
 $('bar').style.width=(t<p.go?960:Math.max(0,960*(1-(t-p.go)/p.think)))+'px';
 $('cap').textContent=end?'How many did you get?':k>0?p.san:t<P[0].go?'Mate in 1':w?'White to play':'Black to play';$('cap').style.color=k>0&&!end?'#ffc93c':'#f5ecd7';$('cap').style.fontSize=end?'70px':'84px'}</script>""" % (css, json.dumps(dict(P=P, end=t0, pieces=pieces)))
print("total", round(total, 1), "solve times", [round(p["solve"], 1) for p in P])
async def main():
    async with async_playwright() as pw:
        br = await pw.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        async def page():
            g = await br.new_page(viewport=dict(width=1080, height=1920)); await g.set_content(html); await g.evaluate("Promise.all([document.fonts.load('400 50px Black'),document.fonts.load('600 50px Arch')])"); return g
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

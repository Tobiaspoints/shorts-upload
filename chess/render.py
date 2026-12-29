"""Render a chess Short. usage: render.py outdir fontdir out.mp4 [still times...]"""
import sys, json, base64, subprocess, glob, os, asyncio, chess, chess.svg
from playwright.async_api import async_playwright
out, fonts, dest = sys.argv[1:4]; stills = [float(x) for x in sys.argv[4:]]
T = json.load(open(f"{out}/timing.json")); story = json.load(open("opera.json")); FPS = 30
S = {b["id"]: b["start"] for b in T["beats"]}
def font(name, pat, w):
    f = glob.glob(f"{fonts}/{pat}")[0]
    return f"@font-face{{font-family:{name};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f,'rb').read()).decode()})}}"
css = font("Black", "archivo-black/files/*latin-400-normal.woff2", 400) + font("Arch", "archivo/files/archivo-latin-600-normal.woff2", 600)
pieces = {p: f'<svg viewBox="0 0 45 45">{chess.svg.piece(chess.Piece.from_symbol(p)).split(">",1)[1]}' for p in "KQRBNPkqrbnp"}
# Board states are driven by real legal moves, so the video cannot show an illegal position.
PRE = "4kb1r/p2n1ppp/4q3/4p1B1/4P3/1Q6/PPP2PPP/2KR4 w k - 0 16"; PUZ = "1n2kb1r/p4ppp/4q3/4p1B1/4P3/8/PPP2PPP/2KR4 w k - 0 17"
def line(fen, moves):
    b = chess.Board(fen); r = []
    for san, at in moves:
        m = b.parse_san(san); before = {chess.square_name(s): p.symbol() for s, p in b.piece_map().items()}
        b.push(m); r.append(dict(at=at, frm=chess.square_name(m.from_square), to=chess.square_name(m.to_square), before=before))
    return dict(moves=r, final={chess.square_name(s): p.symbol() for s, p in b.piece_map().items()}, mate=b.is_checkmate())
segs = [dict(t=0, **line(PUZ, [("Rd8#", S["mate"] + .25)])), dict(t=S["queen"], **line(PRE, [("Qb8+", S["queen"] + 1.5), ("Nxb8", S["queen"] + 2.8), ("Rd8#", S["name"] + .3)]))]
assert all(s["mate"] for s in segs)
caps = []
for b in T["beats"]:
    say = next(x for x in story["beats"] if x["id"] == b["id"]).get("say")
    if not say: continue
    say = say.replace("dee eight", "d8").replace("gee five", "g5").replace("eighteen fifty-eight", "1858"); words = say.split(); ch = []; cur = []
    for w in words:
        cur.append(w)
        if w[-1] in ".!?," or len(" ".join(cur)) > 19: ch.append(" ".join(cur)); cur = []
    if cur: ch.append(" ".join(cur))
    n = sum(len(c) + 3 for c in ch); t = b["start"]
    for c in ch: d = b["voice"] * (len(c) + 3) / n; caps.append([t, t + d, c.rstrip(",.")]); t += d
html = """<style>%s
*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;background:#10201c;overflow:hidden;font-family:Arch;color:#f5ecd7}
#h{position:absolute;top:170px;left:60px;width:960px;height:250px;display:flex;flex-direction:column;justify-content:flex-end;gap:14px}
#h1{font:400 132px/1 Black;letter-spacing:-3px;color:#ffc93c;white-space:nowrap}#h2{font:600 46px/1.15 Arch}
#b{position:absolute;left:60px;top:460px;width:960px;height:960px}.sq,.p{position:absolute;width:120px;height:120px}.p svg{width:120px;height:120px;filter:drop-shadow(0 5px 3px #0006)}
.c{position:absolute;font:600 24px Arch;opacity:.75}#ar{position:absolute;inset:0;width:960px;height:960px}
#cap{position:absolute;top:1462px;left:60px;width:960px;text-align:center;font:400 62px/1.15 Black}
#n{position:absolute;top:1440px;left:0;width:1080px;text-align:center;font:400 190px/1 Black;color:#ffc93c}
#bar{position:absolute;left:60px;top:1420px;height:12px;background:#ffc93c}</style>
<div id=h><div id=h1></div><div id=h2></div></div><div id=b></div><div id=bar></div><div id=cap></div><div id=n></div>
<script>const D=%s;const xy=s=>[(s.charCodeAt(0)-97)*120,(8-+s[1])*120],E=x=>{x=Math.max(0,Math.min(1,x));return 1-(1-x)**3},$=i=>document.getElementById(i);
let base='';for(let r=0;r<8;r++)for(let c=0;c<8;c++){const d=(r+c)%%2;base+=`<div class=sq style="left:${c*120}px;top:${r*120}px;background:${d?'#3f7d6b':'#efe3c8'}">`+(c==0?`<span class=c style="left:7px;top:5px;color:${d?'#efe3c8':'#2d5b4e'}">${8-r}</span>`:'')+(r==7?`<span class=c style="right:7px;bottom:4px;color:${d?'#efe3c8':'#2d5b4e'}">${'abcdefgh'[c]}</span>`:'')+'</div>'}
const hl=(s,c)=>{const[x,y]=xy(s);return`<div class=sq style="left:${x}px;top:${y}px;background:${c}"></div>`};
function arrow(a,b,k,c){let[x,y]=xy(a),[u,v]=xy(b);x+=60;y+=60;u+=60;v+=60;const L=Math.hypot(u-x,v-y),dx=(u-x)/L,dy=(v-y)/L,l=(L-34)*k,ex=x+dx*l,ey=y+dy*l,bx=ex-dx*46,by=ey-dy*46;return`<svg id=ar><path d="M${x+dx*40} ${y+dy*40}L${bx} ${by}" stroke="${c}" stroke-width=20 /><path d="M${ex} ${ey}L${bx-dy*32} ${by+dx*32}L${bx+dy*32} ${by-dx*32}Z" fill="${c}"/></svg>`}
function draw(t){const S=D.S,seg=[...D.segs].reverse().find(s=>t>=s.t);let pos=seg.moves[0].before,mv=null,last=null;
 seg.moves.forEach((m,i)=>{if(t>=m.at){last=m;const k=E((t-m.at)/.3);if(k<1){pos=m.before;mv=[m,k]}else pos=seg.moves[i+1]?seg.moves[i+1].before:seg.final}});
 let h=base;if(last)h+=hl(last.frm,'#ffc93c77')+hl(last.to,'#ffc93caa');
 const mated=last&&last.to=='d8'&&!mv;if(mated)h+=hl('e8','#e5484dcc');
 const w=t-S.why;if(w>=4.6&&t<S.real)h+=hl('e7','#e5484dcc');
 for(const s in pos){let[x,y]=xy(s),z=1;if(mv){if(s==mv[0].to&&mv[1]>.6)continue;if(s==mv[0].frm){const[u,v]=xy(mv[0].to);x+=(u-x)*mv[1];y+=(v-y)*mv[1];z=5}}h+=`<div class=p style="left:${x}px;top:${y}px;z-index:${z}">${D.pieces[pos[s]]}</div>`}
 if(w>=0&&t<S.real)h+=arrow('g5',w<4.6?'d8':'e7',w<4.6?E(w/.5):1,'#ffc93ce6');
 $('b').innerHTML=h;
 const H=t<S.mate+.25?['MATE IN 1','White to play']:t<S.why?['Rd8#','Rook to d8, checkmate']:t<S.real?['WHY IT WORKS','Bishop on g5 does two jobs']:t<S.queen?['PARIS, 1858','Paul Morphy vs the Duke of Brunswick and Count Isouard']:t<S.name?['QUEEN GIVEN','One move earlier: Qb8+']:['OPERA GAME','Opening: Philidor Defence'];
 $('h1').textContent=H[0];$('h2').textContent=H[1];$('h1').style.fontSize='132px';const f=Math.min(1,960/$('h1').scrollWidth);const rng=document.createRange();rng.selectNodeContents($('h1'));const W=rng.getBoundingClientRect().width;if(W>960)$('h1').style.fontSize=132*960/W+'px';
 const c=t-S.count,on=c>=0&&t<S.mate;$('n').textContent=on?5-Math.min(4,Math.floor(c)):'';$('bar').style.width=on?960*(1-c/5)+'px':t<S.count?'960px':'0px';
 const q=D.caps.find(x=>t>=x[0]&&t<x[1]);$('cap').textContent=q?q[2]:''}</script>""" % (css, json.dumps(dict(S=S, segs=segs, caps=caps, pieces=pieces)))
async def main():
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path="/opt/pw-browsers/chromium")
        async def page():
            pg = await br.new_page(viewport=dict(width=1080, height=1920)); await pg.set_content(html); await pg.evaluate("document.fonts.load('400 50px Black').then(()=>document.fonts.load('600 50px Arch'))"); return pg
        async def shot(pg, t, f, **k): await pg.evaluate(f"draw({t})"); await pg.screenshot(path=f, **k)
        if stills:
            pg = await page()
            for t in stills: await shot(pg, t, f"{out}/still_{t}.png")
            return
        os.makedirs(f"{out}/fr", exist_ok=True); N = int(T["total"] * FPS)
        async def work(w):
            pg = await page()
            for i in range(w, N, 4): await shot(pg, i / FPS, f"{out}/fr/{i:05d}.jpg", type="jpeg", quality=95)
        await asyncio.gather(*map(work, range(4)))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{out}/fr/%05d.jpg", "-i", f"{out}/audio.wav", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", dest], check=True)
asyncio.run(main())

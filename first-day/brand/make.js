const {chromium}=require('playwright');const fs=require('fs');
const font=fs.readFileSync(process.argv[2]).toString('base64');
const css=`@font-face{font-family:A;src:url(data:font/woff2;base64,${font})}*{margin:0}text{font-family:A}`;
// nervous new starter in a hard hat; danger glow from below
const face=`<g>
<path d="M-250 330 Q-250 190 0 190 Q250 190 250 330 L250 470 L-250 470Z" fill="#ff7a1a"/>
<path d="M-150 205 L-90 420 M150 205 L90 420" stroke="#fff27a" stroke-width="44"/>
<rect x="-55" y="140" width="110" height="90" rx="40" fill="#e9a97c"/>
<ellipse cx="0" cy="20" rx="178" ry="182" fill="#f6bf92"/>
<ellipse cx="-180" cy="35" rx="30" ry="42" fill="#eeb083"/><ellipse cx="180" cy="35" rx="30" ry="42" fill="#eeb083"/>
<ellipse cx="-68" cy="20" rx="56" ry="62" fill="#fff"/><ellipse cx="68" cy="20" rx="56" ry="62" fill="#fff"/>
<circle cx="-50" cy="30" r="21" fill="#1b1b24"/><circle cx="86" cy="30" r="21" fill="#1b1b24"/>
<circle cx="-43" cy="22" r="7" fill="#fff"/><circle cx="93" cy="22" r="7" fill="#fff"/>
<path d="M-122 -44 L-44 -50 M122 -44 L44 -50" stroke="#5b3420" stroke-width="16" stroke-linecap="round"/>
<rect x="-82" y="106" width="164" height="50" rx="25" fill="#fff" stroke="#5b2b20" stroke-width="10"/>
<path d="M-41 108V154M0 108V154M41 108V154M-80 131H80" stroke="#5b2b20" stroke-width="6"/>
<path d="M-205 -70 Q-200 -245 0 -245 Q200 -245 205 -70Z" fill="#ffd21f"/>
<path d="M-42 -240 Q0 -275 42 -240 L36 -72 L-36 -72Z" fill="#ffe672"/>
<rect x="-238" y="-92" width="476" height="42" rx="21" fill="#f2b900"/>
<path d="M172 -40 q34 50 0 72 q-34 -22 0 -72" fill="#7fd6ff"/>
<g transform="translate(70 318) rotate(-7)"><rect x="-78" y="-46" width="156" height="92" rx="12" fill="#fff" stroke="#1b1b24" stroke-width="8"/><rect x="-78" y="-46" width="156" height="30" fill="#e5322d"/><text x="0" y="32" text-anchor="middle" font-size="42" fill="#1b1b24">DAY 1</text></g>
</g>`;
const rays=(cx,cy,n,R)=>Array.from({length:n},(_,i)=>{const a=i*2*Math.PI/n,b=a+Math.PI/n;return `<path d="M${cx} ${cy}L${cx+R*Math.cos(a)} ${cy+R*Math.sin(a)}L${cx+R*Math.cos(b)} ${cy+R*Math.sin(b)}Z" fill="#fff" opacity=".07"/>`}).join('');
const bg=`<defs><radialGradient id="g" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#19b5a5"/><stop offset="1" stop-color="#06343f"/></radialGradient></defs>`;
const avatar=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">${bg}<rect width="800" height="800" fill="url(#g)"/>${rays(400,400,16,700)}<g transform="translate(400 380) scale(.98)">${face}</g></svg>`;
const banner=(l1,l2)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2560 1440" width="2560" height="1440">${bg}<rect width="2560" height="1440" fill="url(#g)"/>${rays(800,720,28,2400)}<g transform="translate(790 735) scale(.5)">${face}</g><text x="985" y="700" font-size="112" fill="#fff">${l1}</text><text x="985" y="815" font-size="112" fill="#ffd21f">${l2}</text><text x="988" y="880" font-size="38" fill="#d8fff8">True stories. You're the new starter.</text></svg>`;
(async()=>{const b=await chromium.launch();const shot=async(svg,w,h,out)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<style>${css}</style>${svg}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:out});await p.close()};
await shot(avatar,800,800,'avatar.png');await shot(banner('FIRST DAY','GONE WRONG'),2560,1440,'banner.png');
const u=fs.readFileSync('avatar.png').toString('base64'),v=fs.readFileSync('banner.png').toString('base64');
const p=await b.newPage({viewport:{width:1300,height:620}});await p.setContent(`<style>${css}body{background:#fff;font-family:sans-serif}</style><div style="width:1300px;height:215px;background:url(data:image/png;base64,${v}) center/1300px auto"></div><div style="display:flex;gap:40px;padding:40px;align-items:center"><img src="data:image/png;base64,${u}" style="width:300px;border-radius:50%"><div><h1 style="font-size:52px">First Day Gone Wrong</h1><p style="font-size:26px;color:#555;margin-top:10px">@FirstDayGoneWrong</p></div><img src="data:image/png;base64,${u}" style="width:90px;border-radius:50%"><img src="data:image/png;base64,${u}" style="width:44px;border-radius:50%"></div>`);await p.screenshot({path:'preview.png'});await b.close()})()

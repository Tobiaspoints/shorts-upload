const {chromium}=require('playwright'),fs=require('fs');
const f=(n,p)=>`@font-face{font-family:${n};src:url(data:font/woff2;base64,${fs.readFileSync(p).toString('base64')})}`;
const css=f('Black','node_modules/@fontsource/archivo-black/files/archivo-black-latin-400-normal.woff2')+f('Arch','node_modules/@fontsource/archivo/files/archivo-latin-600-normal.woff2')+'*{margin:0}body{background:#10201c}';
// pawn drawn in a 200x260 box, feet at y=260
const pawn=(lx=0,ly=0)=>`<g stroke="#10201c" stroke-width="9" stroke-linejoin="round">
<path fill="#f5ecd7" d="M62 128 C66 176 50 196 36 214 L164 214 C150 196 134 176 138 128Z"/>
<rect fill="#f5ecd7" x="22" y="212" width="156" height="42" rx="14"/>
<rect fill="#f5ecd7" x="46" y="112" width="108" height="24" rx="12"/>
<circle fill="#f5ecd7" cx="100" cy="66" r="56"/></g>
<g fill="#10201c"><ellipse cx="80" cy="62" rx="15" ry="19"/><ellipse cx="122" cy="62" rx="15" ry="19"/></g>
<g fill="#fff"><circle cx="${83+lx}" cy="${55+ly}" r="6"/><circle cx="${125+lx}" cy="${55+ly}" r="6"/></g>
<path d="M66 36 L90 42 M136 32 L112 42" stroke="#10201c" stroke-width="8" stroke-linecap="round"/>
<path d="M86 95 Q103 104 118 91" fill="none" stroke="#10201c" stroke-width="7" stroke-linecap="round"/>`;
const arc=(a,b,r,col)=>{const p=d=>{const t=d*Math.PI/180;return `${500+r*Math.sin(t)} ${500-r*Math.cos(t)}`};return `<path d="M${p(a)} A${r} ${r} 0 0 1 ${p(b)}" stroke="${col}" stroke-width="62" fill="none"/>`};
let ring='';for(let i=0;i<5;i++)ring+=arc(-125+i*50+3,-75+i*50-3,425,i<3?'#ffc93c':'#28433b');
let chk='';for(let i=0;i<4;i++)for(let j=0;j<4;j++)chk+=`<rect x="${i*250}" y="${j*250}" width="250" height="250" fill="${(i+j)%2?'#2d5b4e':'#3f7d6b'}"/>`;
const avatar=`<svg width="1000" height="1000"><rect width="1000" height="1000" fill="#10201c"/><clipPath id="c"><circle cx="500" cy="500" r="372"/></clipPath><g clip-path="url(#c)">${chk}</g><g transform="translate(240 170) scale(2.6)">${pawn(0,0)}</g>${ring}</svg>`;
let tiles='';for(let i=0;i<16;i++)for(let j=0;j<9;j++)if((i+j)%2)tiles+=`<rect x="${i*160}" y="${j*160}" width="160" height="160" fill="#142923"/>`;
let bars='';const H=[80,140,200,260,320],E=[550,750,1050,1550,1700];
for(let i=0;i<5;i++){const x=1370+i*132,y=898-H[i];bars+=`<rect x="${x}" y="${y}" width="120" height="${H[i]}" fill="${i<3?'#ffc93c':'#28433b'}"/><text x="${x+60}" y="${888}" text-anchor="middle" font-family="Arch" font-size="34" fill="${i<3?'#10201c':'#9db5ac'}">${E[i]}</text>`}
const banner=`<svg width="2560" height="1440"><rect width="2560" height="1440" fill="#10201c"/>${tiles}
<text x="520" y="745" font-family="Black" font-size="150" fill="#f5ecd7" letter-spacing="-3">Elo Check</text>
<text x="528" y="835" font-family="Arch" font-size="50" fill="#ffc93c">How many can you solve?</text>${bars}
<g transform="translate(1628 532) scale(.64)">${pawn(3,-6)}</g></svg>`;
(async()=>{const b=await chromium.launch();for(const [n,s,w,h] of [['avatar',avatar,1000,1000],['banner',banner,2560,1440]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.setContent(`<style>${css}svg{display:block}</style>${s}`);await p.evaluate(()=>Promise.all([document.fonts.load('50px Black'),document.fonts.load('50px Arch')]));await p.screenshot({path:n+'.png'})}
await b.close()})();

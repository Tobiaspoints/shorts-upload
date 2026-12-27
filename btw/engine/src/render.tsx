import React from 'react';import {renderToStaticMarkup} from 'react-dom/server';import * as fs from 'fs';import {spawn} from 'child_process';
import {S} from './night';
const {Resvg}=require('@resvg/resvg-js');
const tl=JSON.parse(fs.readFileSync(process.argv[2],'utf8')).lines as {d:number;at:number;words:[string,number,number][]}[];
const mode=process.argv[3];
const n=(s:string)=>s.toLowerCase().replace(/[^a-z0-9]/g,'');
const mk=(i:number)=>{const L=tl[i];return {d:L.d,w:(s:string,k=0)=>{let m=L.words.filter(w=>n(w[0])===n(s));if(!m.length)m=L.words.filter(w=>n(w[0]).startsWith(n(s)));const r=m[k]||m[m.length-1];if(!r)throw new Error(`line ${i}: no word ${s}`);return r[1];}};};
export const svg=(i:number,t:number,w=1920)=>{const c=mk(i);const p=t/tl[i].d;const z=1.0+.045*p;const dx=(i%2?1:-1)*(p-.5)*14;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080" letter-spacing="0.6">`+renderToStaticMarkup(<g transform={`translate(${960+dx} 540) scale(${z}) translate(-960 -540)`}>{S[i](t,c)}</g>)+'</svg>';};
const opt=(w:number)=>({fitTo:{mode:'width',value:w},font:{fontFiles:['/root/btw/fredoka.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'],loadSystemFonts:false,defaultFontFamily:'Fredoka'},shapeRendering:2} as any);
if(mode==='check'){for(let i=0;i<S.length;i++)for(const f of [0,.2,.4,.6,.8,.99])svg(i,tl[i].d*f);console.log('ok',S.length,tl.length);}
if(mode==='sheet'){const [a,b]=[+process.argv[4],+process.argv[5]];for(let i=a;i<b;i++)[.3,.62,.95].forEach((f,k)=>fs.writeFileSync(`/tmp/s/${i}_${k}.png`,new Resvg(svg(i,tl[i].d*f),opt(480)).render().asPng()));}
if(mode==='video'){const [k,N,out]=[+process.argv[4],+process.argv[5],process.argv[6]];const tot=tl[tl.length-1].at+tl[tl.length-1].d;const F=Math.round(tot*30);const a=Math.floor(F*k/N),b=Math.floor(F*(k+1)/N);
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-threads','1',out],{stdio:['pipe','inherit','inherit']});
 (async()=>{let i=0;for(let f=a;f<b;f++){const t=f/30;while(i<tl.length-1&&t>=tl[i+1].at)i++;const px=new Resvg(svg(i,t-tl[i].at),opt(1920)).render().pixels;if(!ff.stdin.write(px))await new Promise(r=>ff.stdin.once('drain',r));if((f-a)%600===0)console.log(k,f-a,b-a);}ff.stdin.end();})();}

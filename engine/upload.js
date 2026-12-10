const FILE=__FILE__, NAME=__NAME__, TITLE=__TITLE__, DESC=__DESC__, TIME=__TIME__, DATE=__DATE__;
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
for (let i=0;i<30 && !document.querySelector('input[type=file]');i++) await sleep(500);
const b = await (await fetch('https://raw.githubusercontent.com/Tobiaspoints/shorts-upload/main/videos/'+FILE, {cache:'no-store'})).blob();
const inp=document.querySelector('input[type=file]'); const dt=new DataTransfer(); dt.items.add(new File([b], NAME, {type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
for (let i=0;i<40 && !document.querySelector('#title-textarea #textbox');i++) await sleep(500);
await sleep(1500);
const setBox=(sel,txt)=>{const t=document.querySelector(sel); t.focus(); document.execCommand('selectAll'); document.execCommand('insertText',false,txt);};
setBox('#title-textarea #textbox', TITLE); await sleep(400); setBox('#description-textarea #textbox', DESC); await sleep(400);
document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').click(); await sleep(800);
for (let i=0;i<3;i++){ document.querySelector('#next-button').click(); await sleep(1500); }
document.querySelector('#second-container-expand-button').click(); await sleep(1000);
if (document.querySelector('#datepicker-trigger').innerText.trim()!==DATE) {
  document.querySelector('#datepicker-trigger').click(); await sleep(800);
  const di=[...document.querySelectorAll('tp-yt-paper-dialog input')].find(x=>x.offsetParent && /\d{4}$/.test(x.value));
  di.focus(); di.select(); document.execCommand('insertText',false,DATE); di.dispatchEvent(new Event('input',{bubbles:true})); di.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',keyCode:13,bubbles:true})); await sleep(1000);
}
const ti=document.querySelector('#time-of-day-container input'); ti.click(); ti.focus(); await sleep(800);
[...document.querySelectorAll('tp-yt-paper-item')].find(x=>x.innerText.trim()===TIME).click(); await sleep(800);
const res={size:b.size, time: ti.value, date: document.querySelector('#datepicker-trigger')?.innerText.trim()};
if (res.time===TIME && res.date===DATE) { document.querySelector('#done-button').click(); await sleep(3000); res.after = document.querySelector('ytcp-uploads-still-processing-dialog, ytcp-video-share-dialog')?.innerText?.slice(0,120); }
res

// node xhiro.js <dosja> <celes...> : bën <dosja>/<celes>.jpg 1080x1350 nga <dosja>/<celes>.html
// Nëse teksti mbivendoset me kutinë «mësimi», zvogëlon gradualisht shkronjat.
const {chromium}=require('playwright');
(async()=>{const [d,...k]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const mat=()=>p.evaluate(()=>{const m=document.querySelector('.mesimi').getBoundingClientRect().top;const els=[...document.querySelectorAll('.p > *, .lista li')];return Math.max(...els.map(e=>e.getBoundingClientRect().bottom))-m});
for(const x of k){await p.goto('file://'+d+'/'+x+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
let ov=await mat(),f=1;
while(ov>-30&&f>0.62){f-=0.04;await p.evaluate(f=>{for(const s of ['.tx','.lista li','h1','.viti']){for(const e of document.querySelectorAll(s)){if(!e.dataset.fs)e.dataset.fs=parseFloat(getComputedStyle(e).fontSize);e.style.fontSize=(e.dataset.fs*f)+'px';}}
document.querySelectorAll('.lista li').forEach(e=>e.style.marginBottom=(28*f)+'px')},f);ov=await mat();}
console.log(x,'mbivendosje',Math.round(ov),'shkalla',f.toFixed(2));
await p.screenshot({path:d+'/'+x+'.jpg',type:'jpeg',quality:93});}
await b.close();})();

const {chromium}=require('playwright');
const [,,FAQ,KZ,DIR,only]=process.argv;const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/'+FAQ);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.evaluate(()=>document.getAnimations().forEach(a=>a.pause()));
const kohet=only?only.split(',').map(Number):[...Array(Math.round(FPS*KZ)).keys()].map(i=>i/FPS);
require('fs').mkdirSync(DIR,{recursive:true});let i=0;
for(const t of kohet){await p.evaluate(ms=>document.getAnimations().forEach(a=>{a.currentTime=ms}),t*1000);
await p.screenshot({path:only?`${DIR}/p${t}.png`:`${DIR}/${String(i++).padStart(4,'0')}.jpg`,...(only?{}:{type:'jpeg',quality:92})});}
await b.close();})();

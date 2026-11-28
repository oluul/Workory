const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1600,height:1200}});
for(const n of process.argv.slice(2)){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const el=await p.$('#d');await el.screenshot({path:n+'.png',omitBackground:true});console.log(n,await el.boundingBox().then(b=>Math.round(b.width)+'x'+Math.round(b.height)));}
await b.close();})();

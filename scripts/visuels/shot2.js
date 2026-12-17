const {chromium}=require('playwright');(async()=>{const [,,src,dst,w,h]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});
await p.goto('file://'+src);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:dst,type:'jpeg',quality:92});await b.close();})();

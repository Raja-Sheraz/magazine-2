// usage: node render.js spec.json outdir
const p=require('puppeteer-core'); const fs=require('fs');
(async()=>{
 const spec=JSON.parse(fs.readFileSync(process.argv[2])); const out=process.argv[3];
 const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new'});
 const pg=await b.newPage();
 const fonts='<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400&family=Roboto:wght@400&family=Inter:wght@400;600;700&family=Plus+Jakarta+Sans:wght@600&family=Barlow+Condensed:wght@700&display=block" rel="stylesheet">';
 for (const it of spec){
   await pg.setViewport({width:800,height:600,deviceScaleFactor:it.dpr||2});
   const bg=it.bg||'transparent';
   await pg.setContent(`<!doctype html><html><head>${fonts}<style>html,body{margin:0;background:transparent}#x{display:inline-block;${it.width?`width:${it.width}px;`:''}${it.height?`height:${it.height}px;`:''}background:${bg};-webkit-font-smoothing:antialiased}</style></head><body><div id="x">${it.html}</div></body></html>`,{waitUntil:'load',timeout:60000});
   await pg.evaluate(async()=>{await document.fonts.ready; return document.fonts.size});
   const el=await pg.$('#x');
   await el.screenshot({path:`${out}/${it.name}.png`,omitBackground:bg==='transparent'});
   const bb=await el.boundingBox(); console.log(it.name, Math.round(bb.width)+'x'+Math.round(bb.height));
 }
 await b.close();
})();

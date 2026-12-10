const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const spec=process.argv[2];const FPS=+(process.argv[3]||30);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
fs.writeFileSync('/home/claude/vid/run-'+spec+'.html',fs.readFileSync('/home/claude/vid/engine2.html','utf8').replace('SPECFILE',spec+'.js'));
await p.goto('file:///home/claude/vid/run-'+spec+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const T=await p.evaluate(()=>TOTAL);const N=Math.round(T*FPS);const d='/home/claude/vid/fr-'+spec;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d);
for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);await p.evaluate(()=>Promise.all([...document.images].filter(x=>x.closest('.scene')&&x.closest('.scene').style.visibility!=='hidden').map(x=>x.complete&&x.naturalWidth?null:x.decode().catch(()=>{}))));await p.screenshot({path:`${d}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:93});}
console.log(spec,'frames',N);await b.close();})();

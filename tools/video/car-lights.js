const {chromium}=require('playwright');
const H='file:///home/claude/vid/src/';
const S=[
{img:H+'downtown.jpg',pos:'58% 50%',eb:'Jacksonville &amp; nearby',ti:"The lights don't go off on the 25th.",st:'Still on this week, and how late.'},
{img:H+'staug.jpg',pos:'25% 50%',eb:'Nightly through Jan 18',ti:'Nights of Lights',st:'Downtown St. Augustine, dusk to dawn.'},
{img:H+'beach.jpg',pos:'35% 50%',eb:'Through Jan 1',ti:'Deck the Chairs',st:'Seawalk Pavilion, Jax Beach. Lit 5 PM to 1 AM.'},
{img:H+'treelights.jpg',pos:'50% 40%',eb:'Select nights through Jan 3',ti:'ZOOLights',st:'Jacksonville Zoo, 6 to 10 PM. Closed Dec 25.'},
{img:H+'skyline.jpg',pos:'62% 50%',eb:'Thursday, Dec 31',ti:'Fireworks over the river',st:'Downtown waterfront, right at midnight.'},
{ever:1,eb:'Want the details?',ti:'Times, prices and tips',st:'Our short list for the week after the 25th.',url:'ccoflorida.com/blog',sm:'Follow for more Jacksonville weekends.'}
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(let i=0;i<S.length;i++){const o={...S[i],n:`0${i+1} / 0${S.length}`};const u='file:///home/claude/vid/car/slide.html?'+new URLSearchParams(o);await p.goto(u);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:`/home/claude/out/lights-${i+1}.jpg`,type:'jpeg',quality:92});}
await b.close();})();

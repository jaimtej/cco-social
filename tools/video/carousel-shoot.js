const {chromium}=require('playwright');
const H='file:///home/claude/vid/hg/';
const S=[
{img:H+'downtown.jpg',pos:'40% 50%',eb:'Sunday, Dec 20',ti:'Save this for Sunday.',st:'Three Jacksonville traditions, one day.'},
{img:H+'palm.jpg',pos:'50% 40%',eb:'11 AM to 4 PM',ti:'RAM Holiday Market',st:'Under the Fuller Warren Bridge, 715 Riverside Ave.'},
{img:H+'luminaria.jpg',pos:'50% 60%',eb:'5 to 8 PM',ti:'Luminaria night',st:'Candlelit streets across Riverside and Avondale.'},
{img:H+'beach.jpg',pos:'40% 50%',eb:'After dark',ti:'Deck the Chairs',st:'Seawalk Pavilion, Jacksonville Beach. Lit until 1 AM.'},
{ever:1,eb:'Want all 43 picks?',ti:'The Jacksonville Holiday Guide',st:'Every area, with dates and times.',url:'ccoflorida.com/holiday-guide',sm:'Follow for more Jacksonville weekends.'}
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(let i=0;i<S.length;i++){const o={...S[i],n:`0${i+1} / 05`};const u='file:///home/claude/vid/car/slide.html?'+new URLSearchParams(o);await p.goto(u);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`/home/claude/out/sunday-${i+1}.jpg`,type:'jpeg',quality:92});}
await b.close();})();

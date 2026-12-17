const {chromium}=require('playwright');
const H='file:///home/claude/kp/';
const S=[
{img:H+'kitchen.jpg',pos:'50% 50%',cr:'7723 Owsley Ct &middot; &copy;2026 NEFMLS, Inc.',eb:'New construction &middot; Northside',ti:'What would you do with $38,000?',st:'New homes at Kings Preserve come with it.'},
{img:H+'living.jpg',pos:'50% 50%',cr:'7723 Owsley Ct &middot; &copy;2026 NEFMLS, Inc.',eb:'Option one',ti:'Cover your closing costs.',st:'Keep more cash in the bank on move-in day.'},
{img:H+'dining.jpg',pos:'50% 50%',cr:'7723 Owsley Ct &middot; &copy;2026 NEFMLS, Inc.',eb:'Option two',ti:'Buy down your rate.',st:'A lower rate means a lower monthly payment.'},
{img:H+'kitchen2.jpg',pos:'50% 50%',cr:'7723 Owsley Ct &middot; &copy;2026 NEFMLS, Inc.',eb:'Inside',ti:'4 bedrooms. Brand new.',st:'1,461 to 1,826 sq ft, open kitchens.'},
{img:H+'front.jpg',pos:'50% 60%',cr:'7723 Owsley Ct &middot; &copy;2026 NEFMLS, Inc.',eb:'Kings Preserve by Breeze Homes',ti:'North Jacksonville.',st:'West of New Kings Road, minutes from I-295.'},
{ever:1,eb:'So what does it cost?',ti:'Your guess?',st:'The answer is on the next slide.'},
{ever:1,eb:'New homes from',ti:'$299,990',st:'With up to $38,000 in flex cash on select homes.',url:'904-309-9303',sm:'Follow for the next one.'}
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
for(let i=0;i<S.length;i++){const o={...S[i],n:`0${i+1} / 0${S.length}`};const u='file:///home/claude/vid/car/slide.html?'+new URLSearchParams(o);await p.goto(u);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);await p.screenshot({path:`/home/claude/out/kp-${i+1}.jpg`,type:'jpeg',quality:92});}
await b.close();})();

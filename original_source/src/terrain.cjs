module.exports=async({page,baseURL,outputDir})=>{
 const fs=require('fs'),logs=[]
 const shot=async name=>{await page.waitForTimeout(120);await page.screenshot({path:outputDir+'/'+name+'.png'})}
 const check=async (name,expr)=>{const value=await page.evaluate(expr);logs.push([name,value]);fs.writeFileSync(outputDir+'/terrain.json',JSON.stringify(logs));if(!value)throw Error(name)}
 await page.setViewportSize({width:844,height:390})
 await page.goto(baseURL);await page.waitForSelector('nav .gold')
 await page.evaluate('start(1)')
 await page.waitForTimeout(1000)
 await check('sprites',"['railfloor','basaltwall','fractureslab','fangrow','pitfang','razordisc','stepswitch','portgrille','gate','sunkey'].every(id=>art[id].naturalWidth>5)")
 await shot('switch')
 await check('step',"(keys={KeyD:true},(()=>{for(let j=0;j<75;j++)tick(1/120);keys={};return latch.down})())")
 await page.evaluate("p.x=latch.saw-103;p.v=240;keys={KeyD:true,Space:true};buffer=.1;for(let j=0;j<55;j++)tick(1/120);keys={};p.v=0;rotationHold=2")
 await check('key','latch.key')
 await shot('key')
 await page.evaluate("rotationHold=2;p.x=tiles.find(t=>t.type==='B').x-60;p.y=0")
 await shot('cracked')
 await page.setViewportSize({width:390,height:844})
 await page.evaluate("start(1);rotationHold=1")
 await shot('portrait')
}

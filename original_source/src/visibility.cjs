module.exports=async({page,baseURL,outputDir})=>{
 const fs=require('fs'),logs=[]
 const shot=name=>page.screenshot({path:outputDir+'/'+name+'.png'})
 const check=async (name,expr)=>{const value=await page.evaluate(expr);logs.push([name,value]);fs.writeFileSync(outputDir+'/visible.json',JSON.stringify(logs));if(!value)throw Error(name)}
 await page.setViewportSize({width:390,height:844})
 await page.goto(baseURL)
 await page.waitForSelector('nav .gold')
 await page.evaluate(`window.storedIdle=art.idle;art.idle=new Image();window.drawn=0;window.originalDraw=g.drawImage.bind(g);g.drawImage=(im,...args)=>{if(im===standby||im===storedIdle)drawn++;originalDraw(im,...args)};start(0)`)
 await check('fallback on first frame','drawn>0')
 await shot('fallback')
 await page.evaluate('art.idle=storedIdle;drawn=0')
 await page.waitForFunction("poseReady('idle')&&poseReady('run')&&poseReady('jump')")
 await check('real idle drawn',"(drawn=0,start(0),drawn>0)")
 await shot('idle')
 await page.evaluate('kill()')
 await page.waitForTimeout(490)
 await check('respawn',"!dead&&p.on&&drawn>1")
 await shot('return')
 await page.setViewportSize({width:844,height:390})
 await page.waitForTimeout(150)
 await shot('wide')
 await page.evaluate('start(1)')
 for(const k of ['X','Y']){
 await page.evaluate(k=>{let h=hazards.find(o=>o.k===k);latch.down=latch.key=true;latch.lift=1;p.x=h.x-100;p.y=h.y;h.age=.5;tick(1/120);rotationHold=1},k)
 await shot(k)
 }
}

module.exports=async({page,baseURL,outputDir})=>{
 const fs=require('fs'),log=[],check=(v,s)=>{log.push([s,v]);fs.writeFileSync(outputDir+'/checks.json',JSON.stringify(log));if(!v)throw Error(s)}
 const shot=name=>page.screenshot({path:outputDir+'/'+name+'.png'})
 const touch=await page.context().newCDPSession(page)
 await touch.send('Emulation.setTouchEmulationEnabled',{enabled:true,maxTouchPoints:5})
 const tap=async s=>{let r=await page.locator(s).first().boundingBox();await press('touchStart',[{x:r.x+r.width/2,y:r.y+r.height/2,id:1}]);await press('touchEnd',[])}
 const press=(type,touchPoints)=>touch.send('Input.dispatchTouchEvent',{type,touchPoints})
 const read=s=>page.evaluate(s)
 await page.setViewportSize({width:390,height:844})
 await page.goto(baseURL);await page.waitForSelector('nav button');await page.waitForTimeout(500)
 await tap('nav .gold');await page.waitForTimeout(180);await shot('mobile')
 check(await read("document.querySelectorAll('.controls button').length===2"),'two controls')
 const right={x:135,y:764,id:1},jump={x:310,y:372,id:2}
 await press('touchStart',[right]);await page.waitForTimeout(100)
 check(await read("p.x>60&&p.on"),'right only')
 await press('touchStart',[right,jump]);await page.waitForTimeout(260)
 check(await read("p.x>90&&p.y<-70&&keys.TouchJump"),'move+hold')
 await press('touchCancel',[]);check(await read("!keys.TouchJump&&!keys.KeyD"),'cancel')
 await tap('[data-action=restart]');await page.waitForTimeout(90)
 check(await read("p.on&&buffer<=0"),'restart no jump')
 await press('touchStart',[jump]);await press('touchEnd',[]);await page.waitForTimeout(155)
 check(await read("p.y<0&&p.y>-60"),'short jump')
 await read('save.open=99;start(99);p.x=end=goal+114;p.y=tiles[tiles.length-1].y')
 await page.waitForSelector('[data-screen=result]:visible',{timeout:4000});await shot('result100')
 await tap('[data-screen=result] .gold')
 check(await read("n===100&&save.open===100"),'level101')
 await read('p.x=flags[0].x;p.y=flags[0].y;tick(1/120);kill()')
 await page.reload();await page.waitForSelector('nav button');await tap('nav .gold')
 check(await read('n===100&&cp===1&&attempt===1&&save.extraDeaths===1'),'endless reload')
 await tap('[data-action=pause]');await tap('.card button:last-child')
 await tap('nav .pair:first-of-type button:first-child');await tap('.card .pair button');await shot('endless')
 await tap('.infinite button');check(await read('n===100&&mode==="gameplay"'),'select101')
 for(let j=0;j<10;j++){
 await page.evaluate(j=>{
  for(let i=1;i<40;i++){
   start(i)
   let h=hazards.find(h=>h.k===String(j))
   if(h){p.x=h.x-150;p.y=h.y;break}
  }
 },j)
 await page.waitForTimeout(140);await shot('hazard'+j)
 }
}

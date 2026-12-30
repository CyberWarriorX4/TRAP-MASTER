module.exports=async({page,baseURL,outputDir})=>{
const fs=require('fs'),log=[]
const check=async(name,expr)=>{let ok=await page.evaluate(expr);log.push([name,ok]);fs.writeFileSync(outputDir+'/log.json',JSON.stringify(log));if(!ok)throw Error(name)}
const shot=async name=>page.screenshot({path:outputDir+'/'+name+'.png'})
const mark=(name,value)=>{log.push([name,value]);fs.writeFileSync(outputDir+'/log.json',JSON.stringify(log))}
const size=async(width,height)=>{await page.setViewportSize({width,height});await page.waitForTimeout(420)}
const errors=[]
page.on('pageerror',e=>errors.push(e.message))
page.setDefaultTimeout(16000)
const ready=async()=>{
 for(let i=0;i<140;i++){
  if(await page.evaluate("!preparing&&mode==='gameplay'&&playing"))return
  await page.waitForTimeout(90)
 }
 throw Error(await page.evaluate("mode+': '+document.body.innerText.slice(-130)+' '+Object.entries(art).filter(([k,im])=>im.naturalWidth<4).map(([k])=>k)"))
}
await size(390,844);await page.goto(baseURL);await page.waitForSelector('nav .gold')
await page.evaluate("save.display='window'")
await page.waitForTimeout(870)
await shot('title')
await size(1366,768);await shot('wide')
await size(320,568)
await page.click('[data-action=start]')
await ready();await shot('play')
await check('first scene and idle', "mountedScene.ready&&mountedScene.id===locationFor(n)&&poseReady('idle')")
await page.keyboard.down('d');await page.keyboard.down('Space');await page.waitForTimeout(190)
await check('movement','p.x>63&&p.y<0')
await page.keyboard.up('Space');await page.keyboard.up('d')
await page.evaluate("p.x=end;p.y=tiles.at(-1).y;p.on=true;tick(1/120)")
await page.waitForSelector('[data-screen=result]:visible')
await shot('result')
await page.getByText('NEXT LEVEL',{exact:true}).click()
await ready()
await check('next scene', "n===1&&mountedScene.ready&&mountedScene.id===locationFor(1)")
await page.click('[data-action=pause]');await shot('pause')
await page.click('[data-action=exit]:visible')
await page.waitForTimeout(350)
await check('exit after save',"closedSession&&!playing&&document.documentElement.classList.contains('ended')&&!document.querySelector('section:not([hidden])')")
await shot('exit')
await page.reload();await page.waitForSelector('nav .gold');await page.click('[data-action=start]');await ready()
await check('reload','n===1&&save.open>0')
await page.evaluate("save.rule=7;start(9)")
await ready()
await page.click('[data-action=keys]')
const x=await page.evaluate('hunter.x')
await page.waitForTimeout(200)
await check('skull while selecting','!keyRow.hidden&&hunter.x>'+x)
await shot('key')
await page.click('#keyRow button:nth-child(2)')
await check('key select','keyRow.hidden&&tracked===2')
await page.evaluate("save.rule=20")
for(let id=1;id<=250;id+=10){
 await page.evaluate(k=>{save.design=Array.from({length:10},(_,i)=>k+i);start(0)},id)
 await ready()
 const ok=await page.evaluate(`(()=>{for(let h of hazards){
 if(h.id>100&&nxPics.get(h.id-100)?.naturalWidth!==(h.id>150?1920:3840))return false
 if(h.id<=100&&h.id>50&&!canopyReady(h.id-50))return false
 p.x=h.x-105;rotationHold=1;draw(0)
 }return mountedScene?.ready&&hazards.length===10})()`)
 if(!ok)throw Error('group '+id)
 if([51,101,151,241].includes(id))await shot('builder'+id)
}
mark('builder ready and drawn',250)
await size(844,390)
await page.evaluate("save.rule=25")
for(const id of [3,11,23,32,44,52,59,61,72,93,94,99,100]){
 await page.evaluate(i=>{save.rift=i;start(0)},id)
 await ready()
 await page.evaluate(i=>{p.x=272;rifts[0].age=i===93?1.94:i===23?.24:1.45;tick(1/120);rotationHold=1;draw(0)},id)
 if([3,23,32,44,59,61,93,99].includes(id))await shot('stage'+id)
}
await check('scenes',`(async()=>{for(let i=0;i<20;i++)if(!await warmScene(i).wait)return false;return true})()`)
mark('errors',errors)
}

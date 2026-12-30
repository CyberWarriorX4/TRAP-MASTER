module.exports=async({page,baseURL,outputDir})=>{
const fs=require('fs'),log=[]
const check=async(name,expr)=>{let ok=await page.evaluate(expr);log.push([name,ok]);fs.writeFileSync(outputDir+'/log.json',JSON.stringify(log));if(!ok)throw Error(name)}
const shot=async name=>page.screenshot({path:outputDir+'/'+name+'.png'})
await page.setViewportSize({width:390,height:844})
await page.goto(baseURL);await page.waitForSelector('nav .gold')
await page.evaluate("chooseRule(20)")
await page.click('button.family')
await shot('editor')
await check('all 50 listed',`(()=>{for(let i=10;i<20;i++){editor(i);if(!document.querySelector('.tools').textContent.includes((i*5+1)+' '))return false}return true})()`)
await page.evaluate("for(let i=1;i<=50;i++)preloadRoof(i)")
for(let i=0;i<50;i++){if(await page.evaluate('canopyFiles.every((u,i)=>canopyReady(i+1))'))break;await page.waitForTimeout(250)}
await check('all sheets', 'canopyData.every((f,i)=>canopyImages.get(i+1).naturalWidth===128*f.length)')
await check('contacts and resets',`(()=>{
 for(let i=1;i<=50;i++){
 save.design=[50+i];start(0)
 const h=hazards[0]
 let hit=false
 for(let j=0;j<150&&!hit;j++){
  p.x=h.x;p.y=h.y
  stepCanopy(h,1/120)
  const zones=canopyData[i-1][h.cell]
  if(!zones.length)continue
  let b=zones[0]
  p.x=h.x-64+(b[0]===2?b[5]:b[1]+([0,3,4].includes(b[0])?b[3]/2:0))
  p.y=h.top+17+(b[0]===2?b[2]+4:b[2]+([0,3,4].includes(b[0])?b[4]/2:0))
  stepCanopy(h,0)
  hit=!!(dead||h.used)
 }
 if(!hit)throw Error('No hit '+i)
 spawn(true);if(dead||h.used||h.age!==-1)return false
 }
 return true
})()`)
await page.evaluate('save.design=[57,64,85,100];start(0)')
await page.waitForTimeout(420);await shot('portrait')
await page.setViewportSize({width:844,height:390})
await page.waitForTimeout(350)
for(const id of [56,72,76,96,100]){
 await page.evaluate(id=>{save.design=[id,80];start(0);p.x=hazards[0].x-83;hazards[0].age=.38;stepCanopy(hazards[0],0);rotationHold=1;draw(0)},id)
 await shot('roof'+id)
}
}

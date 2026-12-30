module.exports=async({page,baseURL,outputDir})=>{
 await page.setViewportSize({width:1366,height:768})
 await page.goto(baseURL)
 await page.click('nav .gold')
 await page.mouse.move(680,400)
 await page.evaluate(()=>window.addEventListener('contextmenu',e=>window.blocked=e.defaultPrevented))
 const log={}
 const read=expr=>page.evaluate(expr)
 const check=async (label,expr)=>{
  log[label]=await read(expr)
  require('fs').writeFileSync(outputDir+'/mouse.json',JSON.stringify(log))
  if(!log[label])throw Error(label)
 }
 await check('play','p.on&&buffer<=0')
 for(const button of ['left','right']){
  const click={button}
  await page.mouse.click(680,400,click)
  await page.waitForTimeout(155)
  const short=await read('-p.y')
  await page.waitForFunction(()=>p.on)
  await page.keyboard.down('d')
  await page.mouse.down(click)
  await page.waitForTimeout(245)
  const long=await read('-p.y')
  await page.mouse.up(click)
  await page.keyboard.up('d')
  log[button]=[short,long]
  if(!(short>0&&long>short))throw Error(button)
  await check(button+' release','!keys.MouseLeft&&!keys.MouseRight&&p.x>58')
  await page.click('[data-action=restart]')
  await check('restart','p.on&&buffer<=0')
 }
 await check('contextmenu','window.blocked')
 await page.click('.sound-toggle')
 await check('mute','p.on&&buffer<=0')
 await page.click('[data-action=pause]')
 await page.click('[data-screen=overlay] .gold')
 await check('resume','p.on&&buffer<=0')
 await page.keyboard.press('Space')
 await page.waitForTimeout(100)
 await check('Space','p.y<0')
 await page.evaluate(()=>{save.open=1;start(1)})
 await page.waitForTimeout(220)
 await page.screenshot({path:outputDir+'/level2.png'})
}

module.exports=async({page,baseURL,outputDir})=>{
 const fs=require('fs'),out=[]
 await page.goto(baseURL)
 await page.waitForSelector('nav .gold');if(await page.locator('#expand').count())throw Error('Unexpected fullscreen icon')
 async function capture(name){
 await page.waitForTimeout(240)
 const data=await page.evaluate(()=>{
 const r=document.querySelector('canvas').getBoundingClientRect()
 return {w:innerWidth,h:innerHeight,full:!!document.fullscreenElement,notice:!document.querySelector('#notice').hidden,filled:r.x===0&&r.y===0&&Math.abs(r.width-innerWidth)<1&&Math.abs(r.height-innerHeight)<1,clipped:[...document.querySelectorAll('button')].filter(b=>{let r=b.getBoundingClientRect();return r.width&&(r.x<0||r.y<0||r.right>innerWidth+1||r.bottom>innerHeight+1)}).map(b=>b.innerText)}
 })
 out.push([name,data]);fs.writeFileSync(outputDir+'/display.json',JSON.stringify(out))
 await page.screenshot({path:outputDir+'/'+name+'.png'})
 }
 for(let [width,height] of [[390,844],[320,568],[844,390],[1366,768]]){
 await page.setViewportSize({width,height});await capture('screen'+width)
 }
 await page.keyboard.press('f');await capture('fullscreen')
 if(await page.evaluate(()=>!!document.fullscreenElement))await page.keyboard.press('f')
 await page.click('nav .gold');await page.keyboard.down('d');await page.waitForTimeout(200);await page.keyboard.up('d');await capture('game')
 await page.keyboard.press('Escape');await capture('pause')
}

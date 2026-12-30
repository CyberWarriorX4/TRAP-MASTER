module.exports=async({page,baseURL,outputDir})=>{
 const fs=require('fs'),screens=new Set()
 await page.setViewportSize({width:320,height:568})
 await page.goto(baseURL)
 await page.waitForSelector('nav .gold')
 const capture=async i=>{
 await page.evaluate(i=>{save.open=99;start(i)},i)
 await page.waitForTimeout(230)
 const state=await page.evaluate(()=>({scene:stageRoot.dataset.scene,background:getComputedStyle(stageRoot,stageRoot.dataset.scene==='9'?null:'::before').backgroundImage.length,mode,n}))
 if(state.background<80||state.mode!=='gameplay'||state.n!==i)throw Error(JSON.stringify(state))
 screens.add(state.scene)
 await page.screenshot({path:outputDir+'/level'+(i+1)+'.png'})
 }
 for(let i=0;i<100;i+=10)await capture(i)
 if(screens.size!==10)throw Error('scene count '+screens.size)
 await page.setViewportSize({width:844,height:390})
 await capture(1)
 await capture(0)
 const result=await page.evaluate(()=>{
 let count=0
 for(let i=0;i<100;i++){
 start(i)
 if(stageRoot.dataset.scene===String(locationFor(i)))count++
 }
 home()
 return {count,title:stageRoot.dataset.scene}
 })
 fs.writeFileSync(outputDir+'/levels.json',JSON.stringify(result))
}

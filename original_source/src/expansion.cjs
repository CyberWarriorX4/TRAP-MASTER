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
 const wait=ms=>page.waitForTimeout(ms)
 const rotate=async(width,height)=>{await page.setViewportSize({width,height});await wait(190)}
 await shot('title')
 await tap('[data-action=modes]')
 let r=await page.locator('.pages button').nth(1).boundingBox()
 await press('touchStart',[{x:r.x+20,y:r.y+14,id:1}])
 check(await read("!!document.querySelector('.pages .is-down')"),'pressed')
 await press('touchCancel',[]);await wait(80)
 check(await read("!document.querySelector('.pages .is-down')"),'cancel')
 await tap('.pages button:nth-child(2)');await wait(120)
 await shot('modes')
 await tap('[data-rule="4"]');await tap('.card .pair button:last-child');await tap('nav .gold');await wait(300)
 check(await read("mode==='gameplay'&&save.rule===4"),'touch mode')
 await shot('night')
 await tap('[data-action=pause]');await shot('pause')
 await read('home();modesMenu(2)')
 await rotate(320,568);await shot('small')
 check(await read("[...document.querySelectorAll('.card button')].filter(b=>b.offsetWidth).every(b=>b.getBoundingClientRect().bottom<=568&&parseInt(getComputedStyle(b).fontSize)>=16)"),'buttons')
 await tap('[data-rule="9"]');await tap('.card .pair button:last-child');await tap('nav .gold');await wait(400)
 await shot('boss')
 await read("window.ends=0;window.oldEnd=Mable.round.end.bind(Mable.round);Mable.round.end=(...args)=>{window.ends++;return window.oldEnd(...args)};void 0")
 const duel=()=>read(`(()=>{
 keys={Space:true};buffer=.1
 for(let i=0;i<2000&&!dead&&!won;i++){
 keys.KeyD=phase===2&&meteorX&&p.x<126
 if(p.on&&!reflected&&shotX-p.x<[124,144,164][phase])buffer=.1
 tick(1/120)
 }
 return !!won
 })()`)
 check(await duel(),'boss victory')
 await wait(1200);await shot('result')
 await tap('[data-screen=result] .gold');await wait(100)
 check(await duel(),'retry');await wait(1200)
 check(await read('window.ends===2&&save.open===0&&save.duelBest>0'),'round ends and campaign')
 await page.reload();await page.waitForSelector('nav .gold')
 check(await read("save.rule===9&&save.duelBest>0&&save.slots.length===12"),'restored')
 await rotate(844,390)
 for(const i of [5,6,7,8,10,11]){
 await read('home();chooseRule('+i+');start(0)')
 await wait(260);await shot('rule'+i)
 }
 await read('home();modesMenu(2)');await shot('wide')
}

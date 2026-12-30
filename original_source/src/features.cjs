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
 const modes=async i=>{await tap('[data-action=modes]');await tap('[data-rule="'+i+'"]');await tap('.card>button:last-child')}
 const leave=async()=>{await tap('[data-action=pause]');await tap('.card button:last-child')}
 const route=async()=>read(`(()=>{
 let targets=hazards.filter(h=>h.k!=='5'&&(h.k!=='I'||world>5)).map(h=>h.x+(h.k==='I'?128:h.k==='C'?-114:'WPM012346789'.includes(h.k)?-103:-83))
 for(let j=0;j<tiles.length-1;j++){
 let t=tiles[j];if(t.type!=='stone')targets.push(t.x-31)
 if(tiles[j+1].x>t.x+t.w)targets.push(t.x+t.w-32)
 }
 targets.sort((a,b)=>a-b);keys={KeyD:true,Space:true}
 for(let f=0;f<6000&&!dead&&!won;f++){
 if(p.x>=targets[0]){buffer=.12;targets.shift()}
 tick(1/120)
 }
 keys={}
 return won>0
 })()`)
 const start=i=>page.evaluate(i=>start(i),i)
 await shot('title');await tap('[data-action=modes]');await shot('modes')
 await tap('[data-action=ghost]');check(await read('!save.ghost'),'toggle')
 await tap('[data-action=ghost]');await tap('.card>button:last-child')
 await tap('nav .gold');await wait(100)
 await press('touchStart',[{x:134,y:765,id:1}]);await wait(280);await press('touchEnd',[])
 await wait(180)
 let old=await read('p.x')
 await rotate(844,390);await shot('wide')
 check(await read("mode==='gameplay'&&Math.abs(p.x-"+old+")<1&&H<504&&n===0"),'rotate wide')
 await rotate(320,568);await shot('short')
 check(await read("mode==='gameplay'&&H>800&&n===0"),'rotate portrait')
 await tap('[data-action=restart]');await wait(290)
 check(await read('echoLength>0&&echo[echoLength-6]>p.x'),'ghost')
 await shot('ghost')
 await leave();await modes(1);await tap('nav .gold')
 check(await read("hazards[0].k==='K'&&hazards.at(-1).k==='F'&&tiles.some(t=>t.type==='D')"),'troll')
 await shot('troll');check(await route(),'troll win');await wait(1200);await shot('earned')
 await tap('[data-screen=result] button:last-child');await tap('[data-action=skins]');await shot('skins')
 await tap('[data-skin="2"]');await tap('.card .pair button:last-child')
 await shot('costume')
 await page.reload();await page.waitForSelector('nav button')
 await wait(550);await shot('reload')
 check(await read("costumes.get(20)?.width>=atlases.idle.frameWidth&&costumes.get(20).getContext('2d').getImageData(0,0,atlases.idle.frameWidth,atlases.idle.frameHeight).data.some((v,i)=>i%4===3&&v>90)"),'visible armor')
 check(await read('save.skin===2&&save.rule===1&&save.medals===7'),'saved unlock')
 await modes(2);await tap('nav .gold');await start(1)
 check(await read('flags.length===0&&cp===0'),'extreme no flags')
 await read('p.x=800;kill()');await wait(600);check(await read('p.x===58'),'full restart')
 check(await route(),'extreme win');await wait(1150)
 await tap('[data-screen=result] button:last-child')
 await modes(3);await tap('nav .gold');await start(0);await wait(250)
 check(await read('!startedRace&&time===0'),'timer waits')
 await shot('race');check(await route(),'race win');await wait(1150)
 check(await read('save.sprints[0]>0&&save.sprints[0]<=par'),'record')
 await shot('raceWin')
 await tap('[data-screen=result] button:last-child');await modes(0);await tap('nav .gold')
 await read('save.open=9;start(9)');await wait(1550);await shot('boss')
 await wait(900);check(await read('attempt>0'),'boss catches')
 await start(9);check(await route(),'boss escape');await wait(1200)
 await tap('[data-screen=result] button:last-child')
 await rotate(844,390);await tap('[data-action=awards]');await shot('awards')
 check(await read("save.medals===63"),'all rewards')
 await tap('.card .pair button');await shot('wideSkins')
 await tap('.card .pair button:last-child');await shot('wideTitle')
 await tap('[data-action=modes]');await shot('wideModes')
}

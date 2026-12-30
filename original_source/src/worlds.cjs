const fs=require('fs'),params=require('./game-params.json'),P=Object.fromEntries(Object.entries(params).map(([k,v])=>[k,v.value]))
let p,n,tiles,end,time,dead,buffer,keys={},save={rule:0,ghost:true,deaths:Array(100).fill(0)}
function screen(){} function eventFX(){} function begin(){} function checkpoint(){} function complete(){}
let source=fs.existsSync('src/core.tmp')?fs.readFileSync('src/core.tmp','utf8'):fs.readFileSync('src/game.html','utf8').split('// Course alphabet')[1].split('function box')[0].split('\n').slice(1).join('\n')
const assert=require('node:assert/strict')
function restartWorld(){}
eval(source+`
function solve(i){
 keys={};save.level=i;start(i)
 let targets=hazards.filter(h=>!(h.id>50)&&h.k!=='5').map(h=>h.x+(h.id?-103:h.k==='I'?135:h.k==='C'?-114:'WPM012346789JZEUVXY'.includes(h.k)?-103:-83))
 for(let j=0;j<tiles.length-1;j++){
 let t=tiles[j];if(t.type!=='stone')targets.push(t.x-31)
 if(tiles[j+1].x>t.x+t.w)targets.push(t.x+t.w-32)
 }
 targets=targets.filter(x=>x>p.x).sort((a,b)=>a-b)
 keys={KeyD:true,Space:true}
 for(let f=0;f<6000&&!dead&&!won;f++){
 if(p.x>=targets[0]){buffer=.12;targets.shift()}
 tick(1/120)
 }

 if(!won)throw Error([save.rule,i,p.x,p.y,targets[0],hazards.find(h=>Math.abs(h.x-p.x)<130)?.id])
}
for(let id=1;id<=100;id++){
 save.rule=20;save.design=[id];solve(0)
 assert.equal(hazards[0].id,id)
 spawn(true);assert.equal(hazards[0].age,-1)
}
for(let id of [21,22,23,25]){
 save.rule=20;save.design=[id];start(0);keys={KeyD:true}
 let h=hazards[0],moved=false
 for(let j=0;j<180;j++){const before=p.x;tick(1/120);if(Math.abs(before-p.x)>3){moved=true;break}}
 assert.ok(moved&&h.used,'warp '+id)
}
for(let r of [3,4,6,12,13,14,16,17,19,23]){
 save.rule=r
 for(let i=0;i<120;i++)solve(i)
 console.log(r,'120')
}
save.rule=12;save.level=25;start(25);kill();for(let i=0;i<53;i++)tick(1/120)
assert.equal(n,20);assert.equal(flags.length,0)
save.rule=18;start(0);keys={};p.x=98;mate.x=171;tick(1/120);assert.ok(duoOpen)
p.x=mate.x=432;tick(1/120);assert.ok(won)
save.rule=22;start(0);mate.x=430;tick(1/120);assert.equal(champ,2)
console.log('all traps, hardcore reset, co-op, race')
`)

const fs=require('fs'),params=require('./game-params.json'),P=Object.fromEntries(Object.entries(params).map(([k,v])=>[k,v.value]))
let p,n,tiles,end,time,dead,buffer,keys={},save={rule:0,ghost:true,deaths:Array(100).fill(0)}
function screen(){} function eventFX(){} function begin(){} function checkpoint(){} function complete(){}
let source=fs.existsSync('src/core.tmp')?fs.readFileSync('src/core.tmp','utf8'):fs.readFileSync('src/game.html','utf8').split('// Course alphabet')[1].split('function box')[0].split('\n').slice(1).join('\n')
const assert=require('node:assert/strict')
eval(source+`
let sk=0,checkpoints=0,ports=0
for(const rule of [7,10,16,19]){
 save.rule=rule
 for(let level=0;level<120;level++){
  start(level)
  const enabled=isBoss()
  for(let i=0;i<135;i++)tick(1/120)
  if(enabled){
   sk++;assert(hunter.x>-158&&hunter.age>1&&hunter.state!=='idle')
   const before=hunter.age
   if(rule===7){
    for(let o=1;o<=3;o++){
     let obj=pickups.find(k=>k.order===o)
     p.x=obj.x;p.y=obj.y+20;tick(1/120);assert.equal(objective,o)
    }
   }
   if(rule===10){p.x=warps[1].x;p.y=0;tick(1/120);assert(warps[1].used)}
   p.x=110;stalk(1/120);assert(hunter.age>before)
   hunter.x=220;stalk(1/120);assert(hunter.x<220&&hunter.look<0)
   kill();for(let j=0;j<68;j++)tick(1/120)
   assert(!dead&&hunter.age>0&&hunter.x<p.x)
  }
  for(let i=1;i<=flags.length;i++){
   cp=i;spawn();assert.equal(p.x,flags[i-1].x)
   let u=hunter.x;tick(1/120);if(enabled)assert(hunter.x>u)
   checkpoints++
  }
 }
}
save.rule=25
for(let r=1;r<=100;r++){
 save.rift=r;start(0)
 assert(rifts.length>0)
 for(let i=0;i<rifts.length;i++){
  const h=rifts[i]
  for(let v of h.ports){
   p.x=h.left+v.x;p.y=0;stepRift(h,0)
   assert(v.used&&!dead&&p.x===h.left+v.to&&p.y===v.y)
   tick(1/120);assert(!dead);ports++
  }
  spawn()
  for(let f=0;f<460;f++){
   p.x=h.left+123;p.y=-440;h.age=f/120
   stepRift(h,0)
   for(let j=0;j<h.count;j++){
    const b=h.fx[j]
    assert([b.x,b.y,b.w,b.h].every(Number.isFinite))
    if(b.hot&&b.h>2) {p.x=b.x+b.w/2;p.y=b.y+Math.min(b.h,28);assert(zone(b.x,b.y,b.w,b.h))}
   }
  }
  spawn()
  if(h.type==='r'&&[1,2,3,4,10].includes(h.v)||h.type==='l'&&h.v===9){
   p.x=h.left+103;tick(1/120);assert(p.mirrored)
   p.x=h.left+431;tick(1/120);assert(!p.mirrored)
  }
  if(h.type==='a'){
   p.x=h.left+220;p.y=[2,6].includes(h.v)?61:0
   h.age=1.2;stepRift(h,0);assert(h.safe&&!dead)
  }
 }
 for(let i=1;i<=flags.length;i++){cp=i;spawn();tick(1/120);assert(!dead&&!p.mirrored);checkpoints++}
 start(0);assert(!p.mirrored&&cp===0&&rifts.every(h=>!h.built&&h.age===-1))
 kill();for(let i=0;i<54;i++)tick(1/120);assert(!dead&&!p.mirrored)
}
console.log({sk,checkpoints,ports})
`)

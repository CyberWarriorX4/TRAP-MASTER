const fs=require('fs'),params=require('./game-params.json'),P=Object.fromEntries(Object.entries(params).map(([k,v])=>[k,v.value]))
let p,n,tiles,end,time,dead,buffer,keys={},save={rule:0,ghost:true,deaths:Array(100).fill(0)}
function screen(){} function eventFX(){} function begin(){} function checkpoint(){} function complete(){}
let source=fs.existsSync('src/core.tmp')?fs.readFileSync('src/core.tmp','utf8'):fs.readFileSync('src/game.html','utf8').split('// Course alphabet')[1].split('function box')[0].split('\n').slice(1).join('\n')
eval(source+`
let fails=0,total=0,seen=new Set
for(let rule=0;rule<4;rule++){save.rule=rule;seen.clear();for(let i=0;i<(rule?120:1100);i++){
 start(i)
 let signature=JSON.stringify([tiles,hazards]);if(seen.has(signature))throw Error(i);seen.add(signature)
 for(let m=0;m<=flags.length;m++){
 total++;start(i);cp=m;spawn()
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
 if(!won||rule===3&&time>par){fails++;console.log(i,m,Math.round(p.x),Math.round(p.y),targets[0],hazards.find(h=>Math.abs(h.x-p.x)<110)?.k,hazards.find(h=>Math.abs(h.x-p.x)<130)?.id)}
 }
}
console.log({rule,fails,total,unique:seen.size})}
save.rule=0
if(fails)process.exitCode=1
`)
const assert=require('node:assert/strict')
eval(source+`
save.rule=0;const tested=new Set
function unlockForContact(){
 if(latch){latch.down=latch.key=true;latch.lift=1}
}
start(1);keys={}
p.x=latch.door;tick(1/120);assert.equal(p.x,latch.door-34)
p.x=latch.pad;tick(1/120);assert.ok(latch.down&&!latch.key)
p.x=latch.saw;p.y=-107;tick(1/120);assert.ok(latch.key)
for(let j=0;j<36;j++)tick(1/120)
assert.equal(latch.lift,1);spawn();assert.ok(!latch.down&&!latch.key)
let pit=pits[0];p.x=pit.x+pit.w/2;p.y=pit.y+120;unlockForContact();tick(1/120);assert.ok(dead)

for(let i=0;i<100;i++){
 start(i)
 for(let a of hazards.slice()){
 if(a.id||tested.has(a.k))continue
 start(i);keys={};unlockForContact()
 let h=hazards.find(t=>t.k===a.k)
 p.x=h.x;p.y=h.y
 if(h.k==='5'){p.y-=50;tick(1/120);assert.ok(dead);spawn()}
 else if(h.k==='I'){tick(1/120);assert.equal(p.gr,-1);p.x+=h.size+5;tick(1/120);assert.equal(p.gr,1)}
 else{
 for(let j=0;j<320&&!dead;j++)tick(1/120)
 assert.ok(dead,h.k)
 for(let j=0;j<54;j++)tick(1/120)
 assert.equal(dead,0);assert.equal(p.x,58)
 }
 tested.add(h.k)
 }
 for(let a of tiles.slice()){
 if(tested.has(a.type)||a.type==='stone')continue
 start(i);keys={};unlockForContact();let t=tiles.find(t=>t.type===a.type)
 p.x=t.x+t.w/2;p.y=t.y
 for(let j=0;j<310&&!dead;j++)tick(1/120)
 if(a.type==='L'){assert.ok(p.on&&p.y===t.y);assert.notEqual(t.y,t.base)}
 else assert.ok(dead,t.type)
 tested.add(a.type)
 }
}
start(99);keys={}
for(let j=0;j<360&&!dead;j++)tick(1/120)
assert.ok(dead)
start(9);p.x=goal-65;p.y=tiles.at(-1).y;tick(1/120);assert.ok(end>goal)
start(8);unlockForContact();let flag=flags[0];p.x=flag.x;p.y=flag.y;tick(1/120);assert.equal(cp,1)
kill();for(let j=0;j<54;j++)tick(1/120);assert.equal(p.x,flag.x)
start(0);keys={KeyA:true};for(let j=0;j<100;j++)tick(1/120);assert.equal(p.x,11)
function height(hold){start(0);keys={Space:hold};buffer=.1;let y=0;for(let j=0;j<120;j++){tick(1/120);y=Math.min(y,p.y)}assert.ok(p.on);return -y}
assert.ok(height(true)>height(false)*2)
console.log('trap contacts',Array.from(tested),'pursuit, moving gate, checkpoint, wall and jump verified')
`)

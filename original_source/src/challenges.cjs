const fs=require('fs'),params=require('./game-params.json'),P=Object.fromEntries(Object.entries(params).map(([k,v])=>[k,v.value]))
let p,n,tiles,end,time,dead,buffer,keys={},save={rule:0,ghost:true,deaths:Array(100).fill(0)}
function screen(){} function eventFX(){} function begin(){} function checkpoint(){} function complete(){}
let source=fs.existsSync('src/core.tmp')?fs.readFileSync('src/core.tmp','utf8'):fs.readFileSync('src/game.html','utf8').split('// Course alphabet')[1].split('function box')[0].split('\n').slice(1).join('\n')
const assert=require('node:assert/strict')
eval(source+`
function run(frames){for(let j=0;j<frames&&!won&&!dead;j++)tick(1/120)}
save.rule=5;start(0);keys={};run(320);assert.ok(reverseNow);keys={KeyD:true};run(20);assert.ok(p.x<58)
save.rule=6;start(0);buffer=.1;run(2000);assert.ok(dead)
save.rule=7;start(0);keys={KeyD:true};run(490);assert.equal(p.x,755)
for(const order of [1,2,3]){const o=pickups.find(o=>o.order===order);p.x=o.x;p.y=o.y;run(1);assert.equal(objective,order)}
save.rule=10;start(0);run(70);assert.ok(warps[0].used&&p.x<150);run(200);assert.ok(warps[1].used&&p.x>620)
save.rule=11;start(0);buffer=.1;keys={};run(460);assert.ok(dead)
for(let i=0;i<100;i++){
 start(i);keys={KeyD:true,Space:true}
 for(let j=0;j<2400&&!dead&&!won;j++){
 if(p.on&&p.x<goal-220&&p.x%178>=60)buffer=.11
 tick(1/120)
 }
 if(!won)throw Error('lava '+[i,p.x,p.y,lavaY])
}
save.rule=9
function battle(range){
 start(0);keys={Space:true};buffer=.1
 for(let i=0;i<2000&&!dead&&!won;i++){
 keys.KeyD=phase===2&&meteorX&&p.x<126
 if(p.on&&!reflected&&shotX-p.x<range[phase])buffer=.1
 tick(1/120)
 }
 return phase
}
let ranges=[]
for(let i=0;i<3;i++){
 let valid=[]
 for(let j=60;j<210;j+=4)if(battle([...ranges,j])>i)valid.push(j)
 console.log(i,valid);assert.ok(valid.length);ranges.push(valid[Math.floor(valid.length/2)])
}
assert.equal(battle(ranges),3);assert.ok(won)
console.log('duel',ranges,'100 lava courses, timeout, reverse, keys, portals')
`)

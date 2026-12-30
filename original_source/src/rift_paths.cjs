const fs=require('fs'),params=require('./game-params.json'),P=Object.fromEntries(Object.entries(params).map(([k,v])=>[k,v.value]))
let p,n,tiles,end,time,dead,buffer,keys={},save={rule:0,ghost:true,deaths:Array(100).fill(0)}
function screen(){} function eventFX(){} function begin(){} function checkpoint(){} function complete(){}
let source=fs.existsSync('src/core.tmp')?fs.readFileSync('src/core.tmp','utf8'):fs.readFileSync('src/game.html','utf8').split('// Course alphabet')[1].split('function box')[0].split('\n').slice(1).join('\n')
const assert=require('node:assert/strict')
eval(source+`
save.rule=25
function snap(moves){
 return {a:{...p},ds:[exitStep,exitAge,exitY,exitVisible,end,cp],hu:{...hunter},r:rifts.map(h=>({...h,fx:[],parts:h.parts.map(b=>({...b})),ports:h.ports.map(b=>({...b}))})),bu:buffer,e:elapsed,moves}
}
function put(state){
 p={...state.a};dead=won=0;buffer=state.bu;elapsed=time=state.e
 ;[exitStep,exitAge,exitY,exitVisible,end,cp]=state.ds;hunter={...state.hu}
 rifts=state.r.map(h=>({...h,fx:[],parts:h.parts.map(b=>({...b})),ports:h.ports.map(b=>({...b}))}))
}
function advance(choice,steps){
 keys={KeyD:[1,2,5].includes(choice),Space:choice===2||choice===3||choice===6,KeyA:choice>=4&&choice!==5}
 if(choice===2||choice===5||choice===6)buffer=.13
 for(let i=0;i<steps&&!dead&&!won;i++)tick(1/120)
}
function path(id){
 save.rift=id;start(0);let group=[snap('')],best=0
 const width=+(process.env.WIDTH||36),steps=+(process.env.STEPS||12)
 for(let step=0;step<Math.max(82,rifts.length*57)&&group.length;step++){
 const seen=new Map()
 for(let state of group){
 for(let choice of (state.a.on||state.a.coyote>0?[1,2,5,0,4]:state.a.u<0?[2,1,0,3,4]:[1,0,4,2])){
 put(state);advance(state.a.mirrored&&choice===2?6:choice,steps)
 if(dead||p.y>92)continue
 const moves=state.moves+(state.a.mirrored&&choice===2?6:choice)
 if(won){
 start(0)
 for(let c of moves)advance(+c,steps)
 if(!won)throw Error('trace '+id)
 console.log(id,moves.length);return true
 }
 best=Math.max(best,p.x)
 const key=[Math.round(p.x/10),exitStep,cp,rifts[0].built,Math.round(p.u/120),Math.round(p.y/10),Math.round(p.v/120),Math.floor(rifts[0].age*3)].join()
 if(!seen.has(key))seen.set(key,snap(moves))
 }
 }
 const all=[...seen.values()].sort((a,b)=>(id===74?((b.ds[0]?3000-b.a.x:b.a.x)-(a.ds[0]?3000-a.a.x:a.a.x)):b.a.x-a.a.x))
 group=all.slice(0,Math.ceil(width*.55))
 if(all.length>group.length)for(let j=group.length;j<all.length;j+=Math.max(1,Math.ceil((all.length-group.length)/(width*.45))))group.push(all[j])
 }
 console.log('miss',id,Math.round(best),hazards.map(h=>h.x));return false
}
let misses=[]
for(const i of (process.argv.length>2?process.argv.slice(2).map(Number):Array.from({length:100},(_,i)=>i+1)))if(!path(i))misses.push(i)
console.log({misses});if(misses.length)process.exitCode=1
`)

const fs=require('fs'),assert=require('node:assert/strict')
let source=fs.readFileSync('src/game.html','utf8').split('const testTerm=')[1].split('function settings()')[0]
let save={wins:0},persist={status:()=>({status:'ready'}),commit(){}},window={},watch=null,dead=0,won=1,playing=false,document={hidden:false},mode='result',card={},$=()=>card
eval('const testTerm='+source+`
;(async()=>{
 const ads=[]
 const host=window.TrapMasterCommerce={platform:'web',authorized:true,restore:async()=>null,ready:()=>true,interstitial:async()=>ads.push(save.wins)}
 for(let i=1;i<=30;i++){
  save.wins=i;mode='gameplay';playing=true;await afterClear()
  assert.equal(ads.length,Math.floor((i-1)/10))
  playing=false;mode='result';await afterClear();await afterClear()
 }
 assert.deepEqual(ads,[10,20,30])
 const now=Date.now()
 const m=host.restore=async()=>({start:now-60,expires:now+testTerm-60,verified:true})
 save.wins=40;await afterClear();assert.equal(ads.length,3)
 host.restore=async()=>({...await m(),cancelled:true})
 save.wins=50;await afterClear();assert.equal(ads.length,3)
 host.platform='android'
 host.restore=async()=>({start:now-testTerm-60,expires:now-60,verified:true})
 save.wins=60;await afterClear();assert.equal(ads.length,4)
 host.ready=()=>false;save.wins=70;await afterClear();assert.equal(ads.length,4)
 host.restore=async()=>{throw Error('offline')};save.wins=80;await afterClear()
 assert(!adOpen&&!card.inert)
 assert.equal(sandboxBilling.confirm(false),null)
 assert(eligible(sandboxBilling.confirm(true),Date.now()))
 sandboxBilling.cancel();assert(sandboxBilling.restore().cancelled)
 console.log('simulated ads',ads)
})()
`)

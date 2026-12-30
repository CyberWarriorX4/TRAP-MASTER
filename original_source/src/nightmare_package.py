from pathlib import Path
import json,zipfile
from PIL import Image, ImageChops
base=Path(__file__).parent
root=base/'Extreme_Nightmare_Obstacles'
data=(root/'manifest.json').read_text()
viewer="""<!doctype html><html lang="ms"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Trap Master · Extreme Nightmare</title>
<style>
*{box-sizing:border-box}body{margin:auto;max-width:740px;background:#100e20;color:#fcf1ce;font:16px system-ui;text-align:center;padding:3vh 16px}h1{font:700 1rem monospace;letter-spacing:.16em;color:#ffb834}h2{font-size:1.4rem}button,select,a{font:inherit;padding:10px;color:#faf1d3;background:#34294b;border:1px solid #916983;border-radius:6px;min-height:46px;max-width:100%;cursor:pointer}button:hover,a:hover{background:#57406e}canvas{display:block;margin:18px auto;width:min(76vh,100%,640px);height:auto;image-rendering:pixelated;background:repeating-conic-gradient(#201d38 0 25%,#292542 0 50%) 0 0/32px 32px;border:2px solid #64455e}section{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:12px 0}a{text-decoration:none}p{color:#83f7d4;font:17px monospace}button:disabled{opacity:.56}
</style>
<h1>TRAP MASTER / 50</h1><h2>Extreme Nightmare</h2><select aria-label="Perangkap"></select>
<canvas width="320" height="192"></canvas><p></p><div id="hint"></div>
<section><button id="prev">◀</button><button id="play">Jeda</button><button id="next">▶</button><button id="hit">Perlanggaran</button></section>
<section><a id="png">PNG</a><a id="sheet">Spritesheet</a><a id="info">JSON</a></section>
<script>
const all=DATAHERE,select=document.querySelector('select'),g=document.querySelector('canvas').getContext('2d'),el=id=>document.getElementById(id)
let item,im,j=0,run=true,boxes=false,timer
all.forEach(a=>select.add(new Option(a.id+' · '+a.name)))
function redraw(){
 clearTimeout(timer)
 if(!im.complete||!im.naturalWidth)return
 const f=item.frames[j]
 g.clearRect(0,0,320,192);g.drawImage(im,j*320,0,320,192,0,0,320,192)
 if(boxes)for(const c of f.colliders){
 g.beginPath()
 if(c.shape==='circle')g.arc(c.x,c.y,c.r,0,2*Math.PI)
 else if(c.kind)g.rect(c.x,c.y,c.w,c.h)
 else{c.points.forEach(([x,y])=>g.lineTo(x,y));g.closePath()}
 g.fillStyle='#f5538260';g.strokeStyle='#98ffbf';g.fill();g.stroke()
 }
 document.querySelector('p').textContent=(j+1)+' / '+item.frames.length+' · '+f.phase+' · '+f.ms+' ms'
 el('play').textContent=run?'Jeda':'Main'
 el('hit').style.color=boxes?'#84ffb6':''
 if(run&&f.ms)timer=setTimeout(()=>{j=(j+1)%item.frames.length;redraw()},f.ms)
}
function pick(){
 clearTimeout(timer);item=all[select.selectedIndex];j=0;im=new Image();im.onload=redraw;im.src=item.sheet
 el('hint').textContent=item.tier+' · '+item.solution;el('png').href=item.image;el('sheet').href=item.sheet;el('info').href=item.category+'/'+item.image.split('/').pop().replace('.png','.json')
 for(const id of ['prev','next','play'])el(id).disabled=item.frames.length===1
}
select.onchange=pick
el('play').onclick=()=>{run=!run;redraw()}
el('hit').onclick=()=>{boxes=!boxes;redraw()}
for(const id of ['prev','next'])el(id).onclick=()=>{run=false;j=(j+item.frames.length+(id==='next'?1:-1))%item.frames.length;redraw()}
pick()
</script></html>"""
(root/'Preview.html').write_text(viewer.replace('DATAHERE',json.dumps(json.loads(data),separators=(',',':'))))
archive=base/'Extreme_Nightmare_Obstacles.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
 for f in sorted(root.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(base))

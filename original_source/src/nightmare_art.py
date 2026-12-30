"""Generate the Extreme Nightmare pixel mechanisms and engine-neutral collision tracks."""
import ceiling_art as px
from ceiling_art import art,rect,oval,poly,rnd,xy,line,bolt
from PIL import Image,ImageDraw
from pathlib import Path
import math,json,zipfile
from math import sin,cos,pi
root=Path(__file__).parent/'Extreme_Nightmare_Obstacles'
groups='Precision_Platforms Timing_Challenges Gravity_Physics Illusion_Challenges Nightmare_Combinations'.split()
tiers=['Very Hard','Extreme','Nightmare','Insane','Nearly Impossible']
names="Needle Platform|Disappearing Landing|Shifting Platforms|Micro Jump Challenge|Rotating Landing Platform|Uneven Platform Chain|Falling Staircase|Invisible Landing|Moving Gap|Collapsing Bridge Sequence|Triple Gate Timing|Rapid Spike Corridor|Rotating Barrier Corridor|Flashing Safe Zone|Delayed Trap Activation|Alternating Laser Passage|Moving Wall Corridor|Timed Platform Chain|Sequential Crusher Hall|Last-Second Exit|Gravity Switching Corridor|Low Gravity Jump|Heavy Gravity Zone|Sliding Ice Maze|Conveyor Chaos|Wind Tunnel|Reverse Momentum Zone|Bouncing Floor Maze|Rotating Gravity Room|Floating Platform Physics|Fake Exit Corridor|Invisible Wall Maze|Disappearing Floor Pattern|False Checkpoint|Shifting Door Maze|Fake Safe Platform|Mirror Control Corridor|Duplicate World|Moving Background Illusion|Changing Route Maze|Perfect Timing Gauntlet|Endless Falling Corridor|Multi-Direction Hazard Room|The Shrinking Arena|Chaos Platform Sequence|Precision Portal Gauntlet|Chase and Escape Corridor|The One-Path Challenge|Final Nightmare Tower|Impossible Gauntlet".split('|')
hints="Land on the centre pin.|Jump again as soon as the landing lights.|Aim for the moving sapphire while airborne.|Tap jump twice under the low beam.|Wait for the outer step to swing in.|Shorten the second jump.|Keep bouncing up the stairs.|Remember the ledge when its outline fades.|Stay with the travelling notch.|Run as the links drop behind you.|Cross each brass shutter when its core dims.|Hop over the live pair.|Jump as the blades sweep down.|Reach the raised shelter in the red pulse.|Move away from each pressure seal.|Watch the floor sockets for the next beam.|Jump the pair as the gap narrows.|Meet the lit pads on consecutive beats.|Dash under each raised anvil.|Clear the hurdle and catch the short green opening.|Ride the alternating ceiling bands.|Release early in the feather field.|Take off close to the heavy ledge.|Brake before the second icy lip.|Jump against the conveyor arrows.|Compensate for the gust in midair.|Rebuild speed after the magnet flips momentum.|Use alternating spring strengths.|Follow the rotating pull across the centre.|Leap before the weighted raft sinks.|Avoid every red door on the way across.|Look for glints at the hidden walls.|Follow the tiles that have just returned.|Jump over the banner or outrun its wake.|Use the door showing a green gem.|Leave the centre before the floor ignites.|Swap direction between the mirrors.|Use the solid lower route, ignore the reflection.|Keep your eyes on the brass studs.|Choose a gap as the columns rearrange.|Time the beam and land on the travelling ledge.|Sprint before the next span drops.|Thread the incoming crossfire.|Get through before the ring closes.|Track the tilting pad sequence.|Find the cyan portal while airborne.|Clear the hurdles ahead of the hunter.|Follow the real gem over the false steps.|Scale the tower before the steps break.|Link the moving pad, fading bridge, low gravity and false door.".split('|')
colors=['47ffd4','ffb63d','36d6ff','da7fff','fc4d70']
black='120e25';rim='e4e6ff';gold='ffb640';brass='9c502d';deep='292043';red='ff3157';mint='63ffce';blue='589bff'
def hit(kind,x,y,w,h):
 if w>0 and h>0:coll.append(dict(kind=kind,x=rnd(2*x),y=rnd(2*y),w=rnd(w*2),h=rnd(h*2)))
def bar(x,y,w,h,c):
 rect(x,y,w,h,black);rect(x+1,y+1,w-2,h-2,deep);rect(x+2,y+1,w-4,1,c);rect(x+1,y+h-2,w-2,1,'533560')
 if w>20 and h>=8:
  for i in [x+4,x+w-5]:bolt(i,y+4)
def light(x,y,c):
 oval(x,y,3,black);oval(x,y,2,c);rect(x,y-1,1,2,'ffffff')
def arrow(x,y,side,col):
 for v in range(4):rect(x+v*side,y-3+v,2,2,col);rect(x+v*side,y+3-v,2,2,col)
def pad(x,w,y=72,kind='solid',col=None,style=0):
 c=col or tint;x=rnd(x);y=rnd(y);left=x-w//2
 if kind!='ghost':hit(kind,left,y,w,9)
 if style==1:
  for q in range(left,left+w-3,6):rect(q,y,4,1,c)
  return
 poly(black,(left,y+5),(left+w-1,y+5),(left+w-6,y+13),(left+5,y+13))
 rect(left+5,y+8,w-10,3,'685172')
 bar(left,y,w,9,c);rect(left+2,y+2,w-4,1,'f8f6d8')
 for u in range(left+8,left+w-8,8):rect(u,y+4,4,2,'5f4565')
 if w>=17:
  light(x,y+7,c)
  if style==2:
   for u in range(left+7,left+w-7,9):arrow(u,y+5,1,c)
def floor():
 bar(2,72,156,12,tint);hit('solid',0,72,160,12)
 for i in range(5,150,15):
  rect(i,75,11,6,'48355f');rect(i+1,75,9,1,'947895')
  rect(i+3,78,4,1,tint if (i//15+frame)%4==0 else '251d37')
def cable(x,y,X,Y):
 line(x,y,X,Y,black,4);line(x,y,X,Y,'786b8f',2);line(x,y,X,Y,brass)
def rail(x,y,w):
 bar(x,y,w,6,gold)
 for i in range(x+5,x+w-4,6):rect(i,y+3,2,1,gold)
def hot(x,w=14,y=72,h=16):
 art('nxmouth',x,y-h/2,w,h);hit('danger',x-w/2+1,y-h+2,w-2,h-2)
 rect(x-w/2,y-2,w,2,red)
def crystal(x,y,c=mint):
 poly(black,(x,y-6),(x+5,y),(x,y+6),(x-5,y))
 poly(c,(x,y-4),(x+3,y),(x,y+4),(x-3,y));rect(x-1,y-2,1,3,rim)
def ray(x,top,bot,on):
 for y in [top-2,bot]:bar(x-6,y,13,5,red if on else mint)
 if on:
  rect(x-3,top,7,bot-top,red);rect(x-1,top,3,bot-top,'fff6b0');hit('danger',x-3,top,7,bot-top)
 else:
  for y in range(top+4,bot,9):rect(x,y,1,2,'73cea9')
def lamp(x,y,active):light(x,y,red if active else mint)
def arch(x,y,good=False,kind='danger',w=26):
 art('nxarch',x,y-20,w,40)
 crystal(x,y-29,mint if good else red)
 for i in (-1,1):rect(x+i*8,y-20,2,18,mint if good else red)
 if kind:hit(kind,x-w*.3,y-32,w*.6,32)
def hall(k,j):
 global tint,coll,frame
 frame=j;coll=[];tint=colors[(k-1)//10]
 px.pic=Image.new('RGBA',(160,96));px.d=ImageDraw.Draw(px.pic)
 f=j/12;a=f*2*pi;s=sin(a);c=cos(a);m=(1-c)*.5
 if k==1:
  for x in (57,103):cable(80,76,x,89);light(x,89,blue)
  art('nxheart',80,81,13,19);pad(80,10,63);crystal(80,44+5*s);line(80,53,80,60,'5bbce1');light(80,79,gold if j%3 else blue)
 elif k==2:
  art('nxclock',80,38,24,24,j*-30)
  for i in (-1,1):line(80+11*i,49,80+16*i,67,blue)
  pad(80,36,70,'ghost' if j>=8 else 'crumb',red if j>4 else mint,int(j>=8))
 elif k==3:
  rail(28,78,104);x=80+31*s;art('nxspool',x,80,19,19,-j*30);pad(x,30,63)
  for i in [-1,1]:arrow(80+i*41,57,i,mint)
 elif k==4:
  rail(6,25,148);hit('danger',6,25,148,8)
  for x in range(14,152,11):lamp(x,31,True)
  for x in [29,80,131]:pad(x,32,72)
  for x in [52,106]:art('nxsun',x,69,13,13,30*j);hit('danger',x-4,65,8,9)
 elif k==5:
  x=80+25*c;y=53+19*s;cable(80,53,x,y)
  art('nxspool',80,53,36,36,-j*30);pad(x,32,y)
 elif k==6:
  for i,(x,y,w) in enumerate([(21,67,26),(69,48,19),(136,71,31)]):
   pad(x,w,y);crystal(x,y-11+sin(a+i)*2)
 elif k==7:
  for i in range(3):
   y=70-i*12;x=28+i*52
   pad(x,37,y,'ghost' if j>=4+3*i else 'crumb',red if j>2+3*i else mint,int(j>=4+3*i))
   for q in range(3):rect(x+q*5-6,y+13+(j*2+q*4)%11,2,2,brass)
 elif k==8:
  art('nxeye',80,35+3*s,34,20);oval(80+4*c,35+3*s,3,black);pad(80,24,68,'solid','bcf6ff',int(j>2))
  for x in (48,112):crystal(x,67,blue)
 elif k==9:
  x=80+37*s
  for X in range(12,154,15):
   if abs(X-x)>24:hot(X,14,80,16)
  pad(x,32,64,'solid',mint,2)
 elif k==10:
  for i in range(6):
   x=15+26*i;pad(x,24,68,'ghost' if j>=4+i else 'link',red if j>=2+i else gold,int(j>=4+i))
   art('nxspool',x,83,11,11,j*30)
 elif k==11:
  floor()
  for i,x in enumerate([24,80,136]):
   h=[64,22,9,9,9,9,9,9,18,43,64,64][(j*(1+i)+i*3)%12]
   art('nxlock',x,6+h/2,26,h);hit('danger',x-10,6,20,h)
   lamp(x,8,h>33)
 elif k==12:
  floor()
  for i,x in enumerate(range(15,150,22)):
   high=(i+j//3)%2==0
   bar(x-8,65,16,8,red if high else mint)
   if high:
    for v in [-5,0,5]:poly(red,(x+v-2,66),(x+v,46),(x+v+2,66))
    hit('danger',x-7,48,14,21)
 elif k==13:
  floor()
  for x,phase in [(35,a),(125,-a+pi/2)]:
   art('nxblade',x,56,56,10,-math.degrees(phase))
   for r in range(-24,25,6):hit('danger',x+r*cos(phase)-3,53+r*sin(phase),6,6)
   art('nxspool',x,56,14,14,-j*30)
 elif k==14:
  floor();pad(80,30,44);art('nxheart',80,60,15,18)
  if j not in (0,1,2,11):
   for x in (34,126):
    rect(x-29,64,58,8,red);rect(x-27,66,54,2,'ffde6b');hit('danger',x-29,64,58,8)
  for x in [12,148]:light(x,61,mint if j in (0,1,2,11) else red)
 elif k==15:
  floor()
  for i,x in enumerate([30,80,130]):
   art('nxclock',x,62,19,19,-j*30);on=5+i<=j<=8+i
   if on:hot(x,28,72,38)
   lamp(x,48,on)
 elif k==16:
  floor();rail(5,6,150)
  for i,x in enumerate([22,60,100,138]):ray(x,14,68,(j-3*i)%12<4)
 elif k==17:
  floor()
  for i in (-1,1):
   x=80+i*(33+20*s)
   art('nxlock',x,53,18,38);hit('wall',x-8,36,16,36)
   arrow(x,23,-i,red)
 elif k==18:
  for i,x in enumerate([33,122]):
   off=(j-5*i)%12>=7
   pad(x,38,60+i*11,'ghost' if off else 'solid',mint,off);art('nxclock',x,32,18,18,-j*30)
 elif k==19:
  floor();rail(8,4,144)
  for i,x in enumerate([30,80,130]):
   y=20+38*max(0,cos(a-i*pi*.65))
   cable(x,8,x,y);art('nxmouth',x,y,30,28);hit('danger',x-12,y-12,24,24)
 elif k==20:
  floor();hot(31,26);hot(65,23)
  on=j not in [4,5,6,7]
  arch(130,72,not on,'danger' if on else None,37)
  art('nxclock',130,20,19,19,-30*j)
 elif k==21:
  floor();rail(4,3,152)
  for i in range(4):
   x=22+i*39;side=(-1)**i
   art('nxhook',x,36+side*3*s,22,22,0,side>0)
   hit('up' if side<0 else 'down',x-19,0,39,72)
   hot(x,16,72,15) if side<0 else None
 elif k==22:
  for i in range(5):
   x=22+i*29;y=70-(j*4+i*11)%56
   poly('8bfff8',(x-5,y),(x,y-6),(x+5,y),(x,y-3))
  for x in [13,147]:art('nxheart',x,79,17,23)
  hit('light',0,0,160,96)
 elif k==23:
  floor()
  for x in (40,117):
   art('nxgem',x,60,18,24);hit('danger',x-8,51,16,21)
   for y in (12,24):poly(red,(x-6,y+3*m),(x,y+6+3*m),(x+6,y+3*m))
  hit('heavy',0,0,160,96)
 elif k==24:
  for i,x in enumerate((27,78,131)):
   y=[64,72,55][i];pad(x,49,y,'solid','d1ffff')
   for z in range(-17,20,8):poly(blue,(x+z-4,y+10),(x+z+1,y+18+3*sin(a+z)),(x+z+4,y+10))
  hit('ice',0,0,160,96);hot(92,16)
 elif k==25:
  for i in range(4):
   x=i*40;side=(-1)**i;pad(x+20,35,72)
   for v in range(3):arrow(x+7+v*10+side*(j%5),65,side,gold if side>0 else blue)
   hit('right' if side>0 else 'left',x,54,40,18)
  hot(81,15,70,21)
 elif k==26:
  for x in [16,144]:
   art('nxfan',x,70,29,29,j*25)
  for i in range(6):
   x=16+(i*23-j*4)%130;y=15+i*6
   line(x,y,x+9,y,'93eade');arrow(x,y,-1,blue)
  pad(75,27,66);hit('wind',0,0,160,95)
 elif k==27:
  floor();art('nxhook',80,25,38,34,180)
  for i in (-1,1):
   arrow(80+i*(28-6*m),54,i,red);hot(80+i*49,14)
  hit('reverse',70,0,20,72)
 elif k==28:
  for i,x in enumerate([24,79,135]):
   y=64+5*sin(a+i)
   cable(x,y+2,x,86)
   for r in range(4):line(x-7,y+4+4*r,x+7,y+1+4*r,gold,2)
   pad(x,35,y,'spring' if i!=1 else 'strong',mint if i!=1 else red)
 elif k==29:
  floor();art('nxspool',80,36,49,49,j*30)
  for i in range(4):
   v=a+i*pi/2;crystal(80+34*cos(v),36+27*sin(v),mint if i==0 else gold)
  hit('spin',4,0,152,72);hot(113,19,72,14)
 elif k==30:
  y=58+14*f;pad(80,48,y,'weight')
  for x in (62,98):
   art('nxspool',x,20,18,18,j*30)
   line(x,26,x,y-1,gold,2)
  art('nxheart',80,y+13,13,14)
 elif k==31:
  floor()
  for i,x in enumerate((32,80,128)):
   arch(x,72,False,'danger',25)
   if i==j//4:art('nxmask',x,28,17,15)
 elif k==32:
  floor()
  for i,x in enumerate([38,115]):
   for y in range(22,72,5):rect(x,y,2,3,blue if (j+i*2)%6==0 else '615882')
   crystal(x,20,blue);hit('wall',x-3,22,7,50)
 elif k==33:
  for i in range(5):
   off=(j-i*2)%12<5;pad(16+i*32,30,68,'ghost' if off else 'solid',blue,off)
 elif k==34:
  floor();line(44,20,44,71,gold,3)
  poly(mint,(45,21),(74,24+5*s),(66,31),(74,40),(45,37))
  art('nxmask',53,30,14,14)
  hit('flag',39,22,10,50)
  for x in (79,111,143):
   if j>4:hot(x,18,72,20)
   else:lamp(x,69,False)
 elif k==35:
  floor()
  for i,x in enumerate((32,80,128)):
   active=j//4==i;arch(x,72,active,'next' if active else 'back')
   arrow(x,21,1 if active else -1,gold)
 elif k==36:
  pad(80,66,69,'solid',gold);art('nxeye',80,81,25,13);oval(80+4*c,81,2,red)
  if j>=5:
   for x in (60,80,100):hot(x,18,69,21)
 elif k==37:
  floor()
  for x in (26,134):art('nxmirror',x,43,27,58,0,x==26)
  for i in (-1,1):arrow(80+i*(21+6*c),30,-i,'de85ff')
  hit('mirror',26,0,108,80);hot(80,20)
 elif k==38:
  for i in range(3):
   x=28+i*53
   pad(x,38,70-i%2*9);pad(160-x,34,22+4*sin(a+i),'ghost','a08bb5')
   crystal(x,49+i%2*18,mint)
  art('nxeye',80,10,22,12)
 elif k==39:
  for i in range(4):
   x=18+((i*32+j*5)%125)
   art('nxtower',x,44,24,44+10*sin(a+i))
  for x in (23,81,137):pad(x,29,69,'solid',gold)
 elif k==40:
  floor()
  for i,x in enumerate([42,116]):
   y=15+42*(m if i else 1-m);art('nxlock',x,y,18,27);hit('danger',x-8,y-13,16,26)
   arrow(x,86,1 if i else -1,gold)
 elif k==41:
  x=49+16*s;pad(x,27,64)
  pad(121,31,70,'crumb',red)
  ray(84,12,73,j in (0,1,2,8,9,10,11))
 elif k==42:
  for i in range(5):
   x=17+i*31;y=48+i*6
   pad(x,28,y,'ghost' if j>=3+2*i else 'link',gold,int(j>=3+2*i))
   for v in (-1,1):rect(x+v*6,y+13+(j*2+i)%8,3,3,red)
 elif k==43:
  floor()
  for i in range(3):
   x=[35+19*s,80,125-17*s][i];y=[51,36+22*c,53][i]
   art('nxsun',x,y,23,23,-j*27);hit('danger',x-8,y-8,16,16)
 elif k==44:
  floor()
  for i in (-1,1):
   x=80+i*(67-47*f);art('nxmouth',x,56,21,33)
   hit('danger',x-9,41,18,31)
   arrow(x,20,-i,red)
  art('nxclock',80,29,25,25,-30*j)
 elif k==45:
  for i in range(3):
   x=27+i*52+12*sin(a+2*i);y=55+15*cos(a+2*i)
   art('nxspool',x,y+11,15,15,j*30);pad(x,25,y)
 elif k==46:
  floor()
  for i,x in enumerate([30,82,134]):
   good=i==(j//4+1)%3;y=49+int(7*sin(a+i))
   art('nxmirror',x,y-18,24,39);crystal(x,y-17,mint if good else red)
   hit('skip' if good else 'back',x-9,y-31,18,28)
  hot(126,36,72,19)
 elif k==47:
  floor();x=17+115*f
  art('nxmask',x,41,28,40);hit('hunter',x-10,18,20,54)
  for x in (55,120):hot(x,18)
 elif k==48:
  for x in (42,116):
   pad(x,34,67,'solid',mint);crystal(x,53+5*s)
  pad(80,29,39,'ghost',red);art('nxeye',80,29,23,15);hit('danger',68,36,24,9)
 elif k==49:
  for i in range(3):
   x=24+55*i;y=70-i*26
   art('nxtower',x,y+10,32,25);pad(x,37,y,('ghost' if j>=9 else 'crumb') if i==1 else 'solid',tint,int(i==1 and j>=9))
  art('nxcrown',134,9,19,12);crystal(81+10*s,27)
 elif k==50:
  pad(32+11*s,25,61)
  pad(100,21,72,'ghost' if j>=9 else 'crumb',tint,int(j>=9))
  arch(140,72,False,'danger',21)
  hit('light',38,0,72,92)
  art('nxsun',68,63+12*c,22,22,-j*20);hit('danger',60,55+12*c,16,16)
 return px.pic.resize((320,192),Image.Resampling.NEAREST),coll
def build():
 records=[]
 for k,name in enumerate(names,1):
  group=groups[(k-1)//10]
  slug=f'{k:02}_'+name.replace('-',' ').replace(' ','_')
  for folder in [group,'Individual_PNG','Spritesheets','Animation_Frames/'+slug]:
   (root/folder).mkdir(parents=True,exist_ok=True)
  sheet=Image.new('RGBA',(3840,192))
  data=[]
  for j in range(12):
   im,hits=hall(k,j)
   path='Animation_Frames/'+slug+'/'+f'{j:02}.png'
   im.save(root/path);sheet.paste(im,(j*320,0))
   data.append(dict(index=j,phase=['idle','activation','movement','movement','active','active','active','active','active','inactive','inactive','reset'][j],ms=120,colliders=hits,png=path))
  show={2:4,8:1,12:3,15:7,18:5,34:8,36:7,41:8,47:3}.get(k,4)
  image='Individual_PNG/'+slug+'.png';strip='Spritesheets/'+slug+'.png'
  sheet.crop((show*320,0,(show+1)*320,192)).save(root/image);sheet.save(root/strip)
  cfg=dict(speed=1,delayMs=90+((k-1)%4)*35,reset='cycle')
  if k in [2,7,10,30,36,42,49]:cfg.update(delayMs=260,reset='respawn')
  if k in [34,44,47]:cfg.update(reset='hold')
  r=dict(id=k,name=name,category=group,tier=tiers[(k-1)//10],solution=hints[k-1],image=image,sheet=strip,frameSize=[320,192],previewFrame=show,pivot=[160,144],activation='first landing' if k in (2,7,10,30,36,42,49) else 'flag contact' if k==34 else '88 px before centre' if k==47 else 'approach within 232 px of centre',settings=cfg,frames=data)
  records.append(r);(root/group/(slug+'.json')).write_text(json.dumps(r,indent=1))
 (root/'manifest.json').write_text(json.dumps(records,indent=1))
 print(len(records),'trials')
if __name__=='__main__':build()


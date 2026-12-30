"""Build the original Trap Master ceiling kit from isolated art components."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter,ImageChops
import math,json,zipfile,glob,functools
here=Path(__file__).parent
root=here/'Ceiling_Traps'
root.mkdir(exist_ok=True)
names="Hanging Single Spikes|Multiple Retractable Spikes|Falling Spike Columns|Rotating Spike Ceiling|Ice Spike Ceiling|Rotating Ceiling Saw|Double Rotating Saws|Heavy Iron Crusher|Ceiling Piston Crusher|Hanging Mechanical Drill|Falling Iron Balls|Ceiling Arrow Launcher|Ceiling Dart Shooter|Hanging Bomb Dispenser|Rotating Shuriken Launcher|Ceiling Fire Emitter|Falling Fireballs|Lava Dripping Trap|Poison Dripping Trap|Acid Rain Emitter|Horizontal Ceiling Laser|Vertical Laser Beam|Moving Laser Grid|Electric Shock Ceiling|Rotating Electric Discharger|Swinging Spiked Ball|Swinging Axe|Moving Ceiling Saw|Sliding Ceiling Crusher|Falling Heavy Boulder|Falling Ice Blocks|Falling Wooden Blocks|Falling Stone Columns|Collapsing Ceiling|Falling Metal Plates|Gravity Inversion Trap|Magical Energy Beam|Dark Energy Orb|Teleportation Ceiling Trap|Time Freeze Trap|Hidden Retractable Spike Ceiling|Delayed Falling Spikes|Fake Safe Ceiling|Pass Trigger Ceiling|Sequential Falling Crusher|Rotating Saw with Laser|Falling Spikes with Fire|Moving Crusher with Electric Beam|Swinging Spiked Ball with Falling Rocks|Multi Stage Ceiling Trap System".split('|')
groups='Spike Mechanical Projectile Elemental Electric_Laser Moving Environmental Magical Surprise Combination'.split()
frames=[1,4,6,8,6,8,8,6,6,8,6,6,8,8,8,6,8,6,6,8,4,4,8,6,8,8,8,8,8,6,6,6,6,8,6,8,6,8,8,8,4,8,6,6,10,8,8,8,8,12]
pi=math.pi
sin=math.sin
cos=math.cos
def rnd(x):return int(math.floor(x+.5))
def xy(*v):return tuple(map(rnd,v))
@functools.lru_cache(None)
def source(key,w,h):
 path=next(Path('assets/image-jobs').glob('*/'+key+'/processed.png'))
 im=Image.open(path).convert('RGBA')
 crop=im.getchannel('A').point(lambda a:255 if a>128 else 0).getbbox()
 im=im.crop(crop)
 if not h:h=round(w*im.height/im.width)
 im=im.resize((w,h),Image.Resampling.LANCZOS)
 a=im.getchannel('A').point(lambda x:255 if x>=124 else 0)
 im=im.convert('RGB').quantize(32,dither=Image.Dither.NONE).convert('RGBA')
 im.putalpha(a)
 return im
def art(key,x,y,w,h=0,angle=0,flip=False):
 im=source(key,rnd(w),rnd(h))
 if flip:im=im.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
 if angle:im=im.rotate(angle,expand=True,resample=Image.Resampling.NEAREST)
 pic.alpha_composite(im,(rnd(x-im.width/2),rnd(y-im.height/2)))
def poly(c,*pts):d.polygon([xy(*q) for q in pts],fill='#'+c)
def rect(x,y,w,h,c):
 if w>0 and h>0:d.rectangle(xy(x,y,x+w-1,y+h-1),'#'+c)
def oval(x,y,r,c):d.ellipse(xy(x-r,y-r,x+r,y+r),'#'+c)
def line(x,y,X,Y,c,width=1):d.line(xy(x,y,X,Y),'#'+c,width)
ink='110e26';light='f3f3ff';silver='a3a8bf';iron='555673';dark='312741';gold='ffbf43';red='fd3e48';ice='4de6ff'
def bbox(x,y,w,h,kind='damage'):
 boxes.append(dict(kind=kind,shape='rect',x=rnd((x-w/2)*2),y=rnd((y-h/2)*2),w=rnd(w*2),h=rnd(h*2)))
def circle(x,y,r,kind='damage'):
 boxes.append(dict(kind=kind,shape='circle',x=rnd(x*2),y=rnd(y*2),r=rnd(r*2)))
def bolt(x,y):
 oval(x,y,2,ink);rect(x-1,y-1,3,3,iron);rect(x-1,y-1,2,1,light)
def plate(x,y,w,h,band=gold):
 x=rnd(x-w/2)
 rect(x,y,w,h,ink);rect(x+1,y+1,w-2,h-2,iron);rect(x+2,y+2,w-4,h-4,dark)
 rect(x+1,y+1,w-2,1,silver);rect(x+2,y+h-3,w-4,1,band)
 if w>=15 and h>=7:
  bolt(x+4,y+3);bolt(x+w-5,y+3)
def mount(w=24,y=3,h=8,c=gold):
 plate(32,y,w,h,c);rect(29,y+2,6,3,ink);rect(30,y+3,4,1,c)
def rod(x,y,x2,y2,width=5):
 line(x,y,x2,y2,ink,width+2);line(x,y,x2,y2,iron,width);line(x-1,y,x2-1,y2,silver,max(1,width//3))
def chain(x,y,X,Y):
 n=max(2,int(math.hypot(X-x,Y-y)/4))
 for j in range(n):
  cx=x+(X-x)*j/n;cy=y+(Y-y)*j/n
  oval(cx,cy,2,ink);rect(cx-1,cy-1,2,3,silver if j%2 else iron)
def spike(x,y,w,h,c='cf344e'):
 if h<2:return
 p=x-w/2;q=x+w/2
 poly(ink,(p,y),(q,y),(x,y+h))
 poly(c,(p+1,y+1),(q-1,y+1),(x,y+h-3))
 poly('ffd898',(p+2,y+1),(x,y+1),(x,y+h-4))
 line(p+2,y+1,x-1,y+h*.59,light)
 rect(p+2,y+1,w-3,2,'92415e')
 if h>4:boxes.append(dict(kind='damage',shape='polygon',points=[xy(p*2,y*2),xy(q*2,y*2),xy(x*2,(y+h)*2)]))
def beam(x,y,X,Y,power=1,c='fe2351'):
 if power<=0:return
 line(x,y,X,Y,ink,6);line(x,y,X,Y,c,5)
 line(x,y,X,Y,light,1+int(power>=.8)*2)
 if power>.25:bbox((x+X)/2,(y+Y)/2,abs(X-x)+4,abs(Y-y)+4)
def zap(x,y,X,Y,j):
 last=(x,y)
 for i in range(1,9):
  off=sin(j*5+i*4)*3 if i!=8 else 0
  pos=(x+(X-x)*i/8+(off if X==x else 0),y+(Y-y)*i/8+(off if X!=x else 0))
  line(*last,*pos,'2675fd',4);line(*last,*pos,ice,2);line(*last,*pos,light);last=pos
 bbox((x+X)/2,(y+Y)/2,abs(x-X)+5,abs(y-Y)+5)
def droplet(x,y,r,col):
 poly(col,(x-r+1,y),(x,y-r*2),(x+r-1,y))
 oval(x,y,r,ink);oval(x,y,r-1,col);rect(x-1,y-2,1,2,light);circle(x,y,r)
def ball(key,x,y,size,rot=0):
 art(key,x,y,size,size,rot);circle(x,y,size*.46)
def swing(j,n,key='mace',length=31,size=20):
 angle=sin(j*2*pi/n)*.62
 x=32+length*sin(angle);y=12+length*cos(angle)
 if key=='duskaxe':
  art(key,(x+32)/2,(y+10)/2,16,46,math.degrees(angle));bbox(x,y,14,12)
  for q in range(1,4):
   last=sin((j-q*.31)*2*pi/n)*.62
   oval(32+34*sin(last),12+34*cos(last),1,'f8c969' if q==1 else 'ad5f55')
 else:
  chain(32,10,x,y);ball(key,x,y,size,-j*22.5)
 mount(21);bolt(32,11)
def drop(i,n):
 return [0,.08,.38,.73,1,.44][i] if n==6 else [0,.05,.16,.39,.7,1,.75,.24][i]
def fire(x,y,w,h):
 art('orchidflame',x,y,w,h,flip=True)
 poly('ff8e13',(x-w*.35,y-h*.39),(x+w*.35,y-h*.39),(x+w*.26,y),(x,y+h*.29),(x-w*.24,y))
 poly('fff682',(x-w*.22,y-h*.34),(x+w*.24,y-h*.35),(x,y+h*.10))
def draw(k,j,n):
 global pic,d,boxes
 pic=Image.new('RGBA',(64,64));d=ImageDraw.Draw(pic);boxes=[]
 t=j/n;u=j/max(1,n-1);a=t*2*pi;m=.5-.5*cos(a);f=drop(j,n) if n in (6,8) else m
 lamp=red if j>0 and j<n-1 else gold
 if k==1:
  spike(32,17,24,39);plate(32,12,30,8,red);mount(21,7)
 elif k==2:
  for x in (14,26,38,50):spike(x,16,11,[5,22,37,16][j])
  plate(32,9,52,9,red);mount(35,4,7,lamp)
 elif k==3:
  for q,x in enumerate([17,32,47]):
   y=13+23*drop((j-q)%n,n)
   rod(x,9,x,y,6);spike(x,y,14,20);plate(x,y-4,14,6,red)
  mount(49,3,8,lamp)
 elif k==4:
  rod(32,10,32,34);mount()
  art('scorpiongear',32,35,39,39,j*-11.25)
  for i in range(8):
   r=i*pi/4+a/4
   poly('ede4cb',*( (32+rad*cos(r+off),35+rad*sin(r+off)) for off,rad in [(-.15,18),(.15,18),(.18,26)] ))
  circle(32,35,23)
 elif k==5:
  for i,x in enumerate([11,22,33,44,54]):
   size=[21,30,33,25,17][i];y=12+size/2+(f*15 if i==2 else 0)
   art('cryoshard',x,y,11,size);bbox(x,y,6,size-2)
  plate(32,5,55,9,ice)
 elif k in (6,7,28,46):
  xs={6:[32],7:[17,47],28:[32+16*sin(a)],46:[24]}[k]
  for i,x in enumerate(xs):
   r={6:21,7:14,28:13,46:17}[k];y=35+(i*5 if k==7 else 0)
   rod(x,9,x,y,6);ball('razordisc',x,y,r*2,j*17*(1 if i else -1));bolt(x,y)
  mount({6:22,7:48,28:58,46:51}[k],4,8,lamp)
  if k==28:plate(xs[0],9,14,6,ice)
  if k==46:
   art('plasmacore',51,15,14,14);beam(51,21,51,22+34*m,m)
 elif k in (8,9,29,48):
  x=32+(sin(a)*12 if k in (29,48) else 0);y=22+f*24
  if k==8:
   for xx in [20,44]:chain(xx,7,xx,y)
   art('maulhead',32,y,37,25);bbox(32,y,35,24)
  else:
   rod(x,9,x,y,10);plate(x,10,18,9,red)
   art('chiselplate',x,y,33,17);bbox(x,y,32,16)
  mount(54 if k!=9 else 28,3,8,lamp)
  if k==48:zap(7,55,57,55,j)
 elif k==10:
  rod(32,8,32,20+16*f,10);art('auger',32,29+16*f,16,33,flip=True)
  plate(32,10+16*f,26,10,red);mount(30,3,9,lamp)
  for i in range(3):line(27+i,23+i*6+16*f+j%3,37-i,26+i*6+16*f+j%3,light)
  bbox(32,31+16*f,11,29)
 elif k in (11,12,13,14,15):
  for i,x in enumerate({11:[21,43],12:[32],13:[14,32,50],14:[32],15:[32]}[k]):
   v=drop((j+2*i)%n,n);y=22+v*28
   if k==11:
    oval(x,y,9,ink);oval(x,y,8,iron);oval(x-1,y-2,6,silver);oval(x-3,y-4,2,light);circle(x,y,8)
   if k==12:
    poly(ink,(9,15),(32,23),(55,15),(32,27));line(11,14,32,23,gold,2);line(32,23,53,14,gold,2)
    y=24+v*20;art('harpoon',x,y,10,32);bbox(x,y,7,31)
   if k==13:art('harpoon',x,y,9,19);bbox(x,y,6,18)
   if k==14:art('coalfuse',x,y,22,24);circle(x,y+3,9)
   if k==15:ball('ninjawheel',x+sin(a)*11,y,21,j*21)
   plate(x,10,{11:19,12:14,13:12,14:28,15:24}[k],7,red)
  mount([46,37,52,35,29][k-11],3,9,lamp)
 elif k==16:
  h=14+27*f
  fire(32,17+h/2,18+8*f,h)
  plate(32,9,23,12,red);mount(33)
  bbox(32,18+h/2,13+6*f,h-3)
 elif k==17:
  for i,x in enumerate([17,45]):
   y=21+30*drop((j+i*3)%n,n);art('orb',x,y,16,20,flip=True);circle(x,y+2,7);plate(x,10,18,8,red)
  mount(48,3,9,lamp)
 elif k==18:
  art('slagrock',32,14,33,20)
  line(17,15,30,20,red,3);line(30,20,44,14,gold,2)
  droplet(32,29+23*f,6,'ff6609');droplet(20,28+13*(1-f),3,gold);mount(38)
 elif k==19:
  art('venomvial',32,18,24,27,flip=True);mount(28,3,8,'91eb40')
  droplet(32,35+19*f,5,'adf21a')
 elif k==20:
  plate(32,8,56,10,'b0ee24')
  for i,x in enumerate(range(12,57,10)):
   plate(x,15,7,6,'acdf13')
   droplet(x,25+((j+i*3)%8)*4,3,'89fa30')
  mount(24,3,7,'96ed28')
 elif k==21:
  for x in (9,55):
   rod(x,7,x,36,4);art('plasmacore',x,36,15,15)
  mount(56,3,7,lamp);beam(13,36,51,36,m)
 elif k==22:
  mount(33,4,9,lamp);art('plasmacore',32,20,22,22);beam(32,23,32,60,m)
 elif k==23:
  mount(58,4,8,ice)
  for x in (18+8*sin(a),46+8*sin(a)):
   art('plasmacore',x,15,11,11);beam(x,21,x,56,.6,'fb3184')
  beam(6,26+m*23,58,26+m*23,.6,ice)
 elif k==24:
  for x in (12,52):art('stormcoil',x,20,15,28,flip=True)
  mount(53,3,8,ice)
  if j:zap(12,29,52,29,j);zap(12,32,52,32,j+2)
 elif k==25:
  rod(32,6,32,31,5);mount(23,4,7,ice)
  for i in range(3):
   r=a+i*pi*2/3;x=32+22*cos(r);y=34+22*sin(r)
   zap(32,34,x,y,j+i);boxes.pop();oval(x,y,4,ink);oval(x,y,3,ice);oval(x,y,1,light)
   for v in (.45,.75,1):circle(32+(x-32)*v,34+(y-34)*v,4)
  art('scorpiongear',32,34,18,18,j*-15)
 elif k in (26,27,49):
  swing(j,n,'knellball' if k==26 else 'duskaxe' if k==27 else 'mace')
  if k==49:
   for i,x in enumerate([8,56]):ball('slagrock',x,14+40*drop((j+i*4)%n,n),10)
 elif k==30:
  y=23+22*f;ball('slagrock',32,y,31,-j*26)
  for i in (-1,1):rod(32+i*13,7,32+i*(14+9*f),21,4)
  mount(44,3,8,lamp)
 elif k in (31,32):
  for i,x in enumerate([18,46] if k==31 else [32]):
   size=23 if k==31 else 30
   y=21+24*drop((j+3*i)%n,n)
   art('glaciercube' if k==31 else 'timberbox',x,y,size,size)
   bbox(x,y,size-3,size-2)
  mount(56 if k==31 else 36,3,7,ice if k==31 else gold)
 elif k==33:
  y=11+20*f
  art('basaltwall',32,y+13,24,27);plate(32,y+23,31,7,gold)
  bbox(32,y+15,25,30);mount(34,3,10,lamp)
 elif k==34:
  for i,x in enumerate([12,25,39,52]):
   y=15+35*drop((j-i)%8,n)
   art('basaltwall',x,y,13,16,j*(3 if i%2 else -3));bbox(x,y,12,15)
  mount(55,3,7,red)
 elif k==35:
  for i in range(3):
   y=12+10*i+(16+i*2)*f;plate(32,y,[45,36,28][i],7,ice);bbox(32,y+3,[45,36,28][i],7)
  mount(55,3,8,lamp)
 elif k in (36,37,38,39,40):
  mount(30,3,8,'df87ff')
  if k==36:
   art('graviton',32,24,25,25,45*j)
   for x in (22,32,42):
    y=48+5*sin(a+x)
    poly('c17aff',(x-4,y),(x,y-6),(x+4,y),(x+1,y),(x+1,y+6),(x-1,y+6),(x-1,y))
   bbox(32,38,30,40,'invert')
  if k==37:
   beam(32,21,32,33+23*f,f,'bb44ff')
   for i in (-1,1):line(32+i*10,23,32+i*6,36+13*f,'fb88ff',2)
   art('cryoshard',32,20,19,24);art('graviton',32,16,16,16,j*44)
  if k==38:
   y=29+13*m;ball('graviton',32,y,28+7*m,j*27)
   for i in range(4):oval(32+21*cos(a+pi*i/2),y+15*sin(a+pi*i/2),2,'ef93ff')
  if k==39:
   art('riftgate',32,33,26+12*m,48)
   for i in (-1,1):oval(32+i*23,34+11*sin(a)*i,2,ice)
   bbox(32,33,19+6*m,39,'warp')
  if k==40:
   art('hourglassgem',32,32,25,37,180*m)
   for i in range(4):oval(32+24*sin(a*.66+i*pi/2),32+24*cos(a*.66+i*pi/2),2,ice)
   circle(32,32,19,'freeze')
 elif k==41:
  for x in (16,32,48):spike(x,18,14,[0,12,31,8][j],'ad8cea')
  art('basaltwall',32,11,51,15);rect(9,16,46,3,ink)
  for x in (16,32,48):rect(x-4,17,8,1,lamp)
 elif k==42:
  for i,x in enumerate([20,44]):
   y=18+26*max(0,(j-2-i)/max(1,5-i))
   spike(x,y,17,16);plate(x,y-4,20,6,lamp)
  mount(48);art('scorpiongear',32,10,15,15,-j*25)
 elif k==43:
  plate(32,7,52,9,'49ee99' if j<2 else red)
  for i in (-1,1):
   x=32+i*(11+5*f);art('timberbox',x,21+8*f,20,14,i*48*f)
  if j>1:spike(32,15,16,40*f)
 elif k==44:
  mount(50);art('plasmacore',45,16,16,16)
  x=46-29*f;rod(16,9,x,22+23*f,3);ball('mace',x,22+23*f,18,j*-37)
 elif k==45:
  for i,x in enumerate([14,32,50]):
   y=20+30*max(0,1-abs(j-2-i*2)/2)
   rod(x,7,x,y,5);art('maulhead',x,y,17,17);bbox(x,y,16,16)
  mount(57,3,8,lamp);rect(8+j*5,6,3,2,light)
 elif k==47:
  for x in (15,49):spike(x,12+23*f,16,19)
  fire(32,22+11*m,14,19+22*m);bbox(32,22+11*m,10,17+22*m)
  mount(55,3,10,lamp)
 elif k==50:
  mount(56,3,8,lamp)
  for i,x in enumerate((13,51)):
   rod(x,9,x,20,3);ball('razordisc',x,21,17,j*21*(-1 if i else 1))
   if 3<=j<=7:beam(x,29,x,55,.8)
  y=21+27*max(0,1-abs(j-9)/3)
  rod(32,10,32,y,7);art('maulhead',32,y,19,19);bbox(32,y,18,18)
 else:raise ValueError(k)
 return pic.resize((128,128),Image.Resampling.NEAREST),boxes
def phase(i,n):
 if n==1:return 'static'
 if i==0:return 'idle'
 if i==1:return 'activation'
 if i==n-1:return 'deactivation'
 if i==n-2 and n>=6:return 'retraction'
 if i<n*.42:return 'movement'
 return 'attack'
def build():
 entries=[]
 for k,(name,n) in enumerate(zip(names,frames),1):
  group=groups[(k-1)//5]+'_Traps'
  stem=f'{k:02}_'+name.replace(' ','_')
  folder=root/group;folder.mkdir(exist_ok=True)
  strip=Image.new('RGBA',(128*n,128))
  directory=root/'Animation_Frames'/stem
  if n>1:directory.mkdir(exist_ok=True,parents=True)
  rows=[]
  peak=0;show=None
  for i in range(n):
   im,hits=draw(k,i,n)
   if n>1:im.save(directory/f'{i:02}.png')
   strip.paste(im,(128*i,0))
   alpha=im.getchannel('A');bb=alpha.getbbox()
   if min(bb[0],bb[1],128-bb[2],128-bb[3])<2:print('edge',k,i,bb)
   score=sum(alpha.histogram()[1:])+len(hits)*50
   if score>peak:peak=score;show=i
   rows.append(dict(index=i,phase=phase(i,n),ms=0 if n==1 else 100 if n<=6 else 80,colliders=hits))
  if k in [2,41]:show=2
  if k==50:show=6
  if k==42:show=7
  if k==35:show=4
  if k==45:show=4
  if k in [8,9,11,12,14,17,18,19,30,32,33,37]:show=round(n*.66)
  icon=folder/(stem+'.png')
  strip.crop((show*128,0,(show+1)*128,128)).save(icon)
  sheet=directory/(stem+'_sheet.png') if n>1 else icon
  if n>1:strip.save(sheet)
  data=dict(id=k,name=name,image=str(icon.relative_to(root)),sheet=str(sheet.relative_to(root)),previewFrame=show,frameSize=[128,128],pivot=[64,0],frames=rows)
  (folder/(stem+'.json')).write_text(json.dumps(data,indent=1))
  entries.append(data)
 (root/'manifest.json').write_text(json.dumps(entries,indent=1))
 print(len(entries),sum(frames))
if __name__=='__main__':build()


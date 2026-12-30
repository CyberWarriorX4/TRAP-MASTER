from nightmare_art import *
import nightmare_art as n
root=Path(__file__).parent/'100_Extreme_Obstacles'
groups="01_Floor 02_Wall 03_Ceiling 04_Moving_Platforms 05_Precision_Jumps 06_Mechanical 07_Elemental 08_Gravity_Physics 09_Illusion_Deception 10_Impossible_Combinations".split()
names="""Sequential Pop-up Spikes|Rotating Spike Floor|Explosive Floor Tiles|Sliding Spike Blocks|Retractable Spike Corridor|Cracked Floor Trap|Electric Floor Grid|Lava Wave Floor|Moving Floor Gaps|False Safe Floor
Horizontal Wall Crusher|Rotating Wall Blades|Hidden Wall Spikes|Sliding Wall Blocks|Laser Wall Barrier|Electric Wall Barrier|Wall-mounted Projectile Launcher|Retracting Wall Columns|Moving Wall Maze|Closing Wall Corridor
Multiple Falling Spike Columns|Rotating Ceiling Saw Chains|Heavy Ceiling Crusher|Falling Iron Ball System|Ceiling Fire Shower|Falling Ice Spear Trap|Hanging Pendulum Blades|Ceiling Laser Sweep|Falling Mechanical Drill|Collapsing Ceiling Sequence
Zigzag Moving Platforms|Disappearing Moving Platforms|Rotating Platform Bridge|Accelerating Platforms|Reversing Direction Platforms|Platforms That Move Vertically|Platforms That Move Diagonally|Platforms That Change Size|Platforms That Follow Player Movement|Platforms That Collapse in Sequence
Extremely Narrow Landing Platforms|Alternating Height Jump Corridor|Consecutive Small Platform Chain|Moving Landing Target|Falling Platform Jump Sequence|Rotating Landing Surface|Short-range Jump Maze|Multi-level Vertical Jump Tower|Moving Gap Jump Challenge|Precision Landing Gauntlet
Giant Rotating Gear Corridor|Moving Mechanical Piston Wall|Multiple Swinging Hammers|Rotating Circular Blade Corridor|Rolling Iron Ball Maze|Moving Guillotine Barriers|Mechanical Clamp Corridor|Rotating Metal Drum|Moving Drill Platform|Giant Mechanical Press Room
Alternating Fire Columns|Rising Lava Chamber|Frozen Floor and Ice Spikes|Poison Gas Corridor|Acid Pool Platform Maze|Water Current Passage|Lightning Strike Floor|Fireball Projectile Corridor|Freezing Wind Tunnel|Multi-element Hazard Chamber
Gravity Reversal Chamber|Rotating Gravity Corridor|Low Gravity Platform Maze|Heavy Gravity Jump Chamber|Horizontal Gravity Tunnel|Slippery Ice Momentum Challenge|Strong Wind Platform Passage|Rebounding Platform Maze|Moving Conveyor Platform Puzzle|Changing Physics Chamber
Invisible Platform Maze|Fake Exit Door|Disappearing Wall Corridor|Fake Checkpoint Trap|Mirror World Passage|False Platform Pattern|Hidden Portal Maze|Shifting Doorway Puzzle|Duplicate Path Illusion|Changing Safe Route
Triple Laser and Moving Platform Gauntlet|Rotating Saw and Falling Spike Corridor|Gravity Switching and Disappearing Platform Tower|Chase Sequence with Moving Walls|Multi-stage Crusher and Electric Floor Room|Portal Maze with Moving Hazards|Shrinking Arena with Multiple Hazard Types|Endless Falling Platform Tower|Final Nightmare Obstacle Gauntlet|THE IMPOSSIBLE ROOM""".replace('\n','|').split('|')
tiers[-1]='Impossible'
def paint(k,j):
 n.frame=j;n.coll=[];n.tint=tint=['ffb543','47e9ff','f685f3','77ffc3','ff667c'][(k-1)//20]
 px.pic=Image.new('RGBA',(160,96));px.d=ImageDraw.Draw(px.pic)
 a=j*pi/6;s=sin(a);c=cos(a);f=j/11
 def hz(key,x,y,w=18,h=18,ang=0,flip=False,kind='danger'):
  art(key,x,y,w,h,ang,flip);hit(kind,x-w*.34,y-h*.34,w*.68,h*.68)
 def teeth(x,w,h,key='fangrow'):
  bar(x-w//2,70,w,5,gold)
  if h>3:hz(key,x,72-h/2,w,h)
  else:lamp(x,69,True)
 def ledge(x,y,w=23,t='solid',style=0):
  pad(x,w,y,t,tint,style)
  if t!='ghost' and w>=14:art(['nxgem','nxheart','plasmacore','nxspool','nxeye'][k%5],x,y+8,9,9,j*30 if k%5==3 else 0)
 def ceiling(x,y,key,w=25):
  cable(x,5,x,y);rail(x-10,3,20)
  hz(key,x,y,w,21,0,True)
 def spark(x,y,w,col='58eaff'):
  for i in range(0,w,4):line(x+i,y,x+i+2,y+(-3 if (i+j)%3 else 3),col,2);line(x+i+2,y+(-3 if (i+j)%3 else 3),x+i+4,y,'ffffff')
  hit('danger',x,y-2,w,5)
 def field(t,x=0,w=160):
  hit(t,x,0,w,78)
 def pool(y,col,hi):
  for i in range(16):
   h=rnd(y+2*sin(i+a));rect(i*10,h,10,94-h,col);rect(i*10,h,10,2,hi);rect(i*10+3,h+5,3,2,hi)
  hit('danger',0,y+2,160,92-y)
 if k in [1,2,3,4,5,7,10,*range(11,31),*range(51,59),60,61,63,64,66,67,68,70,71,72,75,76,80,82,83,84,85,87,88,92,94,95,96,97]:floor()
 if k==1:
  for i in range(4):teeth(35+i*30,21,[3,8,23,19,6,2][(j-i)%6])
 elif k==2:
  for x in (48,112):hz('knellball',x,68,29,29,j*23);art('scorpiongear',x,72,16,16,-j*30)
 elif k==3:
  for x in (51,86,119):
   bar(x-14,70,28,9,red);art('mine',x,68,16,8)
   if 4<=j<=7:hz('orb',x,52,32,39,j*31)
   elif j<4:lamp(x,64,j%2)
 elif k==4:
  for m in (-1,1):
   x=80+m*(38+19*s);hz('maulhead',x,64);hz('fangrow',x,51,18,12)
 elif k==5:
  for i in range(3):teeth(30+i*50,32,3+32*max(0,c*(-1)**i))
 elif k==6:
  for i in range(3):
   x=32+i*48
   if j<6+i:
    art('fractureslab',x,79,46,15);hit('solid',x-22,72,44,9)
    for m in range(j+1):line(x-21+m*6,72,x-18+m*6,77,red)
   else:art('slagrock',x,88,10,10)
 elif k==7:
  for i in range(4):
   x=i*37+5;art('stormcoil',x+5,68,10,14)
   if (i+j//3)%4<2:spark(x+3,62,30)
 elif k==8:
  for i in range(3):ledge(22+i*58,69-i%2*13,32)
  pool(72+13*s,'ad253b','ffcc32')
 elif k==9:
  x=80+31*s
  for u,w in [(x/2-12,rnd(x)-24),(x/2+92,136-rnd(x))]:ledge(u,72,w)
  hz('pitfang',x,81,34,24)
 elif k==10:
  art('stepswitch',80,66,30,13)
  if 5<=j<10:hz('jaw',80,53,50,38)
  else:crystal(80,47,mint if j<3 else red)
 elif k==11:
  for m in (-1,1):
   x=80+m*(41+26*c);bar(min(x,80+73*m),53,abs(x-80-73*m),8,gold);hz('chiselplate',x,55,25,31,m*90)
 elif k==12:
  for m in (-1,1):
   x=80+45*m;bar(x-5,26,10,46,blue);hz('nxblade',x+10*m*c,45+18*s*m,32,26,j*35)
 elif k==13:
  for i in (0,1):
   x=49+66*i;bar(x,36,7,36,red);lamp(x+3,33,j<5)
   if 3+i<=j<8+i:hz('fangrow',x-10,55,25,24,90)
 elif k==14:
  for i in (-1,1):
   x=80+(37+18*s)*i;art('basaltwall',x,58,25,28);hit('wall',x-12,44,24,28);hz('pitfang',x,39,16,10)
 elif k in (15,16):
  for i in (0,1):
   x=56+i*48;on=(j+i*4)%12<5
   if k==15:ray(x,10,69,on);art('plasmacore',x,9,16,16)
   else:
    for y in (10,66):art('stormcoil',x,y,17,16)
    if on:
     for y in range(15,61,6):line(x,y,x+(-1)**(y//6+j)*5,y+7,blue,3)
     hit('danger',x-4,14,8,49)
 elif k==17:
  art('warden',142,54,29,33);hz('bolt',125-110*f,52,28,11);teeth(58,18,12)
 elif k in (18,19,20):
  for i in range(3):
   x=32+i*48+(13*sin(a+i) if k==19 else (1-i)*24*f if k==20 else 0)
   h=round(24+17*sin(a+2*i)) if k==18 else [24,42,17][i]
   art(['railfloor','brick','basaltwall'][k-18],x,72-h/2,20,h);hit('wall',x-10,72-h,20,h)
   if k==20 or k==19 and i==1:hz('knellball',x,68-h,12,11,j*24)
 elif k in (21,24,25,26,30):
  for i in range(3 if k!=25 else 5):
   x=28+i*(26 if k==25 else 52);q=(j-i*(3 if k!=30 else 2))%12
   key={21:'fangrow',24:'knellball',25:'orb',26:'cryoshard',30:'fractureslab'}[k]
   y=12+min(48,max(0,q-3)**2*2)
   if k==21:ceiling(x,y,key,29)
   else:
    art('chiselplate',x,7,19,12)
    if q<3:lamp(x,19,q%2)
    else:hz(key,x+(7*s if k==25 else 0),y,37 if k==30 else 15,25 if k==26 else 18,j*23 if k==24 else 0)
 elif k in (22,27,53):
  for i in (-1,1):
   x=80+36*i;u=sin(a+i*1.5);X=x+u*27;Y=58-u*u*14
   if k==27:u=cos(a)*i;X=x+u*32;Y=60-u*u*25
   if k==53:u=sin(a*(1 if i<0 else 2)+i*.5);X=x+u*18;Y=59-u*u*30
   cable(x,5,X,Y);art('nxspool',x,9,15,15)
   hz({22:'razordisc',27:'duskaxe',53:'maulhead'}[k],X,Y,26 if k==53 else 24,32 if k==27 else 26,j*42 if k==22 else 180+u*34)
 elif k==23:
  ceiling(80,13+46*max(0,-c), 'chiselplate',65)
  for x in [51,109]:lamp(x,69,c<0)
 elif k==28:
  rail(17,4,126);ray(round(80+54*s),13,70,j<7);art('nxfan',80+54*s,10,18,18,j*26)
 elif k==29:
  x=round(80+22*c);y=18+39*max(0,s);ceiling(x,y,'auger',26);spark(x-10,y-9,20)
 elif 31<=k<=40:
  for i in (-1,1):
   x=80+i*38;y=64;w=27;v=sin(a+i)
   if k==31:x+=17*v;y+=10*i*cos(a*2)
   if k==32:x+=14*c*i
   if k==33:art('nxspool',x,66,38,38,j*30);x+=13*c;y-=12*s*i
   if k==34:x+=i*(29*f*f-15);y-=9*i
   if k==35:x+=19*i*(1-abs(2*f-1)*2);y-=i*5
   if k==36:y+=17*v
   if k==37:x+=15*v;y+=15*v
   if k==38:w=round(28+i*s*18)
   if k==39:x+=i*15*c;art('nxeye',x,36,22,12)
   if k==40:y+=max(0,j-6-2*i)*5
   if k==32 and (j+3*i)%12>=9 or y>82:ledge(x,67,w,'ghost',1)
   else:ledge(x,y,w)
   if k in (34,35):arrow(x,y-7,i if k==34 or j<6 else -i,mint)
 elif k==41:
  for x in (32,80,128):ledge(x,71 if x!=80 else 58,9);art('harpoon',x,81,8,17)
  hz('ninjawheel',80,23,13,13,j*30)
 elif k==42:
  for i,y in enumerate([71,44,69,49]):ledge(19+40*i,y,19)
  ceiling(99,16+9*c,'mace',17)
 elif k==43:
  for i in range(5):ledge(16+32*i,70-6*(i%3),11);lamp(16+32*i,84,(i+j)%4)
 elif k==44:
  x=80+36*c;art('nxhook',x,71,35,34);ledge(x,56+10*s,17);crystal(x,36+10*s)
 elif k in (45,98):
  for i in range(3):
   x=29+i*51;y=66-9*i+max(0,j-4-i*2)*5 if k==45 else 34+(j*4+i*18)%48
   if y<83:ledge(x,y,20 if k==45 else 15)
   else:ledge(x,80,20,'ghost',1)
   if k==98:art('hourglassgem',x,14,12,18)
 elif k==46:
  art('scorpiongear',80,62,58,58,-30*j)
  for i in (-1,1):ledge(80+i*26*c,61+22*i*s,19)
 elif k==47:
  for x in (26,80,134):ledge(x,72,27)
  rail(12,15,136)
  for x in (53,107):hz('pitfang',x,30+4*s,22,20,180)
 elif k in (48,93):
  for i in range(3):
   x=26+i*53;y=69-20*i
   if k==93 and i==1 and j>8:ledge(x,y,22,'ghost',1)
   else:ledge(x,y,24-i*4)
   if k==48:art('nxtower',x,y+15,19,18)
  if k==93:field('up',4,73);art('graviton',40,17,23,23,j*37);rail(3,0,74)
 elif k==49:
  for i in (-1,1):ledge(80+i*(35+13*c),69+i*6,31)
  hz('razordisc',80,76+9*s,21,21,j*45)
 elif k==50:
  for i in range(4):ledge(19+41*i,66+8*sin(i+a),14-i*2)
  hz('nxblade',79,28,29,17,j*26)
 elif k==51:
  for i,x in enumerate([30,80,130]):hz('scorpiongear',x,67-14*(i%2),33,33,j*19*(-1)**i)
 elif k==52:
  for i in (-1,1):
   x=80+i*(41+22*s);y=43+14*i
   cable(80+74*i,y,x,y);hz('maulhead',x,y,24,24);art('stormcoil',80+70*i,y,15,20,90)
 elif k==54:
  for i in range(3):hz('razordisc',30+50*i,44+18*sin(a+2*i),26,26,46*j)
 elif k==55:
  for i in (-1,1):hz('knellball',80+59*c*i,60 if i==1 else 38,21,21,45*j*i)
 elif k==56:
  for i,x in enumerate((42,118)):
   for X in [x-20,x+20]:bar(X,6,3,65,brass)
   y=14+44*max(0,c*(-1)**i);hz('blade',x,y,37,24,180)
 elif k==57:
  for i in (-1,1):
   x=80+43*i
   for m in (-1,1):hz('jaw',x,37+m*(23+7*c*i),27,18,180 if m<0 else 0)
 elif k==58:
  art('nxspool',80,56,58,58,j*30)
  for i in range(3):hz('mace',80+28*cos(a+i*2*pi/3),56+28*sin(a+i*2*pi/3),15,15)
 elif k==59:
  for i in (-1,1):
   x=80+i*43+10*c;ledge(x,68,39);hz('auger',x+13*i,58,14,22)
 elif k==60:
  for i in range(3):
   x=34+46*i;y=15+43*max(0,sin(a+i*1.3));bar(x-7,1,14,y,gold);hz('chiselplate',x,y,45,25)
 elif k==61:
  for i in range(4):teeth(23+38*i,24,6+40*max(0,s*(-1)**i),'pitfang')
 elif k==62:
  for i in range(3):ledge(29+50*i,69-12*i,24)
  pool(85-43*f,'d82719','ffda32')
 elif k==63:
  field('ice');rect(3,72,154,3,'85fbff')
  for x in (38,110):hz('cryoshard',x,62,18,23,180);crystal(x,43+3*s,blue)
 elif k==64:
  for i in (0,1):
   x=44+70*i;art('venomvial',x,64,20,19)
   for m in range(4):
    y=64-((j+3*m+i*5)%12)*4;X=x+8*sin(a+m)
    oval(X,y,7,'377152');oval(X,y-1,5,'8bd843');hit('danger',X-4,y-4,8,8)
 elif k==65:
  for i in range(3):ledge(24+i*56,58+8*sin(a+i),21)
  pool(77+5*s,'367d32','c5ff28')
 elif k==66:
  field('current');rect(0,67,160,6,blue)
  for x in range(8,152,20):arrow(x+6*c,61,-1,mint)
  hz('mace',87+18*s,57,22,21,j*31)
 elif k==67:
  for i,x in enumerate((27,75,128)):
   art('stormcoil',x,9,19,18);lamp(x,70,(j+4*i)%12<6)
   if (j+4*i)%12<3:
    for y in range(16,70,9):line(x,y,x+4,y+5,blue,4);line(x+4,y+5,x,y+9,rim,3)
    hit('danger',x-2,16,6,55)
 elif k==68:
  for m in (-1,1):hz('orchidflame',80+m*60*c,41+19*m*s,22,20,m*90)
 elif k==69:
  field('wind');field('ice')
  for i in range(3):ledge(28+i*51,63+i*4,23);art('glaciercube',28+i*51,80+i*4,19,13)
  for i in range(7):line(145-(i*25+j*7)%130,11+i*7,156-(i*25+j*7)%130,10+i*7,'83edff')
 elif k==70:
  field('ice',0,58);art('glaciercube',22,78,43,12);teeth(61,27,15+9*s,'pitfang')
  if c<0:spark(97,64,51)
  art('stormcoil',142,65,15,18)
 elif k in (71,72):
  field('up' if k==71 else 'spin',12,133);bar(12,0,133,6,mint)
  art('graviton',80,35,25,25,30*j)
  hz('cryoshard',65 if k==71 else 80+45*s,13,22,23);teeth(107,23,20)
 elif k==73:
  field('light')
  for i in range(2):ledge(47+i*69,63-16*i,17);art('nxheart',47+i*69,30+5*s,15,16)
  hz('mace',79,14,22,22,30*j)
 elif k==74:
  field('heavy')
  for i in range(3):ledge(28+i*53,66+i%2*9,22);art('knellball',28+i*53,82,14,14)
 elif k==75:
  field('pull');teeth(80,33,21)
  for i in (-1,1):art('nxhook',80+i*53,40,31,32,90*i);arrow(80+i*32,40,-i,red)
 elif k==76:
  field('ice');bar(4,72,151,6,blue);hz('glaciercube',80+37*s,59,25,26)
 elif k==77:
  field('gust')
  for i in range(3):ledge(27+53*i,70-12*(i%2),26);art('nxfan',27+i*53,24,25,25,j*40)
 elif k==78:
  for i in range(3):
   x=30+i*50;art('stepswitch',x,69+3*s,27,25);hit('strong' if i==1 else 'spring',x-12,60+3*s,24,9)
  hz('ninjawheel',96,10,19,19,35*j)
 elif k==79:
  for i in (-1,1):
   x=80+i*38+10*s;ledge(x,62+i*7,46);arrow(x+i*5*c,50+i*7,-i,gold);field('right' if i<0 else 'left',x-23,46)
 elif k==80:
  for i,t in enumerate(('light','wind','heavy')):
   x=28+i*52;field(t,x-26,52);art(['nxheart','nxfan','maulhead'][i],x,22,17,17,j*30 if i==1 else 0);teeth(x,15,10+6*sin(a+i))
 elif k in (81,86,89,90):
  for i in range(4):
   x=19+41*i;y=65-11*(i%2);off=(j//6+i)%2 if k==90 else i in (1,3) and k==86
   if k==81 and (j+i*3)%12>3:hit('solid',x-9,y,18,8);crystal(x,y+9,blue)
   else:ledge(x,y,18,'ghost' if off else 'solid');lamp(x,y+15,off)
   if k==89:ledge(x,26+9*(i%2),18,'ghost');crystal(x,17+9*(i%2),red)
   if k==86:art('nxeye',x,35,15,9+j%4)
 elif k==82:
  arch(63,72,False,'back');hz('nxlock',106,59,20,24);crystal(63,23+4*c)
 elif k==83:
  for i in range(3):
   x=30+50*i
   if (j+4*i)%12<7:art('portgrille',x,46,21,51);hit('wall',x-9,21,18,51)
   else:bar(x-8,16,16,4,mint)
 elif k==84:
  bar(52,21,4,51,gold);poly(mint,(56,22),(84,29+4*s),(56,37));hit('trigger',46,27,13,45)
  for x in [79,108,137]:teeth(x,21,23 if 3<=j<10 else 2)
 elif k==85:
  field('mirror',30,97)
  for i in (-1,1):art('nxmirror',80+49*i,42,29,59);arrow(80+23*i,40,-i,mint)
  hz('nxblade',80,60+5*c,20,19,j*36)
 elif k in (87,88,96):
  for i in range(2):
   x=44+i*73;good=i==(j//6 if k==88 else 1)
   if k==88:arch(x,72,good,'next' if good else 'back')
   elif k==87 and j%6<2:crystal(x,57,blue)
   else:art('riftgate',x,51,31,36,30*j);hit('skip' if good else 'back',x-10,38,20,29);lamp(x,30,not good)
  if k==96:hz('scorpiongear',80+18*s,36+20*c,22,22,-45*j)
 elif k==91:
  for i in range(3):
   x=30+i*49;ledge(x+7*s,68-8*(i%2),27);ray(x-12,9,60,(j+4*i)%12<3)
 elif k==92:
  hz('razordisc',80+28*s,60,23,24,-35*j)
  for x in (31,129):ceiling(x,16+33*max(0,c),'fangrow')
 elif k==94:
  for i in (-1,1):
   x=80+i*37+11*c;art('maulhead',x,57,21,30);hit('wall',x-10,42,20,30)
  x=15+120*f;hz('warden',x,43,29,40,0,False,'hunter')
 elif k==95:
  for i in range(2):
   x=43+76*i;ceiling(x,15+43*max(0,s*(-1)**i),'maulhead',40)
   if c*(-1)**i>.5:spark(x-25,67,50)
 elif k==97:
  for m in (-1,1):hz('knellball',80+m*(69-48*f),60,23,23,j*27)
  ray(80,8,68,4<=j<=6);art('nxclock',80,10,20,20)
 elif k==99:
  for i in range(3):ledge(26+54*i+9*sin(a+i),63-i%2*13,17)
  ceiling(53,16+20*max(0,c),'auger');hz('orb',105,67+10*s,17,15)
 elif k==100:
  for i in (-1,1):ledge(80+43*i+11*s,60+10*c*i,14)
  art('nxcrown',80,17,30,22);ray(80,32,71,j in (2,3,4,8,9));ledge(80,65,19,'ghost');lamp(80,78,True)
 for b in n.coll:
  for v,w,m in [('x','w',320),('y','h',192)]:
   b[w]=min(b[w]+min(0,b[v]),m-max(0,b[v]));b[v]=max(0,b[v])
 return px.pic.resize((320,192),Image.Resampling.NEAREST),[b for b in n.coll if min(b['w'],b['h'])>0]
def build(only=None):
 stage=Path('work/impossible');stage.mkdir(parents=True,exist_ok=True)
 previous=json.loads((root/"manifest.json").read_text()) if only else []
 all=[]
 for k,name in enumerate(names,1):
  if only and k not in only:
   all.append(previous[k-1]);continue
  group=groups[(k-1)//10];slug=f'{k:03}_'+name.replace(' ','_')
  for path in [group,'Animation_Frames/'+slug,'Individual_PNG','Spritesheets','Collision_References','Obstacle_Documentation']:(root/path).mkdir(parents=True,exist_ok=True)
  strip=Image.new('RGBA',(3840,192));frames=[]
  for j in range(12):
   im,boxes=paint(k,j);strip.paste(im,(320*j,0));file=f'Animation_Frames/{slug}/{j:02}.png';im.save(root/file)
   frames.append(dict(index=j,phase='idle warning activation movement active attack attack active movement deactivation inactive reset'.split()[j],ms=130-6*((k-1)//20),png=file,colliders=boxes))
  sheet=f'Spritesheets/{slug}.png';image=f'Individual_PNG/{slug}.png'
  strip.save(root/sheet);strip.resize((1920,96),Image.Resampling.NEAREST).save(stage/f'imp{k:03}.webp',lossless=True,method=4)
  strip.crop((1600,0,1920,192)).save(root/image)
  trigger={3:'landing',6:'second landing',39:'player x',40:'landing',45:'landing',84:'flag',94:'pass hunter',97:'enter arena'}.get(k,'approach')
  reset='hold' if k in (3,6,20,40,45,62,84,94,97) else 'cycle'
  rule=rules[k-1]
  item=dict(id=k,gameID=k+150,name=name,tier=tiers[(k-1)//20],category=group,solution=rule,activation=trigger,settings=dict(reset=reset,speed=1,delayMs=120 if trigger=='approach' else 60),frameSize=[320,192],pivot=[160,144],previewFrame=5,image=image,sheet=sheet,frames=frames)
  all.append(item)
  (root/group/(slug+'.json')).write_text(json.dumps(item,indent=1))
  (root/'Collision_References'/(slug+'.json')).write_text(json.dumps([f['colliders'] for f in frames]))
  (root/'Obstacle_Documentation'/(slug+'.md')).write_text(f'# {k}. {name}\n\n{item["tier"]} · Builder {k+150} · Trigger: {trigger} · Reset: {reset} on animation end, restore on retry.\n\n{rule}\n\nSee README.md for contact rules.\n')
 (root/'manifest.json').write_text(json.dumps(all,indent=1))
rules="""Follow the retreating row.|Leap between the two hubs.|Jump off the mines before detonation.|Cross when the sliders split.|Clear the centre while the ends retract.|Avoid landing twice on cracked stone.|Move behind the lit pair.|Use the raised centre during the surge.|Follow the opening and jump over the vent.|Jump the green pressure switch.
Vault the paired rams.|Slip below the raised rotors.|Wait for the side spikes to withdraw.|Ride the outer edge or leap both blocks.|Pass each beam on green.|Wait for the coils to disconnect.|Jump over the bolt and muzzle.|Run across the descending posts.|Use the low step to vault the crown.|Clear the centre before the posts converge.
Follow each dropped cluster.|Run under a rising chain.|Pass after the plate lifts.|Follow the first impact.|Time a dash between volleys.|Watch the warning bulbs.|Stay outside the returning axes.|Wait until the sweep shuts off.|Cross after the drill rises.|Move before the slabs fall.
Aim for the next diagonal turn.|Launch before the pad dissolves.|Transfer across the arc.|Jump before top speed.|Let the return stroke close the gap.|Jump from the peak.|Ride the upward diagonal.|Land on the widening side.|Your position drives both pads.|Jump before each link falls.
Stick the thin pins under the star.|Jump to the raised step then down.|Use the middle of the five pins.|Intercept the turquoise marker.|Beat the falling wave.|Transfer on the upper arc.|Use short taps below the teeth.|Climb the three towers.|Stay above the roaming disc.|Land near the hub of a moving pin.
Vault the centre gear.|Follow the lower piston.|Run under the backswing.|Cross each gap after the blades rise.|Jump over the converging balls.|Wait for the blades to lift.|Pass below the high jaw or jump the clamp.|Vault the orbiting teeth at their lowest.|Land away from the augers.|Follow the returning presses.
Cross on alternating low jets.|Climb ahead of the molten tide.|Brake before the second shard.|Leap over the poison vents.|Observe the acid tide before landing.|Jump into the current at speed.|Wait for the strike to fade.|Slip between the two fireballs.|Use short jumps against the wind.|Leave the ice before the surge.
Jump off the ceiling under the icicle.|Read the rotating pull and avoid both edges.|Release early under the upper mine.|Use a full jump from the leading edge.|Let the centre pull you over the spikes.|Brake before the sliding cube.|Jump with the gust.|Ride the spring and dodge the star.|Jump before the belts drag you back.|Adjust jump length in each field.
Follow the blue crystals.|Jump over the false return door.|Run through the fading bars.|Clear the flag or outrun the spikes.|Reverse direction between the mirrors.|Only the green lamps support you.|Wait until the first rift fades.|Enter the green arch.|Use the lower set of pads.|Follow the green pair as they switch.
Follow each beam across its pad.|Jump the disc between drops.|Use the inverted ledge then climb.|Keep ahead of the beast over the walls.|Time each press against the floor pulse.|Leap over the first rift and moving gear.|Cross before the closing jaws lock.|Climb the recycling lifts.|Chain the moving steps between the drill and flame.|Link every chamber then cross the crown beam without touching the false centre.""".replace('\n','|').split('|')
if __name__=='__main__':build()


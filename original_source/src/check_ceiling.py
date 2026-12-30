from pathlib import Path
from PIL import Image
from io import BytesIO
import zipfile,json
root=Path(__file__).parent
with zipfile.ZipFile(root/'Ceiling_Traps.zip') as z:
 assert z.testzip() is None
 files=z.namelist()
 def get(p):return z.read('Ceiling_Traps/'+p)
 def sprite(p,n=1):
  im=Image.open(BytesIO(get(p)))
  assert im.format=='PNG' and im.mode=='RGBA' and im.size==(128*n,128)
  assert im.getchannel('A').getextrema()==(0,255)
  assert not any(im.getchannel('A').histogram()[1:255])
  return im
 entries=json.loads(get('manifest.json'))
 assert len(entries)==50
 unique=set();frames=0;collisions=0
 for i,a in enumerate(entries,1):
  assert i==a['id'] and a==json.loads(get(a['image'].replace('.png','.json')))
  single=sprite(a['image']);unique.add(single.tobytes())
  im=sprite(a['sheet'],len(a['frames']))
  poses=set()
  for j,f in enumerate(a['frames']):
   cell=im.crop((128*j,0,128*(j+1),128));poses.add(cell.tobytes())
   x,y,w,h=cell.getbbox();assert x>0 and y>0 and w<128 and h<128
   if j==a['previewFrame']:assert single.tobytes()==cell.tobytes()
   if i>1:
    unit=sprite(str(Path(a['sheet']).parent/(f'{j:02}.png')))
    assert unit.tobytes()==cell.tobytes()
    frames+=1
   for c in f['colliders']:
    if c['shape']=='rect':assert 0<=c['x']<c['x']+c['w']<=128 and 0<=c['y']<c['y']+c['h']<=128,c
    elif c['shape']=='circle':assert c['r']<=min(c['x'],c['y'],128-c['x'],128-c['y']),c
    else:assert all(0<=q<=128 for point in c['points'] for q in point)
    collisions+=1
  assert len(poses)>1 or i==1
  assert any(f['colliders'] for f in a['frames'])
 assert len(unique)==50
 print(len(unique),'individuals',len(entries)-1,'strips',frames,'animation frames',collisions,'colliders',len(files),'files')

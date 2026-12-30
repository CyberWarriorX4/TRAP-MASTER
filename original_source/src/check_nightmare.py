from pathlib import Path
import json,zipfile
from PIL import Image
root=Path(__file__).parent/'Extreme_Nightmare_Obstacles'
d=json.loads((root/'manifest.json').read_text())
assert [e['id'] for e in d]==list(range(1,51))
pics=set()
for e in d:
 assert e==json.loads((root/e['category']/(Path(e['image']).stem+'.json')).read_text())
 a=Image.open(root/e['image']);s=Image.open(root/e['sheet'])
 assert a.mode==s.mode=='RGBA' and s.size==(3840,192) and a.size==(320,192)
 pics.add(a.tobytes())
 assert len(e['frames'])==12
 for i,f in enumerate(e['frames']):
  b=Image.open(root/f['png'])
  assert b.mode=='RGBA' and b.getchannel('A').getextrema()==(0,255)
  assert b.tobytes()==s.crop((i*320,0,i*320+320,192)).tobytes()
  if i==e['previewFrame']:assert b.tobytes()==a.tobytes()
  for c in f['colliders']:
   assert 0<=c['x']<c['x']+c['w']<=320 and 0<=c['y']<c['y']+c['h']<=192,(e['id'],i,c)
assert len(pics)==50
with zipfile.ZipFile(root.with_suffix('.zip')) as z:
 assert z.testzip()==None and len(z.namelist())==753
print('50 distinct RGBA scenes, 600 matching frames, 50 strips, collider bounds, ZIP OK')

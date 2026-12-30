from pathlib import Path
import json,re
here=Path(__file__).parent
data=json.loads((here/'Extreme_Nightmare_Obstacles/manifest.json').read_text())
maps=[]
for e in data:
 maps.append(dict(**e['settings'],track=[[[b['x'],b['y'],b['w'],b['h'],b['kind']] for b in f['colliders']] for f in e['frames']]))
p=here/'game.html';s=p.read_text()
p.write_text(re.sub('const nxSpecs=.*','const nxSpecs='+json.dumps(maps,separators=(',',':')),s))
more=json.loads((here/'100_Extreme_Obstacles/manifest.json').read_text())
for e in more:
 maps.append(dict(**e['settings'],ms=e['frames'][0]['ms']/1000,trigger=e['activation'],track=[[[b['x'],b['y'],b['w'],b['h'],b['kind']] for b in f['colliders']] for f in e['frames']]))
p.write_text(re.sub('const nxSpecs=.*','const nxSpecs='+json.dumps(maps,separators=(',',':')),s))

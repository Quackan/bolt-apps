"""Render a GIF transcript of actual Node transform runs. No simulated Boltex UI."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import subprocess,json,os
from datetime import datetime,timezone
here=Path(__file__).resolve().parent
app=Path.cwd()
fonts=Path(os.environ.get("WINDIR","C:/Windows"))/"Fonts"
font=lambda sz:ImageFont.truetype(str(fonts/'consola.ttf') if (fonts/'consola.ttf').exists() else "DejaVuSansMono.ttf",sz)
regular=font(21)
small=font(17)
title=font(31)
shots=[]
data=[]
cases=[('Before midnight','16:59 UTC Poster'),('One minute later','17:00 UTC Film'),('New Year','2026-12-31T23:50Z Cut'),('Ambiguous time zone','09:45 CST Press'),('Regression checks','')]
for i,(section,example) in enumerate(cases):
 cmd=['node',os.path.relpath(here/'try.mjs',app)]+([example] if example else [])
 run=subprocess.run(cmd,capture_output=True,text=True,check=True)
 output=run.stdout.rstrip()
 data.append(dict(input=example,output=output))
 im=Image.new('RGB',(1000,460),'#0d1928')
 d=ImageDraw.Draw(im)
 d.text((32,26),'DEADLINE CLOCK',font=title,fill='#faf3e5')
 d.text((661,37),'UTC  /  UTC+7     %02d of 05'%(i+1),font=small,fill='#a6c2cc')
 d.line((32,86,968,86),fill='#34485b',width=2)
 d.text((32,115),section,font=regular,fill='#efb94d')
 d.text((32,170),'> '+subprocess.list2cmdline(cmd),font=regular,fill='#d6dfe9')
 d.multiline_text((32,220),output,font=regular,fill='#93edca' if i!=3 else '#ffbb80',spacing=10)
 d.line((32,385,968,385),fill='#34485b',width=1)
 d.text((32,413),'Quackan  /  Offline CLI test  /  Toolkit YAML parser + Node RegExp',font=small,fill='#9ab3ca')
 for k in range(len(cases)):d.rectangle((810+33*k,418,834+33*k,424),fill='#92e5c9' if k<=i else '#33485d')
 shots.append(im)
shots[0].save(here/'deadline-clock.gif',save_all=True,append_images=shots[1:],loop=0,duration=[3900,3900,4300,3900,5000],optimize=True,disposal=2)
(here/'runs.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf8')
with Image.open(here/'deadline-clock.gif') as gif:
 assert gif.n_frames==5
 for j in range(5):
  gif.seek(j);gif.load()
 print('GIF decoded, 5 frames, 21 seconds', (here/'deadline-clock.gif').stat().st_size)


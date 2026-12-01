from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import math, numpy as np
ROOT=Path(__file__).resolve().parents[2]
(ROOT/'examples/proofs').mkdir(parents=True,exist_ok=True)
SRC=ROOT/'examples/stills'; OUT=ROOT/'examples/animated'; OUT.mkdir(exist_ok=True)
S=1.6; SIZE=(960,640); N=80

def mask(poly):
 m=Image.new('L',SIZE); ImageDraw.Draw(m).polygon([(round(x*S),round(y*S)) for x,y in poly],fill=255); return m

def region(im,poly):
 m=mask(poly); layer=im.convert('RGBA'); layer.putalpha(m); base=im.copy(); base.paste('white',(0,0),m); return base,layer,m

def ease(x):
 x=max(0,min(1,x)); return x*x*(3-2*x)

def fade(layer,a):
 c=layer.copy(); c.putalpha(c.getchannel('A').point(lambda p:round(p*a))); return c

def over(base,layer): return Image.alpha_composite(base.convert('RGBA'),layer).convert('RGB')
def save(name,frames):
 # A shared palette avoids color flicker between frames.
 pal=Image.open(SRC/(name+'.png')).convert('RGB').resize(SIZE).quantize(colors=128)
 fs=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
 fs[0].save(OUT/(name+'.gif'),save_all=True,append_images=fs[1:],duration=50,loop=0,disposal=2,optimize=False)
 proof=Image.new('RGB',(960,640),'#eeeeee')
 for j,i in enumerate([0,16,32,48]): proof.paste(frames[i].resize((480,320)),((j%2)*480,(j//2)*320))
 proof.save(ROOT/'examples/proofs'/('gif-proof-'+name+'.jpg'))
 print(name,flush=True)

def load(name): return Image.open(SRC/(name+'.png')).convert('RGB').resize(SIZE,Image.Resampling.LANCZOS)

# Widen the visible story from one app to the whole journey.
name='03a-story-widen-the-frame'; im=load(name); frames=[]
for i in range(N):
 t=i/20; p=ease(t/1.5) if t<2.9 else 1-ease((t-2.9)/1.05)
 box=(int((47-47*p)*S),int((145-145*p)*S),int((153+447*p)*S),int((277+123*p)*S))
 f=Image.new('RGB',SIZE,'white'); f.paste(im.crop(box),box); frames.append(f)
save(name,frames)

# The incompatible brick and upper tower gently rock around their contact.
name='03b-product-bricks-do-not-fit'; im=load(name)
base,tower,m=region(im,[(217,178),(289,151),(298,86),(314,0),(511,0),(520,248),(419,255),(232,267),(217,253)])
frames=[]
for i in range(N):
 t=i/20; ang=2.1*math.sin(t*math.pi*2)*math.sin(math.pi*t/4)**2
 moved=tower.rotate(ang,Image.Resampling.BICUBIC,center=(235*S,260*S))
 frames.append(over(base,moved))
save(name,frames)

# Reveal the connected portfolio around the new capability in a measured build.
name='04-capability-reshapes-portfolio'; im=load(name)
# Preserve the central piece and person while surrounding apps emerge.
central=mask([(224,139),(351,138),(380,208),(354,285),(360,400),(232,400),(231,283),(200,220)])
frames=[]
for i in range(N):
 t=i/20; p=ease((t-.25)/1.2) if t<3 else 1-ease((t-3)/.95)
 m=central.filter(ImageFilter.GaussianBlur(18)).point(lambda x: int(x+(255-x)*(.2+.8*p))); f=Image.new('RGB',SIZE,'white'); f.paste(im,(0,0),m); frames.append(f)
save(name,frames)

# Thought bubbles appear one by one, then attention returns to the shared sheet.
name='05-shared-interpretations-table'; im=load(name)
polys=[[(20,20),(205,20),(205,166),(111,205),(70,174),(20,166)],[(211,3),(388,3),(388,144),(287,168),(249,171),(211,144)],[(399,21),(589,21),(589,166),(511,204),(477,197),(399,161)]]
base=im.copy(); layers=[]
for poly in polys:
 _,l,m=region(im,poly); base.paste('white',(0,0),m); layers.append(l)
frames=[]
for i in range(N):
 t=i/20; f=base.copy(); ending=1-ease((t-3.55)/.4)
 for j,l in enumerate(layers): f=over(f,fade(l,ease((t-.15-j*.45)/.4)*ending))
 frames.append(f)
save(name,frames)


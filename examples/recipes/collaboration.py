from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np, math
R=Path(__file__).resolve().parents[2]; size=(960,640); S=1.6
(R/'examples/proofs').mkdir(parents=True,exist_ok=True)
im=Image.open(R/'examples/stills/06-human-ai-shared-draft.png').convert('RGB').resize(size,Image.Resampling.LANCZOS)
a=np.array(im); base=im.copy()
def mask(poly):
 m=Image.new('L',size);ImageDraw.Draw(m).polygon([(x*S,y*S) for x,y in poly],fill=255);return m
def layer(poly):
 m=mask(poly); l=im.convert('RGBA');l.putalpha(m);base.paste('white',(0,0),m);return l
upper=layer([(117,12),(487,12),(487,121),(407,121),(397,87),(200,80),(117,110)])
lower=layer([(101,306),(173,304),(204,327),(376,320),(463,303),(461,396),(101,396)])
arm=layer([(127,214),(144,205),(159,183),(149,185),(148,174),(168,160),(189,152),(205,152),(205,162),(193,172),(181,183),(172,194),(154,219),(130,231)])
agent=layer([(373,200),(406,200),(413,213),(443,222),(445,231),(413,222),(400,224),(383,219)])
# Isolate only the existing circle stroke, retaining the green wash and text.
outer=mask([(199,159),(205,143),(220,131),(244,127),(261,130),(275,135),(277,149),(266,164),(246,176),(220,180),(204,173)])
inner=mask([(208,158),(216,146),(232,137),(249,135),(266,140),(269,149),(258,159),(242,168),(224,172),(212,169)])
ring=(np.array(outer)>0)&(np.array(inner)==0)&(a.min(axis=2)<170)
# Also preserve antialiasing around the black line.
ringimg=im.convert('RGBA');ringimg.putalpha(Image.fromarray((ring*255).astype('uint8')))
b=np.array(base);b[ring]=[225,251,187];base=Image.fromarray(b)
yy,xx=np.mgrid[:640,:960];cx,cy=238*S,153*S
angle=(np.arctan2((yy-cy)/(.65),xx-cx)-math.pi)%(2*math.pi)
def ease(x):x=max(0,min(1,x));return x*x*(3-2*x)
def comp(f,l):return Image.alpha_composite(f,l)
def reveal(l,p,reverse=False):
 m=np.zeros((640,960),dtype='uint8');end=int(960*p)
 if reverse:m[:,960-end:]=255
 else:m[:,:end]=255
 c=l.copy();c.putalpha(Image.fromarray(np.minimum(np.array(l.getchannel('A')),m)));return c
frames=[]
for i in range(120):
 t=i/20; p=ease((t-.2)/1.25)
 f=base.convert('RGBA')
 c=ringimg.copy();c.putalpha(Image.fromarray((ring&(angle<=p*2*math.pi)).astype('uint8')*255));f=comp(f,c)
 # Move the original pen/forearm around the circle, returning to its initial pose.
 theta=math.pi+p*2*math.pi
 dx=(math.cos(theta)+1)*32*S;dy=math.sin(theta)*20*S
 # Affine deformation anchored at the shoulder follows the pen without detaching the arm.
 v=np.array([73*S,-70*S]);target=v+np.array([dx,dy]);mat=np.eye(2)+np.outer(target-v,v)/np.dot(v,v);inv=np.linalg.inv(mat);pivot=np.array([130*S,226*S]);off=pivot-inv@pivot
 moving=arm.transform(size,Image.Transform.AFFINE,tuple([inv[0,0],inv[0,1],off[0],inv[1,0],inv[1,1],off[1]]),Image.Resampling.BICUBIC)
 f=comp(f,moving)
 f=comp(f,reveal(upper,ease((t-1.6)/1.05)))
 # The agent raises its original pointing arm after receiving the handoff.
 pointing=ease((t-2.85)/.65)
 f=comp(f,agent.rotate(58*(1-pointing),Image.Resampling.BICUBIC,center=(443*S,227*S)))
 f=comp(f,reveal(lower,ease((t-3.65)/1.05),True))
 frames.append(f.convert('RGB'))
# Return to the start during the final 0.45 seconds rather than snapping.
for i in range(111,120):frames[i]=Image.blend(frames[110],frames[0],ease((i-110)/9))
pal=im.quantize(colors=128); fs=[f.quantize(palette=pal,dither=Image.Dither.NONE) for f in frames]
fs[0].save(R/'examples/animated/06-human-ai-shared-draft.gif',save_all=True,append_images=fs[1:],duration=50,loop=0,disposal=2,optimize=False)
proof=Image.new('RGB',(1440,640),'white')
for j,i in enumerate([0,18,32,52,69,95]):proof.paste(frames[i].resize((480,320)),((j%3)*480,(j//3)*320))
proof.save(R/'examples/proofs/gif-collaboration-v2.jpg')

from PIL import Image,ImageDraw,ImageChops,ImageFont
from pathlib import Path
import numpy as np, math,json
ROOT=Path(__file__).resolve().parents[2]
(ROOT/'examples/proofs').mkdir(parents=True,exist_ok=True)
SRC=ROOT/'examples/stills/01-accelerated-discovery.png'
OUT=ROOT/'examples/animated/01-accelerated-discovery.gif'
im=Image.open(SRC).convert('RGB'); W,H=im.size
# Regions trace the supplied raster artwork. No replacement figure is drawn.
def layer(poly):
 mask=Image.new('L',(W,H));ImageDraw.Draw(mask).polygon(poly,fill=255)
 a=np.asarray(im).astype(float)
 # Remove white from cutouts so moving limbs do not carry rectangular paper patches.
 ink=np.clip((255-np.min(a,axis=2))/38,0,1)
 alpha=(np.array(mask)*ink).astype('uint8')
 rgb=im.convert('RGBA');rgb.putalpha(Image.fromarray(alpha));return rgb
parts=[]
def part(name,poly,pivot,amp,phase=0,side=0):parts.append((name,layer(poly),pivot,amp,phase,side))
# Walker: limbs separated at the shoulder and hip. The source's occluded crossing
# remains an intentionally loose marker joint.
part('left-back-leg',[(350,565),(391,584),(384,613),(334,691),(322,700),(360,714),(361,738),(296,741),(277,724),(278,706),(296,687),(331,613)],(368,579),12,0,0)
part('left-front-leg',[(390,567),(426,564),(438,610),(467,682),(504,678),(518,697),(497,718),(458,734),(436,724),(402,661),(373,609)],(407,576),-12,0,0)
part('left-arm',[(367,430),(379,451),(353,490),(328,536),(313,576),(291,590),(273,576),(271,551),(291,528),(319,478)],(366,441),-8,0,0)
part('left-right-arm',[(423,450),(439,461),(463,495),(480,514),(505,516),(523,535),(520,552),(503,562),(476,550),(445,526),(426,499)],(429,460),8,0,0)
part('left-body',[(345,313),(461,313),(468,428),(437,432),(435,574),(400,583),(331,578),(341,478),(361,427),(339,424)],(390,578),0,0,0)
# Runner: separated feet/legs and upper body, with the same cadence multiplied by 3.
part('right-back-leg',[(1105,541),(1153,550),(1153,592),(1070,661),(1048,663),(987,636),(948,675),(924,668),(924,643),(953,589),(974,580),(996,600),(1052,608)],(1114,548),-10,0,1)
part('right-front-leg',[(1150,547),(1200,546),(1267,566),(1298,626),(1338,592),(1367,590),(1370,617),(1300,686),(1278,687),(1260,655),(1228,612),(1198,602),(1145,599)],(1160,557),10,0,1)
part('right-body',[(1028,325),(1310,325),(1310,419),(1365,419),(1378,488),(1310,520),(1270,516),(1235,472),(1208,560),(1164,568),(1092,550),(1100,520),(1130,463),(1114,440),(1097,453),(1103,483),(1091,506),(1065,511),(1046,495),(1042,470),(1065,432),(1102,407),(1133,410),(1190,431),(1181,411),(1170,369)],(1195,548),0,0,1)
# Figure clearing leaves video controls, speed labels and ground strokes intact.
base=im.copy();d=ImageDraw.Draw(base);d.rectangle((270,312,523,743),fill='white');d.polygon([(1048,320),(1310,320),(1310,416),(1375,416),(1375,690),(921,690),(921,584),(1029,584),(1080,524),(1034,524),(1034,452),(1081,402),(1155,402),(1155,320)],fill='white')
# Restore motion streaks that intersect the runner clearing region.
streak=layer([(843,428),(1044,414),(1044,550),(843,550)])
base=base.convert('RGBA');base.alpha_composite(streak)
frames=[]; proofs=[]
for i in range(80):
 t=i/20; f=base.copy()
 for name,p,pivot,amp,phase,side in parts:
  rate=1 if side==0 else 3
  cyc=2*math.pi*rate*t
  # A 1 Hz walking gait and 3 Hz running gait, exactly periodic over 4 s.
  angle=amp*math.sin(cyc+phase)
  bob=(-3 if side==0 else -5)*(1-math.cos(2*cyc))/2
  dx=(1.5 if side==0 else 3)*math.sin(cyc)
  moved=p.rotate(angle,resample=Image.Resampling.BICUBIC,center=pivot,expand=False)
  f.alpha_composite(moved,(round(dx),round(bob)))
 f.paste(im.crop((800,225,1048,399)),(800,225))
 frame=f.convert('RGB').resize((960,640),Image.Resampling.LANCZOS)
 frames.append(frame)
 if i in [0,5,10,15,20,25]:proofs.append(frame)
# One global palette prevents color flicker between frames.
palette=frames[0].quantize(colors=128,method=Image.Quantize.MEDIANCUT)
qs=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
OUT.parent.mkdir(parents=True,exist_ok=True)
qs[0].save(OUT,save_all=True,append_images=qs[1:],duration=50,loop=0,optimize=False,disposal=2)
sheet=Image.new('RGB',(960,640*3),'white')
for i,p in enumerate(proofs):sheet.paste(p.resize((480,320)),((i%2)*480,(i//2)*640))
# Compact 2x3 contact sheet.
sheet=Image.new('RGB',(960,960),'white')
for i,p in enumerate(proofs):sheet.paste(p.resize((480,320)),((i%2)*480,(i//2)*320))
sheet.save(ROOT/'examples/proofs/gif-proof-01.png')
check=Image.open(OUT); durations=[]
for n in range(check.n_frames):check.seek(n);durations.append(check.info.get('duration',0))
print(json.dumps({'path':str(OUT),'size':check.size,'frames':check.n_frames,'duration_ms':sum(durations),'loop':check.info.get('loop'),'bytes':OUT.stat().st_size}))

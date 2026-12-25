import os,struct,zlib,math
S=2;W=H=1024*S
px=bytearray(W*H*3)
def setp(x,y,c):
 if 0<=x<W and 0<=y<H:
  i=(y*W+x)*3;px[i:i+3]=bytes(c)
def rect(x,y,w,h,c):
 for j in range(int(y*S),int((y+h)*S)):
  for i in range(int(x*S),int((x+w)*S)):setp(i,j,c)
def ell(cx,cy,rx,ry,c):
 for j in range(int((cy-ry)*S),int((cy+ry)*S)):
  for i in range(int((cx-rx)*S),int((cx+rx)*S)):
   if ((i/S-cx)/rx)**2+((j/S-cy)/ry)**2<=1:setp(i,j,c)
def circ(cx,cy,r,c):ell(cx,cy,r,r,c)
def poly(pts,c):
 xs=[p[0] for p in pts];ys=[p[1] for p in pts]
 for j in range(int(min(ys)*S),int(max(ys)*S)):
  for i in range(int(min(xs)*S),int(max(xs)*S)):
   x,y=i/S,j/S;inside=False
   for a,b in zip(pts,pts[1:]+pts[:1]):
    if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:inside=not inside
   if inside:setp(i,j,c)
def line(x1,y1,x2,y2,w,c):
 n=int(max(abs(x2-x1),abs(y2-y1))*S)+1
 for k in range(n+1):circ(x1+(x2-x1)*k/n,y1+(y2-y1)*k/n,w/2,c)
def grad(y0,y1,c0,c1):
 for j in range(int(y0*S),int(y1*S)):
  t=(j/S-y0)/(y1-y0);c=tuple(int(c0[i]+(c1[i]-c0[i])*t) for i in range(3))
  for i in range(W):setp(i,j,c)
# room
grad(0,700,(58,32,52),(96,48,58));grad(700,1024,(112,66,40),(74,40,26))
for x in range(0,1024,128):line(x,700,x-60,1024,3,(90,52,32))
# window + moon
rect(56,64,220,300,(24,34,72));rect(56,64,220,14,(150,100,60));rect(56,350,220,14,(150,100,60));rect(158,64,14,300,(150,100,60))
circ(222,128,34,(246,238,200));circ(208,120,30,(24,34,72))
for x,y in [(92,110),(120,210),(240,260),(86,300)]:circ(x,y,4,(255,255,240))
# garland
for k in range(21):
 x=k*52;y=34+26*math.sin(k*1.4);circ(x,y,13,(34,110,58))
 if k%2:circ(x,y+16,8,[(220,50,50),(240,190,60),(80,160,255)][k%3])
# fallen tree right
poly([(880,700),(1010,700),(945,300)],(28,96,52))
poly([(860,560),(1030,560),(945,220)],(34,116,60))
poly([(880,430),(1010,430),(945,150)],(40,132,66))
rect(928,690,36,60,(110,70,40))
for x,y,c in [(945,180,(240,200,70)),(920,300,(220,50,50)),(970,360,(80,160,255)),(905,470,(240,190,60)),(985,520,(220,50,50)),(940,600,(255,120,180))]:circ(x,y,14,c)
# table tilted left
poly([(60,640),(560,590),(600,660),(90,720)],(245,240,228))
poly([(90,720),(600,660),(600,700),(90,760)],(210,200,185))
rect(120,740,26,180,(100,62,36));rect(530,690,26,220,(100,62,36))
# ruined turkey carcass on table
ell(300,600,150,58,(238,238,238));ell(300,592,128,46,(200,120,64))
for dx in [-70,-30,10,50]:
 line(300+dx,600,300+dx-16,548,13,(246,240,225));circ(300+dx-18,544,15,(246,240,225))
ell(300,606,90,30,(150,80,44))
# spilled gravy + peas rolling
ell(470,640,70,20,(140,82,40))
for x,y in [(180,760),(240,800),(640,760),(700,820),(120,860)]:circ(x,y,13,(70,170,70))
# broken plate
poly([(650,880),(760,850),(720,910),(660,920)],(240,240,240));poly([(770,900),(850,880),(820,940)],(225,225,225))
# paw print trail
for x,y in [(250,880),(330,820),(180,950),(820,860)]:
 ell(x,y,22,17,(140,82,40))
 for dx in [-20,-7,7,20]:circ(x+dx,y-24,8,(140,82,40))
# DOG center
# tail wag blur
for a in [-0.5,-0.2,0.1]:line(700,760,800,660+a*120,34,(196,140,84))
# body sitting
ell(560,760,190,210,(214,158,96));ell(560,800,120,150,(246,224,190))
# hind paws
ell(420,950,80,42,(196,140,84));ell(700,950,80,42,(196,140,84))
for x in [390,420,450,670,700,730]:line(x,930,x,962,5,(120,80,50))
# front legs, one paw raised swearing innocence
line(480,800,450,940,58,(214,158,96));ell(450,950,44,30,(246,224,190))
line(640,780,820,600,60,(214,158,96));ell(838,586,56,50,(246,224,190))
for dx in [-34,-11,11,34]:circ(838+dx,540,15,(246,224,190))
ell(838,596,24,18,(214,140,120))
# fork hidden behind back (other side)
line(400,700,330,600,10,(190,190,200))
for dx in [-14,0,14]:line(330+dx,600,330+dx,556,7,(190,190,200))
# head
ell(560,470,205,180,(222,168,104))
# ears flopped
ell(375,470,62,140,(150,96,54));ell(745,470,62,140,(150,96,54))
ell(560,545,130,92,(250,232,200))
# gravy all over muzzle = evidence
ell(560,585,86,42,(140,82,40));ell(500,560,34,22,(160,96,48));ell(625,560,30,20,(160,96,48))
circ(560,528,34,(40,28,28));ell(548,516,12,8,(120,110,110))
line(560,562,560,592,6,(90,60,40))
# guilty sideways eyes
for cx in [480,640]:
 ell(cx,452,44,38,(255,255,255));circ(cx-20,458,17,(35,25,20));circ(cx-26,450,6,(255,255,255))
 # raised worried brows
 line(cx-48,410,cx+40,394,13,(110,70,40))
# sweat drops
for x,y in [(380,330),(740,320),(700,270)]:
 poly([(x,y-34),(x-16,y+18),(x+16,y+18)],(130,200,255));circ(x,y+14,16,(130,200,255))
# Santa hat askew
poly([(430,330),(640,250),(760,360),(500,390)],(206,38,44))
ell(590,352,190,38,(250,250,250));circ(758,362,42,(250,250,250))
# drumstick bone in mouth corner? sticking from behind ear
line(720,380,800,300,16,(246,240,225));circ(806,292,20,(246,240,225));circ(786,282,18,(246,240,225))
# cranberry evidence on belly
for x,y,r in [(520,760,26),(590,820,18),(500,860,14),(640,720,12)]:circ(x,y,r,(168,24,44))
# halo crooked above
for k in range(60):
 a=k/60*2*math.pi;circ(560+130*math.cos(a),205+26*math.sin(a)-0.12*130*math.cos(a),9,(250,214,80))
# downscale + png
out=bytearray()
for j in range(1024):
 row=bytearray()
 for i in range(1024):
  for ch in range(3):
   s=0
   for dy in range(S):
    for dx in range(S):s+=px[((j*S+dy)*W+i*S+dx)*3+ch]
   row.append(s//(S*S))
 out.append(0);out+=row
def chunk(t,d):return struct.pack('>I',len(d))+t+d+struct.pack('>I',zlib.crc32(t+d)&0xffffffff)
png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',1024,1024,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(bytes(out),9))+chunk(b'IEND',b'')
d=os.environ.get('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(d,exist_ok=True)
open(os.path.join(d,'entry.png'),'wb').write(png)
print(len(png))

# Finds what stands in front of a plain wall, so words can be painted behind it.
# python tests/matte.py name out_folder x,y;x,y (wall seeds, 0-1) bottom(0-1) [step] [lo] [hi]
import sys, pathlib
from collections import deque
from PIL import Image, ImageFilter, ImageChops
R=pathlib.Path(__file__).parent.parent; n,out,seeds,bot=sys.argv[1:5]; step=float(sys.argv[5]) if len(sys.argv)>5 else 5; lo=float(sys.argv[6]) if len(sys.argv)>6 else 16; hi=float(sys.argv[7]) if len(sys.argv)>7 else 40
im=Image.open(R/f'site/img/{n}.webp').convert('RGB'); W,H=im.size; B=int(H*float(bot)); im=im.crop((0,0,W,B)); sm=im.filter(ImageFilter.GaussianBlur(1.6)); p=list(sm.getdata()); wall=bytearray(W*B); q=deque()
for s in seeds.split(';'): x,y=map(float,s.split(',')); k=int(y*H)*W+int(x*W); wall[k]=255; q.append(k)
while q:
    k=q.popleft(); a=p[k]; x=k%W
    for j,okk in ((k-1,x>0),(k+1,x<W-1),(k-W,k>=W),(k+W,k<W*(B-1))):
        if okk and not wall[j]:
            b=p[j]
            if abs(a[0]-b[0])+abs(a[1]-b[1])+abs(a[2]-b[2])<step: wall[j]=255; q.append(j)
m=Image.frombytes('L',(W,B),bytes(wall)).filter(ImageFilter.MinFilter(3))
# the wall's own colour near each point, ignoring everything that is not wall
f=8; sz=(W//f,B//f); mm=m.resize(sz,Image.BOX); pr=Image.composite(im,Image.new('RGB',im.size),m).resize(sz,Image.BOX); r=9
mb=mm.filter(ImageFilter.GaussianBlur(r)); pb=pr.filter(ImageFilter.GaussianBlur(r)); mb2=mm.filter(ImageFilter.GaussianBlur(40)); pb2=pr.filter(ImageFilter.GaussianBlur(40))
loc=Image.new('RGB',sz); loc.putdata([tuple(int(min(255,c*255/w)) for c in a) if w>12 else tuple(int(min(255,c*255/max(1,w2))) for c in a2) for a,w,a2,w2 in zip(pb.getdata(),mb.getdata(),pb2.getdata(),mb2.getdata())]); loc=loc.resize((W,B),Image.BICUBIC)
d=ImageChops.difference(im.filter(ImageFilter.GaussianBlur(.5)),loc); A=[max(0,min(255,int((max(c)-lo)/(hi-lo)*255))) for c in d.getdata()]
a=Image.new('L',(W,B)); a.putdata(A)
near=m.filter(ImageFilter.MinFilter(5)); a=ImageChops.multiply(a,ImageChops.invert(near)); solid=ImageChops.invert(m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MaxFilter(9))); a=ImageChops.lighter(a,solid)
full=Image.new('L',(W,H)); full.paste(a,(0,0)); full.save(f'{out}/{n}.png'); print(n,'wall',round(sum(wall)/255/(W*B),2))

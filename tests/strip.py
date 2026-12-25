# Lay tall pictures side by side, cut into columns: python tests/strip.py out.png colheight file...
import sys
from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); T=[]
for f in sys.argv[3:]:
    i=Image.open(f); T+= [i.crop((0,y,i.width,min(i.height,y+h))) for y in range(0,i.height,h)]
s=Image.new('RGB',(sum(t.width+8 for t in T),h),'#f0f'); x=0
for t in T: s.paste(t,(x,0)); x+=t.width+8
s.save(o); print(o,s.size)

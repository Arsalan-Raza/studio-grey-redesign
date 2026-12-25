# python sheet.py "shots/h-*.png" columns thumbwidth out.png
import sys, glob
from PIL import Image
L=[Image.open(f).convert('RGB') for f in sorted(glob.glob(sys.argv[1]))]; c,tw=int(sys.argv[2]),int(sys.argv[3]); th=tw*L[0].height//L[0].width
s=Image.new('RGB',(c*(tw+6),-(-len(L)//c)*(th+6)),'#f0f')
for i,x in enumerate(L): s.paste(x.resize((tw,th)),((i%c)*(tw+6),(i//c)*(th+6)))
s.save(sys.argv[4])

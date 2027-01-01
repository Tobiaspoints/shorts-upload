"""contact sheet. usage: sheet.py <dir> <out.png> <cols> [from] [to]"""
import sys,glob; from PIL import Image,ImageDraw
F=sorted(glob.glob(sys.argv[1]+'/*.png'))[int(sys.argv[4]) if len(sys.argv)>4 else 0:int(sys.argv[5]) if len(sys.argv)>5 else None]; c=int(sys.argv[3]); I=[Image.open(f).convert('RGB') for f in F]; w,h=I[0].size
o=Image.new('RGB',(c*(w+6),-(-len(I)//c)*(h+6)),'white')
for i,m in enumerate(I): ImageDraw.Draw(m).text((6,4),F[i][-9:-4],fill='white'); o.paste(m,(i%c*(w+6),i//c*(h+6)))
o.save(sys.argv[2])

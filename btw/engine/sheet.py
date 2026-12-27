from PIL import Image,ImageDraw
import sys
a,b=int(sys.argv[1]),int(sys.argv[2]);n=b-a;R=(n+1)//2
S=Image.new('RGB',(6*320+20,R*182),'white')
for j,i in enumerate(range(a,b)):
    for k in range(3):
        im=Image.open(f'/tmp/s/{i}_{k}.png').convert('RGB').resize((320,180));ImageDraw.Draw(im).text((4,4),str(i),fill='red')
        S.paste(im,((j%2)*980+k*320,(j//2)*182))
S.save(sys.argv[3])

from PIL import Image,ImageDraw,ImageFont;import glob
P='/home/user/animasi/alat/kr/';F=[f for f in glob.glob('/home/user/animasi/**/*.ttf',recursive=True)];print(F[:4])
f=ImageFont.truetype(F[0],38) if F else ImageFont.load_default(38)
def lb(o,A,k):
    im=Image.new('RGB',(600*k,860*((len(A)+k-1)//k)),(18,20,24));d=ImageDraw.Draw(im)
    for i,(n,t) in enumerate(A):x,y=i%k*600,i//k*860;im.paste(Image.open(P+n+'.png').convert('RGB').resize((600,800)),(x,y));d.text((x+300,y+830),t,font=f,fill=(255,255,255),anchor='mm')
    im.save(o)
lb('karakter_1_kamu_v7.png',[('d1','DEPAN'),('d2','SERONG'),('d3','SAMPING'),('d4','BELAKANG'),('d5','PURA-PURA TIDUR'),('d6','FULL')],3)

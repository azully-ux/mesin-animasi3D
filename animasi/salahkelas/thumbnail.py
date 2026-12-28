"""python3 thumbnail.py : coba/th/TH_0000.png + teks -> thumbnail.png (1080x1920). Render dulu: O=$PWD/coba/th FULL=1 PC=100 SPP=24 TH=4 FR=0 python3 set.py TH 0 0 $PWD/coba/th"""
import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
import skia,math
I=skia.Image.open('coba/th/TH_0000.png');TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');A=dict(AntiAlias=True)
def M(s,b):
    l=(.2126,.7152,.0722);m=[]
    for i in range(3):m+=[b*((1-s)*l[j]+(s if i==j else 0)) for j in range(3)]+[0,(1-b)*.5]
    return skia.ColorFilters.Matrix(m+[0,0,0,1,0])
def tulis(c,s,x,y,sz,col,g=26):
    f=skia.Font(TF,sz);w=f.measureText(s);x-=w/2;st=dict(Style=skia.Paint.kStroke_Style,StrokeJoin=skia.Paint.kRound_Join)
    c.drawString(s,x,y+10,f,skia.Paint(Color=0xA0000000,StrokeWidth=g+8,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14),**st,**A));c.drawString(s,x,y,f,skia.Paint(Color=0xFF14100E,StrokeWidth=g,**st,**A));c.drawString(s,x,y,f,skia.Paint(Color=col,**A))
def panah(c,p,q,k,w=26,col=0xFFFF2D2D):   # panah melengkung dari p ke q lewat k
    P=skia.Path();P.moveTo(*p);P.quadTo(*k,*q);a=math.atan2(q[1]-k[1],q[0]-k[0]);H=skia.Path();h=w*2.9
    H.moveTo(q[0]+h*.75*math.cos(a),q[1]+h*.75*math.sin(a));[H.lineTo(q[0]+h*math.cos(a+d),q[1]+h*math.sin(a+d)) for d in(2.25,-2.25)];H.close()
    for e,cl in((14,0xFFFFFFFF),(0,col)):c.drawPath(P,skia.Paint(Color=cl,Style=skia.Paint.kStroke_Style,StrokeWidth=w+e,StrokeCap=skia.Paint.kRound_Cap,**A));c.drawPath(H,skia.Paint(Color=cl,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=max(1,e),StrokeJoin=skia.Paint.kRound_Join,**A))
def gambar(c,z,x,y,w,h):c.save();c.translate(x,y);c.scale(z,z);c.drawImage(I,0,0,skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=M(1.22,1.10)));c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((w/2,h*.52),max(w,h)*.68,[0,0,0x66000000],[0,.6,1])))
def kotak(c,s,x,y,sz,col=0xFFFF2D2D,rot=0):
    f=skia.Font(TF,sz);w=f.measureText(s)+sz*.9;h=sz*1.5;c.save();c.translate(x,y);c.rotate(rot);R=skia.Rect.MakeXYWH(-w/2,-h/2,w,h);c.drawRoundRect(R,h*.28,h*.28,skia.Paint(Color=0xFFFFFFFF,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=14,**A));c.drawRoundRect(R,h*.28,h*.28,skia.Paint(Color=col,**A));c.drawString(s,-f.measureText(s)/2,sz*.35,f,skia.Paint(Color=0xFFFFFFFF,**A));c.restore()
if __name__=='__main__':
    s=skia.Surface(1080,1920);c=s.getCanvas();gambar(c,1.0,0,0,1080,1920);tulis(c,'SALAH MASUK',540,290,134,0xFFFFFFFF,30);tulis(c,'KELAS!',540,510,240,AKSEN,40)
    panah(c,(560,1560),(470,1290),(640,1400));kotak(c,'ANAK KELAS 7',600,1640,92,rot=-5)
    s.makeImageSnapshot().save('thumbnail.png',skia.kPNG)

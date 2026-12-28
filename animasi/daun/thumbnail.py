import skia   # gambar dasar: O=simpan/tn FULL=1 PC=100 SPP=96 TH=4 FR=0 python3 set.py T90 0 0 simpan/tn
import sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open('simpan/tn/T90_0000.png');s,k=1.22,1.12;L=(.2126,.7152,.0722);M=[]
for i in range(3):w=[a*(1-s) for a in L];w[i]+=s;M+=[a*k for a in w]+[0,(1-k)*.5+.01]
c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(M+[0,0,0,1,0])))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,1000),1300,[0,0,0x70000020],[0,.6,1])))
def tx(t,y,sz,col,g,rot=0):
    w=skia.Font(TF,sz).measureText(t);sz=min(sz,sz*980/w);f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('JANGAN ADA',290,170,0xFFFFFFFF,40,-3);tx('YANG GERAK!',465,185,AKSEN,44,-3)
S.makeImageSnapshot().save('thumbnail_DAUN.png',skia.kPNG)

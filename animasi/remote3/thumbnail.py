import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
import skia
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
S=skia.Surface(W,H);c=S.getCanvas();q_=skia.SamplingOptions(skia.CubicResampler.CatmullRom());MM=[1.22,-.06,-.03,0,.01,-.04,1.18,-.03,0,.01,-.04,-.07,1.22,0,.01,0,0,0,1,0]
def gbr(f,cx,cy,z,ox,oy):im=skia.Image.open(f);k=W/im.width()*z;c.drawImageRect(im,skia.Rect.MakeXYWH(ox-cx*W*z,oy-cy*H*z,im.width()*k,im.height()*k),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
gbr('tn/B0_0064.png',.5,.42,1.04,525,835)
p=skia.Path();p.moveTo(-20,1330);p.lineTo(1100,1170);p.lineTo(1100,1940);p.lineTo(-20,1940);p.close()
c.save();c.clipPath(p,True);gbr('tn/C5_0060.png',.5,.565,1.0,540,1560);c.restore()
g=skia.Path();g.moveTo(-20,1330);g.lineTo(1100,1170);c.drawPath(g,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF,Style=skia.Paint.kStroke_Style,StrokeWidth=16))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,620)],[0xA8000010,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);sz=min(sz,sz*980/f.measureText(t));f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('OYEN MASIH',290,185,0xFFFFFFFF,28,-3);tx('DI DALEM?!',470,200,AKSEN,30,-3)
f=skia.Font(TF,56);t='PART 3 · TAMAT';w=f.measureText(t);x=36;c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,1120,w+64,94),47,47),skia.Paint(AntiAlias=True,Color=0xFFE53935));c.drawString(t,x+32,1187,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
S.makeImageSnapshot().save('thumbnail_PART3.png',skia.kPNG)

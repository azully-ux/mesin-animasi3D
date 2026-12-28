import sys as _s;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
import skia   # python3 thumbnail.py GAMBAR_TM.png thumbnail.png
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open(_s.argv[1]);MM=[1.24,-.07,-.03,0,-.01,-.04,1.19,-.03,0,-.01,-.04,-.07,1.23,0,-.01,0,0,0,1,0]
c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,640)],[0xB0000010,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);sz=min(sz,sz*980/f.measureText(t));f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('SALAH MANGGIL',310,170,PUTIH,30,-3);tx('"KAK"!',548,250,AKSEN,36,-3)
S.makeImageSnapshot().save(_s.argv[2],skia.kPNG)

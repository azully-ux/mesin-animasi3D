"""Bikin thumbnail dari satu gambar: buat(gambar, hasil, baris1, baris2, geser...). Baris 2 = biru langit (AKSEN)."""
import skia
from gaya import AKSEN,PUTIH
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
MM=[1.22,-.06,-.03,0,.02,-.04,1.18,-.03,0,.02,-.04,-.07,1.22,0,.02,0,0,0,1,0]
def buat(gambar,hasil,a,b,z=1.1,ox=None,oy=0,pil=None,pilx=None,pily=572,sudut=-3):
    S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open(gambar);ox=-(W*(z-1))/2 if ox is None else ox
    c.drawImageRect(im,skia.Rect.MakeXYWH(ox,oy,W*z,H*z),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,1000),1300,[0,0,0x80000010],[0,.55,1])))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,640)],[0xB0000010,0])))
    def tx(t,y,sz,col,g):
        f=skia.Font(TF,sz);sz=min(sz,sz*980/f.measureText(t));f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(sudut)
        for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
        c.restore()
    tx(a,290,185,PUTIH,28);tx(b,465,200,AKSEN,30)
    if pil:
        f=skia.Font(TF,58);w=f.measureText(pil);x=1040-w-64 if pilx is None else pilx
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,pily,w+64,94),47,47),skia.Paint(AntiAlias=True,Color=0xFFE53935));c.drawString(pil,x+32,pily+68,f,skia.Paint(AntiAlias=True,Color=PUTIH))
    S.makeImageSnapshot().save(hasil,skia.kPNG)

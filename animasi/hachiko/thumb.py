"""python3 thumb.py GAMBAR KELUAR.png"""
import skia,sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
I=skia.Image.open(sys.argv[1]);W,H=1080,1920;s=skia.Surface(W,H);c=s.getCanvas();TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
cm=[1.10,0,0,0,.02, 0,1.06,0,0,.012, 0,0,1.04,0,.012, 0,0,0,1,0]
c.save();c.translate(540,760);c.scale(1.12,1.12);c.translate(-540,-790);c.drawImageRect(I,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(cm)));c.restore()
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,980),(0,1500)],[0,0xD8060A18])))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,420)],[0x90060A18,0])))
def t(x,y,k,w):
    f=skia.Font(TF,k);b=f.measureText(x)
    if b>980:f=skia.Font(TF,k*980/b);b=980
    p=540-b/2;c.drawString(x,p,y+6,f,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14)))
    c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=0xFF0A0A12,Style=skia.Paint.kStroke_Style,StrokeWidth=max(16,k*.17),StrokeJoin=skia.Paint.kRound_Join));c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=w))
t('KISAH NYATA',250,64,PUTIH);t('DIA NUNGGU',1330,150,PUTIH);t('HAMPIR 10 TAHUN',1490,150,AKSEN)
s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)

"""python3 thumb.py GAMBAR KELUAR.png "BARIS PUTIH" "BARIS BIRU" [zoom geserx gesery]"""
import skia,sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
I=skia.Image.open(sys.argv[1]);W,H=1080,1920;s=skia.Surface(W,H);c=s.getCanvas();TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
z,gx,gy=[float(q) for q in (sys.argv[5:8] or (1.1,0,0))]
cm=[1.30,0,0,0,.03, 0,1.22,0,0,.025, 0,0,1.18,0,.03, 0,0,0,1,0]
c.save();c.translate(540+gx,800+gy);c.scale(z,z);c.translate(-540,-800);c.drawImageRect(I,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(cm)));c.restore()
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,620)],[0xB0040814,0])))
def t(x,y,k,w):
    f=skia.Font(TF,k);b=f.measureText(x)
    if b>970:k=k*970/b;f=skia.Font(TF,k);b=970
    p=540-b/2;c.drawString(x,p,y+8,f,skia.Paint(AntiAlias=True,Color=0xC0000000,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=k*.2,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)))
    c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=0xFF05070D,Style=skia.Paint.kStroke_Style,StrokeWidth=max(18,k*.20),StrokeJoin=skia.Paint.kRound_Join));c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=w))
Y=float(sys.argv[8]) if len(sys.argv)>8 else 300;t(sys.argv[3],Y,150,PUTIH);t(sys.argv[4],Y+190,190,AKSEN)
s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)

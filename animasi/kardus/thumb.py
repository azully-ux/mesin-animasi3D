"""python3 thumb.py GAMBAR KELUAR.png "BARIS PUTIH" "BARIS BIRU" [zoom] [geser_y]"""
import skia,sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH
I=skia.Image.open(sys.argv[1]);W,H=1080,1920;s=skia.Surface(W,H);c=s.getCanvas();TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');z=float(sys.argv[5]) if len(sys.argv)>5 else 1.05;gy=float(sys.argv[6]) if len(sys.argv)>6 else 0
cm=[1.16,0,0,0,.03, 0,1.10,0,0,.022, 0,0,1.06,0,.02, 0,0,0,1,0]
c.save();c.translate(540,960+gy);c.scale(z,z);c.translate(-540,-960);c.drawImageRect(I,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.Mitchell()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(cm)));c.restore()
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,640)],[0xB0060A18,0])))
def t(x,y,k,w):
    f=skia.Font(TF,k);b=f.measureText(x)
    if b>970:k=k*970/b;f=skia.Font(TF,k);b=970
    p=540-b/2;c.drawString(x,p,y+8,f,skia.Paint(AntiAlias=True,Color=0xC0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16)))
    c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=0xFF08080E,Style=skia.Paint.kStroke_Style,StrokeWidth=max(24,k*.20),StrokeJoin=skia.Paint.kRound_Join));c.drawString(x,p,y,f,skia.Paint(AntiAlias=True,Color=w))
t(sys.argv[3],330,165,PUTIH);t(sys.argv[4],505,165,AKSEN)
s.makeImageSnapshot().save(sys.argv[2],skia.kPNG)

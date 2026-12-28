import sys as _s,skia,math;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');S=skia.Surface(W,H);c=S.getCanvas();q_=skia.SamplingOptions(skia.CubicResampler.CatmullRom())
im=skia.Image.open(_s.argv[1] if len(_s.argv)>1 else 'thumbnail_mentah.png');MM=[1.20,-.06,-.03,0,.01,-.04,1.17,-.03,0,.01,-.04,-.07,1.20,0,.01,0,0,0,1,0]
Z=1.0;c.drawImageRect(im,skia.Rect.MakeXYWH(0,60,W,H),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)));c.drawImageRect(im,skia.Rect.MakeXYWH(0,0,im.width(),20),skia.Rect.MakeXYWH(0,0,W,62),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0xC0000010,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);sz=min(sz,sz*990/f.measureText(t));f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('NAMANYA JUGA',300,190,0xFFFFFFFF,32,-3);tx('ANAK KECIL',520,250,AKSEN,38,-3)
S.makeImageSnapshot().save('thumbnail_ANAK_KECIL.png',skia.kPNG)

import skia
P='/home/user/animasi/alat/thk/E2_0050.png';W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
S=skia.Surface(W,H);c=S.getCanvas();z=1.32;im=skia.Image.open(P);MM=[1.22,-.08,-.03,0,-.05,-.04,1.18,-.03,0,-.05,-.04,-.07,1.24,0,-.05,0,0,0,1,0]
q_=skia.SamplingOptions(skia.CubicResampler.CatmullRom());cf=skia.ColorFilters.Matrix(MM);Z=2.15
c.drawImageRect(im,skia.Rect.MakeXYWH(540-515*Z,985-575*Z,W*Z,H*Z),q_,skia.Paint(ColorFilter=cf))
p=skia.Path();p.moveTo(-20,1392);p.quadTo(270,1500,530,1501);p.quadTo(840,1500,1100,1352);p.lineTo(1100,1940);p.lineTo(-20,1940);p.close()   # bibir kloset & air di depan
c.save();c.translate(0,70);c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,30)));c.clipPath(p,skia.ClipOp.kIntersect,True);c.drawImageRect(im,skia.Rect.MakeXYWH(-W*(z-1)*.52,-H*(z-1)*.62,W*z,H*z),q_,skia.Paint(ColorFilter=cf));c.restore()
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x70000000],[0,.55,1])));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,560)],[0x90000000,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);w=f.measureText(t);sz=min(sz,sz*980/w);f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('JANGAN',300,190,0xFFFFFFFF,28,-3);tx('NAIK!!',510,235,0xFFFFCE2E,32,-3)
S.makeImageSnapshot().save('thumbnail_KEBELET.png',skia.kPNG)

import skia,sys
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open('tn/B1_0048.png');k=W/im.width();Z=1.28;MM=[1.24,-.07,-.03,0,-.03,-.04,1.20,-.03,0,-.03,-.04,-.07,1.24,0,-.02,0,0,0,1,0]
q_=skia.SamplingOptions(skia.CubicResampler.CatmullRom());c.drawImageRect(im,skia.Rect.MakeXYWH(-W*(Z-1)*.3,-H*(Z-1)*.6,W*Z,H*Z),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kSoftLight,Shader=skia.GradientShader.MakeRadial((700,1150),750,[0x90FFFFFF,0])))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((640,1100),1300,[0,0,0x80000010],[0,.55,1])));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,640)],[0xA0000010,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);w=f.measureText(t);sz=min(sz,sz*980/w);f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('KOK MAMAH',330,185,0xFFFFFFFF,28,-3);tx('BISA GERAK?!',510,190,0xFFFFCE2E,30,-3)
f=skia.Font(TF,58);t='PART 2';w=f.measureText(t);c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(752,572,w+64,94),47,47),skia.Paint(AntiAlias=True,Color=0xFFE53935));c.drawString(t,784,640,f,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
S.makeImageSnapshot().save('thumbnail_PART2.png',skia.kPNG)

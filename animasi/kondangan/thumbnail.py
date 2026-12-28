import skia,sys   # python3 thumbnail.py GAMBAR.png  (gambar: shot TH dari set.py)
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open(sys.argv[1]);MM=[1.24,-.07,-.03,0,-.06,-.05,1.18,-.03,0,-.06,-.04,-.07,1.22,0,-.06,0,0,0,1,0];z=1.06
c.drawImageRect(im,skia.Rect.MakeXYWH(-W*(z-1)/2,-40,W*z,H*z),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,980),1200,[0,0,0x70000000],[0,.55,1])));c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,700)],[0x99000000,0])))
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);w=f.measureText(t);f=skia.Font(TF,min(sz,sz*960/w));w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('LU SIAPA',395,215,0xFFFFFFFF,30,-3);tx('DAH?!',610,250,0xFFFFCE2E,34,-3)
S.makeImageSnapshot().save('thumbnail_NUMPANG_MAKAN.png',skia.kPNG)

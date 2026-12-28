import sys as _s,skia,math;_s.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN
W,H=1080,1920;TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');S=skia.Surface(W,H);c=S.getCanvas();q_=skia.SamplingOptions(skia.CubicResampler.CatmullRom())
im=skia.Image.open(_s.argv[1] if len(_s.argv)>1 else 'thumbnail_mentah.png');MM=[1.20,-.06,-.03,0,.01,-.04,1.17,-.03,0,.01,-.04,-.07,1.20,0,.01,0,0,0,1,0]
Z=1.0;c.drawImageRect(im,skia.Rect.MakeXYWH(0,60,W,H),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)));c.drawImageRect(im,skia.Rect.MakeXYWH(0,0,im.width(),20),skia.Rect.MakeXYWH(0,0,W,62),q_,skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)))
# cahaya di belakang Rio
RX,RY=940,880
c.drawPaint(skia.Paint(BlendMode=skia.BlendMode.kScreen,Shader=skia.GradientShader.MakeRadial((RX,RY),560,[skia.Color(255,232,150,80),skia.Color(255,225,140,28),0],[0,.5,1])))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,760)],[0xC0000010,0])))
def bintang(x,y,r,a):
    p=skia.Path();[(p.moveTo if i==0 else p.lineTo)(x+(r if i%2==0 else r*.14)*math.cos(a+i*math.pi/4),y+(r if i%2==0 else r*.14)*math.sin(a+i*math.pi/4)) for i in range(8)];p.close();c.drawPath(p,skia.Paint(AntiAlias=True,Color=0x90FFFFFF,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,12)));c.drawPath(p,skia.Paint(AntiAlias=True,Color=0xFFFFFFFF))
for q in((1010,770,62,0),(838,820,40,.2),(1040,1090,30,.1)):bintang(*q)
def tx(t,y,sz,col,g,rot=0):
    f=skia.Font(TF,sz);sz=min(sz,sz*990/f.measureText(t));f=skia.Font(TF,sz);w=f.measureText(t);c.save();c.translate(540,y);c.rotate(rot)
    for q in(skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,16),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,-w/2,0,f,q)
    c.restore()
tx('TUH LIAT',330,215,0xFFFFFFFF,32,-3);tx('ANAK TETANGGA!',540,200,AKSEN,32,-3)
S.makeImageSnapshot().save('thumbnail_TETANGGA.png',skia.kPNG)

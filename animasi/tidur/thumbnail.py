import skia
W,H=1080,1920;P='/home/user/animasi/alat/pt.png';TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');S=skia.Surface(W,H);c=S.getCanvas()
def m(s,k):
    l=(.2126,.7152,.0722);M=[]
    for i in range(3):M+=[k*((1-s)*l[j]+(s if i==j else 0)) for j in range(3)]+[0,(1-k)*.5]
    return skia.ColorFilters.Matrix(M+[0,0,0,1,0])
c.drawImage(skia.Image.open(P),0,0,skia.SamplingOptions(),skia.Paint(ColorFilter=m(1.25,1.12)))
c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,955),1150,[0,0,0x99000000],[0,.5,1])))
def tx(t,y,lebar,col,g):
    f=skia.Font(TF,100);f=skia.Font(TF,100*lebar/f.measureText(t));x=540-f.measureText(t)/2
    for q in(skia.Paint(AntiAlias=True,Color=0x90000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,14),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=g),skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=g,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,x,y,f,q)
tx('JANGAN',835,560,0xFFFFFFFF,24);tx('BANGUN!',1178,590,0xFFFFCE2E,24)
S.makeImageSnapshot().save('/home/user/animasi/tidur/thumbnail_pura_pura_tidur.png',skia.kPNG)

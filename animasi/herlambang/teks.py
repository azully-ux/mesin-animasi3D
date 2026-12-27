import skia
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');Q='/home/user/animasi/alat/';MM=[1.13,-.05,-.02,0,-.03,-.03,1.10,-.02,0,-.03,-.03,-.05,1.14,0,-.03,0,0,0,1,0]
for s,nm,tx,z,fx,fy in(('hl/S1','1_pembuka',[('satu kota',1),('takut.',0)],1.14,.5,.55),('hl/S3','3_meledak',[('SAYA DIAM!',1)],1.26,.5,.58),('hl/S4','4_kriuk',[('Cobain deh,',0),('Mas.',1)],1.10,.5,.62),('hj/S3','5_closeup',[('Sebut',0),('nama saya.',1)],1.06,.65,.4)):
    f=skia.Surface(1080,1920);c=f.getCanvas();c.save();c.translate(1080*fx,1920*fy);c.scale(z,z);c.translate(-1080*fx,-1920*fy);c.drawImageRect(skia.Image.open(Q+s+'_0000.png'),skia.Rect.MakeWH(1080,1920),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(MM)));c.restore()
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x60000000],[0,.5,1])));fn=skia.Font(TF,150 if 'mel' in nm else 108);w=[fn.measureText(a) for a,_ in tx];g=30;x=540-(sum(w)+g*(len(w)-1))/2
    for (a,k),q in zip(tx,w):
        c.drawString(a,x,1505,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9));c.drawString(a,x,1500,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=11,StrokeJoin=skia.Paint.kRound_Join));c.drawString(a,x,1500,fn,skia.Paint(AntiAlias=True,Color=0xFFFFCE2E if k else 0xFFFFFFFF));x+=q+g
    f.makeImageSnapshot().save(nm+'.png',skia.kPNG)

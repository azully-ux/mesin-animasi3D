import sys;O=sys.argv[1];sys.argv=['gabung.py',O,'x'];exec(open('/home/user/animasi/terakhir/gabung.py').read().split("if __name__=='__main__'")[0])
def tulis(c,s,y,sz,col,mx=960):
    f=skia.Font(TF,sz);k=min(1,mx/f.measureText(s));f=skia.Font(TF,sz*k);x=540-f.measureText(s)/2
    c.drawString(s,x,y+10,f,skia.Paint(AntiAlias=True,Color=0xC0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,18),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=22));c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=0xFF1A0E12,Style=skia.Paint.kStroke_Style,StrokeWidth=20,StrokeJoin=skia.Paint.kRound_Join));c.drawString(s,x,y,f,skia.Paint(AntiAlias=True,Color=col))
for nm,sh,fr,L,z,cx,cy in (('A','D1',90,[('MAIN',330,250,0xFFFFFFFF),('TERAKHIR',540,250,0xFFFFD34A)],1.04,522,930),('B','F3',43,[('“BESOK',235,195,0xFFFFFFFF),('LANJUT, YA!”',415,170,0xFFFFD34A)],1.16,540,828)):
    WRNA[sh]=(1.22,1.24,1.2,1.24,1.12,.05);im=jadi(sh,fr);s=skia.Surface(1080,1920);c=s.getCanvas();c.save();c.translate(540,960);c.scale(z,z);c.translate(-cx,-cy);c.drawImage(im,0,0,skia.SamplingOptions(skia.CubicResampler.CatmullRom()));c.restore()
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,900)],[0x90100418,0x00100418])));[tulis(c,t,y,sz,col) for t,y,sz,col in L];s.makeImageSnapshot().save(f'{O}/thumbnail_{nm}.png',skia.kPNG)

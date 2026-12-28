import skia
import os;O=os.environ['O']+'/';TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf');W,H=1080,1350
def buat(src,top,out,baris,z=1.,cx=.5,br=1.2):
    S=skia.Surface(W,H);c=S.getCanvas();im=skia.Image.open(O+src);print(im.width(),im.height());k=W/im.width()*z;iw,ih=im.width()*k,im.height()*k
    M=[br,0,0,0,.01,0,br,0,0,.01,0,0,br,0,.01,0,0,0,1,0]
    c.drawImageRect(im,skia.Rect.MakeXYWH(-(iw-W)*cx,-top*z,iw,ih),skia.SamplingOptions(skia.CubicResampler.CatmullRom()),skia.Paint(ColorFilter=skia.ColorFilters.Matrix(M)))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,0),(0,430)],[0xC0000010,0])))
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,1350),(0,1050)],[0xA0000010,0])))
    for t,y,sz,col in baris:
        f=skia.Font(TF,sz);w=f.measureText(t)
        if w>980:f=skia.Font(TF,sz*980/w);w=f.measureText(t)
        for q in(skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=20,StrokeJoin=skia.Paint.kRound_Join),skia.Paint(AntiAlias=True,Color=col)):c.drawString(t,540-w/2,y,f,q)
    S.makeImageSnapshot().save(O+out,skia.kPNG)
import sys;sys.path.insert(0,'/home/user/animasi/tidur');from gaya import AKSEN,PUTIH;P,K=PUTIH,AKSEN



buat('malu/PB_0000.png',255,'post_malu.png',[('MOMEN PALING',125,118,P),('MALU-MALUIN?',265,128,K)],br=1.1)
buat('bingung/PB_0000.png',255,'post_video_apa.png',[('VIDEO BERIKUTNYA',125,110,P),('CERITA APA?',265,132,K)],br=1.1)
buat('semangat/PB_0000.png',255,'post_nama_muncul.png',[('NAMA KALIAN',125,120,P),('MASUK VIDEO!',265,128,K)],br=1.1)
buat('dadah/PB_0000.png',255,'post_1,5k_subscriber.png',[('1,5K',128,140,P),('SUBSCRIBER!',282,136,K)],br=1.1)

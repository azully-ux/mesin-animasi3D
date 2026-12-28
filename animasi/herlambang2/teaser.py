"""Teaser pembuka Part 3: python3 teaser.py FOLDER keluaran.mp4 | FOLDER x.png t1,t2,...   Hitam putih, cuma permen yang biru; tanpa narator & musik."""
import sys,os,math,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
sys.path.insert(0,'/home/user/animasi/tidur');from gaya import PUTIH
HERE=os.path.dirname(os.path.abspath(__file__))+'/';W,H,FPS,SR=1080,1920,60,48000
SH=[('T1',2.6),('T2',1.6),('T3',1.3),('T4',1.5),('T5',1.4),('T6',1.4),('T7',1.6)];MU={};_t=0
for k,d in SH:MU[k]=_t;_t+=d
GELAP=_t;TOT=GELAP+2.1;TEKS='SEHARI SEBELUMNYA';LEWAT=dict(T4=.40)   # detik awal adegan yang dibuang
FR=sys.argv[1] if __name__=='__main__' else HERE+'akhir'
TF=skia.Typeface.MakeFromFile('/home/user/animasi/parkir/font/Jakarta800.ttf')
ez=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
LUT=np.clip(((lambda x:x*x*(3-2*x)*.45+x*.55)(np.linspace(0,1,256))**1.08)*255,0,255).astype(np.float32)   # kontras film
TERANG=dict(T7=2.1,T1=1.02)
def abu(p,warna,k=1.):
    a=skia.Image.open(p).toarray(colorType=skia.kRGBA_8888_ColorType)
    if a.shape[1]!=W:a=skia.Image.fromarray(a).resize(W,H,skia.SamplingOptions(skia.CubicResampler.CatmullRom())).toarray(colorType=skia.kRGBA_8888_ColorType)
    f=a[...,:3].astype(np.float32);g=LUT[(255*(1-(1-np.clip(f@np.array([.30,.59,.11],np.float32)/255,0,1))**k)).astype(np.uint8)][...,None].repeat(3,2)
    if warna:m=np.clip(((f[...,2]-f[...,0])/np.maximum(f[...,2],1)-.42)/.22,0,1)[...,None];g=g*(1-m)+np.clip(f*np.array([.6,1.,1.12],np.float32),0,255)*m
    return np.dstack([g.astype(np.uint8),a[...,3]]).copy()
def frame(n):   # n = gambar ke-n (60 fps) dari awal teaser
    t=(n+.5)/FPS;s=skia.Surface(W,H);c=s.getCanvas();c.clear(0xFF000000)
    if t<GELAP:
        k=[k for k,_ in SH if MU[k]<=t][-1];u=t-MU[k];f=int((u+LEWAT.get(k,0))*24+1e-4)
        while f>0 and not os.path.exists(f'{FR}/{k}_{f:04d}.png'):f-=1
        im=skia.Image.fromarray(abu(f'{FR}/{k}_{f:04d}.png',k=='T4',TERANG.get(k,1.)));z=1.02;q=1 if k in('T3','T5') else .5;c.save();c.translate(540+4*q*math.sin(t*1.7),960+4*q*math.sin(t*2.3+1));c.scale(z,z);c.translate(-540,-960);c.drawImageRect(im,skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.CubicResampler.CatmullRom()));c.restore()
        c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,960),1220,[0,0x06000000,0x1C000000,0x48000000,0x8C000000],[0,.35,.58,.80,1])))
        if t<.35:c.drawColor(skia.ColorSetARGB(int(255*(1-ez(t/.35))),0,0,0))
    else:
        u=t-GELAP-.35;a=ez(u/.22)*(1-ez((t-TOT+.22)/.18))
        if a>0:
            fn=skia.Font(TF,82);y=930
            for w in TEKS.split():
                J=7;x=540-(sum(fn.measureText(q) for q in w)+J*(len(w)-1))/2
                for q in w:c.drawString(q,x,y,fn,skia.Paint(AntiAlias=True,Color=PUTIH,Alphaf=a));x+=fn.measureText(q)+J
                y+=104
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def baca(f,a=0,d=None,lo=40,hi=15000,fo=.12):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float);x=x[int(a*SR):int((a+d)*SR) if d else None]
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);x=np.fft.irfft(F/(1+(q/hi)**4)*(1-1/(1+(q/lo)**4)),len(x));n=int(.006*SR);x[:n]*=np.linspace(0,1,n);n=min(len(x)//3,int(fo*SR));x[-n:]*=np.linspace(1,0,n);return x/abs(x).max()
def suara():   # stereo, panjang TOT; potong senyap total pas layar gelap
    N=int(TOT*SR);y=np.zeros((N,2));T=np.arange(N)/SR;C=HERE+'sfx/cari/'
    def tr(x,t,g,p=0):
        i=int(t*SR);j=0
        if i<0:j=-i;i=0
        x=x[j:j+N-i];y[i:i+len(x),0]+=x*g*(1-max(0,p));y[i:i+len(x),1]+=x*g*(1+min(0,p))
    an=baca('/home/user/animasi/tidur/ambience/wind.ogg',2,None,70,2600);an=np.resize(an,N+SR);tr(an[:N]*np.minimum(1,T/.8),0,.34,.12);tr(an[SR//3:N+SR//3]*np.minimum(1,T/.8),0,.30,-.12)
    hum=sum(a*np.sin(2*np.pi*f*T+f) for f,a in((50,.6),(100,1.),(150,.5),(200,.35),(300,.2),(450,.1)))/2.4;P=[(0,.05),(MU['T2']-.02,.07),(MU['T2'],.26),(MU['T3']-.02,.30),(MU['T3'],.05),(GELAP,.05)];tr(hum*np.interp(T,*zip(*P)),0,1.)
    fb=baca(C+'dengung_411441.mp3',.15,1.6,200,7000,.05);tr(fb,MU['T2']+.05,.15)
    h=MU['T3']+.62;tr(baca(C+'mik_506504.mp3',.05,.5,60,5000),h-.05,.55);tr(baca(C+'kaca_608677.mp3',.15,.55,300,14000),h-.03,.62)
    for f,a,d,g in ROL:tr(baca(C+f,a,d,200,12000,.4),MU['T4']+.05,g,-.1)
    b=baca(C+'borgol_666604.mp3',5.15,1.1,120,15000);tr(b,MU['T5']+.66-(PK-5.15),.85)
    tr(baca('/home/user/animasi/kebelet/sfx/cari/wus_389590.mp3',0,None,60,2200,.3),MU['T6']+.15,.22);kn=baca('/home/user/animasi/tidur/ambience/wind.ogg',5,.5,900,6000,.3);n=len(kn);tr(kn*np.sin(np.linspace(0,np.pi,n))**2,MU['T7']+.80,.16)
    e=np.clip((GELAP-T)/.012,0,1);y*=e[:,None];return y
ROL=[];PK=5.40
if os.path.exists(HERE+'teaser_suara.py'):exec(open(HERE+'teaser_suara.py').read())
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    OUT=sys.argv[2]
    if len(sys.argv)>3:
        import PIL.Image as I;L=[I.fromarray(frame(int(float(q)*60))).convert('RGB').resize((400,711)) for q in sys.argv[3].split(',')];K=5;o=I.new('RGB',(400*min(K,len(L)),711*math.ceil(len(L)/K)));[o.paste(m,(400*(i%K),711*(i//K))) for i,m in enumerate(L)];o.save(OUT);sys.exit()
    y=suara();y=np.tanh(y*1.15);y*=.80/abs(y).max();sf.write(FR+'/teaser.wav',y,SR)
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/teaser.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(3) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())

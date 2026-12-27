"""python3 gabung.py FOLDER_FRAME suara.json keluaran.mp4   (suara.json: kunci -> [berkas, awal, akhir])"""
import sys,os,math,json,subprocess,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));FR=sys.argv[1];VO=json.load(open(sys.argv[2]));OUT=sys.argv[3];W,H,FPS=1080,1920,60;SR=48000
_au={}
def klip(k):
    f,a,b=VO[k]
    if f not in _au:
        r=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout;_au[f]=np.frombuffer(r,np.float32).astype(float)
    x=_au[f];i=int((a-.05)*SR);x=np.concatenate([np.zeros(max(0,-i)),x[max(0,i):int((b+.12)*SR)]]).copy();n=int(.03*SR);x[:n]*=np.linspace(0,1,n);n=int(.09*SR);x[-n:]*=np.linspace(1,0,n);return x
D=lambda k:VO[k][2]-VO[k][1]
def lin(a,b):return lambda u:min(b-1,a+int(u*24))
def pp(a,m,b):
    def f(u):
        n=a+int(u*24)
        if n<b:return n
        q=(n-b)%(2*(b-m)-2);return b-2-q if q<b-m-1 else m+q-(b-m-1)+1
    return f
def lp(m,b):return lambda u:m+int(u*24)%(b-m)
def tahan(d,m,f):return lambda u:pp(0,0,m)(u) if u<d else f(u-d)   # tahan pose awal d detik, lalu lanjut
SH=[];KL=[];EV=[];t=0
def adegan(k,d,ff,z0,z1,px,py):
    global t
    SH.append((k,t,d,ff,z0,z1,px,py));t+=d
def omong(k,dt,tx):KL.append((k,t+dt,tx));return dt+D(k)
ev=lambda n,dt:EV.append((n,t+dt))
# --- susunan cerita
ev('priit',.03);x=omong('L1',.48,'Di:1 dunia:3 ini,:2 / kamu:2 nggak:2 bisa:2 / kabur:2* dari:2 / tukang:2* parkir.:2.4*');adegan('A0',x+.12,lp(0,20),1.0,1.12,.5,.42)
ev('motor',0);ev('rem',.42);x=omong('L2',.12,'Pas:1 datang,:2.4 / nggak:2 ada:2 / siapa-siapa.:6');adegan('A1',max(1.7,x+.15),pp(0,17,34),1.0,1.07,.5,.5)
x=omong('L3',.06,'Pas:1 mau:2 / pulang...:3');q=max(0,x+.05-.5);pop=q+.5;ev('priit',pop);ev('pop',pop);x=omong('L4',pop+.42,'dia:2 muncul.:2.4*');x=omong('P1',x+.18,'“Dua:2^ ribu,:2^ Bang.”:1.5^');adegan('A2',x+.2,tahan(q,8,pp(0,20,38)),1.0,1.12,.55,.48)
ev('hutan',0);x=omong('L5',.12,'Jadi:2 kamu:2 / parkir:2 di:1 hutan.:2.3*');x=omong('L6',x+.18,'Aman.:2');q=max(0,x+.22-.92);pop=q+.92;ev('priit',pop);ev('semak',pop);x=omong('L7',pop+.5,'Ternyata:3 nggak.:2*');adegan('B',x+.2,tahan(q,16,pp(0,26,44)),1.0,1.12,.6,.45)
ev('laut',0);x=omong('L8',.12,'Kamu:2 pindah:2 / ke:1 dasar:2* laut.:2.3*');q=max(0,x+.12-.6);pop=q+.6;ev('priitair',pop);ev('gelembung',pop);x=omong('L9',pop+.55,'Tetap:2 ada.:2.2*');adegan('C',x+.3,tahan(q,10,pp(0,22,40)),1.0,1.12,.6,.42)
ev('roket',0);x=omong('L10',.12,'Kamu:2 capek.:2.3');x=omong('L11',x+.2,'Kamu:2 jual:2 semuanya,:4 / demi:2 satu:2 tempat:2 / yang:1 nggak:2 / ada:2 dia...:2.6');adegan('D',x+.12,lp(0,16),1.0,1.16,.5,.42)
ev('bulan',0);x=omong('L12',.05,'BULAN.:2!');x=omong('L13',x+.3,'Sepi.:2 / Gratis.:2.3');x=omong('L14',x+.2,'Akhirnya:3 kamu:2 / menang!:2.4*');adegan('E',x+.2,lp(0,20),1.0,1.12,.45,.45)
ev('dorong',0);x=omong('L15',.12,'Tapi:2 pas:1 / mau:2 pulang...:3');x=omong('L16',x+.15,'roketmu:3 nggak:2 / bisa:2 mundur.:2.4*');adegan('F',x+.2,lp(0,14),1.0,1.10,.45,.55)
ev('sedih',0);x=omong('L17',.2,'Seminggu.:3.3 / Sebulan.:3.3');x=omong('L18',x+.25,'Buat:2 pertama:3 / kalinya,:3.4 / kamu:2 kangen:2* / suara:3* itu.:2.3*');q=max(0,x+.15-.98);x=omong('U1',q+1.0,'BAAANG!:2!');adegan('G',x+.35,tahan(q,20,pp(0,26,34)),1.0,1.16,.5,.40)
ev('jreng',.45);ev('priit',1.15);adegan('H',1.65,lin(0,1),1.0,1.22,.52,.44)
ev('ketuk',0);x=omong('P2',.1,'“Terus,:2^ terus...:2.6^ / kiri:2^ dikit...:2.4^ / op!:1.3^');x=omong('P2b',x+.35,'Dua:2^ ribu,:2^ Bang.”:1.5^');adegan('I',x+.2,lp(0,20),1.0,1.10,.45,.42)
ev('peluk',0);adegan('J1',1.7,lp(0,16),1.0,1.12,.52,.42)
ev('uang',.05);x=omong('P3',.15,'“Wah,:1.4^ nggak:2^ ada:2^ / kembalian,:4.2^ Bang.:1.4^ / Bulan:2* depan:2* aja.”:2.2*');adegan('J2',x+.25,lp(0,20),1.0,1.09,.5,.42)
ev('priit',.45);ev('priit',1.15);ev('ufo',.05);ev('tamat',1.5);adegan('Z',2.5,lp(0,20),1.14,1.0,.5,.5)
TOT=t;S0={s[0]:s[1] for s in SH}
CUES=[]
for f,st,tx in KL:
    x=klip(f);d=D(f);n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);cs=[[(w.rsplit(':',1)[0],float(w.rsplit(':',1)[1].strip('*^!')),{'*':1,'!':2,'^':3}.get(w[-1],0)) for w in q.split()] for q in tx.split(' / ')];ws=[w for q in cs for w in q]
    # bobot waktu hanya dihitung saat suara terdengar, jadi jeda di tengah kalimat tidak menggeser kata
    on=(e>max(.004,e.max()*.045)).astype(float);on[:5]=0;on[int((d+.06)*100):]=0;ck=np.cumsum(on);ck=ck/ck[-1];tot=sum(w[1] for w in ws);c=0;T=[]
    for k,w in enumerate(ws):
        z=int(np.searchsorted(ck,c/tot+1e-6))
        if k:z=min(range(max(0,z-6),min(len(e),z+7)),key=lambda i:e[i]*(1+abs(i-z)*.05))
        while k and z<len(on)-1 and not on[z] and z-int(np.searchsorted(ck,c/tot+1e-6))<60:z+=1
        T.append(max(st,st+z/100-.05));c+=w[1]
    k=0
    for q in cs:m=k+len(q);CUES.append([q,T[k:m],T[m] if m<len(ws) else st+d+.28]);k=m
for q,r in zip(CUES,CUES[1:]):q[2]=min(q[2],r[1][0]-.02) if q[2]>r[1][0]-.02 and q[2]!=r[1][0] else q[2]
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*3,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR
    def add(m,t,w,g=1,p=0):i=int(t*SR);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
    def noise(d,lo,hi,dec=0):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    def ting(t,m,g,d=1.2):q=tt(d);f=440*2**((m-69)/12);add(X,t,(np.sin(6.283*f*q)+.35*np.sin(17.3*f*q)*np.exp(-6*q))*np.exp(-3.6*q)*np.minimum(1,q*500),g)
    def priit(t,g=1,air=0):    # dua nada rapat + getaran bola peluit
        for a,d in((0,.13),(.17,.42)):
            q=tt(d);tr=.55+.45*np.sin(6.283*38*q+1);f=2750+120*np.sin(6.283*38*q)+180*np.minimum(1,q/.05);ph=6.283*np.cumsum(f)/SR;w=(np.sin(ph)+.7*np.sin(ph*1.075)+.25*np.sin(2*ph))*tr+.18*filt(R.normal(size=len(q)),2000,6000);w*=np.minimum(1,q*140)*np.minimum(1,(d-q)*45)
            if air:w=filt(w,80,1500)*3.2*(.6+.4*np.sin(6.283*9*q))
            add(X,t+a,w,.30*g,.15)
    pend=lambda w,a,b:w*np.minimum(1,tt(len(w)/SR+.001)[:len(w)]/a)*np.minimum(1,(len(w)/SR-tt(len(w)/SR+.001)[:len(w)])/b)
    dur={s[1]:s[2] for s in SH}
    for nm,t in EV:
        d=dur.get(t,1)
        if nm=='priit':priit(t)
        if nm=='priitair':priit(t,.9,1)
        if nm=='motor':q=tt(.75);f=95-50*np.minimum(1,q/.6);w=np.sign(np.sin(6.283*np.cumsum(f)/SR))*.5+filt(R.normal(size=len(q)),60,900)*1.2;add(X,t,pend(filt(w,50,1400),.05,.25),.22)
        if nm=='rem':q=tt(.22);add(X,t,pend(np.sin(6.283*(1900-500*q)*q)*.5+noise(.22,1500,5000)*.3,.03,.12),.10);add(X,t+.2,noise(.08,200,2500,50),.3)
        if nm in('pop','semak'):add(X,t-.04,sweep(180,720,14,.22,11),.45)
        if nm=='semak':
            for i in range(9):add(X,t+R.uniform(-.03,.35),noise(.10,1800,9000,26),.24,R.uniform(-.2,.6))
        if nm=='hutan':
            for i in range(int(d/.55)):
                for j in range(3):add(X,t+.1+i*.55+j*.09,sweep(3200+500*(i%2),4300,30,.07,30),.05,(-1)**i*.6)
        if nm=='laut':add(X,t,pend(noise(d,60,420),.2,.2),.20)
        if nm in('laut','gelembung'):
            for i in range(int(d*7) if nm=='laut' else 14):add(X,t+R.uniform(0,d if nm=='laut' else .5),sweep(300+R.uniform(0,300),900+R.uniform(0,500),22,.09,26),.10,R.uniform(-.6,.6))
        if nm=='roket':w=noise(d,40,1100);add(X,t,pend(w*(.8+.2*np.sin(6.283*13*tt(d)[:len(w)])),.12,.15),.42);add(X,t,sweep(90,40,3,1.0,2.5),.6)
        if nm=='bulan':
            for i,m in enumerate((72,79,84,88)):ting(t+.03+.09*i,m,.10,1.6)
        if nm=='dorong':
            k=0
            while k*.2917<d-.1:add(X,t+k*.2917,noise(.16,250,2600,16),.22,-.3);k%2==0 and add(X,t+k*.2917,sweep(120,75,14,.16,14),.35,.2);k+=1
        if nm=='sedih':add(X,t,pend(noise(d,120,520),.4,.4),.05)
        if nm=='jreng':add(X,t,sweep(70,46,6,.9,4),.55);ting(t,60,.12);ting(t,66,.10)
        if nm=='ketuk':add(X,t,noise(.2,500,6000,12),.14)
        if nm=='peluk':add(X,t+.02,noise(.22,200,2400,13),.35);[ting(t+.1+.1*i,m,.08) for i,m in enumerate((76,79,83,88))]
        if nm=='uang':add(X,t,noise(.14,2500,10000,24),.24);ting(t+.06,96,.08,.5);ting(t+.13,101,.08,.7)
        if nm=='ufo':q=tt(2.3);add(X,t,pend(np.sin(6.283*np.cumsum(520+160*np.sin(6.283*5*q))/SR),.2,.6),.05)
        if nm=='tamat':[ting(t+.12*i,m,.12) for i,m in enumerate((67,72,76,84))]
    # suara orang: kerasnya disamakan
    for f,st,_ in KL:
        x=filt(klip(f),75,16000);q=x[abs(x)>.02*abs(x).max()];r=np.sqrt((q**2).mean());g=(.16/r)**.92
        if f=='U1':g*=1.15
        y=np.tanh(x*g*1.3)/1.3
        if f=='L9' and 0:pass
        add(V,st-.05,y)
        if f=='U1':
            for i in(1,2,3):add(V,st-.05+.21*i,filt(y,250,2600),.34*.55**i,(-1)**i*.6)
    LG=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',HERE+'/lagu.mp3','-ac','2','-ar',str(SR),'-t',str(TOT+1),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:n].astype(float);LG=LG/np.sqrt((LG**2).mean())*.13;tm=np.arange(len(LG))/SR
    h=S0['H'];vol=np.interp(tm,[0,.04,h-.35,h,h+1.55,h+1.75,TOT-.9,TOT-.02],[0,1,1,0,0,1,1,0]);LG=LG*vol[:,None]
    r=lambda w,a,b:20*np.log10(np.sqrt((w[int(a*SR):int(b*SR)]**2).mean())+1e-9);dk=np.full(len(X),.95);sx=np.ones(len(X))
    for f,st,_ in KL:i,j=int((st-.1)*SR),int((st+D(f)+.1)*SR);dk[i:j]=np.minimum(dk[i:j],10**(min(0,r(V,st,st+D(f))-r(np.pad(LG,((0,len(V)-len(LG)),(0,0))),st,st+D(f))-11)/20));sx[i:j]=.5
    w=np.hanning(int(.18*SR));w/=w.sum();sm=lambda q:np.convolve(np.pad(q,len(w)//2,'edge'),w,'same')[len(w)//2:][:len(X)];M_=np.zeros_like(X);M_[:len(LG)]=LG;M_*=sm(dk)[:,None]
    mix=V+X*.8*sm(sx)[:,None]+M_;m=np.tanh(mix[:n]*1.1);m*=.80/abs(m).max();sf.write(FR+'/mix.wav',m,SR)
    print('suara-vs-lagu',[round(r(V,st,st+D(f))-r(M_,st,st+D(f))) for f,st,_ in KL])
load=lambda p:skia.Image.open(p)
_bg={};_bd={}
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
PR=[t for n,t in EV if n.startswith('priit')]
def frame(n):
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(SH) if x[1]<=t);sh,ts,du,ff,z0,z1,px,py=SH[i];u=t-ts;f=ff(u)
    if sh not in _bg:_bg.clear();_bg[sh]=load(f'{FR}/{sh}_bg.png');_bd[sh]=json.load(open(f'{FR}/{sh}.json'))
    bg=_bg[sh];w,h=bg.width(),bg.height();im=load(f'{FR}/{sh}_{f:04d}.png');x0=round(_bd[sh][0]*w);y0=h-round((1-_bd[sh][1])*h)
    s=skia.Surface(W,H);c=s.getCanvas();z=z0+(z1-z0)*ease(u/du);sx=sy=0
    for q in PR:
        if 0<=t-q<.35:k=(1-(t-q)/.35)**2;z+=.035*k;sx+=9*k*math.sin((t-q)*95);sy+=9*k*math.cos((t-q)*80)
    if sh=='D':sx+=3*math.sin(t*70);sy+=3*math.cos(t*61);z+=.012
    k=W/w*z;c.save();c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k);sm=skia.SamplingOptions(skia.CubicResampler.CatmullRom());c.drawImage(bg,0,0,sm)
    iw,ih=im.width(),im.height();r=skia.Rect.MakeXYWH(x0,y0,iw,ih);c.saveLayer(r,None);c.drawImage(im,x0,y0,sm);F=12
    for (p0,p1,rr,edge) in(((x0,0),(x0+F,0),skia.Rect.MakeXYWH(x0,y0,F,ih),x0>2),((x0+iw,0),(x0+iw-F,0),skia.Rect.MakeXYWH(x0+iw-F,y0,F,ih),x0+iw<w-2),((0,y0),(0,y0+F),skia.Rect.MakeXYWH(x0,y0,iw,F),y0>2),((0,y0+ih),(0,y0+ih-F),skia.Rect.MakeXYWH(x0,y0+ih-F,iw,F),y0+ih<h-2)):
        if edge:c.drawRect(rr,skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],[0,0xFF000000]),BlendMode=skia.BlendMode.kDstIn))
    c.restore();c.restore();c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x58000000],[0,.55,1])))
    for q in PR:   # tulisan PRIIIT
        v=t-q
        if 0<=v<.75:
            sp=spring(v*1.2);al=1-ease((v-.6)/.15);fn=skia.Font(TF,128);tx='PRIIIT!';wd=fn.measureText(tx);c.save();c.translate(540+6*math.sin(t*90)*(v<.55),330);c.rotate(-7+2*math.sin(t*60));c.scale(.5+.5*sp,.5+.5*sp);c.saveLayerAlpha(None,int(255*al))
            c.drawString(tx,-wd/2,45,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=22,StrokeJoin=skia.Paint.kRound_Join));c.drawString(tx,-wd/2,45,fn,skia.Paint(AntiAlias=True,Color=skia.Color(255,120,20)));c.restore();c.restore()
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][2]==2;size=170 if big else 104 if any(q[2]==1 for q in ws) else 94;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10);c.save();c.translate(540,1390);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=(6*math.sin(t*88) if big and v<.5 else 0);c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=skia.Color(255,178,92) if q[2]==3 else skia.Color(255,206,46) if q[2] else skia.Color(255,255,255);y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=10,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
TF=skia.Typeface.MakeFromFile(HERE+'/font/Jakarta800.ttf')
def raw(n):return frame(n).tobytes()
if __name__=='__main__':
    audio();ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-i',FR+'/mix.wav','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','320k','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close();sys.exit(ff.wait())

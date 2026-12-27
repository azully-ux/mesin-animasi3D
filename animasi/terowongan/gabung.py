"""python3 gabung.py FOLDER_FRAME FOLDER_SUARA -> contoh_dengan_suara.mp4, contoh_tanpa_suara.mp4"""
import sys,os,math,subprocess,random,numpy as np,skia,soundfile as sf
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__));FR,NAR=sys.argv[1],sys.argv[2];W,H,FPS=1080,1920,60;SR=48000
#        shot awal akhir  zoom0 zoom1 pusat(x,y)
SH=[('A',0,48,1.0,1.10,.55,.52),('B',0,60,1.0,1.10,.5,.52),('C',0,44,1.0,1.13,.5,.45),('N',72,126,1.0,1.0,.5,.52),('D',0,42,1.0,1.08,.45,.35),('G',0,28,1.02,1.02,.45,.6),('E',0,62,1.0,1.09,.45,.55)]
T0=[];t=0
for s in SH:T0.append(t);t+=(s[2]-s[1])/24
TOT=t;S0=dict(zip('ABCNDGE',T0))
BD=dict(A=(.22,.27,.86,.88),B=(0,.37,1,.82),C=(0,.24,1,1),N=(0,.36,1,1),D=(.18,.13,.88,.96),G=(.08,.03,1,.96),E=(0,.27,.95,.87))
HIT=[S0['G']+x for x in(.22,.58,.94)];TURN=S0['N']+.25;ASK=S0['N']+.85;THR=[S0['E']+.24+.8*k for k in range(3)]
# (berkas, mulai bicara, [(kata, suku kata, penting)], pembagian kartu)
L=[('L1',.35,[('Kamu',2,0),('kebelet',3,1),('pipis',2,1)],[(0,1),(1,3)]),
   ('L2',S0['B']+.2,[('Tapi',2,0),('di',1,0),('ruang',2,0),('tamu,',2,0),('ada',2,0),('dua',2,1),('belas',2,1),('tamu',2,0),('Ibu!',2.4,0)],[(0,2),(2,4),(4,5),(5,7),(7,9)]),
   ('L3',S0['C']+.12,[('Kalau',2,0),('kamu',2,0),('keluar,',3,0),('pasti',2,0),('ditanya...',3.4,0)],[(0,2),(2,3),(3,5)]),
   ('K',ASK,[('KAPAN',2,2),('NIKAH?!',2.3,2)],[(0,2)]),
   ('L4',S0['D']+.25,[('Jadi',2,0),('kamu',2,0),('ambil',2,0),('sendok',2.3,1)],[(0,2),(2,3),(3,4)]),
   ('L5',S0['G']+.55,[('Dan',1,0),('mulai',2,0),('gali',2,0),('terowongan!',4.4,1)],[(0,2),(2,3),(3,4)])]
def rd(f):
    x,sr=sf.read(f'{NAR}/{f}.wav');n=int(len(x)*SR/sr);x=np.interp(np.arange(n)*sr/SR,np.arange(len(x)),x);e=np.where(abs(x)>.02)[0];return x[max(0,e[0]-600):e[-1]+4000],(min(600,e[0]))/SR,(e[-1]-e[0])/SR
CUES=[]
for f,st,ws,cards in L:
    x,o,d=rd('K1' if f=='K' else f)
    if f=='K':d=.62
    n=SR//100;e=np.sqrt(np.convolve(x**2,np.ones(2*n)/(2*n),'same')[::n]);tot=sum(w[1] for w in ws);c=0;T=[]
    for k,w in enumerate(ws):
        q=d*c/tot
        if k and f!='K':z=int((q+o)*100);z=min(range(max(0,z-4),min(len(e),z+5)),key=lambda i:e[i]*(1+abs(i-z)*.04));q=z/100-o
        T.append(st+q);c+=w[1]
    for a,b in cards:CUES.append((ws[a:b],T[a:b],T[b] if b<len(ws) else st+d+(.28 if f!='K' else .55)))
def audio():
    n=int(TOT*SR);R=np.random.default_rng(1);V=np.zeros((n+SR*3,2));X=V.copy();tt=lambda d:np.arange(int(d*SR))/SR
    def add(m,t,w,g=1,p=0):i=int(t*SR);w=w[:len(m)-i];m[i:i+len(w),0]+=w*g*min(1,1-p);m[i:i+len(w),1]+=w*g*min(1,1+p)
    def filt(w,lo,hi):F=np.fft.rfft(w);f=np.fft.rfftfreq(len(w),1/SR);return np.fft.irfft(F/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4)),len(w))
    def noise(d,lo,hi,dec):w=filt(R.normal(size=len(tt(d))),lo,hi);return w/abs(w).max()*np.exp(-dec*tt(d))
    def sweep(a,b,k,d,dec):q=tt(d);return np.sin(6.283*np.cumsum(b+(a-b)*np.exp(-k*q))/SR)*np.exp(-dec*q)*np.minimum(1,q*900)
    for f,st,*_ in L:
        if f=='K':continue
        x,o,_=rd(f);x=filt(x,85,15000);x=np.tanh(x/abs(x).max()*1.7)*.8;add(V,st-o,x)
    for i in range(8):x,o,_=rd(f'K{i}');add(V,ASK-o+.02*(i%4),x/abs(x).max(),.34,(-1)**i*.12*i)
    # gumaman tamu: tumpukan kalimat, disaring biar tidak terbaca
    wal=np.zeros(int(7*SR))
    for i in range(34):x=rd(f'W{i%8}')[0];x=x/abs(x).max();j=int(R.uniform(0,len(wal)-len(x)));wal[j:j+len(x)]+=x*R.uniform(.3,.8)
    w1=filt(wal,120,420)[:int((S0['B'])*SR)];w1/=abs(w1).max();add(X,0,w1,.10);q=int((S0['C']-S0['B'])*SR);w2=filt(wal,150,2300);w2/=abs(w2).max();add(X,S0['B'],w2[SR//2:SR//2+q],.30);w3=filt(wal,120,420);w3/=abs(w3).max();add(X,S0['C'],w3[SR:SR+int((TURN-S0['C'])*SR)],.13)
    for k in range(4):add(X,.1+k*.48,sweep(520,760+60*(k%2),18,.11,22),.10,(-1)**k*.3)   # jinjit
    add(X,S0['B']-.12,noise(.3,500,6000,9),.13);add(X,TURN-.03,noise(.28,700,9000,13),.42);add(X,TURN+.05,sweep(90,48,9,.6,6),.6)
    for k in range(3):add(X,ASK-.34+.0,noise(.02,3000,9000,200),.0)
    for m in(38,45,50,53):q=tt(.9);f=440*2**((m-69)/12);add(X,ASK,sum(np.sin(6.283*f*k*q)/k for k in range(1,6))*np.exp(-4.5*q)*np.minimum(1,q*400),.11)
    tg=S0['D']+.6
    for f,g in((2637,.16),(3951,.12),(5274,.08),(7040,.05)):q=tt(1.3);add(X,tg,np.sin(6.283*f*q)*np.exp(-4.2*q)*np.minimum(1,q*600),g)
    add(X,S0['D']+.12,noise(.3,900,7000,8),.10)
    for i,h in enumerate(HIT):
        add(X,h,noise(.12,1500,11000,38),.5);add(X,h,sweep(210,80,40,.2,20),.75)
        for f in(3120,4710):add(X,h,sweep(f*(1+.05*i),f,1,.35,16),.10)
        for k in range(6):add(X,h+.12+R.uniform(0,.3),noise(.03,3500,12000,110),.12,R.uniform(-.6,.6))
    for h in THR:
        add(X,h-.12,noise(.22,300,3500,9),.32);add(X,h+.1,noise(.3,500,5000,9),.12,-.5)
        for k in range(8):add(X,h+.5+R.uniform(0,.28),noise(.07,120,1400,45),.26,-.5+R.uniform(-.3,.3))
    # musik petik jenaka orisinal, berhenti waktu tamu menoleh
    bt=60/126/2;seq=[45,0,52,57,44,0,52,56,43,0,52,55,42,0,51,54];mel={0:69,3:72,6:71,8:67,10:69,11:67,14:66}
    k=0
    while k*bt<TOT-.2:
        T=k*bt
        if T<TURN-.05 or T>S0['D']+.2:
            m=seq[k%16];act=T>HIT[0]
            for note,g in((m,.17),(mel.get(k%16,0)+(12 if act else 0),.09)):
                if note>12:q=tt(.32);f=440*2**((note-69)/12);add(X,T,(np.sin(6.283*f*q)+.5*np.sin(12.566*f*q)*np.exp(-8*q)+.25*np.sin(18.85*f*q)*np.exp(-14*q))*np.exp(-11*q)*np.minimum(1,q*700),g)
            if act:add(X,T,noise(.05,5000,12000,80),.05);(k%4==0) and add(X,T,sweep(140,50,30,.2,14),.3)
        k+=1
    d=int(.031*SR);rv=np.zeros_like(X)
    for i in range(1,6):rv[d*i*2:]+=X[:-d*i*2][:,::-1]*.16*.62**i
    X+=rv;env=np.convolve(abs(V).max(1),np.ones(4800)/4800,'same');duck=1-.45*np.clip(env/.12,0,1)
    for name,mix in(('dengan',V*.95+X*.62*duck[:,None]),('tanpa',X*.8)):
        m=np.tanh(mix[:n]*1.15);m*=.88/abs(m).max();m[-int(.15*SR):]*=np.linspace(1,0,int(.15*SR))[:,None];sf.write(f'{FR}/{name}.wav',m,SR)
def load(p):return skia.Image.open(p)
_bg={}
def spring(u):return 0 if u<=0 else 1-math.exp(-13*u)*math.cos(17*u)
ease=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)))
def frame(n):
    global TF
    t=(n+.5)/FPS;i=max(k for k,x in enumerate(T0) if x<=t);sh,a,b,z0,z1,px,py=SH[i];u=t-T0[i];f=min(b-1,a+int(u*24));prog=u/((b-a)/24)
    if sh not in _bg:
        _bg.clear();_bg[sh]=load(f'{FR}/{sh}_bg.png')
    bg=_bg[sh];w,h=bg.width(),bg.height();im=load(f'{FR}/{sh}{f:04d}.png');x0=round(BD[sh][0]*w);y0=round(BD[sh][1]*h)
    s=skia.Surface(W,H);c=s.getCanvas();z=z0+(z1-z0)*ease(prog) if sh!='N' else 1+.16*ease((t-TURN)/.16)+.05*max(0,t-TURN-.16)
    sx=sy=0
    for q in HIT+[ASK]:
        if 0<=t-q<.3:k=(1-(t-q)/.3)**2*(11 if q!=ASK else 14);sx+=k*math.sin((t-q)*95);sy+=k*math.cos((t-q)*80)
    if sh in'G':z=1.03
    k=W/w*z;c.save();c.translate(sx+W*px*(1-z),sy+H*py*(1-z));c.scale(k,k);sm=skia.SamplingOptions(skia.CubicResampler.Mitchell());c.drawImage(bg,0,0,sm)
    # tempel area gerak dengan tepi halus
    iw,ih=im.width(),im.height();r=skia.Rect.MakeXYWH(x0,y0,iw,ih);c.saveLayer(r,None);c.drawImage(im,x0,y0,sm);F=14
    for (p0,p1,rr,edge) in(((x0,0),(x0+F,0),skia.Rect.MakeXYWH(x0,y0,F,ih),x0>2),((x0+iw,0),(x0+iw-F,0),skia.Rect.MakeXYWH(x0+iw-F,y0,F,ih),x0+iw<w-2),((0,y0),(0,y0+F),skia.Rect.MakeXYWH(x0,y0,iw,F),y0>2),((0,y0+ih),(0,y0+ih-F),skia.Rect.MakeXYWH(x0,y0+ih-F,iw,F),y0+ih<h-2)):
        if edge:c.drawRect(rr,skia.Paint(Shader=skia.GradientShader.MakeLinear([p0,p1],[0,0xFF000000]),BlendMode=skia.BlendMode.kDstIn))
    c.restore();c.restore()
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial((540,900),1250,[0,0,0x60000000],[0,.55,1])))
    if TURN<=t<ASK:c.drawColor(skia.Color(10,14,40,int(46*ease((t-TURN)/.2))))
    for ws,T,end in CUES:
        if not(T[0]-.04<=t<end):continue
        big=ws[0][2]==2;size=150 if big else 104 if any(q[2] for q in ws) else 92;fn=skia.Font(TF,size);wd=[fn.measureText(q[0]) for q in ws];gp=size*.27;tot=sum(wd)+gp*(len(ws)-1);fit=min(1,930/tot);X=-tot/2;out=ease((t-end+.10)/.10)
        c.save();c.translate(540,1330 if not big else 520);c.scale(fit,fit)
        for q,t1,w_ in zip(ws,T,wd):
            v=t-t1+.04
            if v>0:
                sp=spring(v);al=ease(v/.09)*(1-out);sc=.72+.28*sp-.08*out;jx=(7*math.sin(t*88) if big and t-ASK<.5 else 0);c.save();c.translate(X+w_/2+jx,26*(1-min(1,sp))-14*out);c.scale(sc,sc);col=skia.Color(255,206,46) if q[2] else skia.Color(255,255,255);y=size*.35
                c.saveLayerAlpha(None,int(255*al));c.drawString(q[0],-w_/2,y+5,fn,skia.Paint(AntiAlias=True,Color=0xB0000000,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=9))
                c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=0xFF15110F,Style=skia.Paint.kStroke_Style,StrokeWidth=9,StrokeJoin=skia.Paint.kRound_Join));c.drawString(q[0],-w_/2,y,fn,skia.Paint(AntiAlias=True,Color=col));c.restore();c.restore()
            X+=w_+gp
        c.restore()
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
def raw(n):return frame(n).tobytes()
TF=skia.Typeface.MakeFromFile(HERE+'/font/Jakarta800.ttf')
if __name__=='__main__':
    for ws,T,e in CUES:print([w[0] for w in ws],[round(x,2) for x in T],round(e,2))
    audio();ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',FR+'/v.mp4'],stdin=subprocess.PIPE)
    with Pool(4) as p:
        for b in p.imap(raw,range(round(TOT*FPS)),6):ff.stdin.write(b)
    ff.stdin.close()
    if ff.wait():sys.exit('encode gagal')
    for n in('dengan','tanpa'):subprocess.run(['ffmpeg','-y','-loglevel','error','-i',FR+'/v.mp4','-i',f'{FR}/{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-2.5','-ar','48000','-c:a','aac','-b:a','320k','-movflags','+faststart',f'{HERE}/contoh_{n}_suara.mp4'],check=True)

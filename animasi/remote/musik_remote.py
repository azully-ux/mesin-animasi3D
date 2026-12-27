"""Musik Percepat Waktu Part 1: playful -> mulai janggal -> gelap. Motif kotak musik di bagian gelap = melodi playful yang dibuat minor & lambat."""
import mido,subprocess,random,numpy as np,soundfile as sf
SF='/usr/share/sounds/sf2/FluidR3_GM.sf2';SR=48000
def main(wav,N,prog,d,rev=40,seed=4):   # N: (detik,kanal,nada,lama,keras); prog: kanal->(program,pan,volume)
    r=random.Random(seed);m=mido.MidiFile(ticks_per_beat=960);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=500000));e=[];M=mido.Message
    for ch,(pr,pan,vol) in prog.items():e+=[(0,0,M('program_change',channel=ch,program=pr))]+[(0,1,M('control_change',channel=ch,control=c,value=v)) for c,v in((10,pan),(7,vol),(91,rev))]
    for a,ch,p,l,v in N:
        a=max(0,a+r.gauss(0,.005))
        if a<d:e+=[(a,3,M('note_on',channel=ch,note=int(p),velocity=int(max(1,min(127,v+r.gauss(0,3)))))),(min(a+l,d),2,M('note_off',channel=ch,note=int(p)))]
    e.sort(key=lambda x:(x[0],x[1]));w=0
    for a,_,g in e:k=int(round(a*1920));g.time=k-w;w=k;t.append(g)
    t.append(mido.MetaMessage('end_of_track',time=3840));m.save(wav+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r',str(SR),'-R','1','-C','0','-F',wav,SF,wav+'.mid'],check=True,capture_output=True)
    x,_=sf.read(wav);n=int(d*SR);return np.concatenate([x,np.zeros((max(0,n-len(x)),2))])[:n]
def saring(w,lo,hi):
    F=np.fft.rfft(w,axis=0);f=np.fft.rfftfreq(len(w),1/SR);h=1/(1+(f/hi)**4)*(1-1/(1+(f/max(lo,1))**4));return np.fft.irfft(F*(h[:,None] if w.ndim>1 else h),len(w),axis=0)
# ---- playful: marimba + pizzicato + klarinet + bas, memantul
MOT=[(0,79,.4),(.5,76,.3),(1,79,.4),(1.5,81,.3),(2,79,.6),(3,76,.4),(3.5,72,.3)]
MOT2=[(0,74,.4),(.5,77,.3),(1,81,.6),(2,79,.4),(2.5,77,.3),(3,74,.6)]
MOT3=[(0,72,.3),(.5,74,.3),(1,76,.4),(1.5,79,.3),(2,84,.8),(3.5,79,.3)]
MOT4=[(0,77,.4),(.5,76,.3),(1,74,.4),(2,71,.4),(2.5,74,.3),(3,72,.7)]
CK=[((60,64,67),36,43),((62,65,69),38,45),((60,64,67),40,43),((59,62,65),43,38)]
CM=[((57,60,64),33,40),((57,60,65),41,36),((57,62,65),38,45),((56,59,62),40,35)]      # mulai janggal: minor
def playful(wav,d,janggal):
    b=60/116;N=[];br=0
    while br*4*b<d:
        o=br*4*b;mn=o>janggal-.3;c,x,y=(CM if mn else CK)[br%4]
        for k,p in((0,x),(2,y)):N.append((o+k*b,1,p,.35,88))
        for k in(1,3):N+=[(o+k*b,2,p,.18,66) for p in c]
        for k in(.5,1.5,2.5,3.5):N.append((o+k*b,2,c[int(k)%3]+12,.14,40))
        if br>=1:
            for k,p,l in(MOT,MOT2,MOT3,MOT4)[(br-1)%4]:
                q=p-(1 if mn and p%12 in(4,11,9) else 0);N.append((o+k*b,0,q,l*b,78 if k==0 else 68))
                if br in(3,4,7) and k in(0,2):N.append((o+k*b,3,q-12,.5*b,50))
        for k in range(4):N.append((o+k*b,9,(70 if k%2 else 76),.1,34 if k%2 else 24))
        br+=1
    return main(wav,N,{0:(12,74,104),1:(32,64,98),2:(45,44,92),3:(71,88,70),9:(0,64,64)},d,30)
def kaset(x,a,b,v1):   # dari detik a ke b pita melambat sampai kecepatan v1, makin redup
    n=len(x);t=np.arange(n)/SR;sp=np.interp(t,[a,b],[1,v1])+.012*np.sin(6.283*2.1*t)*np.interp(t,[a,b],[0,1]);ps=np.cumsum(sp)/SR;y=np.stack([np.interp(ps,t,x[:,c]) for c in(0,1)],1)
    k=np.interp(t,[a,b],[0,1])[:,None];return y*(1-k)+saring(y,60,900)*k
# ---- gelap
def gelap(wav,T,W,tot):
    """T: awal adegan; W: waktu penting (absolut): tekan, itu (kata 'itu kamu'), mati, nyala, pilih, tanya"""
    n=int(tot*SR);t=np.arange(n)/SR;R=np.random.default_rng(6);N=[];X=np.zeros((n,2))
    kur=lambda *q:np.interp(t,[a for a,_ in q],[b for _,b in q])
    # dengung bawah: dua nada berdekatan yang saling bergesekan; nada tengah supaya kedengaran di HP
    for i,(f,g) in enumerate(((36.7,.38),(73.4,.62),(77.8,.28),(110.4,.45),(146.8,.42),(155.6,.20),(220.7,.20),(233.5,.09))):
        w=sum(np.sin(6.283*f*h*t*(1+.0008*i)+i+h)/h**1.6 for h in(1,2,3));l=.72+.28*np.sin(6.283*(.07+.021*i)*t+i);p=.5+.35*np.sin(i*2.1);X[:,0]+=w*g*l*p;X[:,1]+=w*g*l*(1-p)
    X=X/np.sqrt((X**2).mean())*.026
    X*=kur((T['A5']+.3,0),(W['tekan'],.55),(T['B1']+.3,.85),(W['itu']-.5,1.15),(W['itu'],1.35),(T['B4']+1,.95),(T['B7']+1,1.25),(T['C1'],1.),(W['mati']-.02,1.),(W['mati']+.03,0),(T['C2']+.3,.0),(T['C2']+2.6,.42),(T['C3'],.62),(T['C4'],.75),(W['pilih'],1.),(W['tanya'],1.25),(tot-.5,1.3))[:,None]
    # senar & paduan suara
    D,E_=38,39
    def pad(a,b,ps,ch,v):N.extend((a,ch,p,b-a,v) for p in ps)
    pad(T['A5']+1.6,W['tekan']+.2,(62,63),1,30);pad(T['B1'],T['B2']+.2,(50,57,62),0,58);pad(T['B1']+1.6,T['B2']+.2,(65,),0,50)
    pad(T['B2'],T['B3']+.3,(50,56,62),0,64);pad(T['B2']+1.2,W['itu'],(68,69),1,46);pad(T['B2'],W['itu'],(50,57),2,54)
    pad(W['itu'],T['B4']+.6,(38,45,51,57),0,86);pad(W['itu'],T['B4']+.4,(63,69),2,60)
    pad(T['B4']+.4,T['B5'],(50,53,57),0,50);pad(T['B4']+2.2,T['B5'],(74,75),1,34)
    for k,c in(('B5',(46,53,61)),('B6',(45,52,60)),('B7',(44,51,59))):   # tiap petunjuk: turun setengah nada + satu pukulan rendah
        e=T[{'B5':'B6','B6':'B7','B7':'C1'}[k]];pad(T[k],e+.1,c,0,66);pad(T[k],e,(c[2]+12,),2,44);N+=[(T[k]+.02,4,c[0]-12,2.2,92),(T[k]+.02,4,c[0]-11,2.0,58)]
    pad(T['B7']+1.4,T['C1'],(70,71,76),1,46);pad(T['C1']+.6,W['mati'],(50,56,63),0,54)
    pad(T['C2']+.5,T['C3'],(81,),1,26);pad(T['C2']+1.6,T['C3']+.2,(82,),1,22);pad(T['C3'],T['C4'],(50,57),0,46)
    L=tot-T['C4'];C=[(50,57,62),(50,56,62),(51,58,63),(49,55,64)]
    for i in range(4):a=T['C4']+L*i/4;pad(a,a+L/4+.1,C[i],0,50+7*i);i>1 and pad(a,a+L/4,(74+i,75+i),1,30+6*i)
    N+=[(W['itu'],4,26,4.,112),(W['itu'],4,27,4.,86),(W['itu'],4,33,4.,80)]
    # kotak musik: melodi playful jadi minor, pelan, sumbang
    def kotak(a,s,v,q):
        for k,p in q:N.append((a+k*s,3,p,1.6,v))
    kotak(T['B1']+.9,.46,50,[(0,79),(1,75),(2,79),(3,80),(4,79),(6,75),(7,72)]);kotak(T['B2']+.5,.52,44,[(0,74),(1,77),(2,80),(4,79)]);kotak(T['B4']+.5,.62,38,[(0,79),(1,75),(2,79),(3,80),(5,73)])
    kotak(T['B6']+1.0,.60,34,[(0,79),(1,75)]);kotak(T['C4']+.2,.66,34,[(0,79),(1,75),(2,79),(3,80),(4,79),(6,75),(7,72)]);kotak(W['nyala']+.2,.60,44,[(0,79),(1,75),(2,79),(3,80),(4,79),(5,75),(6,73),(8,74),(9,77),(10,80)])
    # denyut cello pendek saat memilih, makin rapat
    a=T['C4']+.3
    while a<tot-.35:u=(a-T['C4'])/L;N+=[(a,5,38,.22,58+26*u),(a+.01,5,26,.22,54+22*u)];a+=.75-.30*u
    s=main(wav,N,{0:(48,64,92),1:(44,40,84),2:(52,88,76),3:(10,80,88),4:(0,60,104),5:(43,64,100)},tot,86);s*=1-kur((W['mati']-.01,0),(W['mati']+.05,1),(T['C2']+.2,1),(T['C2']+.5,0))[:,None];X+=s*1.95
    def tambah(a,w,g):
        i=int(a*SR);w=w[:max(0,n-i)];w=w if w.ndim>1 else np.stack([w,w],1);X[i:i+len(w)]+=w*g
    # detak jantung: rumah duka -> petunjuk, lalu saat pilihan
    def dug(a,g):
        for o,k in((0,1.),(.24,.7)):q=np.arange(int(.26*SR))/SR;tambah(a+o,np.sin(6.283*(48*q+3.2*(1-np.exp(-22*q))))*np.exp(-13*q)*np.minimum(1,q*300)+.35*np.sin(6.283*(104*q+3*(1-np.exp(-25*q))))*np.exp(-20*q),g*k)
    a=T['B4']+.5
    while a<T['C1']-.5:dug(a,.10+.09*(a-T['B4'])/(T['C1']-T['B4']));a+=1.06-.26*(a-T['B4'])/(T['C1']-T['B4'])
    a=T['C3']+.4
    while a<tot-.5:dug(a,.10+.12*max(0,(a-T['C4'])/L));a+=1.0-.38*max(0,(a-T['C4'])/L)
    # hantaman rendah & tarikan udara menuju momen besar
    def gebuk(a,g):q=np.arange(int(2.2*SR))/SR;tambah(a,np.sin(6.283*(38*q+4.5*(1-np.exp(-9*q))))*np.exp(-2.1*q)+.5*np.sin(6.283*(76*q+6*(1-np.exp(-12*q))))*np.exp(-3.4*q)+.25*saring(R.normal(size=len(q)),60,500)*np.exp(-7*q),g)
    def tarik(a,l,g):
        q=np.arange(int(l*SR))/SR;u=q/l;z=np.stack([saring(R.normal(size=len(q)),180,1500+900*c) for c in(0,1)],1);z/=abs(z).max();tn=np.sin(6.283*(147*q+38*q*u))+np.sin(6.283*(156*q+42*q*u));w=(z+.22*tn[:,None])*(u**2.6)[:,None];w[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR))[:,None];tambah(a-l,w,g)
    tarik(W['tekan'],1.9,.10);gebuk(T['B1'],.26);tarik(W['itu'],1.9,.13);gebuk(W['itu'],.30);tarik(T['C1'],1.2,.09);tarik(W['nyala'],1.0,.06);tarik(tot-.06,1.5,.20)
    X[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR))[:,None];return X
def lagu(folder,T,W,tot):
    pj=W['tekan']+.35;x=playful(folder+'/pl.wav',pj+3,T['A4']);x=kaset(x,T['A5']+.5,W['tekan']+.1,.55);n=int(tot*SR);t=np.arange(len(x))/SR;x*=np.interp(t,[0,.03,T['A5']+1.2,W['tekan']-.1,W['tekan']+.25],[0,1,1,.55,0])[:,None];y=np.zeros((n,2));y[:min(n,len(x))]+=x[:n]*1.15
    return y,gelap(folder+'/gl.wav',T,W,tot)

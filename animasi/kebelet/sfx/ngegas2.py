import subprocess,soundfile as sf,numpy as np
from scipy.signal import butter,sosfiltfilt,find_peaks
S=48000;D='/home/user/animasi/kebelet/sfx/'
I,_=sf.read(D+'pilihan/I_mic_di_knalpot.wav');I=I if I.ndim==1 else I.mean(1);I=I.astype(float)
rms=lambda x:np.sqrt((x**2).mean())
e=abs(sosfiltfilt(butter(3,[150,2500],'band',fs=S,output='sos'),I));e=sosfiltfilt(butter(2,90,fs=S,output='sos'),e)
def letup(a,b):
    p,_=find_peaks(e[int(a*S):int(b*S)],distance=int(.022*S),prominence=.18*e[int(a*S):int(b*S)].std());return p+int(a*S)
P=letup(.1,3.0);d=np.diff(P)/S;print('letupan',len(P),'jarak ms: median',round(np.median(d)*1e3,1),'p10/p90',np.round(np.percentile(d,[10,90])*1e3,1))
laju0=1/np.median(d)
def bagian(laju,keras,awal,seed=1):   # laju: kali lipat kecepatan letupan; nada & warna suara tiap letupan tetap asli
    T=laju[-1][0];y=np.zeros(int((T+.2)*S));w=np.zeros_like(y);rg=np.random.default_rng(seed);t=0.;k=awal
    while t<T:
        r=np.interp(t,*zip(*laju));jd=1/(laju0*r)
        q=P[k];pre=int(.006*S);n=int(min(max(jd*1.7,.030),.075)*S);g=I[max(q-pre,0):q-pre+n].copy();n=len(g)
        h=np.ones(n);h[:pre]=np.sin(np.linspace(0,np.pi/2,pre))**2;m=int(n*.6);h[-m:]=np.cos(np.linspace(0,np.pi/2,m))**2
        a=np.interp(t,*zip(*keras))*rg.uniform(.92,1.06);j=int(t*S);y[j:j+n]+=g*h*a;w[j:j+n]+=h**2
        t+=jd*rg.uniform(.97,1.03);k+=1
        if k>=len(P)-2:k=int(rg.integers(3,9))
    y/=np.sqrt(np.maximum(w,.6));return y[:int(T*S)]
def sambung(a,c,d=.03):
    n=int(d*S);k=np.linspace(0,1,n);return np.r_[a[:-n],a[-n:]*(1-k)**.5+c[:n]*k**.5,c[n:]]
def spek(x):
    n=4096;F=np.mean([abs(np.fft.rfft(x[i:i+n]*np.hanning(n)))**2 for i in range(0,len(x)-n,n//2)],0);q=np.fft.rfftfreq(n,1/S);b=np.geomspace(60,8000,22);v=10*np.log10([F[(q>=u)&(q<z)].mean()+1e-9 for u,z in zip(b[:-1],b[1:])]);return v-v.mean()
H=I[:P[P<2.6*S][-1]-int(.006*S)+int(.03*S)]
def keluar(n,B):
    B*=rms(H)/rms(B[:int(.4*S)]);x=sambung(H,B);x=np.tanh(x*1.25);m=int(.10*S);x[-m:]*=np.linspace(1,0,m);x*=.89/abs(x).max();sf.write(D+'pilihan/'+n+'.wav',x,S);subprocess.run(['ffmpeg','-y','-v','error','-i',D+'pilihan/'+n+'.wav','-b:a','192k',D+'pilihan/'+n+'.mp3'])
    print(n,round(len(x)/S,2),'dB',[int(20*np.log10(rms(x[i:i+S//4])+1e-6)) for i in range(0,len(x)-S//8,S//4)],'beda warna suara dB',round(abs(spek(x[:len(H)])-spek(x[len(H):])).mean(),1))
# M: sekali tarik panjang.  N: geber pendek 2x lalu tarik panjang
keluar('M_brot_makin_cepat',bagian([(0,1),(.3,1.15),(1.5,2.9),(2.2,3.1),(2.5,1.5)],[(0,1),(1.5,1.5),(2.2,1.5),(2.5,.5)],5))
keluar('N_brot_geber_cepat',bagian([(0,1),(.12,2.2),(.30,2.2),(.42,1.),(.55,2.4),(.74,2.4),(.88,1.1),(1.9,3.1),(2.5,3.2),(2.8,1.5)],[(0,1),(.12,1.3),(.3,1.3),(.42,.8),(.55,1.35),(.74,1.35),(.88,.9),(1.9,1.55),(2.5,1.55),(2.8,.45)],5))
k,_=sf.read(D+'pilihan/K_brot_ngegas.wav');print('pembanding K, beda warna',round(abs(spek(k[:int(2.6*S)])-spek(k[int(3.4*S):])).mean(),1))

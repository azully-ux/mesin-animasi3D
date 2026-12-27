import soundfile as sf,numpy as np
from scipy.signal import resample_poly,butter,sosfiltfilt
S=48000;A='/home/user/animasi/kebelet/sfx/'
def b(n):
    x,s=sf.read(A+'asli/'+n+'.wav');x=x if x.ndim==1 else x.mean(1)
    x=resample_poly(x,160,147);x=sosfiltfilt(butter(4,9500,fs=S,output='sos'),x)
    f=int(.15*S);h=np.linspace(0,1,f)**.5;y=x[f:].copy();y[-f:]=y[-f:]*h[::-1]+x[:f]*h   # sambungan loop mulus
    return y/np.sqrt((y**2).mean())
T=b('2-107228-A-44');M=b('2-78651-A-44')
def geber(x,v,g,mulai=0):
    t=np.arange(int(v[-1][0]*S))/S;p=(mulai*S+np.cumsum(np.interp(t,*zip(*v))))%(len(x)-1)
    return np.interp(p,np.arange(len(x)),x)*np.interp(t,*zip(*g))
def nada(x,L,dur):   # L: (mulai, lama, kecepatan, keras) tiap geberan
    y=np.zeros(int(dur*S))
    for i,(a,d,k,g) in enumerate(L):
        z=geber(x,[(0,k*.72),(.05,k*1.04),(d*.6,k),(d,k*.80)],[(0,0),(.012,g),(d*.65,g*.9),(d,0)],i*.37);j=int(a*S);y[j:j+len(z)]+=z[:len(y)-j]
    return y
def akhir(x,d):
    x=np.tanh(x*d);n=int(.004*S);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);x=x/abs(x).max()*.89;return x
V={}
# D: digeber ngikutin irama ketok pintu "teng, teng-tereng-teng... TENG TENG!"
V['D_geber_ketok_pintu']=nada(T,[(0,.30,2.0,.8),(.34,.15,1.5,.7),(.51,.15,1.5,.7),(.68,.30,1.68,.8),(1.02,.34,1.5,.8),(1.70,.30,1.89,1.),(2.04,.62,2.0,1.2)],2.7)
# E: motor bebek cempreng, digeber genit lalu ngegas panjang dan ngos-ngosan
V['E_bebek_cempreng']=geber(M,[(0,.8),(.10,1.7),(.26,.9),(.36,1.8),(.52,.9),(.62,1.9),(.78,1.),(1.0,1.3),(1.75,3.1),(2.05,3.0),(2.3,1.5),(2.42,1.9),(2.6,1.),(2.72,1.35),(3.0,.5)],[(0,.2),(.08,1),(.25,.25),(.34,1),(.51,.25),(.60,1),(.77,.2),(1.,.7),(1.75,1.3),(2.05,1.2),(2.3,.35),(2.42,.9),(2.6,.2),(2.72,.6),(3.0,0)])
# F: ditahan-tahan "brt.. brt..", hening, meledak panjang, ditutup "pret" kecil
V['F_ditahan_terus_meledak']=nada(T,[(0,.10,1.1,.35),(.32,.12,1.2,.45),(.62,.09,1.3,.4),(.76,.09,1.4,.45)],3.75)
z=geber(T,[(0,1.),(.10,2.2),(.24,1.4),(.36,2.6),(.50,1.6),(1.25,3.3),(1.55,3.1),(1.8,1.1)],[(0,.3),(.05,1.3),(.24,.6),(.36,1.3),(.5,.8),(1.25,1.5),(1.55,1.3),(1.8,0)]);j=int(1.35*S);V['F_ditahan_terus_meledak'][j:j+len(z)]+=z
z=geber(M,[(0,1.6),(.2,2.6)],[(0,0),(.01,.55),(.14,.5),(.2,0)]);j=int(3.5*S);V['F_ditahan_terus_meledak'][j:j+len(z)]+=z
for n,x in V.items():
    y=akhir(x,1.1);sf.write(A+'pilihan/'+n+'.wav',y,S);print(n,round(len(y)/S,2),'dB/0.25s:',*[int(20*np.log10(np.sqrt((y[i:i+S//4]**2).mean())+1e-5)) for i in range(0,len(y)-S//8,S//4)])

"""Bersihkan desis: profil derau diambil dari jeda, dikurangi per frekuensi (Wiener, decision-directed), jeda diredam halus."""
import numpy as np,soundfile as sf
P='/home/user/animasi/alat/df/';SR=48000;N=2048;H=512;w=np.sqrt(np.hanning(N+1)[:-1])
def stft(x):x=np.r_[np.zeros(N),x,np.zeros(N)];return np.array([np.fft.rfft(w*x[i:i+N]) for i in range(0,len(x)-N,H)])
def istft(X,n):
    y=np.zeros(len(X)*H+N);
    for i,f in enumerate(X):y[i*H:i*H+N]+=np.fft.irfft(f)*w
    return y[N:N+n]/(N/H/2)
def hal(p):k=np.hanning(23);k/=k.sum();return np.convolve(np.pad(p,11,'edge'),k,'valid')
def bersih(x,Pn,lantai=.05,lebih=2.0):
    X=stft(x);A=abs(X)**2;G=np.zeros_like(A);pr=np.ones(A.shape[1])
    for i in range(len(A)):
        g=A[i]/(Pn*lebih+1e-14);xi=.96*pr*g_ if i else np.maximum(g-1,0);xi=(xi if i else 0)+.04*np.maximum(g-1,0) if i else xi
        # pandang ke depan supaya awal kata tidak terpotong
        if i+1<len(A):xi=np.maximum(xi,.5*np.maximum(A[i+1]/(Pn*lebih+1e-14)-1,0)*(A[i+1].sum()>4*Pn.sum()))
        G[i]=np.maximum(xi/(1+xi),lantai);pr=G[i]**2;g_=g
    k=np.array([.25,.5,.25]);G=np.apply_along_axis(lambda q:np.convolve(np.pad(q,1,'edge'),k,'valid'),1,G)
    y=istft(X*G,len(x));e=np.sqrt(np.convolve(y**2,np.ones(1440)/1440,'same'));t=np.sqrt(Pn.sum())*0+10**(-46/20);g=np.clip((e/t),0,1)**1.2;k=np.hanning(2400);k/=k.sum();g=np.convolve(np.maximum.reduce([np.roll(g,s) for s in(-1400,-700,0,700,1400,2100)]),k,'same');return y*(.05+.95*g)
a,_=sf.read(P+'HA.wav');b,_=sf.read(P+'HB.wav')
Pa=hal(np.median(abs(stft(a[int(1.9*SR):int(3.0*SR)]))**2,0)/.69)
B=abs(stft(b[int(.05*SR):int(3.2*SR)]))**2;q=hal(np.quantile(B,.06,axis=0));Pb=Pa*np.median(q/Pa)*1.2;print('derau HB terhadap HA dB',round(10*np.log10(np.median(q/Pa)),1))
sf.write('suara/HA_b.wav',bersih(a,Pa),SR);sf.write('suara/HB_b.wav',bersih(b,Pb,.08,1.4),SR)

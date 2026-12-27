import subprocess,soundfile as sf,numpy as np
S=48000;D='/home/user/animasi/kebelet/sfx/'
def b(f,a,d):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f,'-ac','1','-ar',str(S),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(float)
rms=lambda x:np.sqrt((x**2).mean())
I=b(D+'pilihan/I_mic_di_knalpot.wav',0,3.3);H=I[:int(2.75*S)];r=rms(H)          # bagian yang disukai: dibiarkan utuh
X=b(D+'asli/h635610.mp3',.9,1.95);f=int(.08*S);h=np.linspace(0,1,f)**.5;L=X[f:].copy();L[-f:]=L[-f:]*h[::-1]+X[:f]*h;L*=r/rms(L)
def gas(v,g):
    t=np.arange(int(v[-1][0]*S))/S;p=np.cumsum(np.interp(t,*zip(*v)))%(len(L)-1);y=np.interp(p,np.arange(len(L)),L)
    return y*np.interp(t,*zip(*g))
def sambung(a,c,d=.05):
    n=int(d*S);k=np.linspace(0,1,n);return np.r_[a[:-n],a[-n:]*(1-k)**.5+c[:n]*k**.5,c[n:]]
def keluar(n,x):
    x=np.tanh(x*1.5)/1.0;m=int(.12*S);x[-m:]*=np.linspace(1,0,m);x*=.89/abs(x).max();sf.write(D+'pilihan/'+n+'.wav',x,S);subprocess.run(['ffmpeg','-y','-v','error','-i',D+'pilihan/'+n+'.wav','-b:a','192k',D+'pilihan/'+n+'.mp3'])
    print(n,round(len(x)/S,2),[int(20*np.log10(rms(x[i:i+S//4])+1e-6)) for i in range(0,len(x)-S//8,S//4)])
keluar('K_brot_ngegas',sambung(H,gas([(0,1),(.12,1.7),(.34,1.05),(.48,1.9),(.72,1.15),(1.75,3.0),(2.1,3.05),(2.6,1.2)],[(0,1),(.12,1.35),(.34,.9),(.48,1.45),(.72,1.),(1.6,1.9),(2.1,1.9),(2.6,.25)])))
M=b(D+'asli/h584115.mp3',20.93,1.9);M*=1.9*r/rms(M)
keluar('L_brot_ngegas_moge',sambung(sambung(H,gas([(0,1),(.12,1.7),(.34,1.05),(.48,1.9),(.80,1.3)],[(0,1),(.12,1.35),(.34,.9),(.48,1.45),(.8,1.1)])),M,.10))

import subprocess,sys,numpy as np
for f in sys.argv[2:]:
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32);n=160;e=np.sqrt(np.convolve(x**2,np.ones(320)/320,'same')[::n]);on=e>max(.004,e.max()*.045);G=float(sys.argv[1]);S=[];i0=None
    for i in range(len(on)):
        if on[i]:
            if S and i-S[-1][1]<=G*100:S[-1][1]=i
            else:S.append([i,i])
    S=[s for s in S if s[1]-s[0]>5]
    def f0(a,b):
        o=[]
        for k in range(a*160,min(len(x),b*160)-1024,800):
            w=x[k:k+1024]*np.hanning(1024);r=np.fft.irfft(abs(np.fft.rfft(w,4096))**2)[:400];l=40+np.argmax(r[40:260])
            if r[l]>.45*r[0]:o.append(16000/l)
        return round(np.median(o)) if o else 0
    print(f[37:52],f[53:62],round(len(x)/16000,2),'s, f0',f0(0,len(on)));print('  ',' | '.join(f'{a/100:.2f}-{b/100:.2f}({(b-a)/100:.2f})' for a,b in S))

"""potong di jeda lalu dengarkan tiap potongan"""
import re,subprocess,numpy as np,soundfile as sf,sys,json
src=open('../alat/asrh.py').read().split('for f in sorted')[0];exec(src)
x,sr=sf.read('suara/semua.wav');o=subprocess.run(['ffmpeg','-hide_banner','-i','suara/semua.wav','-af','silencedetect=-38dB:d=0.30','-f','null','-'],capture_output=True,text=True).stderr
s=[float(a) for a in re.findall(r'silence_start: ([\d.]+)',o)];e=[float(a) for a in re.findall(r'silence_end: ([\d.]+)',o)];A=[0.]+e;B=s+[len(x)/sr];S_=[(a,b) for a,b in zip(A,B) if b-a>.1];R=[]
for a,b in S_:
    y=x[int(max(0,a-.08)*sr):int((b+.08)*sr)];y=np.interp(np.arange(0,len(y),3),np.arange(len(y)),y).astype(np.float32);y=np.r_[np.zeros(4800,np.float32),y,np.zeros(8000,np.float32)]
    f=np.fft.rfftfreq(4096,1/16000);st=r.create_stream();st.accept_waveform(16000,y);r.decode_stream(st)
    P=[]   # nada dasar
    for i in range(0,len(y)-1024,512):
        w=y[i:i+1024]*np.hanning(1024)
        if np.sqrt((w**2).mean())<.015:continue
        c=np.fft.irfft(abs(np.fft.rfft(w,4096))**2);l=c[32:200]
        if l.max()>.45*c[0]:P.append(16000/(32+int(l.argmax())))
    print(f'{a:7.2f} {b:7.2f} {np.median(P) if P else 0:4.0f}Hz',st.result.text,flush=True)

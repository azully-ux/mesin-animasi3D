"""Pecah tiap file jadi potongan antar-jeda lalu dengarkan dengan whisper + ukur nada"""
import sherpa_onnx as S,numpy as np,os,glob,soundfile as sf,sys
D='/home/user/animasi/alat/asr/m/sherpa-onnx-whisper-small/';g=lambda k:sorted([D+f for f in os.listdir(D) if k in f and f.endswith('.onnx')],key=lambda f:'int8' not in f)[0]
r=S.OfflineRecognizer.from_whisper(encoder=g('encoder'),decoder=g('decoder'),tokens=[D+f for f in os.listdir(D) if 'tokens' in f][0],language='id',num_threads=4)
def nada(x):
    P=[]
    for i in range(0,len(x)-800,400):
        w=x[i:i+800]*np.hanning(800)
        if (w**2).mean()<1e-4:continue
        a=np.correlate(w,w,'full')[799:];l=np.argmax(a[32:230])+32
        if a[l]>.5*a[0]:P.append(16000/l)
    return int(np.median(P)) if P else 0
import sys
for n in sys.argv[1:] or [f[6:-4] for f in sorted(glob.glob('suara/*.wav'))]:
    x,sr=sf.read(f'suara/{n}.wav');x=x[::3].astype(np.float32) if 0 else np.interp(np.arange(0,len(x),3),np.arange(len(x)),np.convolve(x,np.ones(3)/3,'same')).astype(np.float32);e=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same'))[::160];on=e>max(.004,e.max()*.03);v=np.where(on)[0];sg=[[v[0],v[0]]]
    for i in v:
        if i-sg[-1][1]>30:sg.append([i,i])
        sg[-1][1]=i
    print('##',n,round(len(x)/16000,2))
    for a,b in sg:
        if b-a<6:continue
        y=x[max(0,a*160-1600):b*160+2400];s=r.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),y,np.zeros(8000,np.float32)]));r.decode_stream(s);print(f'{a/100:.2f}-{b/100+.02:.2f} nada {nada(y)} |{s.result.text}',flush=True)

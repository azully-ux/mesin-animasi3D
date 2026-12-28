"""python3 cek_suara.py BERKAS [jeda]: potong di jeda lalu tulis isinya (whisper small)"""
import sherpa_onnx as S,subprocess,numpy as np,re,sys
D='/tmp/claude-0/s/016351774559/scratchpad/asr/sherpa-onnx-whisper-small/'
r=S.OfflineRecognizer.from_whisper(encoder=D+'small-encoder.int8.onnx',decoder=D+'small-decoder.int8.onnx',tokens=D+'small-tokens.txt',language='id',num_threads=2)
F=sys.argv[1];dj=sys.argv[2] if len(sys.argv)>2 else '.2'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-hide_banner','-i',F,'-af',f'silencedetect=noise=-38dB:d={float(dj)}','-f','null','-'],capture_output=True,text=True).stderr
a=[0.]+[float(q) for q in re.findall(r'silence_end: ([\d.]+)',o)];b=[float(q) for q in re.findall(r'silence_start: ([\d.]+)',o)]+[len(x)/16000]
if b[0]<.05:a=a[1:];b=b[1:]
def dengar(p,q):s=r.create_stream();s.accept_waveform(16000,np.r_[np.zeros(4000,np.float32),x[int(max(0,p-.05)*16000):int((q+.1)*16000)],np.zeros(8000,np.float32)]);r.decode_stream(s);return s.result.text
def nada(p,q):   # tinggi nada tengah (Hz) buat bedain tokoh
    y=x[int(p*16000):int(q*16000)];P=[]
    for i in range(0,len(y)-1024,400):
        w=y[i:i+1024];w=w-w.mean()
        if (w**2).mean()<2e-4:continue
        c=np.correlate(w,w,'full')[1023:];k=40+np.argmax(c[40:230])
        if c[k]>.45*c[0]:P.append(16000/k)
    return round(float(np.median(P))) if P else 0
for p,q in zip(a,b):
    if q-p>.08:print(f'{p:.2f} {q:.2f} {nada(p,q)}Hz',dengar(p,q),flush=True)

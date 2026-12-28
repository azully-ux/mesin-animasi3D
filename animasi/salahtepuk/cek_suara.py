import sherpa_onnx as S,subprocess,numpy as np,os,re,sys
D='/home/user/animasi/alat/asr/m/sherpa-onnx-whisper-small/'
g=lambda k:[D+f for f in os.listdir(D) if k in f and f.endswith('.onnx')]
e=sorted(g('encoder'),key=lambda f:'int8' not in f)[0];d=sorted(g('decoder'),key=lambda f:'int8' not in f)[0];t=[D+f for f in os.listdir(D) if 'tokens' in f][0]
r=S.OfflineRecognizer.from_whisper(encoder=e,decoder=d,tokens=t,language='id',num_threads=4)
F=sys.argv[1] if len(sys.argv)>1 else 'suara/N.wav'
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',F,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
o=subprocess.run(['ffmpeg','-hide_banner','-i',F,'-af','silencedetect=noise=-38dB:d=0.16','-f','null','-'],capture_output=True,text=True).stderr
a=[0.]+[float(q) for q in re.findall(r'silence_end: ([\d.]+)',o)];b=[float(q) for q in re.findall(r'silence_start: ([\d.]+)',o)]
def dengar(p,q):s=r.create_stream();s.accept_waveform(16000,np.r_[np.zeros(4000,np.float32),x[int(max(0,p-.05)*16000):int((q+.1)*16000)],np.zeros(8000,np.float32)]);r.decode_stream(s);return s.result.text
for p,q in zip(a,b):
    if q>p:print(round(p,2),round(q,2),dengar(p,q),flush=True)

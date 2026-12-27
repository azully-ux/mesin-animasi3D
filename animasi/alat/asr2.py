import sherpa_onnx as S,subprocess,numpy as np,glob
D='/home/user/animasi/alat/asr/m/sherpa-onnx-whisper-small/';import os
g=lambda k:[D+f for f in os.listdir(D) if k in f and f.endswith('.onnx')]
e=sorted(g('encoder'),key=lambda f:'int8' not in f)[0];d=sorted(g('decoder'),key=lambda f:'int8' not in f)[0];t=[D+f for f in os.listdir(D) if 'tokens' in f][0]
r=S.OfflineRecognizer.from_whisper(encoder=e,decoder=d,tokens=t,language='id',num_threads=4)
for f in sorted(glob.glob('/home/user/animasi/remote2/suara/*.wav')):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    o=''
    for a in range(0,len(x),16000*28):
        s=r.create_stream();s.accept_waveform(16000,x[a:a+16000*28]);r.decode_stream(s);o+=' || '+s.result.text
    print(f,o)

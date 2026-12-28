"""suara mesin sementara buat timing; ditimpa suara asli nanti"""
import json,re,sherpa_onnx as S,soundfile as sf,numpy as np,os,glob
D='/tmp/claude-0/s/669045501215/scratchpad/pip/vits-piper-id_ID-news_tts-medium/';src=open('gabung.py').read();a=src.index('TX=dict(');b=src.index('def suku(w)');exec(src[a:b])
_q=open('selaras.py').read();D_=D;import onnxruntime as ort;oj=json.load(open(D+'id_ID-news_tts-medium.onnx.json'));SR_=oj['audio']['sample_rate'];ID=oj['phoneme_id_map'];_ses=ort.InferenceSession(D+'id_ID-news_tts-medium.onnx');exec(_q[_q.index('def ucap'):_q.index('class T_')]);U=ucap;ucap_=lambda q:' '.join(U(re.sub('[,.?!]','',w))+''.join(c for c in w if c in ',.?!') for w in q.split())
def suara(q,sp):
    ids=ID['^']+ID['_']
    for c in ucap_(q.replace('...',',')):
        if c in ID:ids+=ID[c]+ID['_']
    return _ses.run(None,{'input':np.array([ids+ID['$']],np.int64),'input_lengths':np.array([len(ids)+len(ID['$'])],np.int64),'scales':np.array([.6,1/sp,.7],np.float32)})[0].ravel()
os.makedirs('kira',exist_ok=True);J={}
P=dict(N=1.0,K=1.12,M=1.45,R=1.30,T=1.75)
for k,v in TX.items():
    q=re.sub('[*!]([a-zA-Z])',r'\1',v).replace(' / ',' ');r=P[k[0]];y=suara(q,1.12/r*(1.12 if k[0] in 'MRT' else 1));sr=int(SR_*r);n=int(len(y)*48000/sr);y=np.interp(np.arange(n)*sr/48000,np.arange(len(y)),y);i=np.where(abs(y)>.02)[0];y=y[max(0,i[0]-400):i[-1]+2000];sf.write(f'kira/{k}.wav',y/abs(y).max()*.7,48000,subtype='PCM_16');J[k]=[os.path.abspath(f'kira/{k}.wav'),0,round(len(y)/48000,3)]
json.dump(J,open('suara_pakai.json','w'),indent=0);print({k:v[2] for k,v in J.items()})

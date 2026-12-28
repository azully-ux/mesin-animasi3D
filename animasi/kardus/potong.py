"""python3 potong.py : baca potong.json {kunci: [nama_suara, awal, akhir]} -> suara/potong/*.wav + suara_pakai.json"""
import soundfile as sf,numpy as np,json,os
H='/home/user/animasi/kardus/';P=json.load(open(H+'potong.json'));os.makedirs(H+'suara/potong',exist_ok=True);O={};W={}
for k,(n,a,b) in P.items():
    if n not in W:W[n]=sf.read(H+f'suara/{n}.wav')[0]
    x=W[n];y=x[max(0,int((a-.06)*48000)):int((b+.12)*48000)].copy();m=int(.02*48000);y[:m]*=np.linspace(0,1,m);p=H+f'suara/potong/{k}.wav';sf.write(p,np.concatenate([y,np.zeros(2400)]),48000,subtype='PCM_16');O[k]=[p,.06,round(.06+b-a,3)]
json.dump(O,open(H+'suara_pakai.json','w'),indent=0);print(len(O),round(sum(v[2]-v[1] for v in O.values()),1))

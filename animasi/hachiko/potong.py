import soundfile as sf,numpy as np,json,os
H='/home/user/animasi/hachiko/';P=dict(N1=('narator',.12,5.46),N2a=('narator',6.60,10.59),N2b=('narator',11.34,13.98),N3a=('narator',14.71,15.68),N3b=('narator',16.17,18.85),N4a=('narator',19.40,22.04),N4b=('narator',22.52,27.53),N5a=('narator',28.14,32.49),N5b=('narator',33.31,37.49),N5c=('narator',38.05,40.53),N5d=('narator',41.04,42.80),N6a=('narator',43.45,45.69),N6b=('narator',46.14,47.19),N6c=('narator',47.51,49.30),N7=('narator',49.85,55.82),N8a=('narator',56.41,60.03),N8b=('narator',60.36,61.72),N9a=('narator',62.14,65.08),N9b=('narator',65.46,67.80),P1=('profesor',.21,2.33),P2=('profesor',3.74,4.57),P3=('profesor',5.92,10.11))
os.makedirs(H+'suara/potong',exist_ok=True);O={};W={}
for k,(n,a,b) in P.items():
    if n not in W:W[n]=sf.read(H+f'suara/{n}.wav')[0]
    x=W[n];y=x[max(0,int((a-.06)*48000)):int((b+.12)*48000)].copy();m=int(.02*48000);y[:m]*=np.linspace(0,1,m);p=H+f'suara/potong/{k}.wav';sf.write(p,np.concatenate([y,np.zeros(2400)]),48000,subtype='PCM_16');O[k]=[p,.06,round(.06+b-a,3)]
json.dump(O,open(H+'suara_pakai.json','w'),indent=0);print(len(O),round(sum(v[2]-v[1] for v in O.values()),1))

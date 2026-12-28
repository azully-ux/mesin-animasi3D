import json,math
exec(open('urutan.py').read());json.dump(dict(JD=JD,mul={k:MUL[i] for i,(k,_) in enumerate(POT)},lama={k:MUL[i+1]-MUL[i] for i,(k,_) in enumerate(POT)}),open('waktu.json','w'))
N={k:int(math.ceil((MUL[i+1]-MUL[i])*24))+1 for i,(k,_) in enumerate(POT)};N.update(T1=48,T2=48,T3=48,T4=48,T5=48,T6=48);json.dump(N,open('jumlah.json','w'));print('total',MUL[-1],'gambar',sum(v for k,v in N.items() if k[0]=='S'))

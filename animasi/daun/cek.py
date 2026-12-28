"""python3 cek.py keluaran.png [SHOT...]: awal, tengah, akhir tiap potongan yang sudah dirender"""
import glob,re,sys
from PIL import Image,ImageDraw
d={}
for p in sorted(glob.glob('simpan/S*.png')):k,n=re.match(r'simpan/(S\d+)_(\d+)',p).groups();d.setdefault(k,[]).append(int(n))
K=sys.argv[2:] or list(d);L=[]
for k in K:
    v=d.get(k,[]);L+=[(k,v[int(q*(len(v)-1))]) for q in(0,.5,1)] if v else []
o=Image.new('RGB',(160*12,284*((len(L)+11)//12)))
for i,(k,n) in enumerate(L):m=Image.open(f'simpan/{k}_{n:04d}.png').convert('RGB').resize((160,284));ImageDraw.Draw(m).text((4,4),f'{k} {n}',fill=(255,0,0));o.paste(m,(160*(i%12),284*(i//12)))
o.save(sys.argv[1])

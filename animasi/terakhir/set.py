"""Main Terakhir. python3 set.py SHOT awal akhir folder"""
exec(open('/home/user/animasi/terakhir/mesin.py').read())
for _f in('kepala','bocil','dunia','gerak','adegan'):exec(compile(open(RT+_f+'.py').read(),_f,'exec'))
def LANG(a,b):return range(a,b)
if not S.camera:upd(0)
os.environ.setdefault('EV','.55')
_t=AKHIR.replace("C.transparent_max_bounces=6","C.transparent_max_bounces=14").replace("P=[h.o.matrix_world","P_b=[h.o.matrix_world").replace("P+=[c.matrix","P_b+=[c.matrix").replace("for p in P:","for p in P_b:").replace("C.denoiser='OPENIMAGEDENOISE'","C.denoiser='OPENIMAGEDENOISE';C.denoising_prefilter='ACCURATE';C.denoising_quality='BALANCED';C.use_light_tree=False").replace('AgX - Medium High Contrast','AgX - Punchy')
exec(compile("a,b=int(sys.argv[2]),int(sys.argv[3])\nif not S.camera"+_t,'akhir','exec'))

"""Latar hidup Part 1: dipakai sesudah kota.py"""
def _hil(*n):
    for o in bpy.data.objects:
        if o.name.split('.')[0] in n:o.location.z=-300
_cu=cucian;_wr=warung;_lp=labpintu
def cucian():
    _cu();kota()
    for o in bpy.data.objects:
        if o.name.split('.')[0]=='lgt':o.location.y=62
        if o.name.split('.')[0]=='lgt2':o.location.y=-62;o.scale.x*=3
def warung():_wr();_hil('tb');gang_hidup(0)
def labpintu():r=_lp();_hil('luar');gang_hidup(0);box('jl3',(0,6.3,-.04),(30,4.7,.1),mat('asp',(.05,.05,.055),.22),0);return r
HTM_=HT
HT=lambda:mat('htmk',(.02,.02,.022),.6)

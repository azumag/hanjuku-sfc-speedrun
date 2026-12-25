from lab import *
import glob,time
def poke(c,a,v): ctypes.memset(c._lib.retro_get_memory_data(2)+a,v,1)
def rd(c,a,n=1): return ctypes.string_at(c._lib.retro_get_memory_data(2)+a,n)
def month(c,data,k=0x40,idle=0,maxf=30000,shots=None,play=True):
    """月時計を 0x5400-k にし、月が変わるまで進めて、出たイベント番号の列を返す"""
    c.unserialize(data)
    for i in range(idle): c.set_buttons([]);c.run()
    t=0x5400-k;poke(c,0x1602,t&255);poke(c,0x1603,t>>8)
    m=rd(c,0x1606,2);ev=[];last=None;seen=None
    for i in range(maxf):
        c.set_buttons((['a'] if i%30<4 else ['b'] if 15<=i%30<19 else []) if play or ev else []);c.run()
        e=rd(c,0x8d0)[0];x=rd(c,0x948,2) if 0 else None
        n=rd(c,0x998)[0]
        if (e,n)!=last:
            last=(e,n);ev.append((i,'%02x'%e,n))
            seen=i
        if shots is not None and i%60==0: shots.append(grab(c))
        if rd(c,0x1606,2)!=m: return i,ev
    return None,ev

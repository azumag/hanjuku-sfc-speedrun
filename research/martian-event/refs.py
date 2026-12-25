"""WRAM アドレスを参照する命令を ROM から探す。usage: refs.py 1602 ..."""
from d65 import *
import sys
for t in sys.argv[1:]:
    v=int(t,16);b=v.to_bytes(2,'little');i=ROM.find(b);r=[]
    while i>=0:
        op=ROM[i-1];md=T[op].partition(' ')[2]
        if md in('a','a.x','a.y') and T[op][0]!='J': r.append('%06X %s'%(adr(i-1),T[op]))
        i=ROM.find(b,i+1)
    i=ROM.find(b+b'\x7e')
    while i>=0: 
        if 'al' in T[ROM[i-1]]: r.append('%06X %s LONG'%(adr(i-1),T[ROM[i-1]]))
        i=ROM.find(b+b'\x7e',i+1)
    print(t,len(r),r[:60])

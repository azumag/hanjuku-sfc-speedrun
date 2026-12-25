"""火星人イベントの再現: repro.py state 押すボタン 押すフレーム数 k。月末の瞬間だけを k で決め、あとは通常のゲーム処理に任せる"""
from ev import *
c=boot();c.unserialize(core_data(sys.argv[1]));bt=sys.argv[2];n0=int(sys.argv[3]);k0=int(sys.argv[4])
for i in range(400): c.set_buttons(['b'] if i<200 and i%30<4 else []);c.run()
poke(c,0x1604,7);raw=c.serialize()
for k in (k0-1,k0,k0+1):
    c.unserialize(raw);v=0x5400-20-2*k;poke(c,0x1602,v&255);poke(c,0x1603,v>>8);on=0;s=rd(c,0x166c)[0];ev=[];last=0;sh=[]
    for i in range(6000):
        c.set_buttons([bt] if i<n0 else ['a'] if on==2 and i%12<4 else []);c.run();n=rd(c,0x998)[0]
        if not on and n<9: on=1
        if on and n and n!=last: on=2;last=n;ev.append('%02x'%rd(c,0x8d0)[0])
        if k==k0 and i%60==0: sh.append(grab(c))
        if rd(c,0x1604)[0]!=7: break
    print('k',k,ev,'キャトルミュー',s,'→',rd(c,0x166c)[0])
    if k==k0: sheet(sh[:40],'repro.png',10)

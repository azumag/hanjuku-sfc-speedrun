"""小さな65816逆アセンブラ（LoROM）。usage: d65.py アドレス(16進) 命令数 [m x]"""
import os,sys
ROM=open(os.environ['HANJUKU_ROM'],'rb').read()
if len(ROM)%1024==512: ROM=ROM[512:]
def off(a): return ((a>>16&0x7f)<<15)|(a&0x7fff)
def adr(o): return (o>>15)<<16|0x8000|(o&0x7fff)
T='''BRK b,ORA (d.x),COP b,ORA s,TSB d,ORA d,ASL d,ORA [d],PHP,ORA #m,ASL A,PHD,TSB a,ORA a,ASL a,ORA al
BPL r,ORA (d).y,ORA (d),ORA (s).y,TRB d,ORA d.x,ASL d.x,ORA [d].y,CLC,ORA a.y,INC A,TCS,TRB a,ORA a.x,ASL a.x,ORA al.x
JSR a,AND (d.x),JSL al,AND s,BIT d,AND d,ROL d,AND [d],PLP,AND #m,ROL A,PLD,BIT a,AND a,ROL a,AND al
BMI r,AND (d).y,AND (d),AND (s).y,BIT d.x,AND d.x,ROL d.x,AND [d].y,SEC,AND a.y,DEC A,TSC,BIT a.x,AND a.x,ROL a.x,AND al.x
RTI,EOR (d.x),WDM b,EOR s,MVP mv,EOR d,LSR d,EOR [d],PHA,EOR #m,LSR A,PHK,JMP a,EOR a,LSR a,EOR al
BVC r,EOR (d).y,EOR (d),EOR (s).y,MVN mv,EOR d.x,LSR d.x,EOR [d].y,CLI,EOR a.y,PHY,TCD,JMP al,EOR a.x,LSR a.x,EOR al.x
RTS,ADC (d.x),PER rl,ADC s,STZ d,ADC d,ROR d,ADC [d],PLA,ADC #m,ROR A,RTL,JMP (a),ADC a,ROR a,ADC al
BVS r,ADC (d).y,ADC (d),ADC (s).y,STZ d.x,ADC d.x,ROR d.x,ADC [d].y,SEI,ADC a.y,PLY,TDC,JMP (a.x),ADC a.x,ROR a.x,ADC al.x
BRA r,STA (d.x),BRL rl,STA s,STY d,STA d,STX d,STA [d],DEY,BIT #m,TXA,PHB,STY a,STA a,STX a,STA al
BCC r,STA (d).y,STA (d),STA (s).y,STY d.x,STA d.x,STX d.y,STA [d].y,TYA,STA a.y,TXS,TXY,STZ a,STA a.x,STZ a.x,STA al.x
LDY #x,LDA (d.x),LDX #x,LDA s,LDY d,LDA d,LDX d,LDA [d],TAY,LDA #m,TAX,PLB,LDY a,LDA a,LDX a,LDA al
BCS r,LDA (d).y,LDA (d),LDA (s).y,LDY d.x,LDA d.x,LDX d.y,LDA [d].y,CLV,LDA a.y,TSX,TYX,LDY a.x,LDA a.x,LDX a.y,LDA al.x
CPY #x,CMP (d.x),REP b,CMP s,CPY d,CMP d,DEC d,CMP [d],INY,CMP #m,DEX,WAI,CPY a,CMP a,DEC a,CMP al
BNE r,CMP (d).y,CMP (d),CMP (s).y,PEI d,CMP d.x,DEC d.x,CMP [d].y,CLD,CMP a.y,PHX,STP,JML (a),CMP a.x,DEC a.x,CMP al.x
CPX #x,SBC (d.x),SEP b,SBC s,CPX d,SBC d,INC d,SBC [d],INX,SBC #m,NOP,XBA,CPX a,SBC a,INC a,SBC al
BEQ r,SBC (d).y,SBC (d),SBC (s).y,PEA a,SBC d.x,INC d.x,SBC [d].y,SED,SBC a.y,PLX,XCE,JSR (a.x),SBC a.x,INC a.x,SBC al.x'''.replace('\n',',').split(',')
assert len(T)==256
def one(a,m,x):
    o=off(a);b=ROM[o];n,_,md=T[b].partition(' ');k=md.replace('.x','').replace('.y','').strip('()[]')
    k=k.replace(')','').replace('(','').replace(']','').replace('[','')
    if md in('','A'): return 1,n+(' A' if md else ''),m,x
    L=2
    if md=='#m': L=2 if m else 3
    elif md=='#x': L=2 if x else 3
    elif k in('a','rl','mv'): L=3
    elif k=='al': L=4
    v=int.from_bytes(ROM[o+1:o+L],'little')
    if md=='r': s='%s $%04X'%(n,(a+2+(v^128)-128)&0xffff)
    elif md=='rl': s='%s $%04X'%(n,(a+3+(v^0x8000)-0x8000)&0xffff)
    elif md[0]=='#' or md=='b':
        s='%s #$%0*X'%(n,(L-1)*2,v)
        if n=='REP': m,x=(0 if v&32 else m),(0 if v&16 else x)
        if n=='SEP': m,x=(1 if v&32 else m),(1 if v&16 else x)
    else: s='%s %s'%(n,md.replace(k,'$%0*X'%((L-1)*2,v),1))
    return L,s,m,x
def dis(a,n,m=1,x=0):
    for _ in range(n):
        L,s,m2,x2=one(a,m,x);o=off(a);print('%06X %-9s %s'%(a,ROM[o:o+L].hex(),s));m,x=m2,x2;a+=L
if __name__=='__main__': dis(int(sys.argv[1],16),int(sys.argv[2]),*(int(v) for v in sys.argv[3:5]))

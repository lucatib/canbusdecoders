"""Decoding by elimination: each pass locks the parts that are certain and the degrees of freedom drop, down to zero.
Degrees of freedom = which of several identical parts does a job, which way round it is fitted, which MCU pin drives what.
Reads raise_fd10.json (everything seen), writes raise_fd10_finale.json (fitted parts only) and passate.json (the passes)."""
import json,math,collections,copy
d=json.load(open('raise_fd10.json',encoding='utf8'))
parts={p['ref']:p for p in d['parts'] if p.get('fitted')}
pins={f"{q['ref']}.{q['pin']}":q for q in d['pins'] if q['ref'] in parts}
par={}
def f(x):
    while par.setdefault(x,x)!=x: x=par[x]
    return x
conf=collections.defaultdict(float); misurati=set()
for c in d['connections']:
    par[f(c['a'])]=f(c['b']); v=1 if c['status']=='confirmed' else c['confidence']
    for e in(c['a'],c['b']):
        conf[e]=max(conf[e],v)
        if v==1: misurati.add(e)
net={k:f(k) for k in pins}
net['U2.6']=net['U2.8']                      # 4052 enable, active low: to ground per datasheet
ROOT={n:f(k) for n,k in dict(GND='J2.1',V5='J1.1',V12='D1.1',V8='U7.3',BIAS='U5.1').items()}
POWER={ROOT['V5'],ROOT['V12'],ROOT['V8'],ROOT['BIAS']}
side={r:p['side'] for r,p in parts.items()}
# --- MCU: functions to assign to the free pins
FUN={'REV':'R103.2','ILL':'R107.2','ACC':'R111.2','Q111 stage':'R130.1','radio RX':'Q119.3','radio TX':'R150.1','MUX S1':'R4.1','MUX S0':'R3.1',
 'ADC J2.15':'R171.1','ADC J2.19':'R172.1','ADC J2.9':'R163.1','ADC Q121':'R169.2',
 'Q112 stage':'R133.2','Q108 chain':'R126.2','8 V enable':'Q115.1','output J2.7':'R137.1'}
TESTER={'radio RX':13,'radio TX':14,'ADC J2.9':36}
RIF={'REV':27,'ILL':6,'ACC':7,'Q111 stage':28}    # VW-NC03: same on every pin measured so far
FOTO={'MUX S0':2,'MUX S1':3,'ADC Q121':33,'output J2.7':9}                 # tracks seen, or notes
usati={10,11,12,17,18,21,29,30,31,39,40,46}; vuoti={37,38}               # 37 and 38 go to empty places
liberi=[p for p in range(1,49) if p not in usati|vuoti]
VISTO={44:(14,45.3),45:(15,45.9),47:(24.5,42.2),13:(12.5,31.6),14:(12.5,32),34:(8.2,39.2),35:(8.5,39.7),36:(9,40.2)} # how far the track is visible
for v in FUN.values(): net[v]=net[v]     # the end on the part stays
fn={k:net[v] for k,v in FUN.items()}
for p in liberi: net[f'U1.{p}']=None
base={k:n for k,n in net.items()}
mem=collections.defaultdict(set)
for k,n in net.items():
    if n: mem[n].add(k)
def dist(a,b):
    (x,y),(u,v)=pins[a]['position_mm'],pins[b]['position_mm']
    return math.hypot(x-u,y-v)+(1.5 if side[a.split('.')[0]]!=side[b.split('.')[0]] else 0)
def lung(n):                                  # shortest copper of the net; ground is a plane
    if n is None or n==ROOT['GND']: return 0
    v=list(mem[n]); 
    if len(v)<2: return 0
    best={k:dist(v[0],k) for k in v[1:]}; t=0
    while best:
        k=min(best,key=best.get); t+=best.pop(k)
        for j in best: best[j]=min(best[j],dist(k,j))
    return t*(.4 if n in POWER else 1)
def metti(k,n):
    mem[net[k]].discard(k); net[k]=n; mem[n].add(k)
def prova(ch):                                # ch: [(pin, net)]; returns the change in length and undoes it
    old=[(k,net[k]) for k,_ in ch]; R={n for _,n in ch}|{n for _,n in old}
    a=sum(map(lung,R)); [metti(*c) for c in ch]; b=sum(map(lung,R)); [metti(*c) for c in old]
    return b-a
due=[r for r in parts if f'{r}.1' in pins and f'{r}.2' in pins and f'{r}.3' not in pins and r[0] in 'RC' and r!='C1']
def classe(r):
    m=parts[r].get('value') or parts[r].get('marking_raw') or ''
    return (r[0],m if r[0]=='R' and m else ('' if r[0]=='C' else r),parts[r].get('package'))
cl=collections.defaultdict(list)
for r in due: cl[classe(r)].append(r)
def mosse(r,aperti):
    a,b=net[r+'.1'],net[r+'.2']; yield 'reverse',[(r+'.1',b),(r+'.2',a)]
    for s in cl[classe(r)]:
        if s==r or s not in aperti: continue
        x,y=net[s+'.1'],net[s+'.2']
        if {x,y}=={a,b}: continue
        for (p,q) in((x,y),(y,x)):
            for (u,v) in((a,b),(b,a)): yield s,[(r+'.1',p),(r+'.2',q),(s+'.1',u),(s+'.2',v)]
def ottimizza(aperti):
    n=0
    while True:
        m=min(((prova(ch),r,s,ch) for r in aperti for s,ch in mosse(r,aperti)),key=lambda t:t[0],default=(0,))
        if m[0]>-.05: return n
        [metti(*c) for c in m[3]]; n+=1; cambi.append((m[1],m[2],round(-m[0],1)))
def bit(aperti,fun,lib):
    t=sum(math.lgamma(k+1)/math.log(2)+k for k in(sum(r in aperti for r in v) for v in cl.values()))
    return t+sum(math.log2(len(lib)-i) for i in range(len(fun)))
aperti=set(due); fun=set(FUN); lib=set(liberi); cambi=[]; diario=[]; passo={}; mcu={}
def chiudi(refs,nome,n):
    refs=[r for r in refs if r in aperti]
    for r in refs: aperti.discard(r); passo[r]=n
    return refs
def segna(n,nome,refs,fz=()): diario.append(dict(passata=n,nome=nome,bloccati=len(refs),piedini_mcu=len(fz),liberi=len(aperti)+len(fun),bit=round(bit(aperti,fun,lib)),pezzi=sorted(refs)+list(fz)))
def dai(k,p,n): mcu[k]=(p,n); fun.discard(k); lib.discard(p); metti(f'U1.{p}',fn[k]) if net[f'U1.{p}'] else (net.__setitem__(f'U1.{p}',fn[k]),mem[fn[k]].add(f'U1.{p}'))
diario.append(dict(passata=0,nome='start, fitted parts only',bloccati=0,piedini_mcu=0,liberi=len(aperti)+len(fun),bit=round(bit(aperti,fun,lib)),pezzi=[]))
# check of the method on known parts: would distance alone put them back in place?
noti={r for r in due if min(conf[r+'.1'],conf[r+'.2'])>=.4 and max(conf[r+'.1'],conf[r+'.2'])>=.5}
prove=[(r,min((prova(ch) for _,ch in mosse(r,noti)),default=9)) for r in noti]; giusti=sum(m>=-.05 for _,m in prove)
E1='multimeter and followed tracks'
for k,p in TESTER.items(): dai(k,p,1)
segna(1,E1,chiudi([r for r in due if max(conf[r+'.1'],conf[r+'.2'])>=.8],E1,1),list(TESTER))
E2='vital MCU pins: LDO, reset, 5 V, ground'
segna(2,E2,chiudi(['C109','C120','R175','C107','C110','C112','C113'],E2,2))
E3='supplies, CAN bus and multiplexer'
for k in('MUX S0','MUX S1'): dai(k,FOTO[k],3)
segna(3,E3,chiudi(['R174','C105','C201','R5','C116','C121','C119','R1','R2','C104','R161','R3','R4','R173','R182','R183','R169'],E3,3),['MUX S0','MUX S1'])
RX=['R149','R150','R940','R168','R171','R172','R138','R139','R145','R146','R147','R148','R151','R152','R153']       # serial line, analogue inputs and the 100 ohm parts at J2; receive stage shaped like the VW-NC03
E4='identical REV, ILL, ACC stages and reference board'
for k,p in RIF.items(): dai(k,p,4)
segna(4,E4,chiudi([f'R{i}' for i in(*range(101,113),*range(154,158))]+['C101','C102','C103','R115']+RX,E4,4),list(RIF))
E5='analogue inputs: ADC pins only'
def assegna(F,L):                             # exact minimum, dynamic programming over the pins
    F=list(F); L=list(L)
    def cst(k,p):
        t=[q for q in mem[fn[k]] if not q.startswith('U1.')]
        x,y=VISTO.get(p,pins[f'U1.{p}']['position_mm'])
        return min(math.hypot(x-pins[q]['position_mm'][0],y-pins[q]['position_mm'][1]) for q in t)-(15 if FOTO.get(k)==p else 0)
    def solve(viet=None):
        S={0:(0,())}
        for p in L:
            N=dict(S)
            for m,(c,w) in S.items():
                for i,k in enumerate(F):
                    if m>>i&1 or (k,p)==viet: continue
                    z=(c+cst(k,p),w+((k,p),)); j=m|1<<i
                    if j not in N or z[0]<N[j][0]: N[j]=z
            S=N
        return S[(1<<len(F))-1]
    c,w=solve(); out={}
    for k,p in w:
        c2,w2=solve((k,p)); out[k]=(p,round(c2-c,1),dict(w2)[k])
    return out
# --- brute force: swaps and reversals among the parts left; each round locks those with margin
margine={}; alt={}
A=assegna([k for k in FUN if k.startswith('ADC') and k in fun],[p for p in range(32,37) if p in lib])
n0=ottimizza(aperti)
for k,(p,m,a) in A.items(): dai(k,p,5); margine[k]=m; alt[k]=a
segna(5,E5,[],list(A))
for n,soglia in((6,6),(7,3),(8,1)):
    B=assegna(fun,lib) if fun else {}
    nuovi=[]
    for r in sorted(aperti):
        m=min((prova(ch),s) for s,ch in mosse(r,aperti)); 
        if m[0]>=soglia: nuovi.append(r); margine[r]=round(m[0],1); alt[r]=m[1]
    fz=[k for k,(p,m,a) in B.items() if m>=soglia]
    for k in fz: dai(k,B[k][0],n); margine[k]=B[k][1]; alt[k]=B[k][2]
    chiudi(nuovi,'',n); ottimizza(aperti); segna(n,f'brute force, margin of at least {soglia} mm',nuovi,fz)
B=assegna(fun,lib) if fun else {}
for k,(p,m,a) in B.items(): dai(k,p,9); margine[k]=m; alt[k]=a
nuovi=sorted(aperti)
for r in nuovi: m=min((prova(ch),s) for s,ch in mosse(r,aperti)); margine[r]=round(m[0],1); alt[r]=m[1]
chiudi(nuovi,'',9); segna(9,'final choice (guessed)',nuovi,list(B)); assert not aperti and not fun
# --- checks
for r in due: assert net[r+'.1']!=net[r+'.2'],r
FC={1:.85,2:.6,3:.55,4:.5,5:.35,6:.4,7:.3,8:.25,9:.15}
mis=[c for c in d['connections'] if c['status']=='confirmed' or 'evidence' in c]; mis=[c for c in mis if c['a'].split('.')[0] in parts and c['b'].split('.')[0] in parts]
# the SWD holes are not a part: two readings on one hole count as continuity between the two pins
for b in('U3.3','R162.1'): mis.append(dict(a='U1.11',b=b,source='continuity',status='confirmed'))
for c in mis: assert net[c['a']]==net[c['b']],c
par.clear(); C=[]
for c in mis: C.append(c); par[f(c['a'])]=f(c['b'])
def cf(k):
    r=k.split('.')[0]
    if r in RX: return conf[k] or .15           # locked in place, but the nets are still guesses
    if r in passo: return FC[passo[r]]
    if r=='U1':
        for k2,(p,n) in mcu.items():
            if k==f'U1.{p}': return FC[n]
    return min(.8,conf[k] or .3)
for n in sorted(mem,key=str):
    v=sorted(mem[n]); 
    if n is None or len(v)<2: continue
    dentro=[v[0]]; fuori=v[1:]                # shortest tree, not a star
    while fuori:
        _,a,b=min((dist(a,b),a,b) for a in dentro for b in fuori); fuori.remove(b); dentro.append(b)
        if f(a)!=f(b): par[f(a)]=f(b); C.append(dict(a=a,b=b,source='photo',status='hypothesis',confidence=min(cf(a),cf(b))))
out=copy.deepcopy(d); out['parts']=list(copy.deepcopy(list(parts.values()))); out['pins']=[copy.deepcopy(q) for q in pins.values()]; out['connections']=C
nomi={'J2.1':'GND','J2.2':'12V_IN','D1.1':'12V','U1.11':'5V','U7.3':'8V','U5.1':'VBIAS','J2.3':'CANH','J2.4':'CANL','U3.4':'CAN_RX','U3.1':'CAN_TX','U3.8':'CAN_STB','U1.29':'SWDIO','U1.30':'SWCLK','U1.46':'nRESET','U1.10':'LDO_CAP','J2.8':'REV_OUT','J2.10':'ILL_OUT','J2.6':'ACC_OUT','U7.1':'12V_SW','U2.9':'MUX_S1','U2.10':'MUX_S0'}
for q in out['pins']: q['net']=nomi.get(f"{q['ref']}.{q['pin']}")
for r,dx in dict(C103=.12,R157=.1,R148=-.12,C1=.05).items():       # standard footprints too close: shift below the photo error
    for q in [p for p in out['parts'] if p['ref']==r]+[q for q in out['pins'] if q['ref']==r]: q['position_mm'][0]=round(q['position_mm'][0]+dx,3)
json.dump(out,open('raise_fd10_finale.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
EN=dict(diario="passes",passata="pass",nome="name",bloccati="locked_parts",piedini_mcu="locked_mcu_pins",liberi="open_choices",bit="bits",pezzi="parts",piedino="pin",margine_mm="margin_mm",alternativa="alternative",scambi="swaps")
def en(x): return {EN.get(a,a):en(b) for a,b in x.items()} if isinstance(x,dict) else [en(b) for b in x] if isinstance(x,(list,tuple)) else x
json.dump(en(dict(diario=diario,mcu={k:dict(piedino=p,passata=n,margine_mm=margine.get(k),alternativa=alt.get(k)) for k,(p,n) in mcu.items()},scambi=cambi,pezzi={r:dict(passata=passo[r],margine_mm=margine.get(r),alternativa=alt.get(r)) for r in due})),open('passate.json','w',encoding='utf8'),indent=1,ensure_ascii=False)
print(f'method on known parts: {giusti}/{len(noti)} in the right place'); print('wrong',[(r,round(m,1)) for r,m in prove if m<-.05])
for x in diario: print(x['passata'],x['nome'],'| parts',x['bloccati'],'| MCU',x['piedini_mcu'],'| open',x['liberi'],'| bits',x['bit'])
print(len(cambi),'swaps',cambi); print({k:(p,n,margine.get(k),alt.get(k)) for k,(p,n) in mcu.items()})
print('single',[v for n,s in mem.items() if n and len(s)==1 for v in s],'free MCU pins',sorted(lib)); print(len(C),'connections')

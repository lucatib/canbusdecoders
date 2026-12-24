"""Builds the nets of the RZ-FD10. Levels: T = multimeter, F = photo/notes (tracks seen), I = guess from topology.
Suffixes on two-pin parts, as seen on their face: < left, > right, ^ top, _ bottom."""
import json,re
F='raise_fd10.json'; d=json.load(open(F,encoding='utf8'))
side={p['ref']:p['side'] for p in d['parts']}
if 'R103' not in side:  # third stage like the other two: its 10k would sit under the buzzer
    d['parts'].append(dict(ref='R103',package='0603',side='front',position_mm=[8.9,28.0],fitted=True,rotation=0,marking_raw='',function='REV'))
    for n,x in(('1',8.08),('2',9.72)): d['pins'].append(dict(ref='R103',pin=n,name='',net=None,position_mm=[x,28.0],size_mm=[.8,.95]))
    side['R103']='front'
for p in d['parts']:
    if p['ref']=='J1': p['fitted']=False       # empty SWD holes
    # C1:      # chamfer on the right, black segment (-) on the left
for q in d['pins']:
    if q['ref']=='C1': q['position_mm'][0]={'1':2.58,'2':-2.58}[q['pin']]+next(p['position_mm'][0] for p in d['parts'] if p['ref']=='C1')
# footprints corrected after the DRC: two empty rotated SO-8, short diodes, tiny shifts
pk={'D3':'Diode_SMD:D_MiniMELF','D1':'Diode_SMD:D_SMA','D5':'Diode_SMD:D_SMA'}
for p in d['parts']: p['package']=pk.get(p['ref'],p['package'])
b2f=lambda x,y:[round(39.42-x,2),round(y+.13,2)]
so8={'U957':[(10.8+1.27*i,23.0) for i in range(4)]+[(14.61-1.27*i,17.6) for i in range(4)],
     'U995':[(12.0,49.45-1.27*i) for i in range(4)]+[(6.7,45.64+1.27*i) for i in range(4)]}
for q in d['pins']:
    if q['ref'] in so8: q['position_mm']=b2f(*so8[q['ref']][int(q['pin'])-1]); q['size_mm']=[.6,1.95] if q['ref']=='U957' else [1.95,.6]
at={'C1':(34.25,20.9),'R174':(38.3,35.1),'R145':(2.7,1.7),'C127':(12.0,58.3)}
for p in d['parts']:
    if p['ref'] in at:
        dx,dy=(round(n-o,3) for n,o in zip(at[p['ref']],p['position_mm'])); p['position_mm']=list(at[p['ref']])
        for q in d['pins']:
            if q['ref']==p['ref']: q['position_mm']=[round(q['position_mm'][0]+dx,3),round(q['position_mm'][1]+dy,3)]
for q in d['pins']:                            # D3: anode at the bottom, measured; pin 1 is the cathode
    if q['ref']=='D3': q['position_mm']=[22.2,{'1':9.96,'2':14.64}[q['pin']]]
pos={}
for q in d['pins']: pos.setdefault(q['ref'],{})[q['pin']]=q['position_mm']
def res(t):
    m=re.match(r'(\w+)([<>^_])$',t) if not '.' in t else None
    if not m: r,p=t.split('.'); assert p in pos[r],t; return t
    r,s=m.groups(); L=[(x if side[r]=='front' else -x,y,p) for p,(x,y) in pos[r].items()]; assert len(L)==2,t
    return r+'.'+{'<':min(L),'>':max(L),'^':min(L,key=lambda a:a[1]),'_':max(L,key=lambda a:a[1])}[s][2]
C=[]; seen=set()
def add(net,lev,conf,why=''):
    v=[res(t) for t in net.split()]
    for b in v[1:]:
        k=frozenset((v[0],b))
        if k in seen: continue
        seen.add(k); c=dict(a=v[0],b=b,source='continuity' if lev=='T' else 'photo',status='confirmed' if lev=='T' else 'hypothesis')
        if lev!='T': c['confidence']=conf
        C.append(c)
T=lambda n:add(n,'T',1); P=lambda n,c=.6:add(n,'F',c); I=lambda n,c=.25:add(n,'I',c)
# --- measured
for n in ('J1.1 U1.11','J1.2 U1.29','J1.3 U1.31','J1.4 U1.30','J1.5 U1.46','U1.17 U3.4','U1.18 U3.1','J2.3 U3.7','J2.4 U3.6','J1.1 U3.3','U1.21 U3.8',
          'Q119.3 U1.13','J2.9 R164>','R164< R162> R163>','J1.1 R162<','R163< U1.36','J2.6 Q105.3','J2.8 Q101.3','J2.10 Q103.3',
          'Q108.3 D3.2','D3.1 R159>','R159< R158<','J2.1 R158>','J2.7 R165>','R165< Q120.3'): T(n)
G='J2.1 '
# --- grounds
P(G+'J1.3 U3.2 U1.12 U6.1 U2.8 U4.4 U5.4 U7.2',.6)
P(G+'Q102.2 Q104.2 Q106.2 R104> R108> R112> R154< R156< R157<',.45)
P(G+'C1.2 D5.2 D2.2 C107> C105> C110< C120< C113< C112<',.4)
I(G+'Q111.2 Q112.2 Q109.2 Q110.2 Q113.2 Q114.2 Q115.2 Q121.2',.35)
I(G+'BZ1.2 C104^ C111< C114_ C115_ C108> C109< C116< C121< C119_ D117.2 D118.2 R160> U2.7 C201>',.25); P(G+'R174_',.6)  # R174: its track runs into the ground copper of U2 pins 6-8
I(G+'R129< R134_ R125< R136< R138< R140< R147< R167_ R188_ R189_ R193_ R194_ R201< R203_ R184_ R185_ J3.11',.2)
# --- supply
P('J2.2 D1.2 D5.1 D2.1',.55); P('D1.1 C1.1 R5<',.55); P('D1.1 Q101.2 Q103.2 Q105.2 R102> R106> R110>',.45)
P('R5> U6.2 C105<',.55); P('U6.3 J1.1 C201< C110>',.45); P('J1.1 C113>',.8); P('J1.1 C112> U1.39 U1.40 C107<',.45); P('J1.1 R175<',.6); P('U1.10 C109>',.8)  # LDO_CAP, 1 uF required by the datasheet
P('Q116.3 U7.1',.85); P('U7.3 U4.8',.6); P('U7.3 U5.8 U2.16 C116> C121> C119^',.35)
I('D1.1 Q116.2 R142<',.35); I('Q116.1 R142> R141>',.3); I('Q115.3 R141<',.35); I('Q115.1 R140> U1.8',.2)
# --- CAN
P('U3.7 R1>',.6); P('U3.6 R2>',.6); P('R1< R2< C104_',.4); I('U3.5 R161_',.35); I('J1.1 R161^',.25)
# --- reset and mux
P('J1.5 C120> R175>',.6)
P('U1.2 R3<',.4); P('U1.3 R4<',.4); P('U2.10 R3>',.45); P('U2.9 R4>',.84)
P('U2.3 R182^',.84); P('U2.13 R183^',.7)
# --- 12 V outputs: three identical stages
def stadio(q,c,rgs,rgc,n,rb,rbe,rl,gpio):
    P(f'Q{q}.3 C{c}> R{rl}>',.5); P(f'Q{q}.1 C{c}< R{rgs}< R{rgc}<',.5); P(f'Q{n}.3 R{rgc}>',.6)
    P(f'Q{n}.1 R{rbe}< R{rb}<',.5); I(f'R{rb}> U1.{gpio}',.2)
stadio(101,101,102,101,102,103,104,154,27); stadio(103,102,106,105,104,107,108,156,6); stadio(105,103,110,109,106,111,112,157,7)
P('R155> J2.5',.6)  # jumper measured on J2.5, its other side is unknown: not Q103, which drives J2.10
# --- open-collector stages: neither one reaches J2.7, the far ends of R131 and R132 are unknown
I('Q111.3 R131<',.45); I('Q111.1 R129> R130<',.4); I('R130> U1.28',.2)
I('Q112.3 R132>',.35); I('Q112.1 R134^ R133^',.35); I('R133_ U1.1',.15)
# --- fourth stage: Q109 -> Q110 -> Q108
P('Q110.3 R117>',.5); I('Q108.1 R117< R116<',.35); I('D1.1 Q108.2 R116>',.3)  # then D3, R159 and R158 to ground, measured
I('Q109.3 R127> R128<',.35); I('Q110.1 R127<',.35); I('R128> J1.1',.2); I('Q109.1 R125> R126>',.35); I('R126< U1.4',.15)
# --- serial
P('Q114.3 R115<',.8); I('Q107.1 R115> R114<',.35); I('Q107.2 R114> J1.1 R113>',.25); I('Q107.1 R113<',.2)
I('Q107.3 R160<',.35); I('Q114.1 R138> R139<',.35)  # Q107 and Q114 are not on the serial line, their purpose is unknown
I('J2.16 R150> D118.1',.3); I('R150< U1.14',.3)   # measured 100 ohm from J2.16 to MCU 14; which resistor is a guess
# receive: shaped like the VW-NC03, with the emitter on the input, so it does not invert and works from a 3.3 V radio. R152 (22k) has no known place.
P('R148< R153<',.5)                             # track followed by eye, hidden for a moment by the ring of the hole
I('J2.13 R145>',.6); I('R145< Q119.2',.6); I('Q119.2 D117.1 R146<',.2); I('R146> R147> R151< R148>',.2); I('R151> Q119.1',.25); I('Q119.3 R153>',.25)
# --- analogue inputs
I('J2.15 R149>',.2); I('R149< R171^',.2); I('R171_ C114^ U1.34',.2); I('J2.19 R940^',.2); I('R940_ R172^',.2); I('R172_ C115^ U1.35',.2)
I('U1.36 C108<',.2)  # J2.9: measured above. J2.11: no connection found
I('R168^ Q121.1 R167^',.3); P('U1.33 R169^',.45); I('R169_ Q121.3 R166> R170<',.2); I('R166< J1.1',.2); I('R170> C111>',.35)
# --- J2.7 output: Q113 drives Q120, whose collector reaches the connector through R165. The buzzer driver is unknown
I('U1.5 R137>',.15); I('R137< Q113.1 R136>',.3); I('Q113.3 R135<',.25); I('R135> Q120.1',.2); I('Q120.2 D1.1',.2)
# --- audio: bias at half of 8 V, three differential stages, multiplexer
P('U2.9 R173_',.8); I('J1.1 R173^',.2); B='U5.1 '; I(B+'U5.2 R121< R198_ R179> R123^ R124_ R176^ R177^ R143^ R144^',.2)
def diff(op,out,neg,pos_,rf,rin,rip,rb,cn,cp,jn,jp,r):
    I(f'{op}.{out} {rf[0]}',.3); I(f'{op}.{neg} {rf[1]} {rin[1]}',.4); I(f'{op}.{pos_} {rip[1]} {rb}',.4)
    I(f'{rin[0]} {cn[1]}',.4); I(f'{rip[0]} {cp[1]}',.4); I(f'{cn[0]} {r[0][1]} {r[2][0]}',.25); I(f'{cp[0]} {r[1][1]} {r[3][0]}',.25)
    I(f'{jn} {r[0][0]} {r[4][0]}',.2); I(f'{jp} {r[1][0]} {r[4][1]}',.2)
diff('U4',1,2,3,('R118<','R118>'),('R119<','R119>'),('R120<','R120>'),'R121>',('C124<','C124>'),('C125<','C125>'),'J3.1','J3.2',[('R186_','R186^'),('R187_','R187^'),('R188^',),('R189^',),('R190<','R190>')])
diff('U4',7,6,5,('R122>','R122<'),('R196<','R196>'),('R197<','R197>'),'R198^',('C126<','C126>'),('C127<','C127>'),'J3.3','J3.4',[('R191_','R191^'),('R192_','R192^'),('R193^',),('R194^',),('R195<','R195>')])
diff('U5',7,6,5,('R178>','R178<'),('R180_','R180^'),('R181_','R181^'),'R179<',('C128<','C128>'),('C129<','C129>'),'J3.8','J3.5',[('R199<','R199>'),('R200>','R200<'),('R201>',),('R203^',),('R202<','R202>')])
I('U4.1 C130<',.2); I('C130> U2.1 R123_',.2); I('U4.7 C131<',.3); I('C131> U2.12 R124^',.2)
I('U5.7 C122_ C123_',.25); I('C122^ U2.5 R176_',.25); I('C123^ U2.14 R177_',.25); I('U2.4 R143_',.2); I('U2.11 R144_',.2); I('U2.4 U2.2',.1); I('U2.11 U2.15',.1)
I('R182_ R184^ J3.10',.25); I('R183_ R185^ J3.12',.25)
# pin names
N={'U3':'TXD GND VCC RXD NC CANL CANH STB','U4':'OUT1 IN1- IN1+ VEE IN2+ IN2- OUT2 VCC','U5':'OUT1 IN1- IN1+ VEE IN2+ IN2- OUT2 VCC','U2':'B0 B2 B B3 B1 nE VEE GND S1 S0 A3 A0 A A1 A2 VCC','U6':'GND IN OUT','U7':'IN GND OUT'}
nm={(r,str(i+1)):x for r,s in N.items() for i,x in enumerate(s.split())}
nm.update({('U1',k):v for k,v in {'10':'LDO_CAP','11':'VDD','12':'VSS','13':'UART0_RXD','14':'UART0_TXD','17':'CAN0_RXD','18':'CAN0_TXD','21':'PC3','29':'SWDIO','30':'SWCLK','31':'AVSS','40':'AVDD','44':'PF0_XT1_OUT','45':'PF1_XT1_IN','46':'nRESET'}.items()})
for q in d['pins']:
    if (q['ref'],q['pin']) in nm: q['name']=nm[q['ref'],q['pin']]
NET={'J2.1':'GND','J2.2':'12V_IN','D1.1':'12V','J1.1':'5V','U7.3':'8V','U5.1':'VBIAS','J2.3':'CANH','J2.4':'CANL','U3.4':'CAN_RX','U3.1':'CAN_TX','U3.8':'CAN_STB',
 'J1.2':'SWDIO','J1.4':'SWCLK','J1.5':'nRESET','U1.10':'LDO_CAP','J2.8':'REV_OUT','J2.10':'ILL_OUT','J2.6':'ACC_OUT','U7.1':'12V_SW','U2.9':'MUX_S1','U2.10':'MUX_S0'}
for q in d['pins']: q['net']=NET.get(q['ref']+'.'+q['pin'])
V={'101':'100','102':'1k','103':'10k','104':'100k','202':'2k','223':'22k','224':'220k','332':'3k3','472':'4k7','473':'47k','680':'68','5R1':'5R1','0':'0'}
old={frozenset((c['a'],c['b'])):c for c in d['connections'] if 'evidence' in c}
C=[old.pop(frozenset((c['a'],c['b'])),c) for c in C]+list(old.values())
d['connections']=C; json.dump(d,open(F,'w',encoding='utf8'),indent=1,ensure_ascii=False)
used={e.split('.')[0] for c in C for e in(c['a'],c['b'])}
print(len(C),'connections; fitted without connections:',[p['ref'] for p in d['parts'] if p.get('fitted') and p['ref'] not in used])
half=[(r,p) for r,v in pos.items() if len(v)==2 and r in used for p in v if f'{r}.{p}' not in {e for c in C for e in(c['a'],c['b'])}]; print('free pins:',half)
# shorts between the two ends of one part
par={}
def f(x):
    while par.setdefault(x,x)!=x: x=par[x]
    return x
for c in C: par[f(c['a'])]=f(c['b'])
print('shorts:',[r for r,v in pos.items() if len(v)==2 and r in used and f(r+'.1')==f(r+'.2')], 'SWD/12V/GND/5V/8V distinct:',len({f(x) for x in('J2.1','J2.2','D1.1','J1.1','U7.3','U5.1')}))

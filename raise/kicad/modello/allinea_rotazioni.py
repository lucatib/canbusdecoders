"""Confronta le piazzole della scheda generata con i piedini del modello e corregge la rotazione nel modello.
Uso: python allinea_rotazioni.py scheda.kicad_pcb   (poi rigenerare; ripetere finche' dice 0)"""
import json,re,math,sys
F='raise_fd10.json'; d=json.load(open(F,encoding='utf8')); t=open(sys.argv[1],encoding='utf8').read()
M={(q['ref'],q['pin']):q['position_mm'] for q in d['pins']}; P={p['ref']:p for p in d['parts']}; n=0; big=[]
for b in re.split(r'\n\t\(footprint ',t)[1:]:
    r=re.search(r'"Reference" "(\w+)"',b)[1]; m=re.search(r'\n\t\t\(at ([-\d.]+) ([-\d.]+)(?: ([-\d.]+))?\)',b); X,Y,A=float(m[1])-50,float(m[2])-50,float(m[3] or 0)
    pads=[(p[1],float(p[2]),float(p[3])) for p in re.finditer(r'\(pad "(\w+)" \w+ \w+\s+\(at ([-\d.]+) ([-\d.]+)',b) if (r,p[1]) in M]
    if not pads: continue
    def err(k):
        a=math.radians(A+k); return sum(math.hypot(X+x*math.cos(a)+y*math.sin(a)-M[r,p][0],Y-x*math.sin(a)+y*math.cos(a)-M[r,p][1]) for p,x,y in pads)/len(pads)
    e={k:err(k) for k in(0,90,180,270)}; k=min(e,key=e.get)
    if e[0]-e[k]>.3:
        back=P[r]['side']=='back'; P[r]['rotation']=((P[r].get('rotation') or 0)+(-k if back else k))%360; n+=1
    if e[k]>1.3: big.append((r,round(e[k],1)))
json.dump(d,open(F,'w',encoding='utf8'),indent=1,ensure_ascii=False); print('rotazioni corrette:',n,'| ancora lontani:',big)

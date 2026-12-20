from pathlib import Path
p=Path('C:/Workspace/canbusdecoders/raise')
d=p/'kicad/raise_fd10'
import re
f=d/'raise_fd10.kicad_sch'
s=f.read_text(encoding='utf8')
def blocks(s,depth):
 return re.findall(r'(?ms)^'+'\t'*depth+r'\([^\n]+?\n.*?^'+'\t'*depth+r'\)$',s)
items=re.findall(r'(?ms)^\t\((?:wire|label|junction|symbol|sheet)\b.*?^\t\)$',s)

import uuid
def uid():return str(uuid.uuid4())
def lib(t,n,tab):
 return re.search(r'(?ms)^'+'\t'*tab+r'\(symbol "'+re.escape(n)+r'".*?^'+'\t'*tab+r'\)',t)[0]
def update(t,tab,name):
 old=lib(t,name,tab)
 g=lib(s,'Regulator_Linear:L7808',2)
 g=g[g.index('(symbol "L7808_0_1"'):].replace('L7808','LDO_3201-50')
 g=re.sub(r'\(number "([12])"',lambda m:'(number "'+str(3-int(m[1]))+'"',g)
 return t.replace(old,old.replace('(offset 1.016)','(offset 0.254)')[:old.index('(symbol "LDO_3201-50_0_1"')]+g)
assert 'LDO_IN?' in s and 'C201' not in s
l=d/'raise_fd10.kicad_sym'
ls=update(l.read_text(encoding='utf8'),1,'LDO_3201-50')
t=update(s,2,'raise_fd10:LDO_3201-50')
def sym(r):return next(b for b in items if '(property "Reference" "'+r+'"' in b)
def place(r,x,y,a,dx=0):
 b=sym(r)
 pts=iter([(x,y,a),(x+dx,y-6.35,0),(x+dx,y+8.89,0)])
 c=re.sub(r'\(at [^)]+\)',lambda m:'(at '+' '.join(str(round(i,3)) for i in next(pts))+')',b,count=3)
 return c
for b in items:
 pts=re.findall(r'\((?:xy|at) ([-.\d]+) ([-.\d]+)',b)
 if not pts or b.startswith(('\t(symbol','\t(sheet')):continue
 if any(92<=float(x)<229 and float(y)>=225 or float(x)<92 and float(y)>255 for x,y in pts):
  if '228.6 170.18' in b:continue
  t=t.replace(b,'')
def sub(r,b):
 global t
 t=t.replace(sym(r),b)
sub('D1',place('D1',111.76,243.84,180))
sub('R5',place('R5',154.94,243.84,90).replace('154.94 237.49 0','154.94 237.49 90').replace('154.94 252.57 0','154.94 252.57 90').replace('5.1 ?','5R1'))
sub('U6',place('U6',184.15,243.84,0,12.7).replace('"LDO_3201-50"','"3201-50 / 5V?"'))
def shift(b,dx,dy):
 return re.sub(r'\(at ([-.\d]+) ([-.\d]+)',lambda m:f'(at {round(float(m[1])+dx,3)} {round(float(m[2])+dy,3)}',b)
sub('D2',shift(sym('D2'),-2.54,0))
sub('C1',shift(sym('C1'),5.08,0))
sub('#PWR003',shift(sym('#PWR003'),5.08,0))
sub('#PWR004',shift(sym('#PWR004'),-2.54,0))
sub('#PWR002',shift(sym('#PWR007'),120.65,7.62).replace('#PWR007','#PWR002').replace(re.search(r'\(uuid "([^"]+)',sym('#PWR007'))[1],re.search(r'\(uuid "([^"]+)',sym('#PWR002'))[1]))
extra=[]
def wire(x,y,X,Y):extra.append(f'(wire(pts(xy {x} {y})(xy {X} {Y}))(stroke(width 0)(type default))(uuid "{uid()}"))')
def label(x,y,n):extra.append(f'(label "{n}"(at {x} {y} 0)(effects(font(size 1.27 1.27))(justify left bottom))(uuid "{uid()}"))')
for x,X in [(92.71,107.95),(115.57,132.08),(132.08,151.13),(158.75,176.53),(191.77,213.36),(213.36,228.6)]:wire(x,243.84,X,243.84)
wire(92.71,81.28,92.71,243.84)
for x in [92.71,132.08,213.36]:
 extra.append(f'(junction(at {x} 243.84)(diameter 0)(color 0 0 0 0)(uuid "{uid()}"))')
 wire(x,243.84,x,259.08 if x==213.36 else 260.35)
 wire(x,269.24 if x==213.36 else 267.97,x,273.05)
wire(184.15,251.46,184.15,254)
for x,n in [(93.98,'BATT_12V'),(116.84,'VIN_12V'),(160.02,'LDO_IN?'),(194.31,'VDD_5V')]:label(x,243.84,n)
def fresh(b):return re.sub(r'\(uuid "[^"]+"',lambda m:'(uuid "'+uid()+'"',b)
extra.append(fresh(shift(sym('#PWR003'),86.36,0).replace('#PWR003','#PWR008')))
a=(d/'ingressi.kicad_sch').read_text(encoding='utf8')
cap=a.split('(symbol "Foto:C"',1)[1].split(')(text "RZ-FD10',1)[0]
t=t.replace('(lib_symbols','(lib_symbols\n(symbol "Foto:C"'+cap+'\n',1)
root=re.search(r'\(uuid "([^"]+)',s)[1]
extra.append(f'(symbol(lib_id "Foto:C")(at 213.36 264.16 90)(unit 1)(in_bom no)(on_board no)(uuid "{uid()}")(property "Reference" "C201"(at 221 262 90)(effects(font(size 1.27 1.27))))(property "Value" "Cout ?"(at 221 266 90)(effects(font(size 1.27 1.27))))(pin "1"(uuid "{uid()}"))(pin "2"(uuid "{uid()}"))(instances(project "raise_fd10"(path "/{root}"(reference "C201")(unit 1)))))')
t=t.replace('205.74 251.46','256.54 251.46').replace('205.74 250.7','256.54 250.7').replace('205.74 267.46','256.54 267.46')
t=t.replace('(sheet_instances','\n'.join(extra)+'\n(sheet_instances')
(d/'powercheck.kicad_sch').write_text(t,encoding='utf8')
(d/'powercheck.kicad_sym').write_text(ls,encoding='utf8')
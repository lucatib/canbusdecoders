"""Riporta nello schema la revisione foto del 2026-12-20 (pin 6/8, valori, componenti mancanti).

Da eseguire una volta sola, dalla cartella kicad/raise_fd10. Si ferma se il terzo foglio esiste.
"""
import re, sys, uuid
from pathlib import Path

ROOT, ING, NEW = Path('raise_fd10.kicad_sch'), Path('ingressi.kicad_sch'), Path('componenti_foto.kicad_sch')
if NEW.exists():
    sys.exit('componenti_foto.kicad_sch esiste: aggiornamento già applicato')
m, t = ROOT.read_text('utf-8'), ING.read_text('utf-8')
U = lambda: str(uuid.uuid4())

def block(s, i):
    d, q = 0, False
    for j in range(i, len(s)):
        c = s[j]
        if c == '"' and s[j - 1] != '\\': q = not q
        if q: continue
        d += (c == '(') - (c == ')')
        if d == 0: return s[i:j + 1]

def once(s, a, b):
    assert s.count(a) == 1, (s.count(a), a)
    return s.replace(a, b)

def symbol(s, ref):
    return block(s, s.rfind('\n\t(symbol\n', 0, s.index(f'"Reference" "{ref}"')) + 2)

def glabel(name, x, y, just='left', ang=0, size=1.27):
    return (f'\t(global_label "{name}"\n\t\t(shape passive)\n\t\t(at {x} {y} {ang})\n\t\t(effects\n\t\t\t(font\n'
            f'\t\t\t\t(size {size} {size})\n\t\t\t)\n\t\t\t(justify {just})\n\t\t)\n\t\t(uuid "{U()}")\n\t)\n')

def text(s, x, y, size=1.5):
    return (f'\t(text "{s}"\n\t\t(exclude_from_sim no)\n\t\t(at {x} {y} 0)\n\t\t(effects\n\t\t\t(font\n'
            f'\t\t\t\t(size {size} {size})\n\t\t\t)\n\t\t\t(justify left bottom)\n\t\t)\n\t\t(uuid "{U()}")\n\t)\n')

def append(s, extra):  # dopo l'ultimo simbolo, prima della chiusura
    k = s.find('\n\t(sheet_instances')
    k = k + 1 if k > 0 else s.rstrip().rfind(')')
    return s[:k] + extra + s[k:]

# 1. Pin 6 e 8 del 20 poli: etichette globali, e collettori dei due stadi
for n in ('REV_OUT?', 'ACC_OUT?'):
    b = block(m, m.index(f'(label "{n}"'))
    x, y = re.search(r'\(at ([\d.]+) ([\d.]+)', b).groups()
    m = once(m, '\t' + b + '\n', glabel(n, x, y, size=0.9))
for n, x in (('REV_OUT?', 48), ('ACC_OUT?', 218)):
    for k in [k.start() for k in re.finditer(r'\(text "OUT \?"', t)]:
        b = block(t, k)
        if abs(float(re.search(r'\(at ([\d.]+)', b)[1]) - x) < 6:
            t = t.replace('\t' + b + '\n', ''); break
    else: raise SystemExit('testo OUT non trovato ' + n)
    t = append(t, glabel(n, x, 55))

# 2. Valori riletti
for ref, v in dict(R114='3k3', R123='220k', R124='220k', R143='220k', R144='220k', R131='0', R132='0').items():
    b = symbol(t, ref)
    t = once(t, b, re.sub(r'("Value" ")[^"]*', lambda k: k[1] + v, b, count=1))

# 3. Note
def note(s, start, new):
    k = s.index('(text "' + start); b = block(s, k)
    return s.replace(b, re.sub(r'\(text "(?:[^"\\]|\\.)*"', lambda _: f'(text "{new}"', b, count=1))
t = note(t, 'Verifica a scheda scollegata',
         'Da foto, non misurato: pin 8 (REV?) -> collettore Q101; pin 6 (ACC?) -> collettore Q105. Seguiti sul retro fino al via. Stadio centrale non assegnato.')
t = note(t, 'OUT e GPIO restano',
         'Misura: pin 8 - piedino singolo di Q101, pin 6 - piedino singolo di Q105. I nomi REV e ACC vengono dalla RZ-FD69. GPIO MCU ignoti.')

# 4. Terzo foglio: componenti non ancora nello schema (tipo, valore, x, y)
G = [
 ('TOP, angolo alto sinistro', [('R','100',225,90),('R','22k',225,170),('R','2k',225,325),('R','22k',225,400),('R','100',370,70),('R','100',370,140),('R','10k',370,210),('Q','2 terminali?',190,235),('Q','2 terminali?',390,280),('Q','?',365,410)]),
 ('TOP, sopra gli stadi a transistor', [('R','22k',530,460),('R','1k',530,525),('R','47k',525,605),('R','0',705,605),('R','47k',705,675),('R','47k',865,615),('R','100',1005,480),('R','1k',1005,545),('R','?',1005,615),('D','zener vetro?',1140,590)]),
 ('TOP, vicino a SIT1044 e LDO', [('C','C?',1530,520),('R','0',1540,655),('C','C?',1385,1215),('R','1k',1225,1235),('R','1k',1225,1310),('R','100',1385,1290),('C','C?',1225,1435),('C','C?',1225,1505),('C','C?',1855,1220)]),
 ('TOP, vicino al cicalino', [('R','100',345,910),('Q','1AM?',340,1145),('R','4k7',430,1900),('Q','1AM?',220,2040),('R','22k',345,2030),('R','10k',415,2030),('R','10k',480,2030),('R','100',200,2150),('C','C?',210,2230)]),
 ('TOP, a sinistra dello header SWD', [('C','C?',700,2020),('C','C?',700,2090),('R','10k',425,2190),('C','C?',490,2190),('R','10k',555,2190),('C','C?',625,2190),('C','C?',425,2340)]),
 ('TOP, vicino al TPW4052', [('C','C?',1750,1590),('C','C?',1890,1590),('R','22k',1850,1700),('R','22k',1915,1700),('C','C?',1615,1980),('R','47k',1325,2100),('C','C?',1325,2170)]),
 ('TOP audio, a destra del secondo 4558', [('C','C?',1480,2320),('R','220k',1600,2330),('R','220k',1680,2330),('C','C?',1605,2480),('C','C?',1685,2480),('R','22k',1640,2570),('R','22k',1640,2640),('R','10k',1605,2730),('R','10k',1680,2730),('R','10k',1770,2610),('R','10k',1835,2610),('R','220k',1770,2770),('R','220k',1835,2770)]),
 ('TOP audio, vicino al 16 poli, sinistra', [('C','C?',270,2460),('C','C?',270,2560),('R','4k7',140,2490),('R','4k7',180,2650),('R','4k7',255,2650),('R','4k7',325,2650),('R','4k7',290,2770),('R','4k7',430,2720),('R','4k7',500,2720),('R','4k7',430,2870),('R','4k7',500,2870),('R','4k7',465,2980)]),
 ('TOP audio, vicino al 16 poli, centro e destra', [('C','C?',620,2690),('C','C?',620,2790),('R','10k',780,2690),('R','10k',780,2790),('R','22k',890,2740),('R','4k7',1000,2700),('R','4k7',1140,2700),('R','4k7',1000,2790),('R','4k7',1140,2790),('R','4k7',1250,2750),('C','C?',1400,2720),('C','C?',1425,2810)]),
]
root_id = re.search(r'\(uuid "([^"]+)"', m)[1]; sheet_id = U()
tpl = {'R': symbol(t, 'R123'), 'C': symbol(t, 'C104'), 'Q': symbol(t, 'Q107')}; tpl['D'] = tpl['R']
cnt = {'R': 145, 'C': 106, 'Q': 117, 'D': 3}
body = text('RZ-FD10   /   Componenti visti nelle foto, non ancora collegati', 14, 20, 3)
body += text('Censimento del 2026-12-20 su foto/raise_fd10_fronte_raddrizzato.png. Campo Foto_xy = posizione in pixel. Nessuna rete assegnata.', 14, 26)
y = 34
for title, items in G:
    body += text(title, 14, y); y += 9
    for i, (kind, val, px, py) in enumerate(items):
        if i and i % 10 == 0: y += 12
        X, Y = 22 + 38 * (i % 10), y
        b = tpl[kind]; ox, oy = map(float, re.search(r'\(at ([\d.]+) ([\d.]+)', b).groups())
        b = re.sub(r'\(at ([\d.]+) ([\d.]+) 0\)', lambda k: f'(at {round(float(k[1])-ox+X,3):g} {round(float(k[2])-oy+Y,3):g} 0)', b)
        ref = f'{kind}{cnt[kind]}'; cnt[kind] += 1
        b = re.sub(r'("Reference" ")[^"]*', lambda k: k[1] + ref, b)
        b = re.sub(r'(\(reference ")[^"]*', lambda k: k[1] + ref, b)
        b = re.sub(r'("Value" ")[^"]*', lambda k: k[1] + val, b)
        b = re.sub(r'\(uuid "[^"]*"\)', lambda _: f'(uuid "{U()}")', b)
        b = re.sub(r'\(path "[^"]*"', f'(path "/{root_id}/{sheet_id}"', b)
        prop = (f'(property "Foto_xy" "TOP {px},{py}"\n\t\t\t(at {X} {Y} 0)\n\t\t\t(hide yes)\n\t\t\t(effects\n\t\t\t\t(font\n'
                '\t\t\t\t\t(size 1.27 1.27)\n\t\t\t\t)\n\t\t\t)\n\t\t)\n\t\t')
        k = b.index('(pin "1"'); body += '\t' + b[:k] + prop + b[k:] + '\n'
    y += 13
lib = block(t, t.index('(lib_symbols'))
NEW_TEXT = (f'(kicad_sch\n\t(version 20260306)\n\t(generator "eeschema")\n\t(generator_version "10.0")\n\t(uuid "{U()}")\n\t(paper "A3")\n'
            f'\t(title_block\n\t\t(title "Raise FD10 - componenti da foto")\n\t\t(rev "Foto 2")\n\t)\n\t{lib}\n{body})\n')
s = block(m, m.index('\n\t(sheet\n') + 2)
s2 = s.replace('e4c3a8f0-ae96-4119-9dc3-078add677687', sheet_id).replace('Ingressi e uscite - ipotesi', 'Componenti da foto - non collegati').replace('ingressi.kicad_sch', NEW.name).replace('(page "2")', '(page "3")')
s2 = re.sub(r'\(at 256\.54 ([\d.]+)', lambda k: f'(at 330.2 {float(k[1])-27.94:g}', s2)
m = append(m, '\t' + s2 + '\n')
NEW.write_text(NEW_TEXT, 'utf-8', newline='\n'); ING.write_text(t, 'utf-8', newline='\n'); ROOT.write_text(m, 'utf-8', newline='\n')
print('aggiunti', sum(len(g[1]) for g in G), 'componenti; y finale', y)

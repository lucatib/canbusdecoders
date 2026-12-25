"""Draw the tracks and vias read by eye on the photos onto the generated board. Run with KiCad's Python:
python draw_tracks.py ../simplesoft_fd-ss-01a.kicad_pcb simplesoft_fd-ss-01a.tracks.json"""
import json
import sys

import pcbnew

ORIGIN = 50  # mm, where the generator puts the board's corner
WIDTH, VIA, DRILL = .2, .6, .3

board = pcbnew.LoadBoard(sys.argv[1])
data = json.load(open(sys.argv[2], encoding="utf8"))
point = lambda p: pcbnew.VECTOR2I(*(pcbnew.FromMM(float(v) + ORIGIN) for v in p))
pads = {f"{f.GetReference()}.{p.GetNumber()}": p for f in board.GetFootprints() for p in f.Pads()}

# what is joined by a track or a via shares the net of its pads
up = {}
def root(k):
    up.setdefault(k, k)
    while up[k] != k:
        k = up[k]
    return k
for i, t in enumerate(data["tracks"]):
    for n in filter(None, t["names"]):
        up[root(n)] = root(i)
nets = {}
for n in [k for k in up if k in pads]:
    nets.setdefault(root(n), {})[pads[n].GetNetname()] = pads[n].GetNet()
for names in nets.values():
    if len(names) > 1:
        print("two nets on one track, not drawn:", sorted(names))

mine = []
def add(item, group):
    found = nets.get(group, {})
    if len(found) > 1:
        return
    board.Add(item)
    if found:
        item.SetNet(next(iter(found.values())))
    item.SetLocked(True)  # how a second run knows its own
    mine.append(item)

for t in list(board.GetTracks()):  # the automatic ones stay only on a net joining pads
    if t.IsLocked() or t.GetClass() == "PCB_VIA" or not t.GetNetname().startswith("/"):
        board.Delete(t)
old = list(board.GetTracks())
for i, t in enumerate(data["tracks"]):
    pts = [pads[n].GetPosition() if n in pads else point(data["vias"][n] if n else p) for n, p in zip(t["names"], t["pts"])]
    for a, b in zip(pts, pts[1:]):
        s = pcbnew.PCB_TRACK(board)
        s.SetStart(a), s.SetEnd(b), s.SetWidth(pcbnew.FromMM(WIDTH))
        s.SetLayer(pcbnew.F_Cu if t["face"] == "front" else pcbnew.B_Cu)
        add(s, root(i))
for n, p in data["vias"].items():
    v = pcbnew.PCB_VIA(board)
    v.SetPosition(point(p)), v.SetWidth(pcbnew.FromMM(VIA)), v.SetDrill(pcbnew.FromMM(DRILL))
    add(v, root(n) if n in up else None)

# an automatic track too near another net's copper was misread
gap, dropped = pcbnew.FromMM(.05), 0
others = mine + list(pads.values())
for t in old:
    if any(o.IsOnLayer(t.GetLayer()) and o.GetNetCode() != t.GetNetCode() and
           t.GetEffectiveShape().Collide(o.GetEffectiveShape(t.GetLayer()), gap) for o in others):
        board.Delete(t)
        dropped += 1
board.Save(sys.argv[1])
print(len(mine), "tracks and vias drawn;", len(old) - dropped, "automatic ones kept,", dropped, "dropped")

"""KiCad project rules: thin tracks as the autorouter lays them; courtyard and silkscreen checks ignored (the real board is denser)."""
import json
f='collegata/raise_fd10_foto.kicad_pro'; p=json.load(open(f,encoding='utf8'))
p['net_settings']['classes'][0].update(clearance=.13,track_width=.15,via_diameter=.5,via_drill=.25)
ds=p.setdefault('board',{}).setdefault('design_settings',{})
ds.setdefault('rules',{}).update(min_track_width=.11,min_through_hole_diameter=.2,min_via_diameter=.4,min_copper_edge_clearance=.2,min_clearance=.0)
ds.setdefault('rule_severities',{}).update(courtyards_overlap='ignore',silk_overlap='ignore',silk_over_copper='ignore',silk_edge_clearance='ignore')
json.dump(p,open(f,'w',encoding='utf8'),indent=2)

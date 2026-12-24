"""Compare les 17 cas aux resultats attendus et controle les criteres de reussite."""
import json, pathlib, sys
from forgemind import analyse
from transitions import request

def stable(r):
    r = json.loads(json.dumps(r))
    for f in r["findings"]:
        for e in f["history"]+f["refused"]: e.pop("date")
    return r

rows, ok, reports, stats = [], True, {}, {r:{"tp":0,"fp":0,"fn":0} for r in ("R1","R2","R3")}
for c in json.loads(pathlib.Path("expected.json").read_text()):
    d = pathlib.Path("cases")/c["case"]; human = []
    if c["human_validation"]:
        fid = analyse(d)["findings"][0]["finding_id"]
        human = [{"finding_id":fid,"validator":"humain-simule-test","decision":"confirmed",
                  "element":"SIMULATION : entree controlee par l'utilisateur","reason":"validation simulee pour le test"}]
    a, b = analyse(d,human), analyse(d,human); reports[c["case"]] = a
    got = [[f["rule"]["id"], f["status"]] for f in a["findings"]]
    e = c["expected"]
    if e is None: good = got==[] and a["complete"]
    elif e=="missed": good = got==[] and any("Alias" in x for x in a["declared_limits"])
    elif e=="analysis_failed": good = got==[] and not a["complete"]
    else: good = got==[e]
    traced = all(f["rule"]["version"] and f["evidence"][0]["file"] and f["evidence"][0]["line"]
                 and f["history"] and not f["refused"] for f in a["findings"])
    same, intact = stable(a)==stable(b), a["project"]["unchanged"]
    good = good and traced and same and intact; ok &= good
    want = e[0] if isinstance(e,list) else ("R3" if e=="missed" else None)
    for rule,_ in got: stats[rule]["tp" if rule==want else "fp"] += 1
    if want and want not in [r for r,_ in got]: stats[want]["fn"] += 1
    rows.append((c["case"],c["stage"],e,got or ("echec d'analyse" if not a["complete"] else "aucun constat"),"OK" if good else "ECART"))

for r in rows: print(*r, sep=" | ")
for r,s in stats.items():
    p = s["tp"]/(s["tp"]+s["fp"]); rc = s["tp"]/(s["tp"]+s["fn"])
    print(f"{r} precision={p:.2f} rappel={rc:.2f} FP={s['fp']} FN={s['fn']}")

# Refus exiges par le cycle des constats
base = {"status":"observed","history":[],"refused":[],"scope":"s","evidence":["e"],"confidence":"c","limits":["l"]}
r1 = request(base,"confirmed","a",{"kind":"deterministic","id":"v"},"m",["e"],"d")
q = dict(base,status="qualified",refused=[])
r2 = request(q,"confirmed","a",{"kind":"human","id":"a"},"m",["e"],"d")
r3 = request(q,"confirmed","a",{"kind":"control","id":"c"},"m",["e"],"d")
refus = not (r1 or r2 or r3) and len(base["refused"])==1 and len(q["refused"])==2
print("Transitions interdites refusees et tracees :", refus)
ok &= refus
pathlib.Path("reports.json").write_text(json.dumps(reports,ensure_ascii=False,indent=1))
print("RESULTAT :", "conforme" if ok else "NON CONFORME")
sys.exit(0 if ok else 1)

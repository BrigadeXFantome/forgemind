#!/usr/bin/env python3
"""Prototype de phase 0 : analyse en lecture seule d'une COPIE d'un projet Python."""
import argparse, ast, datetime, hashlib, json, pathlib, platform, shutil, sys, tempfile, warnings
import detector, verifier
from transitions import request

RISK = {"R1":"except nu : intercepte et retient KeyboardInterrupt ou SystemExit",
        "R2":"defaut mutable : la valeur partagee est modifiee d'un appel a l'autre",
        "R3":"eval natif : evalue une valeur non constante"}
LIMITS = ["Alias de eval (e = eval) non detecte.",
          "Detecteur et verificateur partagent le meme analyseur AST.",
          "Aucune analyse de flux entre fonctions ou fichiers."]

def sha(b): return hashlib.sha256(b).hexdigest()
def digest(root):
    items = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root).as_posix()
        if p.is_symlink(): items.append((rel,"link:"+str(p.readlink())))
        elif p.is_file(): items.append((rel,sha(p.read_bytes())))
    return sha(json.dumps(items).encode())
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

def analyse(project, human=()):
    project = pathlib.Path(project).resolve(); before = digest(project)
    findings, failures = [], []
    with tempfile.TemporaryDirectory() as tmp:
        copy = pathlib.Path(tmp)/"copy"; shutil.copytree(project, copy, symlinks=True)
        for path in sorted(copy.rglob("*.py")):
            rel = path.relative_to(copy).as_posix()
            if path.is_symlink(): failures.append({"file":rel,"error":"lien symbolique non suivi"}); continue
            try:
                raw = path.read_bytes()
                with warnings.catch_warnings():
                    warnings.simplefilter("ignore"); tree = ast.parse(raw, filename=rel)
                observations = detector.detect(tree)
            except (SyntaxError, ValueError, RecursionError, OSError) as e:
                failures.append({"file":rel,"error":type(e).__name__+": "+str(e)}); continue
            for rule, node, ctx in observations:
                fid = "F-"+sha(f"{rule}|{rel}|{node.lineno}|{node.col_offset}|{sha(raw)}".encode())[:12]
                ev = {"id":"E-"+fid[2:], "file":rel, "line":node.lineno, "column":node.col_offset,
                      "file_sha256":sha(raw), "node":ast.unparse(node)[:200]}
                f = {"finding_id":fid, "rule":{"id":rule,"version":"0.1"}, "risk":RISK[rule], "status":"observed",
                     "scope":f"{rel}:{node.lineno}", "evidence":[ev], "confidence":"Moyen",
                     "limits":["Motif etabli par analyse statique seule."], "history":[], "refused":[]}
                eng = detector.ENGINE["name"]
                request(f,"qualified",eng,{"kind":"control","id":"fm-control"},"champs requis presents",[ev["id"]],now())
                status, why = verifier.verify(rule, node, ctx)
                val = {"kind":"control","id":"fm-control"} if status=="unresolved" else \
                      {"kind":"deterministic","id":verifier.VERIFIER["name"], **verifier.VERIFIER, "config":"defaut", "result":status}
                request(f,status,eng,val,why,[ev["id"]],now())
                if status!="unresolved": f["confidence"]="Élevé"
                for h in human:
                    if h["finding_id"]==fid and f["status"]=="unresolved":
                        who = {"kind":"human","id":h["validator"],"decision":h["decision"]}
                        new = [ev["id"], h["element"]]
                        if h["decision"] in ("confirmed","refuted") and h["element"] and h["validator"]!=eng:
                            request(f,"qualified",eng,{"kind":"control","id":"fm-control"},"element nouveau fourni",new,now())
                            request(f,h["decision"],eng,who,h["reason"],new,now())
                            f["confidence"]="Élevé"
                findings.append(f)
    after = digest(project)
    return {"engine":detector.ENGINE, "verifier":verifier.VERIFIER,
            "environment":{"python":platform.python_version(),"system":platform.system()},
            "project":{"digest_before":before,"digest_after":after,"unchanged":before==after},
            "findings":findings, "analysis_failures":failures, "declared_limits":LIMITS,
            "complete":not failures}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("project"); ap.add_argument("--report", required=True)
    ap.add_argument("--human", help="JSON : liste de validations humaines")
    a = ap.parse_args()
    src, out = pathlib.Path(a.project).resolve(), pathlib.Path(a.report).resolve()
    if not src.is_dir(): ap.error("project doit etre un dossier")
    if out.is_relative_to(src): ap.error("le rapport doit etre hors du projet analyse")
    rep = analyse(src, json.loads(pathlib.Path(a.human).read_text()) if a.human else ())
    out.write_text(json.dumps(rep, ensure_ascii=False, indent=1))
    for f in rep["findings"]: print(f["finding_id"], f["rule"]["id"], f["status"], f["scope"])
    for x in rep["analysis_failures"]: print("ECHEC D'ANALYSE", x["file"], x["error"])
    if not rep["complete"]: print("Analyse INCOMPLETE : aucune conclusion sur les fichiers en echec.")
    return 0 if rep["complete"] and rep["project"]["unchanged"] else 2

if __name__=="__main__": sys.exit(main())

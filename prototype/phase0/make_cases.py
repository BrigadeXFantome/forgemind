"""Ecrit les cas de reference et les resultats attendus, avant tout code d'analyse."""
import json, pathlib
def t(h): return "def f():\n    try:\n        g()\n    except%s:\n        %s\n"%(h[0],h[1])
C=[
("c01",t(("","pass")),["R1","confirmed"],"Confirmation"),
("c02",t(("","raise")),["R1","refuted"],"Réfutation"),
("c03",t(("","log()\n        raise")),["R1","unresolved"],"Qualification"),
("c04",t(("","if c:\n            raise")),["R1","unresolved"],"Qualification"),
("c05",t((" ValueError","pass")),None,"Détection"),
("c06","def f(x=[]):\n    x.append(1)\n",["R2","confirmed"],"Confirmation"),
("c07","def f(x={}):\n    return 0\n",["R2","refuted"],"Réfutation"),
("c08","def f(x=[]):\n    return x\n",["R2","unresolved"],"Qualification"),
("c09","def f(x=[]):\n    x = []\n    x.append(1)\n",["R2","unresolved"],"Qualification"),
("c10","def f(x=None):\n    return x\n",None,"Détection"),
("c11","eval(input())\n",["R3","unresolved"],"Qualification"),
("c12","eval(input())\n",["R3","confirmed"],"Confirmation"),
("c13","eval(\"1 + 1\")\n",["R3","refuted"],"Réfutation"),
("c14","eval(\"os.getcwd()\")\n",["R3","unresolved"],"Qualification"),
("c15","model.eval()\n",None,"Détection"),
("c16","e = eval\ne(data)\n","missed","Limite technique"),
("c17","def f(:\n    pass\n","analysis_failed","Limite technique"),
]
exp=[]
for n,src,res,stage in C:
    d=pathlib.Path("cases")/n; d.mkdir(parents=True,exist_ok=True)
    (d/"sample.py").write_text(src)
    exp.append({"case":n,"expected":res,"stage":stage,"human_validation":n=="c12"})
pathlib.Path("expected.json").write_text(json.dumps(exp,ensure_ascii=False,indent=1))

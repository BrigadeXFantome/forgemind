"""Verification deterministe, separee du detecteur (meme analyseur AST : independance limitee)."""
import ast
VERIFIER = {"name":"fm-verifier","version":"0.1"}
ARITH = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv,
         ast.Mod, ast.Pow, ast.UAdd, ast.USub)

def r1(handler, ctx):
    if ctx["try"].finalbody: return "unresolved", "le try a un finally"
    b = handler.body
    if all(isinstance(s, ast.Pass) for s in b): return "confirmed", "le bloc ne contient que pass"
    if len(b)==1 and isinstance(b[0], ast.Raise) and b[0].exc is None and b[0].cause is None:
        return "refuted", "le bloc ne contient que raise seul"
    return "unresolved", "chemins du bloc non demontrables"

def const(n): return isinstance(n, ast.Constant)
def filled(n):
    if isinstance(n,(ast.List,ast.Set,ast.Tuple)): return bool(n.elts) and all(const(e) for e in n.elts)
    if isinstance(n, ast.Dict): return bool(n.keys) and all(k is not None and const(k) for k in n.keys) and all(map(const,n.values))
    return False

def direct_mutation(s, p, kind):
    if isinstance(s, ast.Expr) and isinstance(s.value, ast.Call):
        c = s.value; f = c.func
        if not (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id==p) or c.keywords: return False
        one = len(c.args)==1
        if (kind,f.attr) in (("list","append"),("set","add")): return one and const(c.args[0])
        if (kind,f.attr) in (("list","extend"),("dict","update"),("set","update")):
            return one and filled(c.args[0]) and (kind!="dict" or isinstance(c.args[0], ast.Dict))
        return False
    if kind=="dict" and isinstance(s, ast.Assign) and len(s.targets)==1:
        t = s.targets[0]
        return isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id==p and const(t.slice) and const(s.value)
    if kind=="list" and isinstance(s, ast.AugAssign) and isinstance(s.op, ast.Add):
        return isinstance(s.target, ast.Name) and s.target.id==p and isinstance(s.value, ast.List) and filled(s.value)
    return False

def r2(default, ctx):
    fn, p, kind = ctx["fn"], ctx["param"], ctx["kind"]
    names = {n.id for s in fn.body for n in ast.walk(s) if isinstance(n, ast.Name)}
    if not names & {p,"locals","vars","eval","exec"}: return "refuted", "le parametre n'apparait pas dans le corps"
    deferred = isinstance(fn, ast.AsyncFunctionDef) or any(isinstance(n,(ast.Yield,ast.YieldFrom)) for n in ast.walk(fn))
    if not fn.decorator_list and not deferred and isinstance(default,(ast.List,ast.Dict,ast.Set)) \
       and direct_mutation(fn.body[0], p, kind):
        return "confirmed", "premiere instruction : modification directe du parametre"
    return "unresolved", "modification partagee non demontrable"

def r3(call, ctx):
    if ctx["binding"]: return "unresolved", "le nom eval est redefini dans le module"
    if len(call.args)==1 and not call.keywords and const(call.args[0]) and isinstance(call.args[0].value, str):
        try: inner = ast.parse(call.args[0].value, mode="eval")
        except (SyntaxError, ValueError): return "unresolved", "chaine non analysable"
        if all(isinstance(n, ARITH) or (const(n) and type(n.value) in (int,float)) for n in ast.walk(inner)):
            return "refuted", "chaine arithmetique constante"
    return "unresolved", "valeur non demontree constante : validation humaine requise"

RULES = {"R1":r1,"R2":r2,"R3":r3}
def verify(rule, node, ctx): return RULES[rule](node, ctx)

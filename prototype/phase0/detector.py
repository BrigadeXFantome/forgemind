"""Detection des motifs par AST. Ne decide d'aucun statut et n'execute jamais le code analyse."""
import ast
ENGINE = {"name":"fm-detector","version":"0.1"}

def mutable_default(node):
    if isinstance(node, (ast.List, ast.Dict, ast.Set)):
        return {ast.List:"list", ast.Dict:"dict", ast.Set:"set"}[type(node)]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("list","dict","set"):
        return node.func.id
    return None

def params_with_defaults(fn):
    a = fn.args; pos = a.posonlyargs + a.args
    pairs = list(zip(pos[len(pos)-len(a.defaults):], a.defaults)) + list(zip(a.kwonlyargs, a.kw_defaults))
    return [(p.arg, d) for p, d in pairs if d is not None]

def eval_binding(tree):
    """'local_def' : eval est une fonction du module ; 'rebound' : redefini autrement ; None : natif."""
    if any(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name=="eval" for n in tree.body):
        return "local_def"
    for n in ast.walk(tree):
        if (isinstance(n, ast.Name) and n.id=="eval" and isinstance(n.ctx, ast.Store)) \
           or (isinstance(n, ast.arg) and n.arg=="eval") \
           or (isinstance(n, ast.alias) and (n.asname or n.name)=="eval") \
           or (isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name=="eval" and n not in tree.body):
            return "rebound"
    return None

def detect(tree):
    """Retourne des observations : (regle, noeud, contexte)."""
    out = []; binding = eval_binding(tree)
    for n in ast.walk(tree):
        if isinstance(n, ast.Try):
            out += [("R1", h, {"try":n}) for h in n.handlers if h.type is None]
        elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)):
            out += [("R2", d, {"fn":n,"param":p,"kind":mutable_default(d)})
                    for p, d in params_with_defaults(n) if mutable_default(d)]
        elif isinstance(n, ast.Call):
            f = n.func
            native = isinstance(f, ast.Name) and f.id=="eval" and binding!="local_def"
            dotted = isinstance(f, ast.Attribute) and f.attr=="eval" and isinstance(f.value, ast.Name) and f.value.id=="builtins"
            if native or dotted:
                out.append(("R3", n, {"binding": binding if native else None}))
    return sorted(out, key=lambda o:(o[1].lineno, o[1].col_offset, o[0]))

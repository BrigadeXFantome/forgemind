"""Cycle des constats : table fermee, historique en ajout seul."""
CONTROL, PROOF = "controle", "preuve"
TABLE = {("observed","qualified"):CONTROL, ("observed","refuted"):PROOF, ("observed","superseded"):CONTROL,
 ("qualified","confirmed"):PROOF, ("qualified","refuted"):PROOF, ("qualified","unresolved"):CONTROL,
 ("qualified","superseded"):CONTROL, ("unresolved","qualified"):CONTROL, ("unresolved","superseded"):CONTROL,
 ("confirmed","superseded"):PROOF}
REQUIRED = ("scope","evidence","confidence","limits")

def request(finding, target, requester, validator, reason, evidence, date):
    """validator = {'kind': 'control'|'deterministic'|'human', 'id': ...}. Retourne True si accepte."""
    src = finding["status"]; level = TABLE.get((src, target)); refusal = None
    if level is None: refusal = "transition absente du tableau"
    elif target == "superseded": refusal = "remplacement non pris en charge par ce prototype"
    elif not reason or not evidence: refusal = "motif ou preuve manquant"
    elif target == "qualified" and any(not finding.get(k) for k in REQUIRED): refusal = "qualification incomplete"
    elif level == PROOF and validator["kind"] not in ("deterministic","human"): refusal = "validation probante exigee"
    elif level == PROOF and validator["id"] == requester: refusal = "le demandeur ne peut pas valider"
    event = {"from":src,"to":target,"requester":requester,"validator":validator,"reason":reason,
             "evidence":evidence,"date":date}
    if refusal:
        finding["refused"].append(dict(event, refusal=refusal)); return False
    finding["history"].append(event); finding["status"] = target; return True

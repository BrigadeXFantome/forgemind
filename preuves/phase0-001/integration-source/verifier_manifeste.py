#!/usr/bin/env python3
"""Verificateur d'integrite du paquet de preuves E2E-PHASE0-001 (manifeste v1.1).

Usage (depuis la racine du depot) :
    python3 preuves/phase0-001/integration-source/verifier_manifeste.py

Controles :
  1. empreintes des sections `fichiers` (v1.0) et `fichiers_ajoutes_v1_1` — chemins
     relatifs au paquet ;
  2. empreintes de `prototype.republication.fichiers_complets` — chemins relatifs a la
     racine du depot ;
  3. empreintes v1.0 du noyau du prototype (controle de continuite v1.0 -> v1.1) ;
  4. completete : aucun fichier attendu manquant, aucun fichier non declare.

Code retour : 0 si toutes les empreintes correspondent, 1 sinon.
"""
import hashlib
import json
import os
import pathlib
import sys

PAQUET = pathlib.Path(__file__).resolve().parents[1]   # preuves/phase0-001
RACINE = pathlib.Path(__file__).resolve().parents[3]   # racine du depot
IGNORE = ("__pycache__", ".git", ".venv", "venv")


def sha256(p: pathlib.Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def ignorable(p: pathlib.Path) -> bool:
    return any(part in IGNORE for part in p.parts) or p.suffix == ".pyc"


def verifier(base: pathlib.Path, entrees: dict, libelle: str, erreurs: list) -> int:
    for chemin, attendu in entrees.items():
        cible = base / chemin
        if not cible.is_file():
            erreurs.append(f"MANQUANT  [{libelle}] {chemin}")
        elif sha256(cible) != attendu:
            erreurs.append(f"DIFFERENT [{libelle}] {chemin}")
    return len(entrees)


def complet(base: pathlib.Path, attendus: dict, libelle: str, erreurs: list):
    reels = {str(p.relative_to(base)).replace(os.sep, "/")
             for p in base.rglob("*") if p.is_file() and not ignorable(p)}
    if base.name == "phase0-001":
        reels.discard("manifeste.json")  # auto-exclu du manifeste
        attendus = {k for k in attendus if k != "manifeste.json"}
    manquants = set(attendus) - reels
    inattendus = reels - set(attendus)
    for m in sorted(manquants):
        erreurs.append(f"MANQUANT  [{libelle}] {m}")
    for i in sorted(inattendus):
        erreurs.append(f"INATTENDU [{libelle}] {i}")


def main() -> int:
    manifeste = json.loads((PAQUET / "manifeste.json").read_text(encoding="utf-8"))
    erreurs = []

    n = 0
    n += verifier(PAQUET, manifeste.get("fichiers", {}), "artefacts v1.0", erreurs)
    n += verifier(PAQUET, manifeste.get("fichiers_ajoutes_v1_1", {}), "ajouts v1.1", erreurs)
    rep = manifeste["prototype"].get("republication", {})
    n += verifier(RACINE, rep.get("fichiers_complets", {}), "prototype", erreurs)
    noyau = {f"prototype/phase0/{nom}": h
             for nom, h in manifeste["prototype"]["fichiers"].items()}
    n += verifier(RACINE, noyau, "noyau v1.0", erreurs)

    complet(PAQUET, {**manifeste.get("fichiers", {}), **manifeste.get("fichiers_ajoutes_v1_1"),
                     "manifeste.json": None}, "completete paquet", erreurs)
    proto_reels = {f"prototype/phase0/" + str(p.relative_to(PROTO)).replace(os.sep, "/")
                   for p in PROTO.rglob("*") if p.is_file() and not ignorable(p)}
    for m in sorted(set(rep.get("fichiers_complets", {})) - proto_reels):
        erreurs.append(f"MANQUANT  [prototype] {m}")
    for i in sorted(proto_reels - set(rep.get("fichiers_complets", {}))):
        erreurs.append(f"INATTENDU [prototype] {i}")

    if erreurs:
        print(f"ECHEC : {len(erreurs)} anomalie(s) sur {n} empreintes verifiees")
        for e in erreurs:
            print("  " + e)
        print("Integrite NON etablie : ne pas se fier au contenu de ce depot en l'etat.")
        return 1
    print(f"OK : {n} empreintes SHA-256 verifiees (paquet v1.0 + ajouts v1.1 + prototype + noyau v1.0).")
    print("Completete de l'arbre verifiee. Integrite du paquet E2E-PHASE0-001 etablie")
    print("par rapport a manifeste.json (auto-exclu ; ancre par le commit de fusion de la PR).")
    return 0


PROTO = RACINE / "prototype" / "phase0"

if __name__ == "__main__":
    sys.exit(main())

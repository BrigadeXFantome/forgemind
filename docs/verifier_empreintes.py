#!/usr/bin/env python3
"""Contrôle documentaire du corpus v0.1 (manifeste docs/empreintes-v0.1.json).

Usage (depuis la racine du dépôt) :
    python3 docs/verifier_empreintes.py
    python3 docs/verifier_empreintes.py --archive ForgeMind_v0.1_corrige.zip

Contrôles :
  1. Pour chacun des huit documents v0.1 : SHA-256 du fichier intégré, comparé à
     l'empreinte enregistrée dans docs/empreintes-v0.1.json.
  2. Avec --archive : empreinte SHA-256 de l'archive comparée à l'ancre de
     provenance du manifeste, puis comparaison octet par octet de chaque fichier
     intégré avec sa source extraite de l'archive ancrée.

Résultat : un tableau des huit chemins avec statut OK/ÉCART ; code retour 0 si
aucune différence, 1 sinon. Ce script est en lecture seule : il ne modifie aucun
fichier et n'écrit aucun rapport.

Il est distinct du contrôle historique du paquet de preuves de la phase 0
(preuves/phase0-001/integration-source/verifier_manifeste.py, 48 empreintes) :
les deux contrôles ont des objets, des procédures et des résultats séparés
(plan de transition v0.2.1, section 3).
"""
import argparse
import hashlib
import json
import pathlib
import sys
import zipfile

DOCS = pathlib.Path(__file__).resolve().parent        # docs/
RACINE = pathlib.Path(__file__).resolve().parents[1]  # racine du dépôt


def sha256_bytes(donnees: bytes) -> str:
    return hashlib.sha256(donnees).hexdigest()


def main() -> int:
    analyseur = argparse.ArgumentParser(
        description="Contrôle documentaire du corpus v0.1 : huit empreintes, "
                    "statut OK/ÉCART, code retour 0/1.")
    analyseur.add_argument(
        "--archive", metavar="CHEMIN",
        help="archive v0.1 ancrée ; ajoute la comparaison octet par octet "
             "avec les sources extraites de l'archive")
    arguments = analyseur.parse_args()

    chemin_manifeste = DOCS / "empreintes-v0.1.json"
    if not chemin_manifeste.is_file():
        print("MANQUANT : docs/empreintes-v0.1.json")
        return 1
    manifeste = json.loads(chemin_manifeste.read_text(encoding="utf-8"))
    documents = manifeste.get("documents", [])
    provenance = manifeste.get("provenance", {})

    archive_ouverte = None
    if arguments.archive:
        chemin_archive = pathlib.Path(arguments.archive)
        if not chemin_archive.is_file():
            print(f"MANQUANT : archive {arguments.archive}")
            return 1
        empreinte_archive = sha256_bytes(chemin_archive.read_bytes())
        attendu = provenance.get("archive_sha256", "")
        if empreinte_archive != attendu:
            print(f"ÉCART : empreinte de l'archive  {empreinte_archive}")
            print(f"       ancre du manifeste      {attendu}")
            return 1
        archive_ouverte = zipfile.ZipFile(chemin_archive)
        print(f"Ancre de provenance OK : {provenance.get('archive', '')} "
              f"({empreinte_archive})")

    ecarts = 0
    largeur = max([len(e.get("chemin", "")) for e in documents] + [1])
    print(f"Contrôle documentaire — corpus v0.1 "
          f"({len(documents)} empreintes attendues)")
    print("-" * (largeur + 14))
    for numero, entree in enumerate(documents, start=1):
        chemin = entree.get("chemin", "")
        attendu = entree.get("sha256", "")
        cible = RACINE / chemin
        statut = "OK"
        detail = ""
        if not cible.is_file():
            statut = "ÉCART"
            detail = "fichier manquant"
            ecarts += 1
        else:
            donnees = cible.read_bytes()
            if sha256_bytes(donnees) != attendu:
                statut = "ÉCART"
                detail = "SHA-256 différent"
                ecarts += 1
            elif archive_ouverte is not None:
                source = entree.get("source", "")
                try:
                    donnees_source = archive_ouverte.read(source)
                except KeyError:
                    statut = "ÉCART"
                    detail = "source absente de l'archive"
                    ecarts += 1
                else:
                    if donnees != donnees_source:
                        statut = "ÉCART"
                        detail = "contenu différent de la source"
                        ecarts += 1
        ligne = f"{numero:>2}. {chemin:<{largeur}}  {statut}"
        print(ligne + (f" ({detail})" if detail else ""))
    print("-" * (largeur + 14))

    if ecarts:
        print(f"ÉCHEC : {ecarts} écart(s) sur {len(documents)} empreintes "
              f"documentaires. Contrôle documentaire NON établi.")
        if archive_ouverte is not None:
            archive_ouverte.close()
        return 1
    message = f"OK : {len(documents)} empreintes documentaires vérifiées"
    if archive_ouverte is not None:
        message += " (empreintes + comparaison octet par octet avec l'archive ancrée)"
    else:
        message += " (empreintes)"
    print(message + ".")
    if archive_ouverte is not None:
        archive_ouverte.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())

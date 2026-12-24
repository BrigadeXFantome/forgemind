# Integration du code source — v1.1 du paquet E2E-PHASE0-001

**Date** : 2026-12-24 — **Decision** : l'auteur de ForgeMind autorise la publication du code
source du prototype dans ce depot. Le paquet de preuves passe en **v1.1** : des entrees sont
ajoutees au manifeste, aucune entree v1.0 n'est supprimee.

## Ce que contient cette mise a jour

1. Le code source complet du prototype phase 0 (27 fichiers) est publie sous
   `prototype/phase0/` a la racine du depot — extraction byte-identique de l'archive d'origine.
2. Le manifeste v1.1 enregistre la provenance (archive + SHA-256), les empreintes de tous les
   fichiers publies, et conserve integralement les empreintes v1.0.
3. Le controle des sorties (ADR-01 §5.6, ADR-02 §8.2) est re-execute sur l'arbre complet du
   depot, code source et documents inclus : `controle-secrets.json`.
4. Un verificateur autonome est fourni : `verifier_manifeste.py`.

## Conventions de chemins du manifeste v1.1

- `fichiers` et `fichiers_ajoutes_v1_1` : relatifs au repertoire du paquet (celui de ce
  fichier) ;
- `prototype.republication.fichiers_complets` : relatifs a la racine du depot ;
- `manifeste.json` s'exclut lui-meme (auto-reference impossible, cf. `ancre_auto`).

## Modifications des fichiers existants

Un seul fichier du paquet v1.0 a ete modifie : `README.md` (mise a jour des points rendus
obsoletes par la publication du code, bloc note v1.1 ajoute en tete). Empreintes avant/apres
dans `manifeste.json`, cle `modifications_v1_1`. Les dix artefacts de resultat (journaux,
rapports, metadonnees) restent strictement inchanges — leurs empreintes v1.0 restent valables.

## Provenance des contenus publies

- Prototype : `ForgeMind_prototype_phase0.zip` — SHA-256 `6b6dca9476321e4c4134552a61ca8f9e50572bf6c2c3054bc67e89d7792eb34e` — 27 fichiers,
  extraction byte-identique vers `prototype/phase0/`.
- ADR-01 / ADR-02 : `ForgeMind_v0.1_corrige.zip` — SHA-256 `4190b838e1acda5ab6295f370b5d261615b9d13a24d092944d5063dd0a245f03` — contenus
  byte-identiques, renommes en `docs/adr/ADR-01-preuves-et-tracabilite.md` et
  `docs/adr/ADR-02-isolation-et-execution.md`.
- Paquet v1.0 avant integration : archive distribuee `ForgeMind_preuves_e2e_phase0.zip` —
  SHA-256 834dbd376efd126fb68b38f916b6e2b6e3df323a5ff47c562d46686b8182e95f.

## Verifier

Depuis la racine du depot :

    python3 preuves/phase0-001/integration-source/verifier_manifeste.py

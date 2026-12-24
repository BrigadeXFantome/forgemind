# ForgeMind

**ForgeMind** est une plateforme intelligente d'ingénierie logicielle : comprendre, évaluer,
vérifier et faire évoluer les logiciels, avec pour cœur d'expertise l'audit et le diagnostic.

Sa signature : chaque conclusion est livrée comme une preuve — vérifiable, traçable et
auditable par un tiers, de bout en bout. ForgeMind augmente le jugement humain, il ne le
remplace pas. À terme, il doit accompagner un projet depuis son idée initiale jusqu'à sa
maintenance et son amélioration continue.

> **Statut actuel** : phase 0 — prototype d'analyse statique Python en lecture seule.
> **Preuve d'exécution** : [`preuves/phase0-001/`](preuves/phase0-001/) — identifiant `E2E-PHASE0-001`.

## Structure du dépôt

| Chemin | Contenu |
|---|---|
| [`prototype/phase0/`](prototype/phase0/) | Code source du prototype — extraction intégrale et byte-identique de la snapshot de l'auteur (27 fichiers) |
| [`preuves/phase0-001/`](preuves/phase0-001/) | Paquet de preuves d'exécution de bout en bout : suite 17/17 reproduite, témoin négatif, témoin positif, manifeste SHA-256 |
| [`docs/adr/`](docs/adr/) | ADR-01 (preuves & traçabilité) et ADR-02 (isolation & exécution), version v0.1 |

Le prototype applique trois règles : **R1** (`except` nu), **R2** (argument par défaut mutable),
**R3** (`eval` natif). L'analyse est purement statique (AST) : le code analysé n'est jamais exécuté.

## Vérifier les preuves

Depuis la racine du dépôt, sans autre dépendance que Python 3 :

```bash
python3 preuves/phase0-001/integration-source/verifier_manifeste.py
```

Le script vérifie les 48 empreintes SHA-256 du [`manifeste.json`](preuves/phase0-001/manifeste.json)
(artefacts du paquet, fichiers du prototype, noyau v1.0) ainsi que la complétude de l'arbre,
et retourne un code erreur si une seule empreinte diverge.

## Reproduire les analyses

```bash
# suite des 17 cas (sortie attendue : identique a resultats.txt)
cd prototype/phase0 && python3 run_tests.py

# temoin negatif : psf/requests (0 constat attendu)
git clone https://github.com/psf/requests.git /tmp/requests
git -C /tmp/requests checkout 76dfda3dbbe33933fa68700320ad889a3b97aa6a
python3 prototype/phase0/forgemind.py /tmp/requests --report /tmp/rapport-requests.json

# temoin positif : paramiko (26 constats R1 attendus)
git clone https://github.com/paramiko/paramiko.git /tmp/paramiko
git -C /tmp/paramiko checkout e93073265bd7d3347ccf9f04fc1d37708edf5ea2
python3 prototype/phase0/forgemind.py /tmp/paramiko --report /tmp/rapport-paramiko.json
```

Détail, empreintes de référence et limites déclarées :
[`preuves/phase0-001/README.md`](preuves/phase0-001/README.md).

## Chaîne d'intégrité

1. Snapshot du prototype : archive d'origine liée par SHA-256 (provenance dans `manifeste.json`) ;
2. Empreintes SHA-256 de chaque fichier de preuve et du prototype (`manifeste.json`,
   auto-exclu) ;
3. Commit de fusion de la PR « E2E-PHASE0-001 » : ancre d'intégrité immuable de l'ensemble ;
4. Après publication, les fichiers de `preuves/` ne sont plus modifiés (toute correction se fait
   par un nouveau paquet et une errata — cf. [`CONTRIBUTING.md`](CONTRIBUTING.md)).

## Contribuer

Le dépôt suit une hygiène stricte — commits conventionnels, preuves immuables, contrôle des
secrets avant chaque poussée : voir [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Licence

Aucune licence n'est déclarée à ce stade (phase 0, prototype expérimental). Les artefacts
d'analyse portent les mentions de licence des projets analysés : `requests` (Apache-2.0) et
`paramiko` (LGPL-2.1) — leur réutilisation reste soumise à ces licences.

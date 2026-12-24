# ForgeMind — Phase 0 — Preuves d'execution de bout en bout

**Identifiant de preuve** : E2E-PHASE0-001 — collecte le 2026-12-23T23:28:40Z par Z.ai (GLM), sur le compte GitHub
`BrigadeXFantome`, a la demande de l'auteur de ForgeMind.

> **v1.1 (2026-12-24)** : le code source du prototype est desormais publie dans ce depot
> (`prototype/phase0/`), sur decision de l'auteur -- details dans
> `integration-source/README.md`. Le manifeste passe en v1.1 : des entrees sont ajoutees,
> aucune entree v1.0 n'est supprimee.

## Objet

Demontrer, de bout en bout et de facon verifiable, que le prototype **phase 0** de ForgeMind
(analyse statique Python en lecture seule : regles R1 `except` nu, R2 defaut mutable, R3 `eval`
natif) s'execute reellement sur des depots externes reels et produit son enveloppe de preuve
conformement aux principes des ADR-01 (preuves & tracabilite) et ADR-02 (isolation & execution) v0.1.

## Chaine de preuve

1. **Reproduction de la suite de 17 cas** dans l'environnement d'execution — sortie identique
   octet par octet au fichier `resultats.txt` enregistre par l'auteur (`phase0-tests/suite-17.log`),
   code retour 0.
2. **Deux cibles reelles epinglees** a un commit precis :
   - `psf/requests` @ `76dfda3dbbe3` — **temoin negatif** : projet sain a HEAD, 0 constat,
     0 faux positif ;
   - `paramiko/paramiko` @ `e93073265bd7` — **temoin positif** : 26 constats R1 reels
     (19 confirmes, 5 non resolus, 2 refutes).
3. **Execution** : `python3 forgemind.py <cible_epinglee> --report rapport.json` — code retour 0,
   analyse complete, **projet inchange** verifie par digest SHA-256 avant/apres.
4. **Controle des sorties** (ADR-01 §5.6, ADR-02 §8.2) : parcours des journaux et rapports a la
   recherche de motifs de secrets/jetons — 0 occurrence, conservation autorisee.
5. **Manifeste** : SHA-256 de chaque artefact publie (`manifeste.json`), et empreinte du code du
   prototype. Le code source du prototype est desormais publie dans ce depot (`prototype/phase0/`,
   v1.1) ; la reproduction cote lecteur se fait depuis le depot lui-meme.
6. **Publication** : depot cree, artefacts pousses sur une branche dediee, PR ouverte puis
   fusionnee — le commit de fusion constitue l'ancre d'integrite de l'ensemble.

## Reproduire

```bash
git clone https://github.com/psf/requests.git && cd requests
git checkout 76dfda3dbbe33933fa68700320ad889a3b97aa6a   # temoin negatif
# temoin positif : paramiko @ e93073265bd7d3347ccf9f04fc1d37708edf5ea2
python3 forgemind.py <chemin_du_clone> --report rapport.json
# attendu : code retour 0 ; puis comparer les SHA-256 avec manifeste.json
```

Prerequis : Python 3.12, le prototype phase 0 publie dans ce depot (`prototype/phase0/`, empreintes SHA-256 dans
`manifeste.json`), sortie des 17 cas identique a `resultats.txt`.

## Limites declarees

- Analyse AST statique seule, lecture stricte : le code analyse n'est jamais execute.
- L'absence de constat n'est pas une preuve d'absence (ADR-01 §6.3).
- Limites propres au prototype : alias d'eval non detecte (c16), fichiers syntaxiquement non
  conformes signales en echec (c17), pas d'analyse de flux inter-fichiers.
- Les `unresolved` ne sont pas forces vers une conclusion (ADR-01 §7.4).

## Structure

```
phase0-tests/suite-17.log      reproduction locale de la suite de 17 cas
analyses/psf-requests/         temoin negatif (meta.json, rapport.json, stdout.log, resume.md)
analyses/paramiko/             temoin positif (meta.json, rapport.json, stdout.log, resume.md)
integration-source/         v1.1 : provenance, controle des secrets etendu, verificateur
manifeste.json                 empreintes SHA-256 + controle des sorties
```

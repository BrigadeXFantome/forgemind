# Contribuer à ForgeMind

Ce dépôt est d'abord un **dépôt de preuve** : son contenu et son historique doivent rester
auditables par un tiers. Les règles ci-dessous s'appliquent à toute contribution ; elles sont
appliquées dès la première poussée.

## 1. Commits

- Format **Conventional Commits** : `<type>(<portée>): <description>` — types : `feat`, `fix`,
  `docs`, `test`, `preuve`, `refactor`, `chore` (le type `preuve` est propre à ce dépôt) ;
- Description à l'impératif, en français, sans point final, idéalement ≤ 72 caractères ;
- **Un commit = un changement logique** : code, preuves et documentation ne se mélangent pas ;
- Aucun secret, jeton, identifiant ou donnée personnelle : contrôle des motifs avant chaque
  poussée (cf. `preuves/phase0-001/integration-source/controle-secrets.json`).

## 2. Branches

- Nommage par espaces de noms : `preuve/<id>`, `proto/<sujet>`, `docs/<sujet>`, `fix/<sujet>` ;
- Aucune poussée directe sur `main` : tout changement passe par une pull request ;
- Pas de `git push --force`, pas de rebasage de branches déjà poussées, pas de réécriture de
  l'historique publié.

## 3. Pull requests

- Titre au format Conventional Commits ; description via le gabarit
  `.github/PULL_REQUEST_TEMPLATE.md` ;
- Les cases d'auto-vérification ne sont cochées que si le contrôle a réellement été exécuté ;
- Toute PR touchant `preuves/**` ou `prototype/**` mentionne les empreintes concernées.

## 4. Immutabilité des preuves

- Les fichiers de `preuves/**` ne sont **jamais modifiés ni supprimés** après fusion ;
- Une correction se fait par un **nouveau paquet** (`phase0-002`, …) et une note d'errata ;
- L'évolution des paquets (v1.0 → v1.1 → …) est consignée dans chaque `manifeste.json`.

## 5. Fusion et ancre d'intégrité

- Fusion par **commit de fusion** (jamais de squash) : le commit de fusion constitue l'ancre
  d'intégrité du paquet publié ;
- Après fusion d'un paquet de preuves : créer le tag `preuves/<id>` sur ce commit.

## 6. Contrôle avant chaque poussée

```bash
python3 preuves/phase0-001/integration-source/verifier_manifeste.py
```

Si le contrôle échoue, la poussée est reportée jusqu'à la résolution.

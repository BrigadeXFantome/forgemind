# ForgeMind — Plan de transition Phase 0 → Phase 1

**Version consolidée v0.2.1 (corrective)**

| Champ | Valeur |
|---|---|
| Projet | ForgeMind — dépôt `BrigadeXFantome/forgemind` |
| Version du document | v0.2.1 (corrective) |
| Date | 25 décembre 2026 |
| Statut | **Validé** — validation formelle par le propriétaire le 25 décembre 2026 (chronologie des décisions : §1.1) |
| Chemin cible | `docs/gouvernance/plan-transition-phase0-phase1-v0.2.1.md` |
| Autorisation de production | Feu vert conditionnel du propriétaire (25 décembre 2026) : rédaction et soumission pour revue critique, uniquement. La présente version corrective est produite dans le même cadre. |
| Autorisation d'intégration (étape A) | Instruction du propriétaire du 25 décembre 2026 : intégration documentaire du présent plan et de l'étape A (§3) préparée sur la branche dédiée `etape-a/corpus-documentaire-v0.1`, **sans fusion**. La création de la PR, la fusion et la publication restent des décisions distinctes du propriétaire. |
| Harmonisation documentaire | Instruction du propriétaire du 26 décembre 2026 : statut et chronologie des autorisations mis en cohérence avec les décisions intervenues (en-tête, §1.1) — sans changement d'identifiant, de version, de contenu décisionnel ni de périmètre. |

## Historique des versions

| Version | Date | Origine | Nature |
|---|---|---|---|
| v0.1 | 24 décembre 2026 | Audit externe, consolidé | Plan de transition initial (onze sections) |
| v0.2 | 25 décembre 2026 | Assistant Z.ai (GLM) | Consolidation : revue critique, amendements du propriétaire, précisions A, B et C |
| v0.2.1 | 25 décembre 2026 | Assistant Z.ai (GLM) | Correction ciblée après revue de la v0.2 : chronologie, deux contrôles distincts, datation du contrôle étendu, niveau de preuve réseau, clarifications |

## 1. Objet et périmètre d'autorisation

Ce document définit le chemin ordonné et vérifiable entre la phase 0 (publiée et verrouillée) et la décision d'implémentation de la tranche M1. Il consolide la version v0.1 du 24 décembre 2026, la revue critique qui l'a examinée, les amendements validés par le propriétaire, les trois précisions requises avant production, puis les corrections issues de la revue de la v0.2. Chaque affirmation factuelle concernant le dépôt a été revérifiée sur la copie locale de référence et sur les ancres GitHub le 25 décembre 2026 ; les vérifications locales datées sont reproductibles (scripts conservés).

### 1.1 Portée exacte du feu vert

La version v0.2, et la présente correction v0.2.1, sont produites en vertu d'un feu vert conditionnel du propriétaire (25 décembre 2026) qui autorise **uniquement leur rédaction et leur soumission pour revue critique**. Ce feu vert initial n'autorisait pas :

- la modification du dépôt ForgeMind (branche, commit, push, fusion) ;
- la publication ou la fusion du présent plan ;
- l'intégration effective des six documents v0.1 ;
- le développement de M1.

**Décisions ultérieures du propriétaire, distinctes du feu vert initial :**

1. **Validation formelle du plan v0.2.1** (25 décembre 2026). Valider le plan n'autorise, à lui seul, que son intégration documentaire selon la procédure du §3.
2. **Préparation de l'étape A** (25 décembre 2026) : intégration documentaire du présent plan et de l'étape A (§3 — six documents v0.1 byte-identiques, manifeste documentaire, outil de contrôle) sur la branche dédiée `etape-a/corpus-documentaire-v0.1`, **sans fusion**. Cette autorisation de préparation ne couvre ni la création de la pull request, ni la fusion, ni la publication, ni le démarrage du développement de M1 ; ces décisions restent distinctes (annexe B).
3. **Harmonisation documentaire du présent plan** (26 décembre 2026) : mise en cohérence du statut et de la chronologie des autorisations avec les décisions intervenues — sans changement d'identifiant, de version, de contenu décisionnel ni de périmètre.

Valider un plan de travail ne signifie pas autoriser son exécution. La séquence décrite en annexe B ne sera exécutée qu'étape par étape, chaque étape faisant l'objet d'une autorisation explicite et distincte du propriétaire. Aucune autorisation permanente n'est déduite du présent document.

### 1.2 Répartition des rôles

Le propriétaire est la seule autorité de décision : fusion des PR, publication, tags, releases, paramètres du dépôt et rulesets. L'assistant rédige, vérifie et propose ; il n'écrit jamais dans le dépôt sans autorisation explicite, tranche par tranche. Cette répartition est celle qui a prévalu pendant toute la phase 0 et elle est maintenue.

## 2. État de référence — Phase 0 verrouillée

### 2.1 Ancres d'intégrité (vérifiées le 25/12/2026)

- **Commit de fusion** `4fad741b9d53a922fc64e975482f79fa5c02b71c2ba8832483d138814f2a63f7` (2026-12-24T01:13:25Z), issu de la fusion de la PR #1 par commit de fusion — deux parents. Il constitue l'ancre d'intégrité du paquet : `manifeste.json` est auto-exclu de son propre hash, c'est le commit de fusion qui l'ancre.
- **Tag** `preuves/phase0-001` pointant sur ce commit.
- **Release** `preuves/phase0-001` publiée le 2026-12-24T11:08:58Z.
- **Rulesets** créés par le propriétaire : `protection-main` (branche par défaut : PR requise avec 0 approbation — configuration solo-mainteneur assumée —, interdiction de suppression et de force-push, historique linéaire non imposé) et `protection-tags-preuves` (motif `preuves/*`).

### 2.2 Vérifications d'intégrité et lecture des chiffres

Effectuées sur clone frais au moment de la fusion, reconfirmées depuis : 48 fichiers (157 601 octets) byte-identiques à la référence locale, comparaison octet par octet ; `verifier_manifeste.py` : 48 empreintes SHA-256 vérifiées, code retour 0 ; contrôle des secrets étendu (regex effectives) : 48 fichiers, 0 occurrence ; 42 ajouts purs, aucun fichier existant modifié ou supprimé.

**Différence entre 42 et 48.** Les « 42 ajouts purs » désignent les fichiers ajoutés par la PR #1 (commits `f2b72d4`, `b68ad3b`, `7a6a2d8`, le 2026-12-24) ; les « 48 fichiers vérifiés » désignent l'arbre complet après fusion. La différence — six fichiers — correspond à l'état du dépôt avant la PR : `README.md` (commit initial `dc0a024`, 2026-12-24T00:17:21Z), puis `.github/PULL_REQUEST_TEMPLATE.md`, `.gitignore`, `CONTRIBUTING.md` et les ADR-01/02 (commit `7b262d9`, 00:17:22Z), l'ADR-02 étant ensuite aligné sur la source v0.1 (commit `21d73b2`, 00:20:02Z). Les 48 fichiers contrôlés incluent donc ces six fichiers préexistants, laissés inchangés par la fusion.

### 2.3 Limites connues

Ces limites sont documentées dans le dépôt ou établies par l'audit ; elles sont reprises, sans minimisation, dans le bilan de l'étape B.

1. **Statut des ADR** : les huit documents v0.1, y compris ADR-01 et ADR-02 déjà intégrés au dépôt, demeurent au statut « Proposé — consolidé, en attente d'acceptation formelle ». La phase 0 ne les a pas acceptés ; le README du prototype l'exclut explicitement (« ce n'est ni une implémentation de production ni l'acceptation d'un ADR »). La formulation antérieure « mis en œuvre de facto » est retirée sur ce point.
2. **Atomicité registre/journal** : le corpus v0.1 (ADR-03) associe un registre et un journal ; l'atomicité entre les deux sources n'est pas démontrée (traitée en §5).
3. **`run_tests.py` réécrit `reports.json`**, fichier versionné (traité en §9.1).
4. **`digest()`** : couvre le contenu des fichiers et les liens, pas les métadonnées.
5. **Cas c12** : validation humaine simulée pour le test ; le nom du validateur n'est pas authentifié.
6. **Auto-vérification** : les cas de référence et le code partagent le même auteur ; c16 (alias d'`eval` non détecté) et c17 (échec d'analyse) sont des limites techniques assumées et documentées.

### 2.4 Réconciliations documentées

**R1 — Secrets : quatre contrôles datés, et l'écart 46/48.** L'écart entre les chiffres, et les formulations apparemment contradictoires « avant fusion » / « re-scan après la fusion », proviennent de l'existence de contrôles distincts, chacun avec son périmètre et sa date :

1. **Contrôle des sorties du paquet** (`controle-secrets.json` v1.1, 2026-12-24T00:00:22Z) : 46 fichiers. Sa note de périmètre précise que `manifeste.json` v1.1 et le fichier de contrôle lui-même sont écrits après le scan, et que le manifeste est re-vérifié en mémoire avant écriture (0 occurrence exigée). Les « patterns » de ce contrôle sont des libellés, pas des expressions régulières. C'est le seul contrôle publié dans le paquet.
2. **Contrôle étendu pré-fusion** : effectué sur le clone frais de la branche, avant la fusion — fenêtre attestée par le message du commit de fusion (2026-12-24T01:13:25Z) qui le documente parmi les « vérifications effectuées avant fusion », et par le script local de re-scan (`scripts/scan_secrets.py`, créé 2026-12-24T00:53:21Z, mention d'origine « vérification indépendante avant fusion »). Regex effectives (jeton GitHub classique, PAT fine-grained, clé AWS, identifiant AWS, PEM, Slack, `sk-`, Google) : 48 fichiers, 0 occurrence. Le corps de la release (2026-12-24T11:08:58Z) reprend ce contrôle comme pré-fusion.
3. **Vérification post-fusion de l'arbre publié** : clone frais de `main` après le tag et la release (2026-12-24T11:41Z, horodatage des fichiers du clone) — comparaison octet par octet 48/48 et `verifier_manifeste.py` : 48 empreintes, code retour 0.
4. **Ré-exécution indépendante du scan étendu, post-fusion** : 25 décembre 2026, 19:53:29 (UTC+1), sur la référence locale et sur le clone frais de `main` — 48 fichiers, 0 occurrence, code retour 0 dans les deux cas ; script conservé, exécution reproductible.

**Décision maintenue : conserver les deux chiffres (46 et 48) en expliquant périmètres et dates ; pas d'erratum** — les éléments publiés démontrent d'eux-mêmes la différence (note de `controle-secrets.json`). La formulation « avant la fusion » de la v0.2 désignait le contrôle n°2, exactement documenté comme pré-fusion par les ancres publiées ; les vérifications n°3 et n°4 sont post-fusion et sont désormais présentées séparément. La contradiction relevée en revue provenait de la confusion entre ces contrôles : elle est levée par la présente énumération.

**R2 — Réseau : niveau de preuve explicite.** Trois constats sont distingués, de valeur probante croissante :

1. absence d'appel réseau dans le code examiné (inspection statique) ;
2. absence de requête réseau observée pendant une exécution (aucune capture n'a été réalisée) ;
3. exécution dans un environnement qui interdit effectivement le réseau (non établie).

La phase 0 ne documente que le premier niveau : le code publié du prototype n'importe aucun module réseau — ses imports se limitent à des modules locaux de la bibliothèque standard (`argparse`, `ast`, `datetime`, `hashlib`, `json`, `pathlib`, `platform`, `shutil`, `sys`, `tempfile`, `warnings`) et à ses modules internes (`detector`, `verifier`, `transitions`) — propriété statique, vérifiable par quiconque lit le code publié. Aucune capture de trafic n'accompagne les exécutions ; l'isolation n'est pas imposée par l'outil, le README du prototype l'assigne explicitement à l'environnement. Par ailleurs, l'acquisition des cibles (clones de `psf/requests` @ `76dfda3` et `paramiko` @ `e930732`) a nécessité le réseau, indépendamment de l'exécution. **Formulation retenue partout : « absence d'appel réseau dans le code examiné »** — jamais « exécution sans réseau observée », ni « isolation démontrée ». Le bilan de l'étape B reprendra cette qualification et son niveau de preuve exact.

**R3 — `digest()` : portée explicite.** L'empreinte couvre le contenu des fichiers et les liens, pas les métadonnées ; « projet inchangé » signifie inchangé en contenu. Le bilan reprendra cette portée exacte, sans généraliser.

**R4 — Cas c12 : qualification exacte.** La validation humaine du cas c12 est simulée pour le test, le validateur n'est pas authentifié. Cette qualification est reprise telle quelle dans le bilan et tous documents dérivés.

**R5 — Reproductibilité.** Le paquet fusionné est intact (§2.2). Une errata ne sera publiée que si le bilan révèle une erreur factuelle dans les éléments publiés ; toute correction se fait par nouveau paquet et errata (cf. CONTRIBUTING), jamais par réécriture de `preuves/**`.

## 3. Étape A — Corpus documentaire v0.1

**Principe : intégration byte-identique, statuts inchangés.** Les six documents v0.1 restants sont intégrés au dépôt avec un contenu identique octet par octet à la source ; seuls les noms de fichiers suivent la convention du dépôt. Le précédent existe : ADR-01 et ADR-02 ont été intégrés byte-identiques avec renommage kebab-case, la provenance étant ancrée dans `preuves/phase0-001/integration-source/README.md` (archive `ForgeMind_v0.1_corrige.zip`, SHA-256 `4190b838e1acda5ab6295f370b5d261615b9d13a24d092944d5063dd0a245f03`).

**Arborescence cible** (noms proposés, à confirmer lors de l'intégration ; contenus inchangés) :

| Document source (v0.1) | Chemin cible proposé |
|---|---|
| ADR-03 Persistance & registre central | `docs/adr/ADR-03-persistance-et-registre-central.md` |
| ADR-04 Orchestration IA & collaboration des agents | `docs/adr/ADR-04-orchestration-ia-et-collaboration-des-agents.md` |
| Addendum normatif | `docs/reference/addendum-normatif-v0.1.md` |
| Catalogue canonique des statuts | `docs/reference/catalogue-canonique-des-statuts-v0.1.md` |
| Matrice de traçabilité | `docs/reference/matrice-de-tracabilite-v0.1.md` |
| Dossier fondateur | `docs/vision/dossier-fondateur-v0.1.md` |

**Deux contrôles distincts, aux procédures et résultats séparés.** L'étape A met en œuvre deux vérifications d'objets différents :

1. **Contrôle historique — paquet de preuves de la phase 0.** `python3 preuves/phase0-001/integration-source/verifier_manifeste.py` : 48 empreintes SHA-256, code retour 0. Il atteste que le paquet publié est intact ; il ne couvre pas les documents intégrés à l'étape A et ne doit jamais être présenté comme les vérifiant.
2. **Contrôle documentaire — les huit documents v0.1.** `docs/empreintes-v0.1.json` enregistre les SHA-256 des huit documents (y compris ADR-01/02 déjà intégrés) et l'ancre de provenance (archive v0.1 et son SHA-256). Procédure, fixée dès à présent : pour chacun des huit documents, comparaison octet par octet du fichier intégré avec la source extraite de l'archive ancrée, et comparaison de son SHA-256 avec l'empreinte du manifeste documentaire. Résultat exigé : un tableau des huit chemins avec statut OK/ÉCART et un code retour 0/1. L'outil — script ou procédure manuelle documentée — est produit à l'étape A et fait partie de la PR d'intégration. Le manifeste documentaire est ancré par le commit de fusion de la PR de l'étape A, selon le même mécanisme que le manifeste des preuves.

**Statuts** : tous les documents demeurent « Proposé — consolidé, en attente d'acceptation formelle ». L'intégration dans le dépôt n'est pas une acceptation.

**Gestion des versions documentaires.** Les documents v0.1 intégrés ne sont jamais modifiés en place. Toute évolution ultérieure d'un document normatif (ADR, référence, vision) produit une nouvelle version du document — v0.2, v0.3… — avec historique des versions et statut explicites ; la proposition d'une nouvelle version se distingue toujours de son acceptation.

**Procédure de vérification** : branche dédiée, PR, puis vérification sur clone frais — exécution des deux contrôles ci-dessus, chacun avec son résultat propre — puis fusion par commit de fusion, jamais squash ni rebase, afin de préserver les ancres et l'historique à deux parents. Porte de validation : le propriétaire valide les deux résultats avant que l'étape B ne démarre.

## 4. Étape B — Bilan formel de la phase 0

**Chemin** : `docs/bilans/bilan-phase0-v1.md`. **Nature** : bilan de qualification de ce qui a été démontré — ce n'est pas une démonstration nouvelle.

Chaque affirmation de la phase 0 y est classée dans l'une des cinq catégories suivantes :

1. **validé expérimentalement** (reproduit, avec preuve) ;
2. **démontré dans un périmètre limité** (vrai dans les conditions observées, sans généralisation) ;
3. **partiellement vérifié** ;
4. **non démontré** ;
5. **hors périmètre**.

À titre indicatif, la reproduction de la suite des 17 cas de référence (sortie identique, code retour 0) relève de la catégorie 1 dans le périmètre de l'environnement d'exécution ; les témoins négatif (`psf/requests` : 0 constat) et positif (`paramiko` : 26 constats R1 — 19 confirmés, 5 non résolus, 2 réfutés) relèvent de la catégorie 2 ; l'absence d'appel réseau dans le code examiné est une propriété statique vérifiable (catégorie 1), tandis que l'atomicité registre/journal et l'isolation effective relèvent de la catégorie 4. Les qualifications définitives sont arrêtées lors de la rédaction du bilan, catégories motivées une à une, chacune avec son niveau de preuve.

Le bilan contient obligatoirement les deux réconciliations documentées (R1 et R2 du §2.4), avec leurs chiffres, périmètres, dates et niveaux de preuve complets. **Porte de validation : le bilan est soumis au propriétaire et validé avant toute publication.**

## 5. Étape C — Cadrage architectural de M1

Objectif : décider l'architecture du couple registre-journal de M1 **avant toute implémentation**, et fixer à cette occasion les critères d'évaluation et le budget temporel de l'étape D. L'étape C ne choisit ni le langage ni le moteur de persistance — elle cadre et fixe les critères du choix (reporté à l'étape D).

Exigences issues de l'audit et des amendements du propriétaire :

1. **Source d'autorité unique ou atomicité démontrée** : pas de couple SQLite + JSONL sans mécanisme d'atomicité démontré entre les deux sources.
2. **Exports JSONL non autoritaires** : les exports sont dérivés du registre, jamais source de vérité.
3. **Journal SQL** : couplage explicite aux migrations ; versionnement distinct du journal envisagé ; la reconstruction du journal n'est jamais supposée automatiquement possible.
4. **Idempotence par catégorie** : le rejeu de chaque catégorie d'opération est sûr et vérifiable.
5. **Migrations** : versionnées et testées, avec stratégie de retour documentée.

**Sortie** : un dossier de cadrage. Les documents v0.1 n'étant jamais modifiés en place (§3), le cadrage se matérialise soit par de nouvelles versions des ADR concernés — avec historique des versions et statut explicites —, soit par de nouveaux ADR. Dans tous les cas, une version proposée se distingue d'une décision acceptée : le passage d'un statut « Proposé » à « Accepté » ne se fait que par décision explicite du propriétaire ; aucun ADR n'est accepté par effet d'annonce.

## 6. Étape D — Évaluation comparative strictement bornée

L'évaluation Python contre Rust est limitée à un **mini-prototype comparatif du couple registre-journal**, et à rien d'autre. Son périmètre se borne aux opérations élémentaires du couple (écriture, lecture, rejeu idempotent, contrôle d'intégrité), avec des critères d'évaluation et un budget temporel fixés à l'étape C et validés par le propriétaire.

**Critères minimaux de comparaison** (la liste définitive et ses seuils sont fixés à l'étape C) : atomicité de l'écriture du couple registre-journal ; comportement à l'interruption ; récupération après interruption ; idempotence du rejeu ; reproductibilité des résultats ; coût de maintenance estimé.

Le mini-prototype n'est pas un début de M1 : aucun code écrit pour l'évaluation n'entre dans le produit sans décision explicite. Les résultats sont livrés sous forme de note comparative avec preuves reproductibles (commandes, empreintes), sans extrapolation au-delà du périmètre évalué. Le code du mini-prototype est archivé ou détruit après l'évaluation, avec un statut explicitement « hors produit ».

## 7. Étape E — Feuille de route M1-M5 et permissions

La feuille de route par tranches M1-M5 introduite par le plan de transition est conservée comme horizon. La présente version n'en redéfinit pas le contenu détaillé : chaque tranche fera l'objet d'un cadrage propre avant implémentation, afin d'éviter toute décision technique prématurée. Deux périmètres seulement sont fixés à ce stade, et ils sont **orthogonaux** :

- **M1 — persistance interne de ForgeMind** : le registre et le journal du système de preuves lui-même (cadrée à l'étape C). M1 n'autorise aucune modification du projet analysé.
- **M3 — capacités du produit vis-à-vis du projet analysé** : strictement en lecture seule — **uniquement `project.read` et `project.inspect`**.

La contrainte de lecture seule s'applique au projet analysé, jamais aux données internes de ForgeMind. M3 reçoit dès maintenant une contrainte fonctionnelle parce qu'il s'agit d'une exigence de périmètre héritée de la phase 0 et des ADR — une borne de sécurité, non une définition fonctionnelle complète. Aucune autre tranche ne reçoit de contrainte à ce stade.

### 7.1 Permissions du produit et autorisation de développement

Les permissions `project.read` et `project.inspect` définissent le périmètre fonctionnel en lecture seule de la première tranche du **produit**. Elles ne constituent pas une autorisation générale de modifier le dépôt ForgeMind, de publier des documents, de fusionner, de créer des tags ou des releases, ni de lancer des opérations externes. Les autorisations de développement sont distinctes, explicites, et données par le propriétaire, étape par étape. Cette distinction est reprise dans le dossier M1 afin qu'aucune confusion entre périmètre produit et autorisation de développement ne puisse subsister.

## 8. Gouvernance et paramètres GitHub

### 8.1 Méthodes de fusion — paramètres généraux du dépôt

La méthode de fusion relève des paramètres généraux des Pull Requests du dépôt, et non du ruleset : un ruleset ne contrôle pas les méthodes de fusion disponibles. Recommandation : dans les paramètres du dépôt (section Pull Requests), laisser « Merge commits » activé et désactiver « Squash and merge » et « Rebase and merge », afin que le commit de fusion à deux parents reste la seule voie de fusion et que les ancres d'intégrité soient préservées. **Action : propriétaire.** Ce point ne peut être confirmé que par la consultation des paramètres du dépôt par le propriétaire.

### 8.2 Rulesets — rôles et limites

`protection-main` (branche par défaut) : PR requise avec 0 approbation — configuration solo-mainteneur assumée —, interdiction de suppression et de force-push, historique linéaire non imposé, ce qui est compatible avec les commits de fusion. `protection-tags-preuves` : protection des tags correspondant au motif `preuves/*`. Limites documentées : les rulesets ne couvrent ni les méthodes de fusion (§8.1), ni ce qui relève des paramètres généraux. CONTRIBUTING, rulesets et paramètres du dépôt doivent décrire la même réalité ; l'harmonisation documentaire suit l'harmonisation effective.

### 8.3 CONTRIBUTING

Documenter : la méthode de fusion obligatoire (commit de fusion, pas de squash ni de rebase) ; l'immuabilité de `preuves/**` (toute correction par nouveau paquet et errata) ; le processus de décision des ADR (statut « Proposé » puis « Accepté » par décision explicite du propriétaire) ; le vocabulaire exact des vérifications (§9.2).

## 9. Intégrité continue et vocabulaire des vérifications

### 9.1 CI et `reports.json` (précision A)

Fait établi : `run_tests.py` réécrit `reports.json` (`pathlib.Path("reports.json").write_text(...)`), un fichier versionné du prototype. Une CI exécutant la suite sur chaque PR modifierait donc le dépôt de travail et rendrait le contrôle instable. Avant de rendre un contrôle obligatoire, l'une des deux solutions suivantes doit être mise en œuvre :

- le runner écrit ses résultats dans un **emplacement temporaire ou explicitement configuré** (variable d'environnement, répertoire hors arbre versionné) ;
- ou l'exécution a lieu dans un **environnement temporaire** (copie de l'arbre, conteneur), sans modifier les références versionnées.

**Principe directeur : la CI doit vérifier les preuves existantes, pas les réécrire silencieusement.** Aucun contrôle CI obligatoire n'est activé avant la mise en œuvre de cette exigence.

**Conservation et rattachement des sorties.** Les sorties de la CI sont conservées et rattachées au commit testé — chaque rapport référence le SHA du commit et l'empreinte de l'arbre vérifié — dans un emplacement distinct des preuves historiques. La CI ne modifie jamais `preuves/**` ni les références versionnées : elle produit des artefacts annexes (journaux, rapports datés), jamais des corrections.

### 9.2 Cas de référence et tests automatisés (précision B)

La suite des **17 cas de référence** (`prototype/phase0/cases/c01` à `c17` + `expected.json`, exécutée par `run_tests.py` : « RESULTAT : conforme », code retour 0, avec la limite c16 documentée) n'est pas une suite de 17 tests unitaires. Tout document ou workflow emploie le vocabulaire exact du dépôt : « cas de référence ». Le workflow appelle les véritables commandes de vérification et de test — par exemple `python3 preuves/phase0-001/integration-source/verifier_manifeste.py` (attendu : 48 empreintes vérifiées, code retour 0) et l'exécution de la suite des cas de référence dans les conditions du §9.1. Aucune étiquette « tests unitaires » n'est apposée sur la suite des cas.

## 10. Conditions préalables au démarrage de M1

La liste ci-dessous consolide les conditions de la v0.1 ; la vérification des huit empreintes documentaires est désormais une condition distincte de celle des 48 empreintes historiques. Le démarrage effectif de M1 exige que les treize conditions soient satisfaites.

1. Paramètres généraux des Pull Requests harmonisés (§8.1).
2. Six documents v0.1 intégrés byte-identiques, statuts inchangés, manifeste documentaire enrichi publié (§3).
3. Contrôle documentaire passé : les huit empreintes de `docs/empreintes-v0.1.json` vérifiées sur clone frais, résultat vérifiable (tableau des huit chemins, code retour 0).
4. Contrôle historique passé : `verifier_manifeste.py`, 48 empreintes, code retour 0 — paquet de preuves intact.
5. Bilan de la phase 0 rédigé, avec les deux réconciliations (R1 et R2) documentées (§4).
6. Bilan validé par le propriétaire, puis publié.
7. Dossier de cadrage M1 (registre, journal, atomicité, idempotence, migrations) décidé et documenté (§5), statuts des ADR mis à jour par décision explicite.
8. Critères d'évaluation et budget temporel de l'étape D fixés et validés (§5).
9. Évaluation comparative bornée exécutée et documentée (§6).
10. Comportement de `run_tests.py` corrigé (sortie hors arbre versionné) avant toute CI obligatoire (§9.1).
11. Vocabulaire des vérifications aligné (cas de référence, pas tests unitaires) dans tous les documents et workflows (§9.2).
12. Distinction permissions du produit / autorisation de développement documentée dans le dossier M1 (§7.1).
13. Décision explicite du propriétaire de démarrer M1, prise après présentation du dossier M1 — la présentation du dossier n'est pas le démarrage.

## 11. Décisions ouvertes

1. **Licence du dépôt** — reportée par le propriétaire, sans échéance fixée.
2. **Choix de persistance et de langage pour M1** — tranché aux étapes C et D, dans les limites fixées.
3. **Acceptation formelle des ADR** — décision du propriétaire lors du cadrage (étape C).
4. **Plateforme et périmètre de la CI** — après mise en œuvre du §9.1.
5. **Errata éventuelle de la phase 0** — seulement si le bilan révèle une erreur factuelle (§2.4 R5).
6. **Nommage définitif des documents cibles** — noms proposés au §3, à confirmer à l'intégration.

## Annexe A — Traçabilité des entrées v0.1 vers v0.2.1

**Bloc 1 — entrées consolidées en v0.2** :

| Entrée | Traitement | Sections |
|---|---|---|
| Audit v0.1 — état de référence et limites | Repris, avec correction de qualification (ADR « Proposé ») | §2 |
| Revue critique — ADR non acceptés par la phase 0 | Correction intégrée et retirée de toutes les formulations | §2.3, §3 |
| Amendement : écart 46/48 | Deux chiffres conservés, périmètres et dates expliqués, pas d'erratum | §2.4 R1, §10 |
| Amendement : réseau | Acquisition vs exécution distinguées, isolation non présentée comme démontrée | §2.4 R2 |
| Amendement : étape D | Mini-prototype registre-journal uniquement, critères et budget fixés à l'étape C | §5, §6 |
| Amendement : journal SQL | Couplage aux migrations, versionnement distinct, reconstruction jamais supposée | §5-3 |
| Emplacement du bilan | `docs/bilans/bilan-phase0-v1.md` | §4 |
| Emplacement du plan | `docs/gouvernance/`, statut « Proposé » tant que non validé | En-tête, §1 |
| Amendement : méthodes de fusion | Paramètres généraux des Pull Requests, pas le ruleset | §8.1 |
| Précision A : CI et `reports.json` | Deux solutions exigées, principe « vérifier, ne pas réécrire » | §9.1, §10 |
| Précision B : cas de référence | Vocabulaire exact du dépôt, véritables commandes appelées | §9.2, §10 |
| Précision C : permissions | Distinction permissions produit / autorisation de développement | §1, §7.1, §10 |

**Bloc 2 — corrections issues de la revue de la v0.2 (25 décembre 2026)** :

| Entrée de la revue | Correction v0.2.1 | Sections |
|---|---|---|
| Chronologie incohérente (dates du 26/12) | Dates du document, des vérifications et du feu vert alignées sur le 25 décembre 2026 | En-tête, §1, §2.1 |
| Vérification des huit documents insuffisamment définie | Deux contrôles distincts : historique (48 empreintes) et documentaire (huit empreintes), procédure et résultat exigés dès maintenant | §3, §10-3 et §10-4 |
| Contradiction sur le contrôle des 48 fichiers | Quatre contrôles datés et sourcés ; le contrôle étendu pré-fusion est celui des ancres publiées, les vérifications post-fusion sont séparées | §2.4 R1 |
| Qualification de l'absence de réseau | Trois niveaux distingués ; seul le premier (inspection statique du code) est documenté ; formulation unique retenue | §2.4 R2 |
| Différence 48 contrôlés / 42 ajouts | Six fichiers préexistants identifiés (commits `dc0a024`, `7b262d9`, `21d73b2`) | §2.2 |
| Gestion des versions documentaires | Jamais de modification en place ; nouvelles versions avec historique et statut explicites | §3, §5 |
| Critères minimaux du mini-prototype | Atomicité, interruption, récupération, idempotence, reproductibilité, coût de maintenance | §6 |
| Séparation fonctionnelle M1/M3 | M1 = persistance interne, sans modification du projet analysé ; M3 = lecture seule sur le projet analysé ; justification de la contrainte M3 | §7 |
| Traçabilité des résultats CI | Sorties conservées et rattachées au commit testé, hors preuves historiques | §9.1 |
| Condition distincte pour les huit empreintes | Condition 3 (documentaire) distincte de la condition 4 (historique) | §10 |

## Annexe B — Séquence d'exécution et portes de validation

Ordre retenu par le propriétaire. Chaque étape requiert une autorisation d'exécution distincte ; l'ordre est séquentiel, et un retour en arrière reste possible à toute porte, avec mise à jour documentaire.

| # | Étape | Porte de validation |
|---|---|---|
| 1 | Harmonisation des paramètres GitHub (propriétaire) | Paramètres confirmés par le propriétaire |
| 2 | Étape A : intégration des six documents et du manifeste enrichi | PR vérifiée, fusion autorisée par le propriétaire |
| 3 | Vérification d'intégrité : contrôles historique et documentaire | 48 empreintes vérifiées, code retour 0 ; huit empreintes documentaires vérifiées, code retour 0 |
| 4 | Étape B : bilan de la phase 0, deux réconciliations documentées | Projet de bilan soumis |
| 5 | Validation du bilan avant publication | Décision explicite du propriétaire |
| 6 | Étape C : cadrage architectural de M1 | Dossier de cadrage validé |
| 7 | Étape D : comparaison technique strictement bornée | Note comparative validée |
| 8 | Présentation du dossier M1 et décision explicite avant implémentation | Feu vert M1 du propriétaire |

Le présent document est validé par le propriétaire le 25 décembre 2026. Sa validation n'autorise, à elle seule, que son intégration documentaire selon la procédure du §3 ; chaque étape ultérieure fera l'objet d'une autorisation distincte du propriétaire. La v0.2.1 est une correction ciblée : elle ne modifie ni l'architecture ni l'ordre d'exécution retenus en v0.2 ; l'harmonisation documentaire du 26 décembre 2026 ne modifie ni l'identifiant, ni la version, ni les décisions.

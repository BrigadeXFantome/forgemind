ForgeMind — Matrice de traçabilité v0.1

Statut : Proposé — consolidé, en attente d'acceptation formelle
Version : 0.1
Nature : Document complémentaire de pilotage
Document de référence : ForgeMind — Dossier fondateur v0.1

---

1. Objet et positionnement

La présente matrice établit les correspondances entre les dimensions de qualité définies dans le Dossier fondateur, les domaines d'audit dans lesquels elles doivent être évaluées et les phases au cours desquelles les capacités correspondantes seront progressivement développées.

Elle poursuit quatre objectifs :

1. Vérifier la cohérence entre les ambitions fonctionnelles et les capacités prévues.
2. Identifier les domaines couverts, partiellement couverts ou encore absents.
3. Relier les évaluations à des preuves identifiables et vérifiables.
4. Piloter le développement de ForgeMind sans perdre de vue les exigences de qualité, de sécurité et de gouvernance.

Cette matrice est un document complémentaire autonome. Elle ne modifie pas le contenu du Dossier fondateur v0.1.

1.1. Principes directeurs

- Une capacité annoncée n'est pas une capacité démontrée.
- Une analyse ne constitue pas automatiquement une preuve.
- Une absence de détection ne démontre pas l'absence de défaut.
- Toute conclusion doit être proportionnée aux preuves disponibles.
- Les limites et incertitudes doivent être explicites.
- Une amélioration n'est considérée comme démontrée qu'après vérification.
- Une décision d'application reste distincte d'une validation technique.
- Aucune dimension de qualité ne doit être artificiellement masquée par un score global.
- Les preuves, les constats et les conclusions doivent conserver des identités et des rôles distincts.
- Les états de couverture du référentiel ne doivent pas être confondus avec les statuts opérationnels.

---

2. Matrice de couverture — Dimensions de qualité × Domaines d'audit

2.1. Périmètre des domaines

Les huit domaines initiaux du Dossier fondateur sont conservés :

1. Code et conception.
2. Architecture.
3. Sécurité.
4. Fiabilité.
5. Tests et validation.
6. Maintenance et évolutivité.
7. Performance et ressources.
8. Portabilité.

Deux domaines complémentaires sont proposés dans cette matrice de travail :

9. Documentation.
10. Observabilité.

Leur présence ici ne modifie pas rétroactivement la définition du Dossier fondateur v0.1. Leur intégration formelle au référentiel fondateur nécessitera une décision distincte.

2.2. Légende

- ● Direct : le domaine contribue directement à l'évaluation de la dimension.
- ◐ Indirect : le domaine fournit des informations ou éléments complémentaires.
- — Non identifié : aucune relation principale n'est retenue à ce stade.

L'absence de relation principale ne signifie pas qu'aucune influence secondaire n'existe.

2.3. Matrice

| Dimension de qualité | Code / conception | Architecture | Sécurité | Fiabilité | Tests | Maintenance | Performance | Portabilité | Documentation* | Observabilité* |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Fiabilité | ● | ● | ◐ | ● | ● | ◐ | ◐ | ◐ | — | ● |
| Sécurité | ● | ● | ● | ◐ | ● | ◐ | — | ◐ | — | ◐ |
| Qualité architecturale | ● | ● | ◐ | ● | ◐ | ● | ◐ | ◐ | ◐ | — |
| Maintenabilité | ● | ● | — | ◐ | ◐ | ● | — | ◐ | ● | — |
| Qualité des tests | ◐ | ◐ | ◐ | ● | ● | ◐ | ◐ | ◐ | — | ◐ |
| Performance | ◐ | ● | — | ◐ | ● | — | ● | ◐ | — | ● |
| Portabilité | ◐ | ● | ◐ | ◐ | ● | ◐ | ◐ | ● | ◐ | — |
| Documentation | ◐ | ◐ | ◐ | ◐ | ◐ | ● | — | ◐ | ● | — |
| Évolutivité | ● | ● | ◐ | ◐ | ◐ | ● | ◐ | ● | ◐ | — |
| Observabilité | ◐ | ● | ◐ | ● | ◐ | ◐ | ● | ◐ | — | ● |
| Résilience | ◐ | ● | ◐ | ● | ● | ◐ | ◐ | ◐ | — | ● |
| Maîtrise des dépendances | ◐ | ◐ | ● | ◐ | ◐ | ● | ◐ | ● | — | — |

Domaines complémentaires proposés.

2.4. Lecture et limites

Cette matrice représente une cartographie initiale des relations entre dimensions et domaines d'audit.

Elle ne constitue pas encore une spécification exhaustive des contrôles à réaliser.

Chaque relation directe devra progressivement être associée à des indicateurs, des méthodes d'analyse et des preuves adaptées.

Une dimension peut nécessiter plusieurs domaines d'audit. Inversement, un domaine peut contribuer à plusieurs dimensions.

Aucune relation ne doit être interprétée comme une garantie automatique de conformité.

Les correspondances proposées pourront évoluer lorsque les méthodes d'évaluation et les capacités concrètes de ForgeMind seront précisées. Toute évolution importante devra rester traçable.

---

3. Matrice de développement — Dimensions × Phases

3.1. Phases de référence

La planification s'appuie sur les huit phases du Dossier fondateur :

- P0 — Fondations : définition des principes, contrats, exigences et critères de validation.
- P1 — Socle technique : construction des mécanismes communs et de l'infrastructure fondamentale.
- P2 — Intelligence d'audit : développement des premières capacités concrètes d'analyse et de diagnostic.
- P3 — Référentiel qualité : structuration des dimensions, indicateurs, mesures et évaluations.
- P4 — Collaboration intelligente : intégration des modèles, agents spécialisés et mécanismes de vérification.
- P5 — Atelier d'ingénierie : conception, expérimentation et validation en environnement contrôlé.
- P6 — Évolution contrôlée : préparation, autorisation, application et vérification des changements.
- P7 — Écosystème : extension des intégrations, environnements et capacités complémentaires.

Ces phases constituent une trajectoire indicative. Elles ne signifient pas qu'une dimension cesse d'être prise en compte après son introduction.

3.2. Légende

- ● Introduction ou renforcement majeur : capacité développée ou considérablement renforcée.
- ◐ Préparation, suivi ou consolidation : capacité secondaire, dépendance ou amélioration progressive.
- — Non prioritaire dans cette phase : aucun développement spécifique principal identifié.

3.3. Matrice

Dimension| P0| P1| P2| P3| P4| P5| P6| P7| Dépendances principales
Fiabilité| ◐| ●| ●| ●| ◐| ●| ●| ◐| P1 : état et journaux ; P2 : tests et diagnostics
Sécurité| ◐| ●| ●| ●| ●| ●| ●| ●| P1 : permissions et isolation ; P6 : autorisations
Qualité architecturale| ◐| ●| ◐| ●| ◐| ●| ●| ◐| P2 : graphe et dépendances ; P3 : maturité
Maintenabilité| ◐| ●| ●| ●| ◐| ●| ●| ◐| P2 : complexité et duplication
Qualité des tests| ◐| ●| ●| ●| ●| ●| ●| ◐| P2 : exécution et assertions ; P5 : expérimentation
Performance| ◐| ●| ◐| ●| ◐| ●| ●| ◐| P1 : métrologie ; P5 : comparaison isolée
Portabilité| ◐| ●| ◐| ◐| ◐| ●| ●| ●| P1 : compatibilité et modes dégradés
Documentation| ◐| ●| ●| ●| ◐| ●| ●| ●| P2 : extraction ; P3 : traçabilité
Évolutivité| ◐| ●| ◐| ●| ●| ●| ●| ●| P3 : contrats et versions ; P6 : migrations
Observabilité| ◐| ●| ●| ●| ●| ●| ●| ●| P1 : journaux et traces ; P6 : audit des actions
Résilience| ◐| ●| ●| ●| ●| ●| ●| ●| P1 : reprise et interruptions ; P6 : réversibilité
Maîtrise des dépendances| ◐| ●| ●| ◐| ◐| ●| ●| ●| P1 : inventaire ; P2 : vulnérabilités et licences

Les dépendances principales indiquées dans la dernière colonne constituent des relations de planification. Elles identifient des prérequis ou capacités contributives, mais ne représentent ni une liste exhaustive des livrables d'une phase ni une garantie de disponibilité à son terme.

3.4. Interprétation de P0 et P1

P0 ne doit pas être interprétée comme une phase de couverture fonctionnelle complète.

Elle établit les exigences, principes, contrats et conditions nécessaires à la construction future des capacités.

P1 introduit les mécanismes techniques communs qui permettront de développer et de contrôler ces capacités.

Les premières évaluations effectives des projets apparaissent principalement en P2.

La présence de ● en P1 indique une introduction ou un renforcement du socle nécessaire à une dimension. Elle ne signifie pas que tous les contrôles associés à cette dimension doivent être implémentés dès P1.

En particulier, les dépendances mentionnées dans la dernière colonne sont des orientations de planification. Elles devront être affinées lors du cadrage architectural. Elles ne constituent pas des engagements de périmètre exhaustif pour chaque phase.

---

4. Exigences transversales

Certaines exigences ne correspondent pas à une seule dimension de qualité. Elles doivent être respectées durant l'ensemble du cycle de développement.

Exigence transversale| P0| P1| P2| P3| P4| P5| P6| P7
Gouvernance et permissions| G| G| G| G| G| G| G| G
Preuves et traçabilité| G| G| G| G| G| G| G| G
Sécurité et confidentialité| G| G| G| G| G| G| G| G
Respect des autorisations| G| G| G| G| G| G| G| G
Gestion des limites et incertitudes| G| G| G| G| G| G| G| G
Réversibilité des opérations| ◐| G| G| G| G| G| G| G
Gestion des dégradations| G| G| G| G| G| G| G| G

G : garde-fou transversal obligatoire.

Un garde-fou ne signifie pas que toute l'implémentation technique correspondante est déjà disponible. Il signifie que les capacités développées doivent respecter cette exigence et que les limites éventuelles doivent être explicites.

Une dégradation technique ne doit jamais supprimer silencieusement une garantie de sécurité ou de gouvernance.

Les mécanismes concrets permettant de satisfaire ces exigences pourront être introduits progressivement. Leur disponibilité partielle ne dispense pas de respecter les limites et interdictions applicables.

---

5. Référentiel des preuves et indicateurs

5.1. Principes

Chaque indicateur utilisé par ForgeMind doit être traçable et contextualisé.

La présence d'une mesure ne suffit pas à justifier une conclusion. Sa méthode, sa provenance, son périmètre et ses limites doivent être connus.

La matrice distingue trois objets complémentaires :

- Indicateur : décrit ce que ForgeMind cherche à mesurer ou à évaluer.
- Preuve : documente les éléments utilisés pour étayer ou contredire un résultat.
- Conclusion : interprétation formulée à partir des éléments disponibles, dans un périmètre déterminé.

Un indicateur ne constitue pas automatiquement une preuve. Une preuve ne constitue pas automatiquement une conclusion. Une conclusion doit rester proportionnée aux éléments qui l'étayent.

Le modèle de preuve de référence est défini par ADR-01 — Preuves et traçabilité. La matrice en précise les usages pour le pilotage des dimensions de qualité.

5.2. Champs obligatoires des indicateurs

Chaque indicateur doit comporter :

1. Un identifiant stable.
2. La dimension de qualité concernée.
3. La méthode de mesure.
4. La source des données.
5. Le périmètre et l'environnement de mesure.
6. La date et la version de la mesure.
7. Le niveau de confiance qualitatif associé à la conclusion.
8. Les limites connues et biais méthodologiques.
9. Le critère d'acceptation, lorsqu'il est applicable.
10. Les références aux preuves associées, lorsqu'elles existent.

Ces informations décrivent l'indicateur et son résultat. Elles ne remplacent pas l'enveloppe de preuve définie par ADR-01.

5.3. Enveloppe de preuve et provenance

Les preuves utilisées pour étayer les évaluations doivent respecter le cadre de référence défini dans ADR-01.

L'enveloppe minimale de preuve comprend notamment :

- "schema_version" ;
- "evidence_id" ;
- "evidence_type" ;
- "source" ;
- "scope" ;
- "collected_at" ;
- "integrity_status" ;
- "reproducibility_status" ;
- "confidence_level" ;
- "confidence_justification" ;
- "limitations" ;
- "content_reference".

La provenance nécessaire à l'interprétation d'une preuve doit être accessible et suffisamment précise.

Elle doit notamment permettre, lorsque cela est pertinent, d'identifier :

- le projet concerné ;
- sa version ou son état de référence ;
- le périmètre évalué ;
- l'environnement d'exécution ;
- l'outil ou le moteur d'analyse ;
- sa version ;
- sa configuration et ses paramètres ;
- la date de collecte ;
- les conditions de reproduction ;
- les transformations éventuellement appliquées aux données.

Les preuves et leurs références doivent respecter les règles d'intégrité, de reproductibilité, de confidentialité et de traçabilité définies par ADR-01.

Une référence vers une preuve ne dispense pas de préserver les informations nécessaires à son interprétation.

5.4. Niveaux de confiance

Niveau| Définition
Indéterminé| Preuves insuffisantes pour évaluer la conclusion.
Faible| Indices indirects, incomplets ou difficilement reproductibles.
Moyen| Éléments vérifiables, mais couverture ou reproductibilité limitée.
Élevé| Preuves directes, reproductibles et suffisamment étendues au regard du périmètre annoncé.

Ces niveaux sont qualitatifs et non probabilistes.

Ils ne constituent pas une probabilité statistique de correction.

La confiance doit être attribuée à une conclusion déterminée, et non globalement à un projet ou à un outil.

Elle doit être justifiée par les preuves disponibles, leur qualité, leur couverture, leur reproductibilité et leurs limites.

Le niveau de confiance d'une preuve ne se transfère pas automatiquement à une conclusion qui en découle. Une conclusion doit faire l'objet de sa propre appréciation.

Les niveaux de confiance ne doivent pas être interprétés comme une échelle universelle indépendante du contexte. Leur attribution doit tenir compte de la nature de la conclusion et du périmètre réellement évalué.

5.5. Preuves primaires et limites méthodologiques

Dimension| Preuves primaires attendues| Limites et pièges méthodologiques
Fiabilité| Rapports de tests, taux d'échec, scénarios de reproduction| Un test réussi ne prouve pas l'absence de défaut hors périmètre.
Sécurité| Résultats d'analyse, vulnérabilités étayées, contrôles d'accès| Faux positifs statiques ; exclusion des secrets et données sensibles des artefacts.
Architecture| Graphes de dépendances, cycles, couplage, frontières| Un couplage apparent peut être légitime, par exemple avec des façades ou adaptateurs.
Maintenabilité| Complexité, duplication, lisibilité, évolution du code| Les métriques locales peuvent être trompeuses sans contexte fonctionnel.
Tests| Couverture ciblée, qualité des assertions, tests instables| Une couverture élevée peut coexister avec des assertions faibles.
Performance| Benchmarks reproductibles, p95/p99, consommation CPU et mémoire| Bruit environnemental et variabilité matérielle.
Portabilité| Matrices d'exécution par système, architecture et runtime| Divergences silencieuses de comportement entre environnements.
Documentation| Cohérence code/spécification, fraîcheur, couverture d'API| Une documentation peut être présente mais obsolète ou trompeuse.
Évolutivité| Compatibilité ascendante, impact des changements| Rétrocompatibilité non testée sur les données existantes.
Observabilité| Corrélation journaux/traces/métriques, temps de diagnostic| Un volume excessif de journaux peut masquer les signaux utiles.
Résilience| Tests d'interruption, reprise partielle, restauration| Une restauration non testée en conditions représentatives reste une hypothèse.
Maîtrise des dépendances| Inventaire/SBOM, vulnérabilités, licences, provenance et maintenance amont| Les dépendances transitives et dépôts abandonnés peuvent être négligés.

5.6. Règle de conclusion

Toute conclusion issue d'un indicateur doit préciser :

- ce qui a effectivement été vérifié ;
- ce qui n'a pas été vérifié ;
- les preuves disponibles et leurs références ;
- les limites de l'analyse ;
- le niveau de confiance et sa justification ;
- les éventuelles conditions nécessaires à une validation ultérieure.

Une absence de preuve ne doit jamais être présentée comme une preuve d'absence.

Les éléments contradictoires doivent être conservés et traités selon les règles d'arbitrage définies par ADR-01.

Une conclusion non résolue doit rester identifiée comme telle. ForgeMind ne doit pas forcer une conclusion pour donner une apparence artificielle de complétude.

---

6. Registre des lacunes et des décisions

6.1. États de couverture autorisés

État| Définition
Non couvert| Aucune capacité ou méthode de contrôle disponible.
Prévu| Capacité identifiée et planifiée, mais non encore disponible.
Partiellement couvert| Une partie du périmètre est prise en charge.
Couvert avec preuves| Capacité disponible et résultats étayés par des preuves adaptées.
Validé| Capacité évaluée selon des critères d'acceptation définis et résultats validés dans le périmètre concerné.

Ces états ne constituent pas un score global.

Ils doivent être associés à un périmètre, une version et une date d'évaluation.

Une validation ne vaut que pour les conditions et le périmètre effectivement testés. Elle n'est pas une garantie permanente.

Les états de couverture sont des états de pilotage du référentiel. Ils sont indépendants des familles de statuts opérationnels définies dans le catalogue canonique des statuts.

Ils ne remplacent ni les statuts des constats, ni ceux des recommandations, expérimentations, autorisations, applications et vérifications.

En particulier :

- « Couvert avec preuves » ne signifie pas que tous les critères d'acceptation sont satisfaits.
- « Validé » exige des critères explicites et une validation dans un périmètre défini.
- Un statut opérationnel ne détermine pas automatiquement l'état de couverture d'une dimension.
- Un état de couverture ne confère aucune autorisation d'exécution ou d'application.

6.2. Registre initial

ID| Lacune ou écart identifié| Impact potentiel| Décision ou traitement proposé
GAP-01| Documentation et Observabilité ne figurent pas explicitement parmi les huit domaines initiaux d'audit.| Évaluation incomplète de deux dimensions de qualité.| Les suivre comme domaines complémentaires dans cette matrice ; décider ultérieurement de leur intégration formelle.
GAP-02| Les risques liés aux dépendances ne sont pas suffisamment différenciés.| Confusion entre risque de sécurité, risque juridique et risque de pérennité.| Définir quatre familles : sécurité, juridique, chaîne d'approvisionnement et pérennité.
GAP-03| Le schéma minimal partagé des preuves entre moteurs et agents est défini au niveau conceptuel, mais sa réalisation et sa validation restent à établir.| Incompatibilités entre producteurs et consommateurs de preuves, conclusions difficiles à arbitrer ou à reproduire.| S'appuyer sur le cadre de preuve défini par ADR-01 ; réaliser, intégrer et valider le schéma partagé.
GAP-04| Les mécanismes techniques d'isolation et de dégradation maîtrisée doivent encore être implémentés et validés dans des environnements aux ressources limitées.| Exécution insuffisamment maîtrisée ou refus excessif de capacités.| S'appuyer sur les principes normatifs et ADR-02 ; définir, implémenter et tester les mécanismes de dégradation, d'isolation et de reprise.
GAP-05| Les familles de statuts et leurs distinctions conceptuelles sont définies, mais leur cohérence d'implémentation et leur intégration restent à vérifier.| Confusion entre constats, recommandations, expérimentations, autorisations, applications et vérifications.| S'appuyer sur le catalogue canonique et l'Addendum normatif ; vérifier les transitions, les usages et leur intégration dans les composants concernés.

Les traitements proposés distinguent la définition conceptuelle, la formalisation normative, l'implémentation et la validation. Une lacune ne doit pas être déclarée résolue au seul motif qu'un principe ou un modèle documentaire a été défini.

6.3. Classification des risques liés aux dépendances

Les indicateurs associés à la maîtrise des dépendances devront distinguer :

1. Sécurité : vulnérabilités connues, CVE et exposition.
2. Juridique : licences, obligations et restrictions de redistribution.
3. Chaîne d'approvisionnement : provenance, intégrité, authenticité et reproductibilité.
4. Pérennité : maintenance amont, obsolescence, disponibilité et compatibilité.

Ces familles peuvent partager certaines sources, mais leurs conclusions doivent rester distinctes.

Un même composant peut présenter plusieurs catégories de risques. Leur regroupement dans une seule appréciation ne doit pas masquer les différences de nature, de gravité ou de traitement.

6.4. Séparation des familles de statuts

La matrice identifie cinq familles indépendantes, définies dans le catalogue canonique des statuts :

- Constats : cycle de qualification d'un élément de connaissance relatif à un problème ou à un élément observé.
- Recommandations : état d'une proposition d'amélioration.
- Expérimentations : état d'un essai réalisé en environnement contrôlé.
- Autorisations : état de la permission accordée pour une opération déterminée.
- Applications et vérifications : état de l'exécution effective et de la validation après changement.

Les observations, preuves et artefacts sont des objets documentaires distincts. Ils ne constituent pas des familles de statuts supplémentaires.

Une observation décrit un élément observé. Un constat peut être enregistré à partir de cette observation, puis suivre son propre cycle de qualification.

Le statut "observed" correspond à l'état initial d'un constat enregistré à partir d'une observation. Il ne représente pas un statut de l'objet documentaire Observation.

Les preuves étayent ou contredisent les constats et conclusions. Leur intégrité, leur reproductibilité et leur provenance sont gérées comme des propriétés distinctes, conformément à ADR-01.

Les arbitrages représentent l'état de résolution d'une question ou d'une contradiction. Ils ne remplacent pas le statut du constat concerné.

En conséquence :

- Un constat confirmé ne signifie pas que sa correction est autorisée.
- Une expérimentation techniquement réussie ne signifie pas qu'une modification peut être appliquée.
- Une opération achevée ne signifie pas nécessairement que son résultat est validé.
- Une preuve enregistrée ne constitue pas automatiquement une conclusion démontrée.
- Une autorisation accordée ne garantit pas la réussite technique de l'opération.

La définition normative détaillée des statuts et de leurs transitions relève du catalogue canonique et de l'Addendum normatif.

---

7. Règles d'utilisation et de maintenance

7.1. Utilisation pendant le développement

À chaque phase, la matrice doit permettre de répondre aux questions suivantes :

- Quelles dimensions sont concernées ?
- Quels domaines d'audit sont impliqués ?
- Quelles capacités doivent être introduites ou renforcées ?
- Quelles dépendances doivent être satisfaites ?
- Quelles preuves permettront de vérifier les résultats ?
- Quelles limites restent connues ?
- Quels garde-fous doivent être respectés ?

7.2. Évaluation des capacités

Une capacité ne doit pas passer à l'état « couvert avec preuves » sans éléments vérifiables.

Le passage à « validé » exige des critères d'acceptation adaptés et une validation dans un périmètre défini.

Les résultats doivent être réévalués lorsque les conditions changent de manière significative : évolution de l'environnement, modification d'une dépendance, changement d'architecture ou nouvelle version du composant concerné.

La validation doit conserver une portée explicite. Elle ne doit pas être généralisée à des environnements, versions ou configurations qui n'ont pas été évalués.

7.3. Évolution du référentiel

Toute modification importante de la matrice doit être traçable.

Les évolutions doivent préciser :

- la modification effectuée ;
- sa justification ;
- les dimensions et domaines concernés ;
- les phases impactées ;
- les conséquences sur les indicateurs et preuves ;
- la date et la version de référence.

Les extensions proposées ne doivent pas être considérées comme des décisions acquises sans validation explicite.

Une évolution de la matrice ne modifie pas automatiquement le Dossier fondateur, le catalogue canonique, l'Addendum normatif ou les ADR associés. Les documents concernés doivent faire l'objet de leurs propres décisions de modification.

7.4. Indépendance vis-à-vis des outils

La matrice définit les objectifs d'évaluation, pas une obligation d'utiliser une technologie ou un outil déterminé.

Les moteurs d'analyse, outils de mesure, modèles et agents pourront évoluer sans modifier automatiquement les exigences de qualité.

Une substitution d'outil ne dispense jamais de démontrer que les résultats restent suffisamment fiables et traçables.

La continuité des preuves, de leur provenance et de leur interprétation doit être préservée lorsque les outils ou méthodes évoluent.

---

8. Relations avec les prochains travaux

Travail ultérieur| Relation avec la matrice
Addendum normatif| Formalisation des statuts, permissions, autonomie et dégradation maîtrisée.
ADR-01 — Preuves et traçabilité| Modèle de preuve, provenance, confiance et arbitrage des conclusions.
ADR-02 — Isolation et exécution| Exécution contrôlée, permissions, limites et environnements dégradés.
ADR-03 — Persistance et registre central| Persistance, cohérence, reprise et évolution des données.
ADR-04 — Orchestration IA et collaboration des agents| Gouvernance de l'orchestration, collaboration, indépendance fournisseur et vérification des résultats.

Ces relations constituent des orientations de travail et ne préjugent pas des décisions techniques qui seront prises dans les ADR.

Les intitulés indiqués correspondent aux intitulés documentaires de référence retenus pour les travaux de consolidation. Leur mention ne vaut pas, à elle seule, acceptation formelle des documents concernés.

Les responsabilités respectives restent distinctes :

- ADR-01 définit les exigences relatives aux preuves et à leur traçabilité.
- ADR-02 encadre l'isolation, l'exécution et les conditions de dégradation.
- ADR-03 définit les responsabilités et garanties relatives à la persistance et au registre central.
- ADR-04 encadre l'orchestration IA, la collaboration des agents et la séparation des responsabilités de gouvernance et d'exécution.

---

9. Critères de stabilisation

La matrice pourra être considérée comme stabilisée lorsque :

- les dimensions de qualité et les domaines d'audit seront cohérents ;
- les deux domaines complémentaires seront clairement distingués des huit domaines initiaux ;
- les correspondances et les phases de développement seront suffisamment justifiées ;
- les exigences transversales seront séparées de la couverture fonctionnelle ;
- le cadre minimal de preuve sera défini et cohérent avec ADR-01 ;
- les niveaux de confiance et les états de couverture ne seront pas confondus ;
- les lacunes initiales seront enregistrées et disposeront d'un traitement prévu ;
- les relations avec les travaux normatifs et architecturaux seront explicites ;
- les distinctions entre observations, constats, preuves, arbitrages et statuts opérationnels seront cohérentes ;
- les états de couverture seront utilisés comme instruments de pilotage et non comme autorisations ou statuts d'exécution.

La stabilisation de cette matrice ne signifie pas que toutes les capacités de ForgeMind sont déjà réalisées.

Elle signifie que leur couverture attendue, leur méthode d'évaluation et les lacunes connues disposent d'un cadre de référence cohérent.

---

10. Conclusion

La matrice de traçabilité constitue un instrument de cohérence et de pilotage pour ForgeMind.

Elle relie les ambitions du Dossier fondateur aux capacités qui devront être construites, aux preuves qui permettront de les évaluer et aux décisions nécessaires pour combler les lacunes.

Son objectif n'est pas de produire une impression artificielle de maîtrise, mais de rendre visible l'état réel du projet, ses progrès, ses limites et ses incertitudes.

ForgeMind doit pouvoir démontrer ce qu'il sait faire, identifier ce qu'il ne sait pas encore faire et expliquer pourquoi ses conclusions sont justifiées.

Principe directeur : aucune capacité ne doit être considérée comme maîtrisée sans preuve adaptée à son périmètre.

---

Fin du document — ForgeMind : Matrice de traçabilité v0.1

Statut : Proposé — consolidé, en attente d'acceptation formelle.
Relation documentaire : Complément distinct de ForgeMind — Dossier fondateur v0.1.
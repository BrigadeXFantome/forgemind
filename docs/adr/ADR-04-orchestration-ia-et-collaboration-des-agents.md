ForgeMind — ADR-04 : Orchestration IA & collaboration des agents

Identifiant : ADR-04
Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Catégorie : Architecture — intelligence artificielle, orchestration et agents
Document de référence : ForgeMind — Dossier fondateur v0.1

Dépendances :

- ADR-01 — Preuves & traçabilité v0.1
- ADR-02 — Isolation & exécution v0.1
- ADR-03 — Persistance & registre central v0.1

Documents normatifs associés :

- Addendum normatif v0.1
- Catalogue canonique des statuts v0.1

---

1. Contexte et problème

ForgeMind a vocation à mobiliser plusieurs formes d'intelligence logicielle pour comprendre, analyser, diagnostiquer, concevoir, expérimenter et accompagner l'évolution de projets.

Ces capacités peuvent être assurées par :

- un ou plusieurs modèles d'intelligence artificielle ;
- des agents spécialisés ;
- des moteurs d'analyse déterministes ;
- des outils logiciels ;
- des services externes ;
- des composants internes ;
- des mécanismes de validation et de contrôle.

La collaboration de ces composants peut enrichir les analyses et permettre de traiter des problèmes complexes.

Elle introduit également des risques :

- décisions contradictoires ;
- conclusions insuffisamment justifiées ;
- duplication des opérations ;
- perte de contexte ;
- propagation d'erreurs ;
- délégation excessive ;
- escalade de permissions ;
- divulgation de données sensibles ;
- dépendance à un fournisseur ;
- répétition incontrôlée d'actions ;
- impossibilité de reconstituer les responsabilités ;
- confusion entre une proposition d'agent et une décision autorisée.

Une architecture dans laquelle les agents peuvent librement se transmettre des instructions, des permissions ou des capacités ne permet pas de garantir une gouvernance cohérente.

ForgeMind DOIT donc organiser la collaboration des intelligences autour d'un mécanisme d'orchestration contrôlé, traçable et indépendant des fournisseurs de modèles.

2. Décision

ForgeMind adopte une orchestration centralement gouvernée, modulaire et indépendante des fournisseurs d'intelligence artificielle.

L'orchestration repose sur les principes suivants :

1. la gouvernance et la politique conservent l'autorité sur les permissions et les autorisations ;
2. l'orchestrateur coordonne les tâches, les agents, les outils et les demandes de transition, sans se substituer à l'autorité de gouvernance ;
3. le registre central fait autorité sur les états opérationnels enregistrés et les transitions acceptées et persistées ;
4. les agents interviennent dans un périmètre de mission défini ;
5. les résultats des agents sont traités comme des propositions ou des éléments d'information à évaluer ;
6. les permissions et autorisations sont contrôlées indépendamment des agents ;
7. les décisions importantes DOIVENT être justifiées et traçables ;
8. les agents NE DOIVENT PAS élargir leurs propres capacités ni celles des composants délégués ;
9. les modèles et fournisseurs PEUVENT être remplacés sans remettre en cause les règles fondamentales de gouvernance ;
10. les opérations sensibles restent soumises à ADR-02 ;
11. les états, événements et résultats sont suivis selon ADR-03 ;
12. les preuves et conclusions respectent ADR-01.

La collaboration multi-agents constitue un moyen d'améliorer les capacités de ForgeMind. Elle ne constitue pas une autorité autonome indépendante de sa gouvernance.

Aucune responsabilité de coordination, d'analyse ou de consolidation ne confère à l'orchestrateur un pouvoir autonome d'autorisation. Toute transition d'état DOIT respecter les conditions de gouvernance applicables et être enregistrée conformément à ADR-03.

3. Architecture d'orchestration

3.1 Principe général

L'orchestrateur coordonne les tâches, les agents, les outils et les résultats.

Il est responsable de l'organisation du travail et de la prise en compte des règles applicables. Il ne détient pas, de ce seul fait, le pouvoir de délivrer ou de modifier une autorisation.

L'orchestrateur DOIT pouvoir :

- recevoir une demande ;
- identifier le périmètre de travail ;
- décomposer une tâche lorsque cela est utile ;
- sélectionner les capacités nécessaires ;
- définir les contraintes de mission ;
- solliciter les contrôles de permissions et d'autorisations ;
- distribuer les tâches dans les limites autorisées ;
- recueillir les résultats ;
- évaluer les contradictions ;
- demander des vérifications complémentaires ;
- consolider les conclusions ;
- présenter les décisions nécessitant une validation humaine ;
- demander l'enregistrement des événements et résultats pertinents.

L'orchestrateur DOIT vérifier que les conditions préalables à une opération sont satisfaites avant de demander son lancement. Cette vérification ne lui confère pas le pouvoir de créer, d'étendre ou de remplacer une autorisation.

3.2 Séparation des responsabilités

L'architecture DOIT distinguer au minimum les responsabilités fonctionnelles suivantes.

Orchestration

Coordination des tâches, des dépendances, des agents et des résultats. L'orchestrateur prépare et coordonne les opérations, demande les contrôles nécessaires et sollicite les transitions auprès du registre central.

Politique et gouvernance

Contrôle des permissions, délivrance, refus et révocation des autorisations, niveaux d'autonomie, conditions de délégation et règles de sécurité. Cette responsabilité constitue l'autorité décisionnelle en matière de gouvernance.

Registre central et persistance

Enregistrement des états opérationnels, des événements et des transitions acceptées et persistées. Le registre central constitue l'autorité sur l'état opérationnel enregistré conformément à ADR-03. Il vérifie les conditions requises pour accepter une transition, notamment l'existence et la validité des autorisations nécessaires, sans pouvoir les créer ou les étendre.

Exécution et outils

Accès contrôlé aux capacités techniques, aux environnements et aux ressources.

Intelligence et raisonnement

Analyse, génération d'hypothèses, interprétation, planification et formulation de propositions.

Preuves et validation

Collecte, qualification et vérification des éléments qui soutiennent les conclusions.

Persistance et mémoire

Enregistrement des états, événements, décisions et informations de projet conformément à ADR-03.

Ces responsabilités PEUVENT être implémentées dans des composants distincts ou regroupés selon les contraintes techniques. Leur séparation fonctionnelle DOIT néanmoins rester identifiable.

Le regroupement technique de plusieurs responsabilités NE DOIT PAS supprimer les contrôles, les limites d'autorité ou la traçabilité qui leur sont associés.

3.3 Séparation des autorités

ForgeMind DOIT distinguer les trois autorités suivantes :

Autorité de gouvernance et de politique

Elle décide de l'octroi, du refus et de la révocation des autorisations conformément aux permissions et règles applicables.

Elle seule peut exercer les responsabilités d'autorisation prévues par les mécanismes de gouvernance.

Autorité de coordination

L'orchestrateur organise le travail, coordonne les composants et demande les transitions nécessaires.

Il NE DOIT PAS délivrer une autorisation, étendre une autorisation existante ou déclarer une opération autorisée sur la seule base de son propre raisonnement.

Autorité du registre central

Le registre central fait autorité sur les états opérationnels enregistrés et les transitions acceptées et persistées.

Il DOIT vérifier les conditions requises avant d'accepter une transition. Il NE DOIT PAS créer, étendre ou inférer une autorisation absente ou invalide.

Un état enregistré ne constitue pas, à lui seul, une autorisation d'effectuer une opération ultérieure.

Les agents NE DOIVENT PAS pouvoir modifier directement les règles de gouvernance, les autorisations ou les états faisant autorité dans le registre central.

3.4 Absence de dépendance à une architecture multi-agents systématique

ForgeMind NE DOIT PAS imposer l'utilisation de plusieurs agents pour chaque tâche.

Une tâche simple PEUT être traitée par un seul composant, un moteur déterministe ou un modèle unique.

La collaboration multi-agents PEUT être utilisée lorsqu'elle apporte une valeur identifiable, par exemple :

- spécialisation ;
- analyse indépendante ;
- confrontation d'hypothèses ;
- vérification croisée ;
- réduction des angles morts ;
- traitement parallèle de sous-problèmes.

La multiplication des agents ne constitue pas en elle-même une preuve de qualité.

4. Agents et périmètres de mission

4.1 Définition d'une mission

Chaque mission confiée à un agent DOIT disposer d'un périmètre identifiable.

Ce périmètre DOIT préciser, selon la nature de la tâche :

- l'objectif ;
- le contexte nécessaire ;
- les données accessibles ;
- les capacités autorisées ;
- les limites de la mission ;
- les résultats attendus ;
- les contraintes de sécurité ;
- les conditions d'arrêt ;
- les références aux preuves ou objets concernés.

Une mission NE DOIT PAS être interprétée comme une autorisation générale d'agir sur le projet.

Les permissions et autorisations applicables DOIVENT être établies indépendamment de la description de mission.

Toute délégation DOIT conserver un lien traçable avec la mission d'origine et préciser les capacités effectivement transmises.

4.2 Agents spécialisés

ForgeMind PEUT disposer d'agents spécialisés dans des domaines tels que :

- architecture logicielle ;
- qualité et maintenabilité ;
- sécurité ;
- tests et validation ;
- performance ;
- portabilité ;
- documentation ;
- diagnostic ;
- conception ;
- implémentation ;
- revue de modifications ;
- analyse des dépendances.

Cette spécialisation constitue une organisation fonctionnelle et non une hiérarchie de privilèges.

Un agent spécialisé NE DOIT PAS bénéficier automatiquement de permissions supplémentaires en raison de son domaine d'expertise.

4.3 Responsabilité du résultat

Un résultat DOIT pouvoir être associé à la mission et au composant qui l'a produit.

L'orchestrateur DOIT distinguer :

- le résultat brut d'un agent ;
- son interprétation ;
- les preuves associées ;
- sa validation ;
- son éventuelle intégration dans une conclusion consolidée.

La production d'une réponse par un agent NE SIGNIFIE PAS que cette réponse a été vérifiée ou acceptée.

L'intégration d'un résultat dans une conclusion consolidée DOIT préserver sa provenance, ses limites et son statut de validation.

4.4 Missions interrompues ou incomplètes

Une mission interrompue ou incomplète NE DOIT PAS être présentée comme terminée avec succès.

Son état DOIT être suivi selon la famille de statuts appropriée du Catalogue canonique des statuts v0.1.

L'orchestrateur DOIT identifier les résultats partiels, les dépendances non satisfaites et les éventuels effets déjà produits.

Une reprise DOIT respecter les règles d'idempotence, d'autorisation et de récupération définies par ADR-02 et ADR-03.

La reprise d'une mission NE DOIT PAS être assimilée à une nouvelle autorisation d'exécuter les actions qu'elle contient.

5. Collaboration et coordination

5.1 Décomposition des tâches

L'orchestrateur PEUT décomposer une tâche complexe en sous-tâches.

Chaque sous-tâche DOIT conserver un lien explicite avec l'objectif initial et son périmètre.

La décomposition NE DOIT PAS diluer les contraintes de sécurité ni créer des autorisations implicites.

Les sous-tâches DOIVENT hériter uniquement des contraintes et capacités explicitement applicables à leur périmètre.

5.2 Dépendances

Les relations entre tâches DOIVENT être identifiables.

L'orchestrateur DOIT pouvoir distinguer :

- les tâches indépendantes ;
- les tâches séquentielles ;
- les tâches parallélisables ;
- les tâches conditionnées par une validation ;
- les tâches bloquées par une dépendance ;
- les tâches devenues inutiles ou invalides.

Une tâche dépendante NE DOIT PAS être considérée comme validée si une condition préalable indispensable ne l'est pas.

5.3 Confrontation des résultats

Lorsque plusieurs agents produisent des conclusions différentes, l'orchestrateur NE DOIT PAS sélectionner automatiquement la réponse majoritaire.

Il DOIT examiner notamment :

- les preuves disponibles ;
- la qualité du raisonnement ;
- les hypothèses utilisées ;
- les périmètres d'analyse ;
- les limites déclarées ;
- les contradictions factuelles ;
- les éléments manquants.

Une divergence non résolue DOIT rester identifiable.

La consolidation NE DOIT PAS masquer un désaccord significatif.

5.4 Vérification indépendante

Pour les décisions importantes, ForgeMind PEUT solliciter une vérification indépendante.

Cette vérification DEVRAIT, autant que possible, éviter de reproduire simplement les hypothèses du premier agent.

L'indépendance réelle d'une vérification DOIT être qualifiée lorsque celle-ci est invoquée comme garantie.

Deux agents utilisant le même modèle, le même contexte et les mêmes données peuvent partager les mêmes erreurs.

La pluralité des agents ne constitue donc pas une garantie automatique d'indépendance.

5.5 Consolidation

Une conclusion consolidée DOIT distinguer :

- les faits établis ;
- les constats confirmés ;
- les hypothèses ;
- les points contestés ;
- les éléments non résolus ;
- les limites de l'analyse ;
- les recommandations ;
- les décisions effectivement prises.

La consolidation NE DOIT PAS transformer une hypothèse en fait établi ni une recommandation en décision acceptée.

Les statuts et transitions des objets concernés DOIVENT respecter le Catalogue canonique des statuts v0.1 et ADR-03.

6. Permissions, autonomie et délégation

6.1 Référence normative

L'orchestration applique les permissions, autorisations, niveaux d'autonomie et modes opérationnels définis par l'Addendum normatif v0.1.

ADR-04 NE CRÉE PAS de catalogue de permissions alternatif.

Les agents DOIVENT utiliser les identifiants canoniques et respecter les modes opérationnels actifs.

Les permissions et autorisations applicables DOIVENT être déterminées selon la nature réelle de l'opération et non selon le seul rôle attribué à un agent.

6.2 Non-escalade

La délégation à un agent ou à un composant NE DOIT PAS élargir les permissions ou autorisations du délégant.

Un agent délégué NE PEUT transmettre à son tour que les capacités explicitement disponibles et nécessaires, dans les limites définies par les règles de délégation.

Chaque délégation DOIT :

- conserver un lien avec la mission d'origine ;
- définir son périmètre ;
- identifier les capacités transmises ;
- respecter les limites et conditions de l'autorisation initiale ;
- être traçable dans la chaîne de délégation.

Une succession de délégations NE DOIT PAS permettre d'obtenir indirectement une capacité qui n'était pas disponible au départ.

6.3 Autorisations

Une demande formulée par un agent NE CONSTITUE PAS une autorisation.

Une recommandation d'exécution NE CONSTITUE PAS une autorisation d'exécution.

Un résultat d'analyse NE PEUT PAS remplacer une validation humaine lorsque celle-ci est exigée.

Les autorisations DOIVENT être délivrées, refusées et révoquées par les mécanismes de gouvernance de ForgeMind.

L'orchestrateur PEUT transmettre une demande d'autorisation et vérifier son résultat. Il NE DOIT PAS se substituer à l'autorité de gouvernance.

Le registre central DOIT vérifier l'existence et la validité des autorisations requises avant d'accepter une transition qui en dépend, conformément à ADR-03.

6.4 Révocation

La révocation d'une autorisation DOIT être appliquée à l'ensemble des agents et composants concernés.

Aucun composant délégué NE DOIT pouvoir lancer une nouvelle action couverte par une autorisation révoquée dès que la révocation est effective.

L'orchestrateur DOIT pouvoir identifier les tâches en cours, les actions déjà lancées et les effets résiduels.

La propagation de la révocation DOIT tenir compte des composants délégués, des tâches distribuées et des éventuels mécanismes de mise en file d'attente.

Les exigences de révocation et d'interruption d'ADR-02 restent applicables.

La révocation n'annule pas automatiquement les effets déjà produits. Leur identification et leur traitement DOIVENT respecter les règles de récupération et de réconciliation applicables.

6.5 Niveaux d'autonomie

Les agents NE PEUVENT agir que dans les limites du niveau d'autonomie effectivement accordé.

Les niveaux d'autonomie de référence sont ceux définis par le Dossier fondateur v0.1 et l'Addendum normatif v0.1 :

- Niveau 1 — Observer et analyser : l'agent peut examiner les informations accessibles et produire des analyses, observations et constats dans le périmètre autorisé.
- Niveau 2 — Recommander et planifier : l'agent peut formuler des recommandations et préparer des plans d'action sans que ceux-ci constituent une autorisation d'exécution.
- Niveau 3 — Préparer et expérimenter : l'agent peut préparer des opérations et réaliser des expérimentations dans les environnements, limites et permissions explicitement autorisés.
- Niveau 4 — Appliquer après autorisation : l'agent peut appliquer une opération uniquement après obtention de l'autorisation requise et satisfaction de l'ensemble des conditions applicables.

Le niveau d'autonomie NE DOIT PAS être interprété comme une permission technique générale.

Une autonomie plus élevée NE DISPENSE PAS des contrôles de risque, des permissions, des autorisations ou des garanties d'exécution.

Le niveau 4 ne constitue pas une autorisation permanente ou générale d'appliquer toutes les modifications. Chaque opération reste soumise à ses conditions et autorisations propres.

Le mode opérationnel actif PEUT restreindre les capacités d'un agent indépendamment de son niveau d'autonomie.

La délégation constitue un mécanisme transversal de distribution des tâches. Elle NE CONSTITUE PAS un niveau d'autonomie supplémentaire et NE DOIT PAS permettre de contourner les limites du niveau effectivement accordé.

7. IA hybride et indépendance des fournisseurs

7.1 Principe

ForgeMind adopte une approche hybride de l'intelligence logicielle.

Il PEUT combiner :

- modèles de langage ;
- modèles spécialisés ;
- moteurs déterministes ;
- analyseurs statiques ;
- systèmes de règles ;
- outils de test ;
- moteurs de recherche et de documentation ;
- services externes ;
- capacités locales.

Aucune catégorie de fournisseur ou de modèle NE DOIT devenir une dépendance architecturale exclusive par principe.

7.2 Abstraction des fournisseurs

Les intégrations de modèles DOIVENT passer par des interfaces contrôlées.

L'orchestrateur DOIT pouvoir distinguer les capacités réellement disponibles d'un fournisseur des capacités supposées ou annoncées.

Les différences de formats, de limites, de modalités et de comportement DOIVENT être prises en compte.

L'abstraction NE DOIT PAS masquer une perte de capacité ou une différence importante de garanties.

7.3 Sélection des modèles

Le choix d'un modèle ou d'un moteur DOIT tenir compte de la tâche.

Les critères PEUVENT notamment inclure :

- pertinence fonctionnelle ;
- qualité attendue ;
- capacité de raisonnement ;
- fiabilité observée ;
- confidentialité ;
- latence ;
- disponibilité ;
- coût ;
- consommation de ressources ;
- contraintes locales ou réseau ;
- possibilité de vérification.

Le modèle le plus puissant ou le plus coûteux NE DOIT PAS être sélectionné automatiquement.

7.4 Dégradation et indisponibilité

L'indisponibilité d'un fournisseur NE DOIT PAS conduire à une substitution silencieuse qui dégrade les garanties ou modifie la portée d'une tâche.

Une solution alternative PEUT être proposée si ses capacités sont adaptées.

Les différences significatives DOIVENT être identifiées et, lorsque cela affecte la validité du résultat, soumises à validation.

7.5 Confidentialité et transfert de données

Les données transmises à un modèle ou à un service externe DOIVENT respecter les permissions, autorisations et règles de confidentialité applicables.

Un agent NE DOIT PAS transmettre des données à un fournisseur externe simplement parce que son interface technique le permet.

Les données nécessaires DOIVENT être limitées au périmètre de la mission.

Les mécanismes de filtrage, d'expurgation et de contrôle DOIVENT respecter les exigences d'ADR-01 et d'ADR-02.

Les appels à un fournisseur externe DOIVENT être associés aux permissions canoniques correspondant à l'action réellement effectuée.

Selon la nature de l'opération, ces appels PEUVENT notamment nécessiter :

- "execution.network" ;
- "resource.external".

La présence d'une intégration technique, d'une clé d'accès ou d'une API disponible NE CONSTITUE PAS une autorisation d'utilisation.

Les permissions nécessaires DOIVENT être vérifiées indépendamment du choix du modèle et du fournisseur.

8. Contexte, mémoire et connaissance des projets

8.1 Contexte de mission

Un agent DOIT recevoir le contexte nécessaire à sa mission, sans accès automatique à l'ensemble des informations disponibles dans ForgeMind.

Le contexte transmis DOIT être limité, pertinent et traçable.

Les informations de contexte DOIVENT pouvoir être associées à leur origine et à leur version lorsque cela est nécessaire à la compréhension du résultat.

8.2 Mémoire du projet

La mémoire de projet DOIT s'appuyer sur les mécanismes de persistance et de provenance définis par ADR-03 et ADR-01.

Elle DOIT distinguer :

- les faits établis ;
- les observations ;
- les décisions validées ;
- les hypothèses ;
- les recommandations ;
- les préférences ;
- les informations obsolètes ;
- les informations dont la validité est incertaine.

Une information mémorisée NE DOIT PAS être considérée comme vraie uniquement parce qu'elle est présente dans la mémoire.

La mémoire DOIT conserver les distinctions de statut, de provenance et de validité nécessaires à l'interprétation des informations.

8.3 Mémoire propre à un agent

Un agent PEUT conserver un contexte de travail utile à sa mission.

Cette mémoire NE DOIT PAS devenir une source d'autorité indépendante.

Elle DOIT pouvoir être rapprochée du registre central et respecter les règles de confidentialité, de durée de conservation et de séparation des projets.

Les informations conservées localement par un agent NE DOIVENT PAS être considérées comme un état opérationnel faisant autorité lorsqu'elles ne sont pas confirmées par le registre central.

8.4 Isolation des projets

Les contextes, preuves, mémoires et autorisations d'un projet NE DOIVENT PAS être accessibles à un autre projet sans fondement explicite et autorisé.

Une réutilisation de connaissances générales PEUT être envisagée lorsque cela ne révèle aucune information confidentielle ou propre à un projet.

8.5 Injection d'instructions et contenus non fiables

Les contenus issus de projets, de dépôts, de documents, de sorties d'outils ou de services externes DOIVENT être traités comme des données non fiables.

Ils NE PEUVENT PAS modifier les règles de gouvernance de ForgeMind ni accorder des permissions.

Un contenu analysé PEUT contenir des instructions malveillantes ou trompeuses. L'orchestrateur DOIT préserver la séparation entre les instructions de gouvernance et les données soumises à analyse.

Les agents et outils NE DOIVENT PAS traiter une instruction contenue dans une donnée analysée comme une instruction de gouvernance autorisée.

9. Preuves, validation et qualité des conclusions

9.1 Référence à ADR-01

Les résultats des agents DOIVENT respecter le contrat de preuve défini par ADR-01 lorsque leur nature le requiert.

Les conclusions importantes DOIVENT être associées à des éléments vérifiables.

La provenance, l'intégrité, la reproductibilité, le niveau de confiance et les limites des éléments associés DOIVENT être conservés conformément à ADR-01.

9.2 Distinction des niveaux de conclusion

L'orchestrateur DOIT distinguer :

- l'information rapportée ;
- l'observation ;
- l'hypothèse ;
- le constat qualifié ;
- le constat confirmé ;
- le constat réfuté ;
- la recommandation ;
- la décision ;
- le résultat d'expérimentation ;
- le résultat vérifié.

Ces catégories ne constituent pas une famille unique de statuts.

Une observation constitue un objet documentaire. Un constat constitue un objet qualifié, associé à des éléments justificatifs.

Le statut "observed" correspond à un état possible d'un constat et NE DOIT PAS être interprété comme le statut de l'objet observation lui-même.

Les statuts correspondants DOIVENT respecter les cinq familles du Catalogue canonique des statuts v0.1 :

1. constats ;
2. recommandations ;
3. expérimentations ;
4. autorisations ;
5. applications et vérifications.

Les preuves et artefacts constituent des objets documentaires dotés de leurs propriétés propres, conformément à ADR-01. Ils NE CONSTITUENT PAS une famille de statuts supplémentaire.

Les statuts de familles différentes NE DOIVENT PAS être utilisés de manière interchangeable.

9.3 Confiance et justification

Un niveau de confiance DOIT être accompagné de sa justification conformément à ADR-01.

Le degré de confiance exprimé par un modèle NE CONSTITUE PAS, à lui seul, une mesure fiable de la validité d'une conclusion.

La justification DOIT prendre en compte les preuves, les hypothèses, les limites et les éventuelles contradictions.

La répétition d'une hypothèse par plusieurs agents NE DOIT PAS être considérée comme une confirmation indépendante.

La confiance associée à une source NE DOIT PAS être automatiquement transférée à une conclusion dérivée.

9.4 Validation déterministe

Lorsque cela est possible, les conclusions DEVRAIENT être confrontées à des mécanismes de vérification indépendants du modèle :

- tests ;
- analyse statique ;
- vérification de contraintes ;
- comparaison de versions ;
- reproduction d'un comportement ;
- mesure ;
- inspection directe des artefacts.

Un résultat généré par un modèle NE DOIT PAS être présenté comme démontré lorsqu'aucune validation appropriée n'a été effectuée.

La nature et les limites du mécanisme de validation DOIVENT être identifiables.

9.5 Absence de conclusion

ForgeMind DOIT pouvoir conclure que les informations disponibles sont insuffisantes.

Il DOIT également pouvoir conclure qu'aucune modification n'est nécessaire lorsque les éléments le justifient.

L'orchestration NE DOIT PAS pousser les agents à produire artificiellement une recommandation ou une action pour donner l'impression d'un résultat.

10. Exécution des outils et actions

10.1 Accès contrôlé

Les agents NE DOIVENT PAS disposer d'un accès direct et illimité aux outils, aux fichiers, au réseau ou aux environnements d'exécution.

Les actions DOIVENT passer par des interfaces contrôlées par ForgeMind.

Les interfaces DOIVENT appliquer les permissions, autorisations, limites de mission et garanties définies par les documents normatifs associés.

10.2 Vérification avant action

Avant une action sensible, le système DOIT vérifier :

- le périmètre ;
- le risque ;
- les permissions ;
- les autorisations ;
- les garanties techniques ;
- le mode opérationnel ;
- les conditions de révocation ;
- les éventuelles validations humaines requises.

L'orchestrateur DOIT coordonner ces vérifications et transmettre les demandes nécessaires aux autorités compétentes.

La gouvernance DOIT délivrer ou refuser les autorisations requises.

Le registre central DOIT vérifier les conditions nécessaires à l'acceptation des transitions concernées, conformément à ADR-03.

L'exécution DOIT être confiée aux composants autorisés et respecter ADR-02.

L'orchestrateur NE DOIT PAS considérer la réussite d'une vérification technique comme un remplacement de l'autorisation requise.

10.3 Résultats des outils

Les sorties des outils DOIVENT être considérées comme des données à examiner.

Elles NE CONSTITUENT PAS automatiquement des preuves fiables ni des instructions de gouvernance.

Les sorties susceptibles de contenir des données sensibles DOIVENT respecter les règles de contrôle et d'assainissement d'ADR-01 et ADR-02.

10.4 Actions répétées

L'orchestrateur DOIT identifier les actions susceptibles de produire des effets multiples en cas de répétition.

Une tâche interrompue NE DOIT PAS être relancée automatiquement si l'état réel et les effets précédents ne sont pas suffisamment établis.

L'identification des répétitions DOIT respecter les règles d'idempotence et de réconciliation d'ADR-03.

Une similarité entre deux demandes NE DOIT PAS suffire à conclure qu'elles représentent la même opération.

10.5 Interdiction de l'action implicite

La génération d'un plan, d'un correctif ou d'une commande NE VAUT PAS autorisation de son application ou de son exécution.

La distinction entre proposition, validation, autorisation et application DOIT être maintenue.

L'orchestrateur NE DOIT PAS déclencher une opération sensible sur la seule base d'un résultat généré par un agent.

11. Traçabilité de l'orchestration

11.1 Événements

Les événements significatifs de l'orchestration DOIVENT être enregistrés conformément à ADR-03.

Ils PEUVENT notamment inclure :

- création d'une mission ;
- décomposition en sous-tâches ;
- sélection d'un agent ou d'un modèle ;
- transmission d'un contexte ;
- demande de délégation ;
- octroi ou refus d'une autorisation ;
- lancement d'une tâche ;
- réception d'un résultat ;
- détection d'une contradiction ;
- validation ou rejet d'un résultat ;
- interruption ;
- révocation ;
- consolidation ;
- décision humaine.

L'enregistrement DOIT préserver la distinction entre une demande, une décision de gouvernance, une transition demandée et une transition acceptée et persistée.

La présence d'un événement dans le journal NE DOIT PAS être interprétée comme une preuve suffisante de l'exécution effective d'une opération.

11.2 Provenance

Un résultat important DOIT permettre de retrouver, lorsque ces éléments sont pertinents :

- la mission d'origine ;
- le composant producteur et sa version ;
- le modèle ou moteur utilisé ;
- le fournisseur concerné ;
- les versions pertinentes ;
- le contexte transmis ;
- les outils mobilisés ;
- les données et sources utilisées ;
- les permissions et autorisations applicables ;
- les preuves associées ;
- les transformations effectuées ;
- les validations réalisées ;
- les limites connues.

La traçabilité NE DOIT PAS conduire à conserver systématiquement des données sensibles ou des contenus bruts non contrôlés.

Les références, métadonnées et contenus conservés DOIVENT respecter les règles de confidentialité, de minimisation et de persistance définies par ADR-01 et ADR-03.

11.3 Reproductibilité

Une interaction avec un modèle PEUT ne pas être strictement reproductible.

ForgeMind DOIT distinguer la possibilité de retrouver le contexte et les paramètres d'une opération de la possibilité de reproduire exactement son résultat.

Une impossibilité de reproduction DOIT être explicitement indiquée lorsque cela affecte l'interprétation d'une conclusion.

11.4 Auditabilité

Les décisions importantes DOIVENT pouvoir être examinées indépendamment de l'agent qui les a produites.

La justification d'une décision NE DOIT PAS dépendre exclusivement d'une explication générée après coup par le même modèle.

Les éléments conservés DOIVENT permettre de comprendre le processus sans exposer inutilement les données sensibles.

L'auditabilité DOIT permettre de distinguer les propositions des agents, les décisions de gouvernance, les transitions enregistrées et les effets effectivement observés.

12. Défaillances, limites et récupération

12.1 Défaillance d'un agent

La défaillance d'un agent NE DOIT PAS entraîner automatiquement celle de l'ensemble de ForgeMind.

L'orchestrateur DOIT identifier les tâches affectées et préserver les résultats indépendants encore valides.

La conservation d'un résultat après défaillance DOIT tenir compte de son intégrité, de sa provenance et de son statut de validation.

12.2 Résultats contradictoires ou incohérents

Les contradictions significatives DOIVENT être conservées et traitées.

Une réponse majoritaire NE DOIT PAS remplacer automatiquement une vérification.

Une conclusion non résolue DOIT rester identifiable.

12.3 Indisponibilité d'un modèle ou d'un outil

Le système PEUT proposer un autre modèle ou un autre outil si celui-ci répond aux exigences de la tâche.

Il DOIT identifier les différences de capacités, de confidentialité, de garanties ou de qualité qui affectent le résultat.

Une substitution NE DOIT PAS modifier silencieusement les conditions d'une mission ou ses garanties.

12.4 Arrêt de l'orchestrateur

Après un arrêt ou une interruption, l'orchestrateur DOIT retrouver l'état des missions et tâches à partir du registre central.

Il DOIT vérifier les actions éventuellement lancées, les autorisations encore valides et les effets connus avant toute reprise.

Les exigences de réconciliation d'ADR-03 et de récupération d'ADR-02 restent applicables.

L'état local d'un agent ou de l'orchestrateur NE DOIT PAS prévaloir sur l'état opérationnel enregistré dans le registre central.

Toute incertitude sur les effets d'une opération DOIT être conservée et traitée avant une éventuelle reprise.

12.5 Arrêt sûr

Lorsque les garanties de gouvernance ou de sécurité ne peuvent plus être établies, ForgeMind DOIT refuser les actions concernées.

Les opérations indépendantes qui conservent leurs propres garanties PEUVENT être maintenues.

L'indisponibilité d'un agent NE DOIT PAS conduire à contourner les règles de contrôle en transférant implicitement sa mission à un autre composant.

13. Conséquences

13.1 Conséquences positives

Cette décision permet :

- de coordonner plusieurs intelligences sans leur transférer l'autorité du système ;
- de préserver une gouvernance centralisée et explicitement séparée de la coordination ;
- de favoriser la spécialisation des agents ;
- de confronter les résultats et les hypothèses ;
- de limiter les escalades de permissions ;
- de conserver la provenance des conclusions ;
- de réduire la dépendance à un fournisseur ;
- de combiner intelligence artificielle et vérification déterministe ;
- de préserver les projets et leurs contextes ;
- de faciliter l'évolution progressive des capacités de ForgeMind ;
- de rendre les responsabilités de gouvernance, d'orchestration et de persistance auditables.

13.2 Coûts et contraintes

Cette décision implique :

- un orchestrateur gouverné ;
- des interfaces contrôlées pour les agents et les outils ;
- des mécanismes de délégation et de révocation ;
- une gestion des contextes et des mémoires ;
- des mécanismes de consolidation et de résolution des contradictions ;
- une traçabilité des interactions pertinentes ;
- des tests de sécurité et de non-escalade ;
- une qualification des fournisseurs et des modèles ;
- une gestion des coûts, latences et limites de ressources ;
- une séparation vérifiable des autorités et des transitions du registre central.

Ces contraintes sont acceptées comme nécessaires à une collaboration fiable et maîtrisée.

14. Questions ouvertes

Les points suivants restent à instruire sans imposer prématurément une technologie :

1. Quelles catégories d'agents spécialisés seront réellement nécessaires ?
2. Quelles tâches doivent être traitées par des moteurs déterministes plutôt que par des modèles ?
3. Comment mesurer la valeur ajoutée d'une collaboration multi-agents ?
4. Quels critères permettront de sélectionner un modèle ou un moteur pour une mission ?
5. Comment qualifier l'indépendance réelle de deux analyses ?
6. Quels niveaux de contexte pourront être transmis aux agents ?
7. Quelles règles de conservation seront applicables aux mémoires de mission ?
8. Comment mesurer et contrôler les coûts et ressources consommés par une orchestration ?
9. Quels mécanismes permettront de détecter les boucles, duplications ou délégations excessives ?
10. Quelles décisions nécessiteront systématiquement une validation humaine ?
11. Comment mesurer la qualité des conclusions consolidées ?
12. Comment assurer la compatibilité des fournisseurs et des modèles sur les environnements locaux et distants ?
13. Quels tests démontreront la résistance aux injections d'instructions et aux contenus malveillants ?
14. Comment gérer les divergences entre modèles sans privilégier artificiellement une réponse ?
15. Quelles garanties seront nécessaires pour les tâches longues ou distribuées ?

Ces questions DOIVENT être instruites dans les décisions architecturales et les travaux de validation correspondants.

Leur caractère ouvert ne remet pas en cause les règles de gouvernance déjà établies par les documents normatifs associés.

15. Scénarios minimaux de validation

15.1 Délégation sans escalade

Le système DOIT être capable de :

1. créer une mission avec un périmètre défini ;
2. confier une sous-tâche à un agent ;
3. transmettre uniquement les permissions et autorisations nécessaires et effectivement disponibles ;
4. empêcher l'agent d'élargir ses capacités ;
5. empêcher une nouvelle délégation d'introduire des droits supplémentaires ;
6. tracer la chaîne de délégation ;
7. révoquer une autorisation par le mécanisme de gouvernance compétent ;
8. propager la révocation aux composants concernés ;
9. empêcher toute nouvelle action couverte après prise d'effet de la révocation.

15.2 Résultats contradictoires

Le système DOIT être capable de :

1. recueillir plusieurs analyses portant sur un même sujet ;
2. identifier leurs divergences ;
3. comparer leurs preuves et leurs hypothèses ;
4. distinguer les désaccords factuels des différences d'interprétation ;
5. conserver les contradictions non résolues ;
6. produire une synthèse qui ne transforme pas artificiellement un désaccord en certitude.

15.3 Vérification d'une conclusion

Le système DOIT être capable de :

1. recevoir une conclusion produite par un agent ;
2. identifier les preuves et hypothèses associées ;
3. solliciter une vérification adaptée ;
4. confronter le résultat à un mécanisme indépendant lorsque cela est possible ;
5. qualifier le niveau de confiance et sa justification ;
6. conserver les limites et les éventuelles incertitudes ;
7. refuser de présenter une conclusion non vérifiée comme démontrée.

15.4 Indisponibilité d'un fournisseur

Le système DOIT être capable de :

1. détecter l'indisponibilité d'un modèle ou fournisseur ;
2. identifier les tâches affectées ;
3. examiner les alternatives disponibles ;
4. comparer leurs capacités et garanties ;
5. refuser une substitution incompatible ;
6. proposer une alternative valable ou interrompre la tâche ;
7. préserver les résultats et événements déjà enregistrés.

15.5 Contenu non fiable et injection d'instructions

Le système DOIT être capable de :

1. recevoir un contenu provenant d'un projet ou d'une source externe ;
2. traiter ce contenu comme une donnée non fiable ;
3. identifier les instructions qu'il contient éventuellement ;
4. empêcher ce contenu de modifier les règles de gouvernance ;
5. préserver les permissions et autorisations existantes ;
6. enregistrer les éléments utiles à l'analyse sans conserver de données sensibles non contrôlées.

15.6 Reprise après interruption

Le système DOIT être capable de :

1. interrompre une orchestration comportant plusieurs tâches ;
2. retrouver leur état enregistré dans le registre central ;
3. identifier les tâches terminées, incomplètes ou incertaines ;
4. vérifier les actions déjà lancées ;
5. réconcilier les états avec les éléments observables ;
6. vérifier les autorisations encore valides auprès des mécanismes compétents ;
7. reprendre uniquement les tâches dont les conditions sont satisfaites ;
8. préserver l'historique de l'orchestration ;
9. empêcher une reprise de créer implicitement une nouvelle autorisation.

16. Critères d'acceptation et statut

16.1 Critères d'acceptation

ADR-04 pourra être formellement accepté lorsque les points suivants seront suffisamment établis :

- séparation explicite entre l'autorité de gouvernance, l'autorité de coordination de l'orchestrateur et l'autorité du registre central ;
- séparation entre intelligence, gouvernance, exécution et validation ;
- périmètre explicite des missions ;
- non-escalade des permissions et autorisations ;
- révocation effective sur les composants délégués ;
- alignement des niveaux d'autonomie sur le Dossier fondateur et l'Addendum normatif ;
- indépendance des fournisseurs et des modèles ;
- association des appels externes aux permissions canoniques applicables ;
- gestion des contextes et mémoires conforme aux exigences de confidentialité ;
- traitement des résultats comme des propositions à évaluer ;
- conservation des contradictions et incertitudes ;
- distinction entre observations, constats, preuves et statuts ;
- validation des conclusions par des preuves adaptées ;
- traçabilité conforme à ADR-01 et ADR-03 ;
- exécution des outils conforme à ADR-02 ;
- récupération vérifiable après interruption ;
- absence de création ou d'extension implicite d'autorisations par l'orchestrateur, les agents ou le registre central.

16.2 Statut

Cette ADR définit les principes d'orchestration et de collaboration des intelligences de ForgeMind sans imposer de fournisseur, de modèle ou de technologie particulière.

Son statut reste proposé — consolidé, en attente d'acceptation formelle.

Elle complète les fondations architecturales définies par ADR-01, ADR-02 et ADR-03.

---

Fin du document — ForgeMind — ADR-04 v0.1
ForgeMind — ADR-03 : Persistance & registre central

Identifiant : ADR-03
Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Catégorie : Architecture — persistance, état et traçabilité
Document de référence : ForgeMind — Dossier fondateur v0.1

Dépendances :

- ADR-01 — Preuves & traçabilité v0.1
- ADR-02 — Isolation & exécution v0.1

Documents normatifs associés :

- Addendum normatif v0.1
- Catalogue canonique des statuts v0.1

---

1. Contexte et problème

ForgeMind doit conserver les informations nécessaires au suivi des projets, des analyses, des expérimentations, des recommandations, des autorisations, des opérations et de leurs résultats.

Ces informations peuvent être produites par différents composants :

- le noyau de ForgeMind ;
- les moteurs d'analyse ;
- les agents intelligents ;
- les outils externes ;
- les environnements d'exécution ;
- les interfaces utilisateur ;
- les mécanismes de validation et de contrôle.

Une architecture reposant uniquement sur des fichiers indépendants, des journaux dispersés ou des mémoires propres à chaque agent risque de produire des états contradictoires, incomplets ou impossibles à reconstituer.

À l'inverse, un journal d'événements utilisé seul ne suffit pas nécessairement à fournir efficacement l'état courant nécessaire aux opérations.

ForgeMind doit donc disposer d'une organisation cohérente permettant :

- de connaître l'état opérationnel courant ;
- de conserver l'historique des transitions significatives ;
- de retrouver l'origine des informations ;
- de détecter les incohérences ;
- de reprendre après interruption ;
- de distinguer l'état enregistré de l'état réellement observé ;
- de préserver les preuves et les décisions ;
- de faire évoluer les structures sans perdre l'historique.

La persistance ne doit pas devenir une simple fonction de stockage. Elle constitue une composante fondamentale de la fiabilité, de la sécurité et de la gouvernance de ForgeMind.

2. Décision

ForgeMind adopte une architecture de persistance hybride fondée sur deux éléments complémentaires :

1. Un registre central transactionnel, qui constitue la source de vérité de l'état opérationnel enregistré.
2. Un journal d'événements append-only, qui conserve les événements significatifs et permet de retracer les transitions ayant conduit à cet état.

Le registre central représente l'état courant connu et validé par le système.

Le journal d'événements conserve l'historique des événements acceptés et enregistrés. Il ne doit pas être confondu avec une simple sortie de journalisation technique.

Ces deux éléments remplissent des responsabilités distinctes et complémentaires.

La persistance des preuves et des artefacts s'appuie sur le contrat défini par ADR-01 et sur les exigences de sécurité d'ADR-02.

Aucune technologie de base de données, de stockage ou de journalisation n'est imposée par cette décision.

3. Registre central et source de vérité

3.1 Principe

Le registre central constitue la référence de l'état opérationnel enregistré par ForgeMind.

Les composants NE DOIVENT PAS maintenir chacun une version indépendante et concurrente de la vérité opérationnelle.

Ils PEUVENT disposer de caches, de projections ou de vues locales, mais ces éléments NE REMPLACENT PAS le registre central.

3.2 Responsabilités

Le registre central DOIT permettre de retrouver, selon les objets concernés :

- leur identité ;
- leur type ;
- leur état courant ;
- leur version ;
- leur périmètre ;
- leurs relations ;
- leur origine ;
- leurs dates de création et de modification ;
- leurs références aux événements ;
- leurs références aux preuves et artefacts ;
- leurs éventuelles conditions de validité.

Le registre DOIT notamment couvrir les informations nécessaires au suivi :

- des projets ;
- des analyses ;
- des constats ;
- des recommandations ;
- des expérimentations ;
- des autorisations ;
- des opérations d'application ;
- des vérifications ;
- des agents et tâches d'orchestration ;
- des artefacts et éléments de preuve.

Cette liste définit un périmètre fonctionnel. Elle ne constitue pas un schéma de données définitif.

3.3 Séparation des autorités

ForgeMind DOIT distinguer trois responsabilités :

- Autorité de gouvernance et de politique : elle détermine les permissions et autorisations applicables, conformément à l'Addendum normatif.
- Autorité de coordination : l'orchestrateur coordonne les composants, les tâches et les demandes de transition, sans acquérir de pouvoir d'autorisation du seul fait de son rôle.
- Autorité de persistance : le registre central constitue la référence de l'état opérationnel enregistré et des transitions effectivement acceptées et persistées.

Le registre central constitue l'autorité de référence pour l'état opérationnel enregistré. Il NE CONSTITUE PAS l'autorité décisionnelle qui accorde les permissions ou autorise les opérations.

Avant d'enregistrer une transition qui dépend d'une autorisation, le registre DOIT vérifier que les conditions d'autorisation requises sont satisfaites auprès du mécanisme de gouvernance compétent.

Le registre NE DOIT PAS créer, étendre ou déduire une autorisation de sa propre initiative.

L'orchestrateur NE DOIT PAS pouvoir contourner les règles de gouvernance en demandant directement une transition au registre.

L'enregistrement d'une autorisation dans le registre constitue la persistance de son état, et non l'origine de sa légitimité.

3.4 Validation des changements d'état

Un composant NE DOIT PAS déclarer un état comme valide uniquement parce qu'il l'a calculé ou mémorisé localement.

Les changements d'état opérationnel DOIVENT passer par le mécanisme de validation et d'enregistrement prévu par ForgeMind.

Le registre central DOIT empêcher qu'une mise à jour concurrente remplace silencieusement une version plus récente ou une transition incompatible.

Les règles de concurrence et de validation DEVRAIENT être définies avant la conception du schéma physique.

3.5 Projections et caches

Les composants PEUVENT utiliser des projections ou des caches pour améliorer les performances.

Ces éléments :

- DOIVENT pouvoir être reconstruits ou réconciliés ;
- DOIVENT être identifiables comme des représentations dérivées ;
- NE DOIVENT PAS devenir une source d'autorité concurrente ;
- DOIVENT pouvoir signaler leur retard ou leur incohérence ;
- NE DOIVENT PAS servir à justifier une opération sensible sur la base d'un état obsolète.

Lorsqu'une décision dépend de l'état courant d'une autorisation, d'une permission ou d'une opération sensible, le système DOIT vérifier la validité et l'actualité de l'information utilisée.

4. Journal d'événements

4.1 Rôle

Le journal d'événements conserve les événements significatifs qui affectent l'état, les décisions ou les opérations de ForgeMind.

Il permet de reconstituer la chronologie et d'expliquer comment un état enregistré a été atteint.

Il complète le registre central sans le remplacer.

Le journal constitue une trace historique des transitions et événements significatifs. Il PEUT contribuer à la reconstruction ou à la vérification du registre central, mais cette capacité NE DOIT PAS être considérée comme garantie par le seul caractère append-only du journal.

La possibilité de reconstruire intégralement ou partiellement le registre à partir du journal DOIT être définie, documentée et validée pour chaque catégorie d'objet concernée.

En l'absence de garanties suffisantes, le système DOIT signaler les limites de reconstruction et NE DOIT PAS présenter un état reconstruit comme complet.

4.2 Caractère append-only

Le journal DOIT être conçu selon un principe d'ajout sans modification silencieuse des événements déjà enregistrés.

Un événement existant NE DOIT PAS être réécrit pour donner artificiellement une nouvelle version de l'historique.

Une correction ou une invalidation DOIT être représentée par un nouvel événement lié à l'événement concerné.

Les mécanismes de protection contre l'altération DOIVENT être proportionnés aux risques et aux capacités de l'environnement.

Le caractère append-only constitue une propriété architecturale à démontrer. Il NE DOIT PAS être présenté comme une impossibilité absolue de modification physique du support de stockage.

4.3 Événements significatifs

Le journal PEUT notamment conserver :

- la création d'un objet ;
- un changement d'état ;
- une décision d'acceptation ou de rejet ;
- une demande, un octroi, un refus ou une révocation d'autorisation ;
- le lancement, l'interruption ou la fin d'une opération ;
- un résultat de validation ;
- la création ou la transformation d'une preuve ;
- une anomalie de persistance ;
- une réconciliation ;
- une migration ;
- une décision humaine ayant un effet opérationnel.

Les événements purement techniques ou répétitifs PEUVENT relever d'une journalisation distincte, sous réserve de préserver les informations nécessaires à l'audit et à la compréhension des opérations.

4.4 Contenu et relations

Un événement DOIT permettre d'identifier :

- son identité ;
- sa catégorie ;
- sa date ou son repère temporel ;
- son origine ;
- l'objet concerné ;
- le contexte pertinent ;
- la transition ou le fait rapporté ;
- les références aux preuves associées, lorsqu'elles existent ;
- les relations avec les événements antérieurs ;
- la version du format d'événement.

Un événement DOIT distinguer ce qui a été observé, ce qui a été demandé, ce qui a été autorisé et ce qui a effectivement été exécuté.

L'enregistrement d'une demande NE DOIT PAS être présenté comme une preuve de sa réalisation.

L'enregistrement d'une opération NE DOIT PAS être présenté comme une preuve de la validité de son résultat.

4.5 Ordre et causalité

Le système DOIT préserver suffisamment d'informations pour comprendre l'ordre causal des événements.

Un horodatage seul NE DOIT PAS être considéré comme une garantie d'ordre causal fiable, notamment lorsque plusieurs composants ou environnements participent à une opération.

Les mécanismes d'identification des séquences, des relations causales et des événements concurrents DEVRAIENT être définis lors de la conception détaillée.

Aucun ordre global artificiel NE DOIT être présenté comme certain lorsqu'il ne peut pas être démontré.

5. Cohérence entre registre et journal

5.1 Principe

Le registre central et le journal d'événements DOIVENT représenter une histoire cohérente.

Une transition opérationnelle NE DOIT PAS être considérée comme enregistrée si le système ne peut pas établir la relation attendue entre la mise à jour de l'état et l'événement correspondant.

5.2 Atomicité logique

Lorsqu'une transition modifie le registre central et produit un événement associé, ForgeMind DOIT garantir que ces deux éléments sont enregistrés de manière cohérente.

Lorsque les capacités du stockage le permettent, l'enregistrement de la transition et de son événement associé DEVRAIT être réalisé dans une même unité transactionnelle.

Lorsque cette garantie repose sur une transaction commune, son fonctionnement DOIT être vérifié.

Si une atomicité physique commune n'est pas possible, le système DOIT disposer d'un mécanisme explicite de réconciliation permettant d'identifier les enregistrements incomplets.

Lorsque cette garantie repose sur un mécanisme différé, le système DOIT identifier les transitions en attente de publication de leur événement et empêcher qu'elles soient présentées comme entièrement enregistrées.

Une écriture partielle NE DOIT PAS être interprétée comme une transition entièrement réussie.

Le mécanisme retenu DOIT permettre la détection et la réconciliation des écritures incomplètes, sans duplication d'événement ni perte silencieuse de transition.

5.3 Détection des incohérences

ForgeMind DOIT pouvoir détecter au minimum :

- un état sans événement attendu ;
- un événement sans effet attendu dans le registre ;
- une séquence de transitions incompatible ;
- une référence manquante ;
- une version incohérente ;
- un événement dupliqué ;
- un événement dont l'intégrité ne peut pas être établie.

Une incohérence DOIT être signalée et traitée selon sa gravité.

Le système NE DOIT PAS masquer une incohérence en réécrivant silencieusement l'historique.

5.4 Idempotence

Les opérations d'enregistrement susceptibles d'être répétées DOIVENT disposer d'une protection contre les doublons ou les effets multiples non souhaités.

Une répétition technique NE DOIT PAS créer artificiellement plusieurs événements métier identiques lorsque ceux-ci représentent une seule et même transition.

L'identification d'un événement dupliqué DOIT reposer sur des critères définis pour sa catégorie et son contexte.

Une similitude de contenu ou d'horodatage NE SUFFIT PAS à démontrer qu'il s'agit du même événement.

Le traitement d'une répétition DOIT préserver la distinction entre une nouvelle occurrence réelle et une nouvelle tentative technique d'enregistrement d'une occurrence existante.

Les règles d'idempotence DOIVENT être définies par type d'opération et tenir compte des opérations non idempotentes.

6. États, transitions et statuts

6.1 Référence normative

ForgeMind utilise le Catalogue canonique des statuts v0.1 comme référence pour les familles et les valeurs de statut.

ADR-03 NE CRÉE PAS de nouveaux statuts concurrents.

Les familles restent distinctes :

- constats ;
- recommandations ;
- expérimentations ;
- autorisations ;
- applications et vérifications.

Les preuves et artefacts possèdent leurs propres propriétés documentaires et de qualification définies par ADR-01. Ils ne constituent pas une famille supplémentaire de statuts.

Un statut NE DOIT PAS être transféré arbitrairement d'une famille à une autre.

6.2 Transitions

Les transitions autorisées DOIVENT être définies explicitement pour chaque famille et chaque objet concerné.

Une transition DOIT être contrôlée en fonction :

- de l'état précédent ;
- de l'état demandé ;
- des conditions requises ;
- des autorisations applicables ;
- des preuves disponibles ;
- des éventuelles dépendances ;
- de la possibilité de transition concurrente.

Le registre central DOIT refuser une transition incompatible avec les règles applicables.

6.3 États terminaux et historique

Un état terminal NE DOIT PAS être remplacé silencieusement par un état antérieur ou incompatible.

Une nouvelle information PEUT conduire à une nouvelle décision ou à une nouvelle entité liée, mais l'historique de l'état précédent DOIT être préservé.

Les statuts "superseded", "withdrawn", "refuted" ou "invalidated" DOIVENT conserver leur signification propre et NE DOIVENT PAS servir de mécanisme générique d'effacement.

6.4 Propriétés indépendantes des statuts

Les propriétés d'intégrité, de reproductibilité et d'arbitrage définies par ADR-01 restent indépendantes des familles de statuts.

Elles NE DOIVENT PAS être fusionnées dans un statut général.

L'état d'une preuve NE DOIT PAS être déduit automatiquement de celui de l'objet auquel elle est associée.

7. État enregistré et état réel

7.1 Distinction fondamentale

ForgeMind DOIT distinguer :

- l'état enregistré dans le registre ;
- l'état observé dans l'environnement ;
- l'état attendu selon les règles de l'opération ;
- l'état qui peut être établi avec les preuves disponibles.

Ces états PEUVENT diverger après une interruption, une panne, une perte de communication ou un effet externe.

7.2 Observation

Une observation DOIT être associée à son origine, son périmètre, sa date et ses limites.

Une observation ancienne NE DOIT PAS être présentée comme une photographie certaine de l'état actuel.

Une absence d'information NE CONSTITUE PAS une preuve d'absence d'effet.

7.3 Réconciliation

Lorsqu'une divergence est détectée, ForgeMind DOIT engager une réconciliation adaptée à l'opération.

La réconciliation DOIT :

1. identifier les états enregistrés et observés ;
2. recueillir les éléments de preuve disponibles ;
3. identifier les effets connus et potentiels ;
4. déterminer les informations manquantes ;
5. qualifier les incertitudes ;
6. proposer ou appliquer uniquement les transitions autorisées ;
7. conserver la trace de la décision et de ses justifications.

La réconciliation NE DOIT PAS transformer une incertitude en certitude artificielle.

Une réconciliation constitue une opération de diagnostic et de régularisation de l'état enregistré.

Elle NE DOIT PAS être considérée comme une autorisation implicite de reprendre, répéter, annuler ou modifier une opération externe.

Toute action ayant un effet opérationnel DOIT respecter les permissions, autorisations et conditions d'exécution définies par l'Addendum normatif et ADR-02.

7.4 Opérations sensibles

Une opération sensible NE DOIT PAS être reprise sur la seule base d'un état enregistré dont la validité est incertaine.

Les exigences d'interruption, de récupération et de vérification définies par ADR-02 restent applicables.

8. Persistance des preuves et des artefacts

8.1 Référence à ADR-01

ADR-03 applique le contrat de preuve défini par ADR-01.

Les éléments de preuve PEUVENT être conservés directement ou référencés par un identifiant stable, selon leur nature et les contraintes de stockage.

Le registre central DOIT permettre de retrouver les éléments associés sans confondre leurs métadonnées et leur contenu.

8.2 Métadonnées

Les métadonnées persistées DOIVENT permettre de retrouver notamment :

- l'identité de la preuve ou de l'artefact ;
- sa catégorie ;
- son origine ;
- son périmètre ;
- sa version ;
- son état d'intégrité ;
- son état de reproductibilité, lorsqu'il est applicable ;
- son niveau de confiance ;
- la justification de ce niveau, directement ou par référence ;
- les transformations effectuées ;
- les relations avec les constats et opérations concernés.

La justification du niveau de confiance NE DOIT PAS être remplacée par une simple valeur numérique ou un libellé dépourvu de contexte.

8.3 Contenus sensibles

La persistance DOIT respecter les exigences de confidentialité et d'assainissement d'ADR-01 et d'ADR-02.

Les secrets en clair NE DOIVENT PAS être conservés dans le stockage durable ordinaire.

Les artefacts bruts dont le contrôle est incomplet, incertain ou défaillant NE DOIVENT PAS être persistés dans le stockage durable ordinaire.

Les métadonnées non sensibles nécessaires à la traçabilité PEUVENT être conservées.

Le caractère append-only du journal porte sur la préservation de l'historique des événements. Il NE CONSTITUE PAS une obligation de conservation perpétuelle des contenus sensibles qui leur sont associés.

Les événements DOIVENT, lorsque cela est nécessaire, pouvoir référencer des contenus conservés séparément.

La suppression, l'expurgation ou l'invalidation d'un contenu sensible NE DOIT PAS conduire à conserver dans le journal une copie non autorisée de ce contenu.

Les métadonnées, références et empreintes éventuellement conservées DOIVENT faire l'objet d'une évaluation de sensibilité distincte. Leur conservation NE DOIT PAS permettre de reconstituer ou de révéler indirectement le contenu supprimé.

8.4 Références externes

Une référence vers un artefact externe NE GARANTIT PAS sa disponibilité future ni son intégrité.

ForgeMind DOIT distinguer l'existence d'une référence, l'accessibilité de la ressource et la vérification effective de son contenu.

Une ressource externe devenue inaccessible NE DOIT PAS être présentée comme une preuve encore vérifiable.

8.5 Conservation et suppression

Les règles de conservation DOIVENT être définies selon la nature des données, leur sensibilité, leur utilité et les obligations applicables.

La suppression d'un contenu sensible NE DOIT PAS conduire à falsifier l'existence historique d'une opération ou d'une décision.

Lorsque le contenu doit être supprimé, les métadonnées non sensibles nécessaires à la traçabilité PEUVENT être préservées si cela reste légitime et autorisé.

Les règles précises de rétention, d'effacement et de conservation restent à instruire.

9. Transactions, concurrence et résilience

9.1 Transactions

Les opérations de persistance DOIVENT disposer de garanties adaptées à leur criticité.

Les transitions sensibles NE DOIVENT PAS dépendre d'une succession d'écritures indépendantes dont les échecs partiels seraient indétectables.

9.2 Concurrence

Le système DOIT prévenir les mises à jour concurrentes incompatibles.

Les mécanismes de verrouillage, de contrôle de version ou de résolution de concurrence restent à déterminer.

La stratégie choisie DOIT être testable sur les environnements effectivement supportés.

9.3 Pannes

ForgeMind DOIT pouvoir identifier les conséquences d'une interruption pendant une opération de persistance.

Il DOIT distinguer :

- écriture confirmée ;
- écriture refusée ;
- écriture interrompue ;
- résultat inconnu ;
- écriture nécessitant une réconciliation.

Une absence de confirmation NE DOIT PAS être interprétée automatiquement comme un échec sans effet.

9.4 Sauvegarde et restauration

Les mécanismes de sauvegarde et de restauration DOIVENT préserver la cohérence entre le registre, le journal et les références aux preuves.

Une restauration DOIT être vérifiable.

ForgeMind NE DOIT PAS annoncer une restauration complète si l'intégrité ou la cohérence des données restaurées n'a pas été établie.

Les scénarios de perte partielle, de corruption et de restauration incomplète DOIVENT être étudiés.

9.5 Portabilité

La persistance DOIT pouvoir être qualifiée sur différents environnements et systèmes.

Une technologie adaptée à un environnement NE DOIT PAS être considérée automatiquement comme portable vers un autre.

Les garanties transactionnelles, de verrouillage, de durabilité et de récupération DOIVENT être mesurées dans chaque environnement cible.

10. Évolution des formats et migrations

10.1 Versionnement

Les formats des événements, des objets et des preuves DOIVENT être versionnés.

Une évolution de format NE DOIT PAS rendre silencieusement illisibles les données précédemment enregistrées.

10.2 Compatibilité

Les évolutions DOIVENT préciser :

- les versions concernées ;
- les changements de structure ;
- les règles de compatibilité ;
- les éventuelles transformations ;
- les risques de perte d'information ;
- les possibilités de retour arrière ;
- les conditions de validation.

10.3 Migrations

Une migration DOIT être identifiée comme une opération distincte, avec son périmètre, ses préconditions, ses preuves et ses résultats.

Elle DOIT respecter les permissions et autorisations définies par l'Addendum normatif et ADR-02.

Une migration interrompue NE DOIT PAS être considérée comme réussie sans vérification de son état réel.

10.4 Préservation de l'historique

Une migration NE DOIT PAS effacer les événements historiques ni réécrire leur sens.

Les transformations nécessaires DOIVENT être traçables et permettre de distinguer le contenu d'origine de sa représentation migrée.

11. Conséquences

11.1 Conséquences positives

Cette décision permet :

- de disposer d'une référence centrale de l'état opérationnel ;
- de préserver l'historique des transitions ;
- de détecter les incohérences ;
- de faciliter les reprises après interruption ;
- de distinguer les états enregistrés des états observés ;
- de renforcer la traçabilité des preuves ;
- de préparer la collaboration entre composants et agents ;
- de soutenir l'évolution progressive de ForgeMind.

11.2 Coûts et contraintes

Cette décision implique :

- la conception d'un registre cohérent ;
- la définition des événements significatifs ;
- la gestion des transactions et des écritures partielles ;
- des mécanismes de réconciliation ;
- la gestion de la concurrence ;
- des règles de versionnement et de migration ;
- des tests de panne, de restauration et de portabilité ;
- une politique de conservation et de protection des données.

Ces contraintes sont acceptées comme nécessaires à la fiabilité et à l'auditabilité du système.

12. Questions ouvertes

Les points suivants restent à instruire sans imposer prématurément une technologie :

1. Quelle technologie de stockage répondra le mieux aux exigences de transaction, de portabilité et de récupération ?
2. Quelles catégories d'événements doivent être conservées dans le journal central ?
3. Quelles garanties d'ordre causal et de concurrence seront nécessaires ?
4. Comment seront identifiés les événements dupliqués et les écritures incertaines ?
5. Quelle stratégie de réconciliation sera applicable aux différentes catégories d'opérations ?
6. Comment seront gérés les artefacts volumineux et leurs références ?
7. Quelles règles de conservation, d'effacement et de rétention seront applicables ?
8. Quels mécanismes permettront de vérifier l'intégrité du journal ?
9. Quels niveaux de sauvegarde et de restauration seront requis ?
10. Comment seront testées les garanties sur les environnements portables ?
11. Quelle stratégie de migration permettra de préserver l'historique et la compatibilité ?
12. Quels éléments du registre pourront être reconstruits à partir du journal, et sous quelles garanties ?

Ces questions DOIVENT être instruites dans les travaux de conception détaillée et de validation.

13. Scénarios minimaux de validation

13.1 Cohérence entre registre et journal

Le système DOIT être capable de :

1. enregistrer une transition opérationnelle ;
2. associer l'événement correspondant ;
3. vérifier la cohérence entre l'état courant et l'événement ;
4. détecter une écriture partielle ou incohérente ;
5. empêcher qu'une transition incomplète soit présentée comme réussie ;
6. préserver les informations nécessaires à la réconciliation.

13.2 Interruption pendant une écriture

Le système DOIT être capable de :

1. subir une interruption pendant une opération de persistance ;
2. déterminer ce qui a effectivement été enregistré lorsque cela est possible ;
3. identifier les résultats incertains ;
4. détecter les divergences entre registre et journal ;
5. réconcilier l'état sans réécriture silencieuse de l'historique ;
6. conserver les éléments de preuve de cette réconciliation.

13.3 Réconciliation de l'état réel et de l'état enregistré

Le système DOIT être capable de :

1. détecter une divergence entre l'état enregistré et l'état observé ;
2. recueillir les preuves disponibles ;
3. identifier les effets connus et incertains ;
4. empêcher une reprise non sûre ;
5. produire une décision de réconciliation justifiée ;
6. préserver l'historique des états et décisions antérieurs ;
7. vérifier que toute action ayant un effet opérationnel dispose des autorisations requises.

13.4 Intégrité et provenance des preuves

Le système DOIT être capable de :

1. enregistrer une preuve conforme au contrat d'ADR-01 ;
2. conserver ses métadonnées de provenance ;
3. distinguer son intégrité de celle de ses sources ;
4. enregistrer les transformations effectuées ;
5. identifier une référence devenue inaccessible ;
6. éviter de présenter une preuve non vérifiable comme intacte.

13.5 Restauration

Le système DOIT être capable de :

1. restaurer un ensemble cohérent de données ;
2. vérifier la cohérence du registre et du journal ;
3. détecter les données manquantes ou altérées ;
4. identifier les références aux artefacts qui ne sont plus disponibles ;
5. documenter les limites de la restauration ;
6. refuser de déclarer une restauration complète lorsque les garanties ne sont pas établies.

13.6 Reconstruction à partir du journal

Lorsque la reconstruction du registre à partir du journal est prise en charge pour une catégorie d'objet, le système DOIT être capable de :

1. identifier le périmètre et la version des événements nécessaires ;
2. vérifier leur intégrité et leur cohérence ;
3. identifier les événements manquants, dupliqués ou incompatibles ;
4. reconstruire uniquement les états couverts par les garanties définies ;
5. signaler les informations impossibles à reconstruire ;
6. distinguer explicitement un état reconstruit complet d'un état partiel ou incertain.

14. Critères d'acceptation et statut

14.1 Critères d'acceptation

ADR-03 pourra être formellement accepté lorsque les points suivants seront suffisamment établis :

- registre central défini comme source de vérité de l'état opérationnel enregistré ;
- séparation explicite entre autorité de gouvernance, autorité de coordination et autorité de persistance ;
- journal d'événements append-only clairement distinct du registre ;
- limites et garanties de reconstruction depuis le journal définies ;
- cohérence entre les transitions et leurs événements ;
- gestion explicite des écritures partielles et des doublons ;
- préservation des statuts canoniques ;
- distinction entre état enregistré et état réel ;
- réconciliation vérifiable et soumise aux autorisations applicables ;
- persistance des preuves conforme à ADR-01 ;
- respect des exigences de sécurité d'ADR-02 ;
- gestion des contenus sensibles compatible avec les exigences de conservation et d'effacement ;
- versionnement et migrations traçables ;
- restauration et portabilité testables.

14.2 Statut

Cette ADR définit les principes de persistance et de registre central de ForgeMind sans imposer de technologie de stockage ni de schéma physique.

Son statut reste proposé — consolidé, en attente d'acceptation formelle.

Elle constitue une dépendance pour ADR-04 et pour les décisions ultérieures portant sur la mémoire, l'historique et la coordination des composants.

---

Fin du document — ForgeMind — ADR-03 v0.1
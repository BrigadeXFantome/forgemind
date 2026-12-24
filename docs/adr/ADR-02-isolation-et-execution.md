ForgeMind — ADR-02 : Isolation & exécution

Identifiant : ADR-02
Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Catégorie : Sécurité — exécution et isolation
Document de référence : ForgeMind — Dossier fondateur v0.1
Dépendance : ADR-01 — Preuves & traçabilité v0.1
Documents normatifs associés : Addendum normatif v0.1

---

1. Contexte et problème

ForgeMind doit pouvoir analyser, expérimenter et, lorsque cela est autorisé, exécuter du code et des opérations sur des projets logiciels.

Ces opérations peuvent présenter des risques importants :

- exécution de code non fiable ;
- accès à des ressources locales ;
- accès réseau ;
- accès à des ressources externes ;
- modification de fichiers ;
- lancement de processus ;
- consommation excessive de ressources ;
- effets persistants ou difficilement réversibles ;
- propagation d'une action par un agent ou un processus délégué.

La simple existence d'un environnement d'exécution ne garantit pas qu'il soit suffisamment isolé.

De même, une autorisation fonctionnelle ne garantit pas que les conditions techniques soient adaptées.

ForgeMind DOIT donc distinguer le risque d'une opération, les permissions nécessaires et les garanties techniques effectivement disponibles.

2. Décision

ForgeMind adopte une approche d'isolation fondée sur le risque et les garanties requises.

Une opération DOIT satisfaire les conditions suivantes avant son exécution :

1. son périmètre est identifié ;
2. ses risques sont évalués ;
3. les permissions nécessaires existent ;
4. les autorisations requises sont valides ;
5. les garanties d'exécution sont adaptées ;
6. les conditions de surveillance, d'interruption et de récupération sont suffisantes.

Lorsqu'une garantie indispensable est absente, l'opération concernée DOIT être refusée.

Ce refus NE DOIT PAS interdire automatiquement les analyses indépendantes qui restent sûres et possibles.

3. Séparation entre risque, permission et garantie

3.1 Risque

Le risque décrit les conséquences possibles d'une opération et leur gravité.

Il peut notamment concerner :

- la confidentialité ;
- l'intégrité ;
- la disponibilité ;
- la sécurité du système hôte ;
- les ressources du projet ;
- les ressources externes ;
- les effets irréversibles ;
- les conséquences d'une délégation.

Le niveau de risque DOIT être évalué en fonction du contexte réel, et non uniquement du nom de l'opération.

3.2 Permission

La permission désigne la capacité fonctionnelle nécessaire.

ADR-02 utilise exclusivement le catalogue canonique défini par l'Addendum normatif v0.1 :

- "project.read" ;
- "project.inspect" ;
- "execution.local" ;
- "execution.network" ;
- "resource.external" ;
- "experiment.create" ;
- "experiment.modify" ;
- "project.modify" ;
- "patch.apply" ;
- "migration.execute" ;
- "publication.execute".

ADR-02 NE DOIT PAS introduire de clés alternatives ou concurrentes.

La permission "project.modify" reste distincte de "patch.apply". La première concerne une capacité de modification du projet ; la seconde concerne l'application d'un correctif identifié et autorisé.

La permission "publication.execute" ne signifie pas automatiquement que les opérations de déploiement sont couvertes. Cette question reste soumise à une décision normative distincte.

3.3 Garantie

Une garantie est une condition technique ou organisationnelle permettant de réduire un risque à un niveau acceptable pour l'opération considérée.

Elle peut notamment porter sur :

- l'isolation du processus ;
- le contrôle des accès ;
- la limitation des ressources ;
- le contrôle réseau ;
- la séparation des espaces de travail ;
- la surveillance ;
- l'interruption ;
- la traçabilité ;
- la récupération après incident.

La présence d'une permission ne prouve pas l'existence des garanties correspondantes.

4. Évaluation du risque et exigences d'exécution

4.1 Qualification préalable

Avant une opération d'exécution, ForgeMind DOIT identifier :

- le code ou l'action à exécuter ;
- son origine et son niveau de confiance ;
- les ressources auxquelles elle pourrait accéder ;
- les effets potentiels ;
- les permissions nécessaires ;
- les garanties requises ;
- les conditions d'interruption ;
- les limites connues de l'environnement.

Une qualification insuffisante NE DOIT PAS être remplacée par une supposition favorable.

4.2 Proportionnalité

Les garanties DOIVENT être proportionnées aux risques.

Une analyse statique non modificatrice ne nécessite pas automatiquement les mêmes garanties qu'une exécution de code non fiable.

À l'inverse, une opération présentée comme une expérimentation NE DOIT PAS être considérée comme inoffensive si elle peut modifier des ressources ou produire des effets externes.

4.3 Environnement non qualifié

Un environnement dont les garanties nécessaires ne peuvent pas être établies NE DOIT PAS être utilisé pour une opération qui dépend de ces garanties.

ForgeMind DOIT identifier la garantie manquante et expliquer pourquoi elle empêche l'exécution.

4.4 Absence de dégradation silencieuse

ForgeMind NE DOIT PAS exécuter une opération en supprimant silencieusement une garantie requise.

Une alternative plus restrictive PEUT être proposée si elle reste techniquement et fonctionnellement valable.

5. Isolation et périmètre d'exécution

5.1 Principe

L'exécution DOIT être contenue dans un périmètre défini.

Ce périmètre DOIT limiter les accès, les effets et les ressources au strict nécessaire.

5.2 Isolation

Le mécanisme d'isolation DOIT être choisi en fonction du risque et des capacités réelles de l'environnement.

La simple utilisation d'un conteneur, d'un processus séparé ou d'un répertoire dédié ne constitue pas automatiquement une garantie suffisante.

La qualification DOIT tenir compte des limites de l'environnement hôte et des mécanismes effectivement disponibles.

5.3 Ressources

Les opérations DOIVENT être soumises à des limites adaptées lorsque leur consommation peut affecter le système ou d'autres opérations.

Ces limites peuvent concerner :

- le temps d'exécution ;
- la mémoire ;
- le processeur ;
- l'espace disque ;
- les processus ;
- les accès aux fichiers ;
- les communications réseau.

Les limites appliquées DOIVENT être observables autant que possible.

5.4 Réseau et ressources externes

L'accès réseau et l'accès à une ressource externe sont deux capacités distinctes du catalogue de permissions.

L'autorisation d'un accès réseau ne vaut pas autorisation générale d'accéder à toutes les ressources externes.

Les destinations, protocoles et périmètres DOIVENT être limités selon les besoins de l'opération.

5.5 Modes opérationnels

ADR-02 applique les modes définis dans l'Addendum normatif v0.1, §4.4 :

- "normal" ;
- "degraded" ;
- "restricted" ;
- "read_only" ;
- "safe_stop".

ADR-02 ne redéfinit pas ces modes.

Le mode actif limite les opérations disponibles. Une opération qui n'est pas compatible avec le mode courant DOIT être refusée.

Le passage à un mode plus restrictif NE DOIT PAS être contourné par une délégation ou un changement de composant.

5.6 Maintien des analyses sûres indépendantes

Lorsqu'une opération nécessite des garanties d'exécution indisponibles, ForgeMind DOIT refuser cette opération sans interdire automatiquement les analyses indépendantes qui ne nécessitent pas ces garanties.

Le refus DOIT être limité à l'opération concernée, sauf si l'incident compromet également les conditions de sécurité des autres opérations.

Les analyses maintenues DOIVENT conserver leur propre périmètre, leurs autorisations et leurs garanties.

Une analyse statique ou une inspection non modificatrice peut donc être maintenue si ses propres conditions de sécurité restent satisfaites.

6. Permissions, autorisations et délégation

6.1 Permissions canoniques

Toutes les permissions mobilisées par ADR-02 DOIVENT correspondre aux identifiants de l'Addendum normatif v0.1.

Aucun alias NE DOIT être introduit dans les traces ou les décisions d'autorisation.

6.2 Autorisation spécifique

L'autorisation DOIT préciser l'opération, son périmètre, ses conditions et sa durée lorsque cela est pertinent.

Une autorisation d'exécuter un programme ne vaut pas autorisation de modifier le projet, d'accéder au réseau ou de publier un résultat.

6.3 Délégation

Un agent ou processus délégué NE DOIT recevoir que les permissions et autorisations nécessaires à sa mission.

La délégation NE DOIT PAS élargir les droits du délégant.

Les restrictions, limites et conditions de révocation DOIVENT être transmises aux composants délégués.

6.4 Publication et déploiement

La publication et le déploiement NE DOIVENT PAS être considérés comme équivalents par défaut.

La permission "publication.execute" couvre une opération de publication explicitement autorisée, dans le périmètre défini par l'Addendum normatif.

La portée des opérations de déploiement reste ouverte et nécessite une décision normative distincte avant toute assimilation.

7. Interruption, révocation et récupération

7.1 Interruption

Une opération DOIT pouvoir être interrompue selon les capacités réelles de son environnement.

ForgeMind DOIT distinguer :

- demande d'interruption ;
- interruption confirmée ;
- processus arrêté ;
- effets résiduels identifiés ;
- état réel non déterminé.

Une demande d'interruption ne prouve pas que le processus a cessé toute activité.

7.2 Révocation

Lorsqu'une autorisation est révoquée, aucun agent, processus ou composant délégué NE DOIT pouvoir lancer une nouvelle action couverte par cette autorisation dès que la révocation est effective.

Le mécanisme de révocation peut être centralisé ou distribué, mais il DOIT garantir le refus avant toute nouvelle action concernée.

La propagation de la révocation NE DOIT PAS reposer uniquement sur une notification asynchrone dont l'application ne serait pas vérifiée.

Les actions déjà lancées DOIVENT être identifiées et traitées selon les capacités d'interruption disponibles.

7.3 Récupération

Après interruption ou incident, ForgeMind DOIT identifier l'état réel de l'environnement avant de reprendre une opération.

Il DOIT notamment examiner :

- les processus encore actifs ;
- les modifications déjà produites ;
- les accès ou ressources encore mobilisés ;
- les effets externes éventuels ;
- la validité des autorisations ;
- la disponibilité des garanties.

7.4 Absence de garantie de retour arrière

L'arrêt d'un processus ne garantit pas le retour à l'état initial.

ForgeMind NE DOIT PAS annoncer un rollback comme réussi sans preuve suffisante de son résultat.

Il DOIT distinguer l'arrêt, la compensation, le retour arrière effectivement vérifié et les effets qui demeurent incertains.

7.5 Reprise

Une opération non idempotente NE DOIT PAS être relancée automatiquement sans vérification préalable de ses effets et de son état réel.

Toute reprise DOIT être compatible avec les autorisations et garanties encore valides.

8. Traces, sorties et artefacts

8.1 Traçabilité

Les opérations d'exécution DOIVENT produire des éléments de preuve compatibles avec ADR-01.

La traçabilité DOIT permettre de retrouver :

- le contexte de l'opération ;
- le code ou l'action concernée ;
- l'environnement ;
- les permissions ;
- les autorisations ;
- les garanties appliquées ;
- les événements significatifs ;
- les résultats ;
- les interruptions et révocations.

8.2 Sorties standard

Les sorties "stdout" et "stderr" DOIVENT être considérées comme des données non fiables.

Elles peuvent contenir des secrets, des données personnelles, des chemins sensibles, des informations internes ou des contenus malveillants.

Avant toute indexation, persistance durable ou archivage, elles DOIVENT passer par le même principe de contrôle, de détection et d'assainissement applicable aux artefacts natifs, conformément à ADR-01.

En cas de contrôle incomplet, incertain ou défaillant, les sorties brutes NE DOIVENT PAS être conservées dans le stockage durable ordinaire.

Les métadonnées non sensibles nécessaires à la traçabilité PEUVENT être conservées.

8.3 Artefacts

Les artefacts produits par une exécution DOIVENT être identifiés et associés à leur contexte.

Leur intégrité et leur provenance DOIVENT être distinguées de celles des sources dont ils dérivent.

8.4 Secrets

Les journaux et artefacts NE DOIVENT PAS conserver de secrets en clair dans le stockage ordinaire.

L'assainissement DOIT être traçable sans reproduire le secret dans les métadonnées.

L'absence de détection ne constitue pas une garantie absolue d'absence de secret.

9. Conséquences

9.1 Conséquences positives

Cette décision permet :

- de limiter les effets d'une exécution non fiable ;
- d'associer les garanties au risque réel ;
- de séparer les autorisations des capacités techniques ;
- de prévenir les escalades de privilèges ;
- de préserver les analyses sûres indépendantes ;
- de rendre les interruptions et révocations vérifiables ;
- de limiter les risques liés aux sorties et artefacts ;
- de préparer une exécution portable selon les capacités des environnements.

9.2 Coûts et contraintes

Cette décision implique :

- une qualification des environnements ;
- une gestion des garanties par type d'opération ;
- des mécanismes d'isolation variables selon les plateformes ;
- une propagation vérifiable des révocations ;
- des contrôles avant conservation des sorties ;
- une gestion explicite des effets résiduels ;
- des tests spécifiques aux environnements supportés.

Ces contraintes sont acceptées comme nécessaires à la sécurité d'exécution.

10. Questions ouvertes

Les points suivants restent à instruire sans imposer prématurément une technologie :

1. Quels niveaux de garantie d'isolation seront définis pour les différentes catégories de risque ?
2. Quels mécanismes permettront de qualifier les capacités réelles d'un environnement ?
3. Quelles limites de ressources seront obligatoires selon les opérations ?
4. Comment contrôler les accès réseau et les destinations externes ?
5. Comment détecter et traiter un processus qui ne répond plus aux demandes d'interruption ?
6. Quelles opérations nécessiteront systématiquement une confirmation humaine ?
7. Quels tests permettront de démontrer l'effectivité de la révocation sur les agents et processus délégués ?
8. Comment distinguer précisément les opérations de publication et de déploiement dans le futur catalogue normatif ?
9. Comment garantir la non-escalade dans une orchestration multi-agents ?
10. Comment qualifier les contrôles de secrets et d'assainissement dans les environnements portables ?
11. Quels environnements pourront prétendre à chaque niveau de garantie ?

Ces questions DOIVENT être instruites dans les décisions architecturales et les travaux de validation correspondants.

11. Scénarios minimaux de validation

11.1 Refus d'exécution et maintien d'une analyse indépendante

Le système DOIT être capable de :

1. identifier une opération impliquant l'exécution de code non fiable ;
2. déterminer les garanties nécessaires ;
3. examiner les capacités réelles de l'environnement ;
4. détecter l'indisponibilité d'une garantie indispensable ;
5. refuser l'exécution sans réduire silencieusement les exigences ;
6. limiter le refus à l'opération concernée ;
7. maintenir une analyse statique indépendante lorsque ses propres conditions de sécurité restent satisfaites ;
8. préserver le périmètre, les autorisations et les garanties de cette analyse ;
9. enregistrer les raisons du refus et les éléments justificatifs ;
10. proposer une nouvelle exécution uniquement dans un environnement qualifié et sous autorisation valide.

Le scénario DOIT vérifier qu'un refus d'exécution ne provoque pas une régression injustifiée des capacités d'analyse sûres.

11.2 Révocation et délégation

Le système DOIT être capable de :

1. lancer une opération autorisée impliquant un composant délégué ;
2. révoquer l'autorisation ;
3. rendre effective la révocation ;
4. empêcher tout lancement d'une nouvelle action couverte par cette autorisation ;
5. vérifier ce comportement sur le composant principal et les composants délégués ;
6. identifier les actions déjà lancées ;
7. documenter les effets qui ne peuvent pas être annulés ;
8. conserver les preuves de la révocation et de ses effets.

11.3 Interruption et récupération

Le système DOIT être capable de :

1. interrompre une opération ;
2. déterminer si le processus a réellement cessé ;
3. identifier les effets déjà produits ;
4. détecter un état incertain ;
5. empêcher une reprise automatique non sûre ;
6. réconcilier l'état réel et l'état enregistré avant toute reprise.

11.4 Contrôle des sorties

Le système DOIT être capable de :

1. recueillir "stdout" et "stderr" ;
2. les traiter comme des données non fiables ;
3. détecter les éléments sensibles selon les mécanismes disponibles ;
4. assainir les contenus destinés à être conservés ;
5. empêcher la conservation brute lorsque le contrôle est incomplet ou incertain ;
6. conserver les métadonnées non sensibles nécessaires à la traçabilité ;
7. documenter les transformations effectuées.

12. Critères d'acceptation et statut

12.1 Critères d'acceptation

ADR-02 pourra être formellement accepté lorsque les points suivants seront suffisamment établis :

- cohérence stricte avec le catalogue canonique des permissions ;
- séparation effective entre risque, permission et garantie ;
- refus d'exécution lorsque les garanties nécessaires sont absentes ;
- maintien des analyses sûres indépendantes ;
- absence d'escalade des permissions lors des délégations ;
- révocation effective avant toute nouvelle action concernée ;
- interruption et récupération vérifiables ;
- absence de promesse de rollback non démontrée ;
- assainissement des sorties et artefacts avant conservation ;
- distinction explicite entre publication et déploiement.

12.2 Statut

Cette ADR définit les principes d'isolation et d'exécution de ForgeMind sans imposer de mécanisme technique particulier.

Son statut reste proposé — consolidé, en attente d'acceptation formelle.

Elle constitue une dépendance pour ADR-03 et ADR-04.

---

Fin du document — ForgeMind — ADR-02 v0.1
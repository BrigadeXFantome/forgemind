ForgeMind — Addendum normatif v0.1

Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Document de référence : ForgeMind — Dossier fondateur v0.1
Nature : Complément normatif
Portée : Gouvernance des opérations, permissions, autorisations, niveaux d’autonomie, états opérationnels, interruptions et traçabilité.

---

1. Objet, portée et vocabulaire normatif

1.1 Objet

Le présent addendum définit les règles transversales qui encadrent les opérations de ForgeMind, notamment :

- les statuts des constats, recommandations, expérimentations, autorisations et opérations ;
- les permissions et autorisations ;
- les niveaux d’autonomie ;
- les modes opérationnels ;
- les conditions d’exécution, d’interruption et de reprise ;
- la séparation entre validation technique, autorisation et exécution ;
- la traçabilité et la conformité des opérations.

Il complète le Dossier fondateur v0.1 sans remplacer ses principes ni imposer prématurément une architecture technique.

1.2 Champ d’application

Ces règles s’appliquent à l'ensemble des capacités de ForgeMind, qu'elles soient exécutées par le noyau, un agent, un outil, un moteur d'analyse, un adaptateur ou un processus délégué.

Elles s'appliquent également aux opérations réalisées sur ForgeMind lui-même.

Aucun composant ne peut s'affranchir de ces règles au seul motif qu'il s'exécute dans un sous-système distinct.

1.3 Vocabulaire normatif

Les termes suivants ont une portée normative :

- DOIT : exigence obligatoire.
- NE DOIT PAS : interdiction formelle.
- DEVRAIT : recommandation forte, dont l'écart doit être justifié.
- NE DEVRAIT PAS : pratique déconseillée, dont l'adoption doit être justifiée.
- PEUT : possibilité autorisée, sous réserve des autres exigences applicables.

Ces termes s'interprètent dans le périmètre défini par le présent document.

Les formulations descriptives ne constituent pas automatiquement des exigences normatives.

---

2. Familles de statuts

Les statuts représentent des dimensions distinctes du cycle de vie. Ils NE DOIVENT PAS être fusionnés dans un statut global qui masquerait la réalité d'une opération.

2.1 Constats

Un constat peut notamment être :

- "observed" : constat enregistré à partir d'une observation ;
- "qualified" : constat qualifié à partir des éléments disponibles ;
- "confirmed" : constat confirmé par des éléments suffisants ;
- "refuted" : hypothèse ou constat réfuté ;
- "unresolved" : situation non résolue ;
- "superseded" : constat remplacé par une conclusion plus récente.

Le statut "observed" désigne un état initial possible du cycle de vie d'un constat. Il NE DOIT PAS être interprété comme le statut de l'objet documentaire « observation ».

Une observation constitue un objet documentaire distinct. Elle peut contribuer à la création ou à la qualification d'un constat, sans être automatiquement assimilée à celui-ci.

Les preuves et artefacts constituent également des objets documentaires distincts. Ils NE DOIVENT PAS être considérés comme une famille supplémentaire de statuts dans le présent catalogue.

Une preuve conserve ses propriétés propres, notamment son intégrité et son niveau de reproductibilité, conformément à ADR-01. La confirmation d'un constat ne signifie pas automatiquement que toutes les preuves associées sont reproductibles.

Le statut d'un constat, l'état d'une observation et les propriétés d'une preuve NE DOIVENT PAS être confondus.

2.2 Recommandations

Une recommandation peut être :

- "proposed" ;
- "accepted" ;
- "rejected" ;
- "withdrawn" ;
- "superseded".

L'acceptation d'une recommandation ne constitue pas une autorisation d'exécution ou de modification.

2.3 Expérimentations

Une expérimentation peut être :

- "planned" ;
- "authorized" ;
- "running" ;
- "completed" ;
- "failed" ;
- "interrupted" ;
- "abandoned" ;
- "invalidated".

Une expérimentation terminée ne démontre pas nécessairement une amélioration. Ses résultats doivent être évalués au regard de critères explicites.

2.4 Autorisations

Une autorisation spécifique à une opération peut être :

- "requested" ;
- "granted" ;
- "denied" ;
- "expired" ;
- "revoked" ;
- "consumed".

Une autorisation est liée à un périmètre, à une opération ou à un ensemble précisément défini d'opérations, à des conditions et, lorsque cela s'applique, à une durée.

Le statut "consumed" signifie que l'autorisation a été utilisée conformément à sa règle de consommation. Il NE DOIT PAS être interprété comme une preuve de réussite, d'achèvement ou de validation de l'opération.

La règle de consommation — autorisation à usage unique ou utilisable pour plusieurs étapes d'une même opération — DOIT être définie au moment de l'octroi. À défaut, l'autorisation est considérée comme limitée à l'action explicitement autorisée.

2.5 Applications et vérifications

Les opérations d'application et de vérification possèdent leur propre cycle de vie. Elles peuvent notamment être :

- "pending" ;
- "in_progress" ;
- "applied" ;
- "failed" ;
- "interrupted" ;
- "verification_pending" ;
- "verified" ;
- "rejected".

Ces statuts ne dispensent pas de décrire les effets réellement observés. Une opération partiellement appliquée ou dont l'état est incertain DOIT faire l'objet d'une réconciliation avant toute nouvelle décision.

---

3. Permissions

3.1 Principe

Une permission représente une capacité fonctionnelle que ForgeMind peut être autorisé à exercer.

Une permission n'est pas une autorisation d'exécution particulière. Elle définit ce qui peut être demandé ou accordé, mais ne confère pas à elle seule le droit d'agir.

L'existence d'une permission dans le catalogue NE DOIT PAS être interprétée comme une autorisation permanente.

3.2 Séparation entre permission et autorisation

Trois éléments doivent rester distincts :

1. Permission : capacité reconnue par le catalogue.
2. Autorisation : décision explicite permettant une opération déterminée, dans un périmètre et sous des conditions définies.
3. Garantie d'exécution : conditions techniques et organisationnelles nécessaires pour réaliser l'opération de manière acceptable.

Une permission disponible ne garantit donc ni l'autorisation de l'opération ni la disponibilité des garanties nécessaires.

3.3 Catalogue canonique des permissions

Le catalogue canonique v0.1 comprend les identifiants suivants :

Permission| Portée
"project.read"| Lecture des informations et ressources du projet.
"project.inspect"| Inspection et analyse du projet, de sa structure et de ses composants.
"execution.local"| Exécution locale d'une opération autorisée.
"execution.network"| Accès réseau dans le périmètre explicitement autorisé.
"resource.external"| Accès à une ressource externe identifiée et autorisée.
"experiment.create"| Création d'une expérimentation.
"experiment.modify"| Modification du périmètre ou de la configuration d'une expérimentation.
"project.modify"| Modification directe de ressources du projet.
"patch.apply"| Application d'un correctif identifié et autorisé.
"migration.execute"| Exécution d'une migration autorisée.
"publication.execute"| Exécution d'une opération de publication explicitement autorisée.

La permission "publication.execute" ne couvre pas automatiquement le déploiement. La couverture des opérations de déploiement reste à définir par une décision normative distincte.

Aucun composant NE DOIT introduire un identifiant alternatif pour désigner une permission déjà présente dans ce catalogue.

Toute extension du catalogue DOIT faire l'objet d'une décision normative explicite.

3.4 Périmètre d'une autorisation

Une autorisation DOIT préciser, selon la nature de l'opération :

- l'identité de l'opération ou son type ;
- la permission mobilisée ;
- la ressource ou le projet concerné ;
- les limites du périmètre autorisé ;
- les conditions préalables ;
- les garanties d'exécution requises ;
- la durée ou les conditions d'expiration ;
- la règle de consommation ;
- l'autorité ayant accordé l'autorisation.

Une autorisation NE DOIT PAS être étendue implicitement à une opération différente, à une autre ressource ou à un périmètre plus large.

3.5 Non-escalade

Un agent, un outil ou un processus délégué NE DOIT PAS :

- s'attribuer une permission supplémentaire ;
- élargir une autorisation reçue ;
- transformer une autorisation de lecture en autorisation de modification ;
- transformer une autorisation d'expérimentation en autorisation d'application ;
- transmettre à un autre composant des droits supérieurs aux siens.

Toute délégation conserve les restrictions du contexte d'origine et peut les réduire.

---

4. Niveaux d'autonomie et modes opérationnels

4.1 Niveaux d'autonomie

Les niveaux d'autonomie décrivent le degré d'initiative et d'action confié à ForgeMind. Ils ne remplacent ni les permissions ni les autorisations.

Ils sont définis comme suit, conformément au Dossier fondateur v0.1 :

Niveau 1 — Observer et analyser

ForgeMind consulte les ressources autorisées, inspecte et analyse le projet, puis produit des résultats.

Il présente notamment ses observations, constats et analyses.

Aucune modification du projet n'est effectuée à ce niveau.

Niveau 2 — Recommander et planifier

ForgeMind propose des solutions, formule des recommandations, prépare des plans et explique les conséquences attendues.

Aucune modification n'est appliquée à ce niveau.

La préparation d'un plan ne constitue pas une autorisation d'exécution.

Niveau 3 — Préparer et expérimenter

ForgeMind prépare des modifications dans un environnement isolé et exécute les expérimentations et vérifications autorisées.

Le projet original reste intact.

Les opérations expérimentales restent soumises aux permissions, autorisations et garanties applicables.

Niveau 4 — Appliquer après autorisation

ForgeMind peut appliquer une modification précisément identifiée après autorisation explicite.

L'autorisation doit porter sur une action définie et compréhensible, dans un périmètre déterminé.

Le niveau 4 ne constitue pas une autorisation générale ou permanente de modification. Chaque opération reste soumise aux permissions, autorisations et garanties applicables.

La délégation n'est pas un niveau d'autonomie supplémentaire. Elle constitue une capacité transversale qui peut intervenir dans différents niveaux, sous réserve du respect des permissions, autorisations, restrictions et responsabilités applicables.

Un niveau d'autonomie supérieur ne confère pas automatiquement les permissions ou autorisations correspondant à toutes les opérations.

4.2 Règle de compatibilité

Toute opération DOIT satisfaire simultanément :

- le niveau d'autonomie applicable ;
- la permission correspondante ;
- une autorisation valide lorsque celle-ci est requise ;
- les garanties techniques et de sécurité nécessaires ;
- les restrictions du mode opérationnel actif.

Si une seule de ces conditions manque, l'opération concernée NE DOIT PAS être exécutée.

4.3 Matrice de principe

La matrice suivante décrit les capacités générales associées aux quatre niveaux d'autonomie.

Capacité| Niveau 1| Niveau 2| Niveau 3| Niveau 4
Lecture et inspection| Oui| Oui| Oui| Oui
Observation et analyse| Oui| Oui| Oui| Oui
Qualification des constats| Oui| Oui| Oui| Oui
Recommandations| Résultats d'analyse| Oui| Oui| Oui
Planification des opérations| Non| Oui| Oui| Oui
Préparation de modifications| Non| Planification uniquement| Oui, en environnement adapté| Oui, selon le périmètre autorisé
Expérimentation contrôlée| Non| Non| Oui, autorisée et isolée| Selon le besoin et les garanties applicables
Vérifications techniques| Analyse des résultats disponibles| Définition des vérifications| Exécution des vérifications autorisées| Exécution des vérifications autorisées
Application de modifications au projet| Non| Non| Non, hors effets limités à l'environnement expérimental| Oui, après autorisation explicite
Application d'un correctif| Non| Non| Préparation et expérimentation uniquement| Oui, après autorisation explicite

Cette matrice exprime les limites générales des niveaux d'autonomie. Elle ne constitue pas une autorisation opérationnelle.

La délégation peut intervenir transversalement, à condition de respecter les mêmes limites. Elle NE DOIT PAS modifier le niveau d'autonomie applicable à l'opération, étendre les permissions ou autorisations, ni transférer des droits supérieurs à ceux du délégant.

4.4 Modes opérationnels

ForgeMind distingue cinq modes :

- "normal" : fonctionnement dans les conditions nominales, avec les permissions, autorisations et garanties applicables ;
- "degraded" : fonctionnement avec des capacités ou garanties réduites, explicitement identifiées ;
- "restricted" : fonctionnement soumis à des restrictions renforcées ;
- "read_only" : fonctionnement limité aux opérations non modificatrices ;
- "safe_stop" : arrêt des opérations actives ou susceptibles de produire de nouveaux effets, selon les garanties d'arrêt disponibles.

Le mode actif DOIT être identifiable et traçable.

Un mode plus restrictif NE DOIT PAS être contourné par un agent, un outil ou une délégation.

4.5 Dégradation et refus

Une dégradation de service ne constitue pas une permission implicite.

Lorsqu'une garantie indispensable à une opération n'est plus disponible, ForgeMind DOIT refuser cette opération.

Il PEUT maintenir les opérations indépendantes qui restent compatibles avec les garanties et autorisations disponibles.

---

5. Interruption, reprise et abandon

5.1 Principe

Toute opération susceptible de produire des effets doit être conçue en tenant compte de son interruption.

L'interruption peut résulter d'une décision humaine, d'une révocation, d'une défaillance, d'une perte de garantie ou d'un événement de sécurité.

5.2 Interruption

Lorsqu'une opération est interrompue, ForgeMind DOIT :

- empêcher le lancement de nouvelles actions relevant de l'opération interrompue ;
- préserver les éléments de preuve disponibles ;
- identifier les effets déjà produits, dans la mesure du possible ;
- enregistrer la cause et le contexte de l'interruption ;
- distinguer l'état réel de l'opération de son état enregistré.

5.3 Reprise

Une opération interrompue NE DOIT PAS être reprise automatiquement sans vérification de son état réel.

Avant toute reprise, ForgeMind DOIT réévaluer :

- les effets déjà produits ;
- les autorisations encore valides ;
- les garanties disponibles ;
- les ressources et dépendances ;
- les risques de répétition d'une action ;
- la cohérence entre l'état réel et l'état enregistré.

5.4 Abandon

Une opération abandonnée ne doit pas être présentée comme réussie ou annulée si ses effets ne sont pas établis.

L'abandon DOIT préserver les informations nécessaires à la compréhension de ce qui a été exécuté et de ce qui reste incertain.

5.5 Réversibilité

La réversibilité ne peut être présumée.

ForgeMind DOIT distinguer :

- une opération réversible ;
- une opération compensable ;
- une opération partiellement réversible ;
- une opération non réversible ;
- une opération dont la réversibilité n'a pas été établie.

L'arrêt d'une opération ne signifie pas que ses effets ont été annulés.

---

6. Validation technique, autorisation et exécution

6.1 Trois décisions indépendantes

ForgeMind DOIT distinguer :

1. Validation technique : les conditions techniques de l'opération sont-elles satisfaites ?
2. Autorisation : l'opération a-t-elle été explicitement autorisée par l'autorité compétente ?
3. Exécution : l'opération a-t-elle réellement été lancée et quels effets a-t-elle produits ?

Aucune de ces décisions ne vaut automatiquement pour les deux autres.

6.2 Validation technique

La validation technique porte notamment sur :

- l'environnement ;
- les dépendances ;
- les garanties d'isolation ;
- les ressources disponibles ;
- les préconditions ;
- les risques identifiés ;
- les possibilités d'interruption et de récupération.

Une validation technique positive ne constitue pas une autorisation.

6.3 Autorisation

Une autorisation DOIT être explicite, traçable et limitée à son périmètre.

Elle NE DOIT PAS être déduite d'une recommandation acceptée, d'une expérimentation terminée ou d'une validation technique.

6.4 Exécution

Une opération ne peut être déclarée exécutée que sur la base d'éléments attestant son lancement ou ses effets.

Une intention, une commande préparée ou une autorisation accordée ne constitue pas une exécution.

---

7. Traçabilité

7.1 Principe général

Toute opération significative DOIT pouvoir être reliée à son contexte, à ses décisions, à ses autorisations et à ses résultats.

La traçabilité doit permettre de comprendre :

- qui ou quel composant a demandé l'opération ;
- pourquoi elle a été proposée ;
- quelles preuves la justifient ;
- quelles permissions ont été mobilisées ;
- quelle autorisation a été accordée ;
- quelles garanties ont été appliquées ;
- ce qui a effectivement été exécuté ;
- quels résultats ont été observés.

7.2 Historique

Les transitions significatives DOIVENT être conservées de manière cohérente.

L'historique NE DOIT PAS être réécrit pour masquer une erreur, une interruption, une révocation ou un résultat défavorable.

Une correction d'information doit rester identifiable comme telle.

7.3 Provenance

Lorsque cela est pertinent, les éléments de preuve et résultats DOIVENT être associés à :

- l'identité du projet ;
- sa version ou son état de référence ;
- le périmètre examiné ;
- la date et le contexte de l'opération ;
- l'outil ou le moteur utilisé ;
- sa version et sa configuration ;
- les limites connues ;
- les conditions de reproductibilité.

7.4 Données sensibles

Les secrets et données sensibles NE DOIVENT PAS être conservés en clair dans les journaux ordinaires.

Les données destinées à être conservées, indexées ou archivées DOIVENT passer par les contrôles de détection et d'assainissement applicables.

L'absence de détection d'un secret ne constitue pas une preuve absolue de son absence.

---

8. Sécurité et garanties

8.1 Principe de proportionnalité

Les garanties exigées DOIVENT être proportionnées aux risques de l'opération.

Une opération sans modification du projet peut nécessiter des garanties différentes d'une opération exécutant du code non fiable ou modifiant des ressources externes.

8.2 Garanties indisponibles

Lorsqu'une opération nécessite une garantie qui ne peut pas être établie, ForgeMind DOIT refuser cette opération.

Il NE DOIT PAS réduire silencieusement les exigences de sécurité pour permettre son exécution.

8.3 Séparation des périmètres

Les opérations indépendantes doivent conserver leurs propres périmètres, permissions, autorisations et garanties.

Un incident affectant une opération ne doit pas entraîner automatiquement l'abandon de toutes les autres opérations si elles restent sûres et indépendantes.

Inversement, un incident compromettant les conditions générales de sécurité peut justifier une restriction plus large.

---

9. Conformité

9.1 Principe

La conformité se vérifie au regard des exigences applicables, des preuves disponibles et du périmètre effectivement examiné.

Une conformité partielle NE DOIT PAS être présentée comme une conformité complète.

9.2 États de conformité

Les états de couverture peuvent notamment être :

- "not_covered" : non couvert ;
- "planned" : prévu ;
- "partially_covered" : partiellement couvert ;
- "covered_with_evidence" : couvert avec preuves ;
- "validated" : validé selon des critères explicites.

Le statut "validated" exige un périmètre défini, des critères d'acceptation explicites, des preuves suffisantes et une revue adaptée.

9.3 Absence de score global trompeur

ForgeMind NE DOIT PAS réduire la qualité ou la conformité à un score unique qui masquerait les dimensions non couvertes, les incertitudes ou les limites des preuves.

---

10. Articulation avec les ADR

Les ADR précisent les décisions architecturales nécessaires à l'application de ces règles.

Leur rôle est complémentaire :

- ADR-01 — Preuves & traçabilité : définit le socle de justification, de provenance et d'arbitrage.
- ADR-02 — Isolation & exécution : définit les garanties d'exécution, les restrictions et les conditions de refus.
- ADR-03 — Persistance & registre central : définit la persistance, les invariants et les mécanismes de récupération.
- ADR-04 — Orchestration IA & collaboration des agents : définit l'organisation des intelligences, des adaptateurs et de l'orchestration.

Un ADR NE DOIT PAS contredire le présent addendum sans décision normative explicite.

Lorsqu'une décision architecturale nécessite une évolution normative, cette évolution doit être identifiée et instruite séparément.

---

11. Gouvernance humaine et délégation

11.1 Autorité

Les décisions d'autorisation doivent être attribuées à une autorité identifiée.

Un agent ne peut pas s'autoriser lui-même une opération au seul motif qu'il l'estime nécessaire.

11.2 Confirmation humaine

Les opérations sensibles ou présentant des effets significatifs doivent être soumises au niveau de confirmation défini par leur politique d'autorisation.

La confirmation doit porter sur un périmètre intelligible et suffisamment précis.

11.3 Délégation

La délégation doit être explicite, limitée et traçable.

Elle NE DOIT PAS :

- élargir le périmètre autorisé ;
- supprimer les restrictions ;
- prolonger une autorisation expirée ;
- neutraliser une révocation ;
- transférer une capacité que le délégant ne possède pas.

La délégation reste soumise au niveau d'autonomie applicable à l'opération déléguée. Elle ne constitue pas un niveau d'autonomie autonome et ne permet aucune escalade de privilèges.

11.4 Révocation

Une révocation DOIT empêcher toute nouvelle action couverte par l'autorisation révoquée.

La propagation de la révocation doit être vérifiable et tenir compte des composants délégués.

Les effets déjà produits doivent être identifiés séparément : la révocation n'annule pas automatiquement ces effets.

---

12. Évolution normative

12.1 Évolution contrôlée

Toute évolution du présent addendum doit être identifiée, justifiée et traçable.

Une évolution ne doit pas modifier silencieusement le sens d'une permission, d'un statut, d'un niveau d'autonomie ou d'une règle de sécurité.

12.2 Compatibilité

Les évolutions doivent préciser leurs conséquences sur les documents, les opérations et les composants existants.

Les changements incompatibles doivent être explicitement signalés et accompagnés d'une stratégie de transition.

12.3 Référence normative

Le présent document constitue l'addendum normatif v0.1 de ForgeMind.

Son statut reste proposé — consolidé, en attente d'acceptation formelle.

---

Fin du document — ForgeMind — Addendum normatif v0.1
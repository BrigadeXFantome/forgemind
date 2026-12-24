ForgeMind — ADR-01 : Preuves & traçabilité

Identifiant : ADR-01
Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Catégorie : Fondations — preuve, provenance et arbitrage
Document de référence : ForgeMind — Dossier fondateur v0.1
Dépendances : Aucune dépendance ADR préalable
Consommateurs : ADR-02, ADR-03 et ADR-04

---

1. Contexte et problème

ForgeMind doit produire des analyses, diagnostics, recommandations et conclusions dont la fiabilité puisse être examinée.

Une conclusion logicielle ne peut pas reposer uniquement sur l'affirmation d'un agent, sur un résultat de modèle ou sur une sortie d'outil non contextualisée.

Les analyses peuvent combiner des sources hétérogènes :

- inspection du code ;
- résultats de tests ;
- exécution d'outils ;
- journaux ;
- mesures ;
- documentation ;
- résultats de moteurs spécialisés ;
- interprétations produites par des intelligences artificielles ;
- observations humaines.

Ces sources peuvent être incomplètes, contradictoires, altérées, non reproductibles ou insuffisamment contextualisées.

Sans modèle commun de preuve et de provenance, ForgeMind risque de produire des conclusions impossibles à vérifier, de confondre hypothèses et faits, ou de perdre le lien entre un constat et les éléments qui le justifient.

La présente décision définit le socle conceptuel de preuve et de traçabilité. Elle ne fixe pas prématurément un format de stockage, un moteur de base de données ou une technologie particulière.

2. Décision

ForgeMind adopte un modèle de preuve structuré reposant sur trois couches complémentaires :

1. une enveloppe minimale obligatoire ;
2. un contenu typé et extensible ;
3. un artefact natif ou une référence vers celui-ci, lorsque sa conservation est autorisée et nécessaire.

Toute conclusion significative DOIT pouvoir être reliée aux éléments qui la justifient, à leur provenance, à leur intégrité et à leurs limites connues.

ForgeMind DOIT distinguer explicitement :

- une observation ;
- une preuve ;
- un constat ;
- une hypothèse ;
- une interprétation ;
- une conclusion ;
- une recommandation ;
- une décision d'arbitrage.

Ces éléments ne sont pas interchangeables.

3. Modèle conceptuel

3.1 Observation

Une observation est un élément recueilli par ForgeMind ou fourni par une source identifiée.

Elle décrit ce qui a été observé sans préjuger de son interprétation.

Une observation peut être exacte tout en étant insuffisante pour confirmer un défaut.

3.2 Preuve

Une preuve est un élément mobilisé pour soutenir, nuancer ou réfuter un constat.

Elle DOIT être contextualisée et traçable.

Une preuve NE DOIT PAS être considérée comme concluante du seul fait qu'elle est enregistrée.

3.3 Constat

Un constat est une qualification portant sur une situation identifiée.

Il DOIT être accompagné de ses éléments justificatifs, de son niveau de confiance et de ses limites.

Les statuts canoniques d'un constat sont :

- "observed" ;
- "qualified" ;
- "confirmed" ;
- "refuted" ;
- "unresolved" ;
- "superseded".

Ces statuts décrivent le cycle de qualification du constat. Ils ne décrivent ni l'intégrité ni la reproductibilité des preuves qui lui sont associées.

Un constat peut être associé à un arbitrage distinct. L'état de cet arbitrage NE DOIT PAS être confondu avec le statut du constat.

3.4 Arbitrage

L'arbitrage représente l'état de résolution d'une question ou d'une contradiction entre éléments.

Les états canoniques sont :

- "resolved" ;
- "partially_resolved" ;
- "unresolved".

L'arbitrage NE DOIT PAS effacer les éléments contradictoires qui l'ont précédé.

Un arbitrage "partially_resolved" signifie qu'une partie du problème est clarifiée, mais qu'une incertitude ou une contradiction demeure.

4. Enveloppe obligatoire

4.1 Champs minimaux

Toute preuve structurée DOIT disposer d'une enveloppe comportant au minimum :

- "schema_version" : version du schéma de preuve ;
- "evidence_id" : identifiant stable de la preuve ;
- "evidence_type" : nature de la preuve ;
- "source" : origine identifiée ;
- "scope" : périmètre concerné ;
- "collected_at" : date de collecte ;
- "integrity_status" : état d'intégrité ;
- "reproducibility_status" : état de reproductibilité ;
- "confidence_level" : niveau de confiance ;
- "confidence_justification" : justification du niveau de confiance, directement ou par référence ;
- "limitations" : limites connues ;
- "content_reference" : contenu ou référence vers l'artefact, lorsque disponible et autorisé.

Les informations de provenance nécessaires à l'interprétation DOIVENT être accessibles sans ambiguïté.

4.2 Justification de confiance

Lorsque le niveau de confiance est évalué, sa justification DOIT être disponible directement ou par référence explicite.

Lorsqu'il n'est pas possible d'évaluer ce niveau, cette impossibilité DOIT être indiquée et justifiée.

Un niveau de confiance NE DOIT PAS être présenté comme une probabilité statistique lorsqu'aucune méthode probabiliste appropriée n'a été appliquée.

4.3 Extensibilité

Le modèle PEUT accueillir des champs supplémentaires selon les types de preuve.

Les extensions NE DOIVENT PAS rendre ambigus les champs obligatoires ni modifier silencieusement leur sémantique.

Un consommateur DOIT pouvoir ignorer un champ facultatif sans perdre l'interprétation des éléments obligatoires.

5. Intégrité, provenance et reproductibilité

5.1 États d'intégrité

Les états canoniques d'intégrité sont :

- "intact" : aucune altération connue ;
- "incomplete" : contenu incomplet ;
- "altered" : contenu modifié par rapport à la référence attendue ;
- "unknown" : intégrité non déterminée.

Ces états décrivent l'intégrité de l'élément examiné. Ils ne constituent pas à eux seuls une appréciation de sa pertinence ou de sa véracité.

5.2 États de reproductibilité

Les états canoniques de reproductibilité sont :

- "reproducible" ;
- "partially_reproducible" ;
- "non_reproducible" ;
- "not_assessed".

La reproductibilité DOIT être évaluée en fonction des conditions réelles de collecte et de vérification.

L'absence de reproductibilité ne signifie pas automatiquement que la preuve est fausse. Elle réduit toutefois la capacité de vérification indépendante.

5.3 Provenance

La provenance DOIT permettre d'identifier, selon le contexte :

- le projet et sa version ;
- le périmètre examiné ;
- l'environnement ;
- l'outil ou le moteur utilisé ;
- la version et la configuration de l'outil ;
- la date de collecte ;
- les paramètres pertinents ;
- les conditions de reproduction ;
- les transformations effectuées sur l'artefact.

5.4 Transformations

Toute transformation significative d'une preuve ou d'un artefact DOIT être traçable.

ForgeMind DOIT distinguer :

- l'intégrité de la source initiale ;
- l'intégrité de la copie expurgée ou transformée ;
- la traçabilité de la transformation entre les deux.

Une copie expurgée NE DOIT PAS être présentée comme identique à la source initiale.

5.5 Contradictions

Les preuves contradictoires DOIVENT être conservées comme éléments distincts, sous réserve des règles de sécurité et de conservation.

ForgeMind DOIT documenter les contradictions, les limites de l'arbitrage et les éléments qui restent incertains.

5.6 Secrets et données sensibles

Les secrets NE DOIVENT JAMAIS être persistés en clair dans le stockage ordinaire des preuves.

Avant toute persistance, indexation ou conservation durable, les contenus DOIVENT passer par un mécanisme de détection et d'assainissement adapté.

Les contrôles DOIVENT reconnaître leurs propres limites : une détection incomplète ou incertaine ne démontre pas l'absence de secret.

Les artefacts bruts non contrôlés NE DOIVENT PAS être conservés automatiquement dans le stockage durable ordinaire.

Si les contrôles échouent, sont incomplets ou produisent un résultat incertain, l'artefact brut DOIT rester non persisté dans ce stockage. Des métadonnées non sensibles PEUVENT être conservées afin de documenter l'incident et la décision de conservation.

6. Qualité des conclusions

6.1 Distinction des niveaux

ForgeMind DOIT distinguer le niveau de confiance associé à une preuve, à un constat et à une conclusion.

La confiance accordée à une source NE DOIT PAS être transférée automatiquement à toutes les conclusions qui en dérivent.

6.2 Justification

Une conclusion significative DOIT être accompagnée :

- des preuves qui la soutiennent ;
- des éléments qui la contredisent, s'il y en a ;
- de son niveau de confiance ;
- de la justification de ce niveau ;
- de ses limites ;
- de son périmètre de validité.

6.3 Absence de preuve

L'absence de preuve ne constitue pas automatiquement une preuve d'absence.

ForgeMind DOIT éviter de transformer une absence de détection en affirmation de sécurité ou de conformité absolue.

6.4 Hypothèses

Une hypothèse DOIT rester identifiée comme telle tant qu'elle n'a pas été confirmée.

Une hypothèse répétée par plusieurs agents NE DOIT PAS être considérée comme un fait par simple répétition.

7. Arbitrage et résolution

7.1 Principe

Les contradictions DOIVENT être traitées explicitement.

ForgeMind DOIT pouvoir conserver plusieurs interprétations concurrentes lorsque les éléments disponibles ne permettent pas de trancher.

7.2 Résolution

Un arbitrage "resolved" DOIT indiquer les éléments et critères ayant permis de résoudre la question.

7.3 Résolution partielle

Un arbitrage "partially_resolved" signifie qu'une partie du problème est clarifiée, mais qu'une incertitude ou une contradiction demeure.

La partie non résolue DOIT rester visible.

7.4 Non-résolution

Un arbitrage "unresolved" est légitime lorsque les éléments disponibles ne permettent pas une conclusion suffisamment fiable.

ForgeMind NE DOIT PAS forcer une conclusion pour donner une apparence d'exhaustivité.

8. Conservation et accès

8.1 Conservation proportionnée

La conservation des preuves DOIT être proportionnée à leur utilité, à leur sensibilité et aux règles de sécurité applicables.

La conservation d'un artefact brut NE DOIT JAMAIS être automatique lorsqu'il n'a pas été contrôlé.

8.2 Références externes

Lorsqu'un artefact est conservé hors du stockage ordinaire, sa référence DOIT être stable autant que possible et son accessibilité DOIT être vérifiable.

La disparition d'un artefact externe NE DOIT PAS entraîner la suppression de son historique ou des informations de provenance qui restent disponibles.

8.3 Accès

Les accès aux preuves DOIVENT respecter le périmètre de confidentialité du projet et les autorisations applicables.

Les éléments sensibles DOIVENT bénéficier de restrictions adaptées.

9. Exploitation par les autres composants

9.1 Moteurs d'analyse

Les moteurs d'analyse DOIVENT produire des éléments compatibles avec le modèle conceptuel, directement ou par l'intermédiaire d'un adaptateur.

9.2 Agents

Les agents PEUVENT interpréter et mettre en relation des preuves, mais ils NE DOIVENT PAS modifier leur provenance ni leur état d'intégrité.

9.3 Orchestration

L'orchestrateur DOIT conserver les liens entre les entrées, les opérations, les preuves produites et les conclusions.

9.4 Stockage

Le stockage DOIT préserver les identifiants, les relations, les états et les informations de provenance nécessaires à la reconstruction de l'historique.

Les modalités techniques sont précisées par ADR-03.

10. Conséquences

10.1 Conséquences positives

Cette décision permet :

- de justifier les conclusions ;
- de comparer les résultats entre versions ;
- de conserver les contradictions ;
- d'identifier les limites des analyses ;
- de rendre les diagnostics auditables ;
- de préparer la coopération entre agents ;
- de séparer les éléments bruts de leurs interprétations.

10.2 Coûts et contraintes

Cette décision implique :

- un modèle de données plus exigeant ;
- une gestion explicite de la provenance ;
- des contrôles de sécurité avant conservation ;
- une discipline de qualification des preuves ;
- des mécanismes de résolution des contradictions ;
- un effort de compatibilité entre producteurs et consommateurs.

Ces contraintes sont acceptées comme nécessaires à la fiabilité de ForgeMind.

11. Scénarios minimaux de validation

11.1 Scénario de contradiction et de conservation sécurisée

Le système DOIT être capable de :

1. examiner un projet dans un périmètre défini ;
2. produire deux preuves contradictoires ;
3. conserver les deux preuves comme éléments distincts ;
4. identifier une situation qui ne peut être que partiellement résolue ;
5. enregistrer l'arbitrage "partially_resolved" ou "unresolved" ;
6. conserver l'historique de l'arbitrage ;
7. identifier un artefact contenant potentiellement un secret ;
8. appliquer le mécanisme de détection et d'assainissement ;
9. ne pas archiver l'artefact brut si le contrôle échoue, est incomplet ou demeure incertain ;
10. conserver uniquement les métadonnées non sensibles autorisées ;
11. rendre consultables les raisons de la décision de conservation.

Le scénario DOIT permettre d'observer les décisions et leurs effets, et non uniquement un résultat final.

11.2 Scénario de reproductibilité

Le système DOIT pouvoir distinguer une preuve reproductible d'une preuve partiellement reproductible ou non reproductible.

Il DOIT conserver les conditions nécessaires à l'interprétation de cette différence.

11.3 Scénario de transformation

Le système DOIT pouvoir identifier la source initiale, la copie expurgée, les transformations effectuées et les états d'intégrité propres à chaque élément.

12. Points de vigilance pour les ADR dépendants

12.1 ADR-02 — Isolation & exécution

ADR-02 DOIT appliquer le modèle de preuve aux opérations d'exécution, aux garanties, aux refus, aux interruptions et aux révocations.

12.2 ADR-03 — Stockage & migrations

ADR-03 DOIT garantir la persistance de "confidence_justification", directement ou par référence, ainsi que la distinction entre :

- intégrité de la source ;
- intégrité de la copie expurgée ;
- traçabilité des transformations.

Il DOIT également préserver les relations entre preuves, constats, arbitrages, opérations et artefacts.

12.3 ADR-04 — Abstraction & orchestration IA

ADR-04 DOIT préserver la provenance des éléments produits par les agents et moteurs spécialisés, sans transformer une sortie générée en preuve confirmée par défaut.

13. Statut de la décision

Cette ADR constitue le socle conceptuel de preuve et de traçabilité de ForgeMind.

Elle ne fixe pas de technologie de stockage, de format d'échange ou de moteur d'analyse.

Son statut reste proposé — consolidé, en attente d'acceptation formelle.

---

Fin du document — ForgeMind — ADR-01 v0.1
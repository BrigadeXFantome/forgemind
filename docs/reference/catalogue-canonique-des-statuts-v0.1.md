ForgeMind — Catalogue canonique des statuts v0.1

Document de référence normative

Version : v0.1
Statut : Proposé — consolidé, en attente d'acceptation formelle
Portée : Référence commune à l'Addendum normatif, ADR-01, ADR-02, ADR-03 et ADR-04.

1. Objet

Ce catalogue définit les familles de statuts et leurs valeurs canoniques dans ForgeMind.

Il vise à garantir une interprétation cohérente des états, à éviter les synonymes implicites et à permettre une persistance fiable des transitions.

Les statuts décrivent l'état d'un objet ou d'une opération dans son cycle de vie. Ils doivent être distingués des attributs indépendants qui décrivent notamment l'intégrité, la reproductibilité ou l'état d'un arbitrage.

2. Familles canoniques

2.1 Constats

Les statuts canoniques des constats sont :

- "observed" : constat enregistré à partir d'une observation ;
- "qualified" : constat qualifié à partir des éléments disponibles ;
- "confirmed" : constat confirmé par des éléments suffisants ;
- "refuted" : hypothèse ou constat réfuté ;
- "unresolved" : situation non résolue ;
- "superseded" : constat remplacé par une conclusion plus récente.

Ces statuts décrivent le cycle de qualification d'un constat.

Ils ne décrivent ni l'intégrité des preuves associées, ni leur reproductibilité, ni l'état de résolution d'un arbitrage.

2.2 Recommandations

Les statuts canoniques des recommandations sont :

- "proposed" ;
- "accepted" ;
- "rejected" ;
- "withdrawn" ;
- "superseded".

L'acceptation d'une recommandation ne constitue pas une autorisation d'exécution ou d'application.

2.3 Expérimentations

Les statuts canoniques des expérimentations sont :

- "planned" ;
- "authorized" ;
- "running" ;
- "completed" ;
- "failed" ;
- "interrupted" ;
- "abandoned" ;
- "invalidated".

Ces statuts décrivent le cycle de vie de l'expérimentation.

"completed" signifie que l'expérimentation est terminée, sans préjuger de la validité ou de la qualité de son résultat.

2.4 Autorisations

Les statuts canoniques des autorisations sont :

- "requested" ;
- "granted" ;
- "denied" ;
- "expired" ;
- "revoked" ;
- "consumed".

"consumed" signifie que l'autorisation a été consommée conformément à sa règle de consommation. Il ne signifie pas que l'opération a réussi, qu'elle est terminée ou que son résultat a été vérifié.

2.5 Applications et vérifications

Les statuts canoniques des applications et vérifications sont :

- "pending" ;
- "in_progress" ;
- "applied" ;
- "failed" ;
- "interrupted" ;
- "verification_pending" ;
- "verified" ;
- "rejected".

"applied" signifie qu'une modification a été appliquée. Il ne signifie pas que son résultat a été vérifié.

"verified" indique que la vérification prévue a satisfait ses critères dans le périmètre défini.

Ces statuts ne dispensent pas de décrire les effets réellement observés.

3. Principes d'interprétation

1. Chaque statut appartient à une famille déterminée.
2. L'identité d'un statut est toujours constituée de son type de famille et de sa valeur. Une valeur textuelle identique dans deux familles distinctes désigne deux statuts distincts.
3. Les statuts ne sont pas interchangeables entre familles.
4. Un statut ne confère jamais, à lui seul, une permission ou une autorisation.
5. Toute transition doit être traçable.
6. Les transitions autorisées sont définies par famille.
7. Un changement d'état ne doit jamais effacer l'historique antérieur.
8. Un statut terminal ne peut pas être réécrit silencieusement.
9. "consumed" signifie que l'autorisation a été consommée, non que l'opération a réussi.
10. "applied" ne signifie pas que le résultat a été vérifié.
11. "completed" signifie que l'expérimentation est terminée, sans préjuger de la validité ou de la qualité de son résultat.
12. Un statut de constat ne doit pas être utilisé pour représenter l'état de résolution d'un arbitrage.
13. Un attribut d'intégrité ou de reproductibilité ne doit pas être interprété comme un statut de constat.

4. États indépendants

Les états suivants ne constituent pas des familles supplémentaires de statuts opérationnels.

Ils décrivent des propriétés distinctes et peuvent être associés aux objets concernés sans remplacer leur statut canonique.

4.1 Intégrité

- "intact" ;
- "incomplete" ;
- "altered" ;
- "unknown".

L'intégrité décrit l'état d'un élément ou d'un artefact au regard des contrôles applicables.

4.2 Reproductibilité

- "reproducible" ;
- "partially_reproducible" ;
- "non_reproducible" ;
- "not_assessed".

La reproductibilité décrit la possibilité de reproduire une observation, une vérification ou un résultat dans les conditions définies.

4.3 Arbitrage

- "resolved" ;
- "partially_resolved" ;
- "unresolved".

L'arbitrage décrit l'état de résolution d'une question, d'une contradiction ou d'une divergence entre éléments.

Il est indépendant du statut du constat concerné.

En particulier, "partially_resolved" est exclusivement un état d'arbitrage dans le présent catalogue. Il ne constitue pas un statut de constat.

Lorsque plusieurs propriétés utilisent une même valeur textuelle, leur identité reste déterminée par leur type et leur contexte. Ainsi, "unresolved" dans la famille des constats et "unresolved" dans l'état d'arbitrage désignent deux propriétés distinctes.

5. États incertains et opérations partielles

Une opération partiellement appliquée ou dont l'état réel ne peut pas être établi ne doit pas être artificiellement ramenée à "failed" ou "applied".

Elle nécessite une réconciliation documentée entre :

- l'état enregistré ;
- l'état réel observable ;
- les preuves disponibles ;
- les effets potentiellement produits ;
- les actions restant à effectuer.

Aucun nouveau statut canonique n'est introduit à ce stade pour représenter ces situations.

La réconciliation doit préserver les états antérieurs et rendre visibles les incertitudes restantes.

6. Évolution du catalogue

Toute modification ultérieure du catalogue doit :

- être explicitement proposée ;
- justifier la nécessité du changement ;
- identifier les documents et composants concernés ;
- préserver la compatibilité ou définir les règles de migration ;
- conserver la traçabilité des versions précédentes.

Aucun composant de ForgeMind ne doit introduire silencieusement une nouvelle valeur canonique.

Toute évolution doit également préserver la distinction entre les statuts opérationnels et les attributs indépendants.

7. Référence

Ce catalogue constitue la référence commune pour les futurs modèles de données et de persistance, sous réserve de son acceptation formelle.
# ForgeMind : prototype de phase 0 (experimental)

Lecture seule, sans dependance externe. Le code analyse n'est jamais execute.
Ce n'est ni une implementation de production ni l'acceptation d'un ADR.

    python3 run_tests.py
    python3 forgemind.py <projet> --report <rapport.json hors du projet> [--human validations.json]

validations.json : [{"finding_id","validator","decision":"confirmed|refuted","element","reason"}]

## Limites
- L'isolation (Linux isole, sans reseau) est a assurer par l'environnement : l'outil ne l'impose pas.
- Enveloppe de preuve partielle par rapport a l'ADR-01.
- Cas c12 : validation humaine SIMULEE pour le test. Le nom du validateur n'est pas authentifie.
- Alias de eval non detecte (c16).
- Empreinte : contenu des fichiers et liens, pas les metadonnees.
- Les cas de reference et le code ont le meme auteur.

## Choix d'interpretation (plus stricts que le protocole, a valider)
- R2 : docstring en premiere instruction, generateur ou fonction async : unresolved.
- R2 : un defaut list()/dict()/set() n'est jamais confirmed.
- R3 : seuls les nombres comptent comme constantes ; tout argument supplementaire : unresolved.

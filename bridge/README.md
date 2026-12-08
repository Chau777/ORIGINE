# ORIGINE Bridge

Prototype d'API locale de gestion contrôlée des fichiers du workspace. Ce n'est pas un service prêt à être exposé sur Internet.

Sécurité de prototype : écoute sur 127.0.0.1 ; jeton Bearer obligatoire pour les opérations fichiers ; racine définie par variable d'environnement ; aucun endpoint de commande système ; contrôle des chemins et refus des liens symboliques ; journal d'audit et limites de taille. Ces contrôles ne constituent pas encore une garantie de sécurité suffisante : les courses sur le système de fichiers, les jonctions Windows, les écritures concurrentes, la portée du jeton et le cycle de vie des sauvegardes restent à tester et renforcer. Ne pas publier le port sur le routeur ni activer de tunnel avant revue. Ne jamais committer .env ou un vrai jeton.

## Installation Windows
Depuis ce dossier, PowerShell :
1. py -3 -m venv .venv
2. .\\.venv\\Scripts\\Activate.ps1
3. python -m pip install -r requirements-dev.txt
4. Copy-Item .env.example .env
5. Modifier .env : workspace existant et jeton privé long et aléatoire.
6. .\\start.ps1

Générer un jeton local : python -c "import secrets; print(secrets.token_urlsafe(48))"

API : http://127.0.0.1:8765 ; documentation : http://127.0.0.1:8765/docs ; tests : pytest.

Endpoints : GET /health, GET /files, GET /files/read, POST /files/write, PUT /files/edit, POST /backups/create, GET /logs.

État : prototype statique non déclaré validé. Les tests sont écrits mais leur exécution et la restauration réelle d'une sauvegarde restent à confirmer. Voir [l'audit technique](../docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md) et le [plan de tests](../docs/11_PLAN_DE_TESTS.md).
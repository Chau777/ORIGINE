# ORIGINE Core

Premier noyau local de données pour les instances, événements, identités, mémoires et conversations. Il ne contient pas encore de moteur de génération LLM : le branchement Ollama sera ajouté après benchmark matériel et validation du modèle.

## Démarrage
Depuis ce dossier :
- py -3 -m venv .venv
- .\.venv\Scripts\Activate.ps1
- pip install -r requirements.txt
- copier .env.example vers .env si besoin
- python -m uvicorn app.main:app --host 127.0.0.1 --port 8766

Documentation API : http://127.0.0.1:8766/docs

## État et limites de sécurité
Prototype de développement, localhost uniquement. Ne pas exposer sur le réseau et ne pas utiliser avec des conversations privées réelles. L'audit statique du 8 décembre 2026 a confirmé l'absence d'authentification : les champs author_id et reader sont fournis par le client et peuvent être usurpés. Les contrôles d'accès actuels ne prouvent donc pas l'identité réelle de l'acteur. Authentification serveur, autorisations centralisées, validation canonique des participants et tests anti-usurpation sont bloquants avant tout usage privé.

Le fichier .env.example est fourni, mais Core ne charge pas actuellement explicitement un fichier .env. ORIGINE_DB_PATH doit être défini dans l'environnement du processus tant que ce point n'est pas corrigé.

Les tests sont présents mais leur exécution n'a pas été confirmée sur le PC du fondateur. Voir [l'audit technique](../docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md).

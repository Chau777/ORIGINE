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

## Important
Prototype de développement, localhost uniquement. Ne pas exposer sur le réseau. Les contrôles d'accès aux conversations sont un premier modèle à auditer avant utilisation réelle. Les données SQLite et les journaux doivent être sauvegardés.

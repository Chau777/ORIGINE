 # Matériel et choix techniques

Configuration connue : AMD Ryzen 5 3600X, NVIDIA RTX 2070 (VRAM exacte à vérifier, souvent 8 Go selon variante), 32 Go RAM indiqués, Windows (version inconnue), espace SSD libre inconnu.

La VRAM est une contrainte importante. Commencer par des modèles quantifiés compacts. Un modèle 7B/8B en 4 bits peut demander un partage VRAM/RAM selon contexte et runtime ; mesurer avant de promettre une performance.

Au départ, un seul moteur partagé par ELIA et ARIA évite de charger deux copies en VRAM. Mémoires, historiques, configurations et identités restent séparés. Une file de génération séquentielle est acceptable pour le prototype.

À vérifier : version Windows, nvidia-smi, GPU/VRAM exacts, pilote NVIDIA, RAM disponible, espace SSD et virtualisation.

Pile candidate : Ollama (premier moteur à tester, sans le rendre obligatoire dans le code métier), Python, FastAPI, SQLite, interface web locale, pytest et Ruff. Docker n'est pas requis au premier prototype. Ne pas migrer vers Linux uniquement par principe.

Benchmark : taille, quantification, runtime/version, VRAM/RAM, chargement, tokens/s, latence premier token, qualité sur tâches identiques, stabilité et contexte réellement utilisable.
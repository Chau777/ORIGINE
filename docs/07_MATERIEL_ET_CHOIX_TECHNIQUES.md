 # Matériel et choix techniques

Configuration connue : AMD Ryzen 5 3600X, NVIDIA RTX 2070 (VRAM exacte à vérifier, souvent 8 Go selon variante), 32 Go RAM indiqués, Windows (version inconnue), espace SSD libre inconnu.

La VRAM est une contrainte importante. Commencer par des modèles quantifiés compacts. Un modèle 7B/8B en 4 bits peut demander un partage VRAM/RAM selon contexte et runtime ; mesurer avant de promettre une performance.

Au départ, un seul moteur partagé par ELIA et ARIA évite de charger deux copies en VRAM. Mémoires, historiques, configurations et identités restent séparés. Une file de génération séquentielle est acceptable pour le prototype.

À vérifier : version Windows, nvidia-smi, GPU/VRAM exacts, pilote NVIDIA, RAM disponible, espace SSD et virtualisation.

Pile candidate : Ollama (premier moteur à tester, sans le rendre obligatoire dans le code métier), Python, FastAPI, SQLite, interface web locale, pytest et Ruff. Docker n'est pas requis au premier prototype. Ne pas migrer vers Linux uniquement par principe.

Benchmark : taille, quantification, runtime/version, VRAM/RAM, chargement, tokens/s, latence premier token, qualité sur tâches identiques, stabilité et contexte réellement utilisable.

## 5. Concurrence du moteur et isolation des sessions

Le choix d'un runtime partagé ne signifie pas que les deux instances doivent partager leur contexte. Chaque requête doit recevoir l'historique, les mémoires, les outils et les instructions de visibilité de la seule instance concernée. Les caches de contexte et les états de session doivent être isolés et testés contre toute fuite entre ELIA et ARIA.

Pour le premier prototype, une file de génération séquentielle est préférable. Une concurrence supérieure ne sera envisagée qu'après benchmark de la mémoire GPU/RAM, du contexte et de la latence. La documentation Ollama précise que les requêtes parallèles augmentent la mémoire de contexte nécessaire ; ne pas supposer que deux générations simultanées seront confortables sur la RTX 2070.

Référence : [FAQ officielle Ollama — concurrence et mémoire](https://github.com/ollama/ollama/blob/main/docs/faq.mdx).

## 6. Informations matérielles manquantes

Avant de sélectionner un modèle, relever la VRAM exacte avec nvidia-smi, le modèle précis de RTX 2070, la version du pilote NVIDIA, la version Windows, la RAM réellement disponible et l'espace SSD libre. Les 8 Go de VRAM sont une hypothèse fréquente pour une RTX 2070, pas une mesure confirmée de cette machine.

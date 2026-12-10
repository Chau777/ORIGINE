# ORIGINE — Projet d'inférence locale avec Colibrì
## Cahier des charges, étude de faisabilité et protocole de conception avant développement

**Version :** 1.0  
**Date :** 10 décembre 2026  
**Statut :** cadrage initial — aucune intégration Colibrì n'est encore réalisée  
**Dépôt :** https://github.com/Chau777/ORIGINE  
**Projet moteur étudié :** https://github.com/JustVugg/colibri

> **Règle de départ : comprendre, mesurer et décider avant de développer.** Ce document n'autorise pas Claude Code à installer des composants, télécharger des modèles, modifier l'architecture ou écrire l'intégration sans avoir d'abord présenté son analyse et obtenu l'accord explicite du fondateur.

---

# 0. Instructions impératives pour Claude Code

Tu interviens dans le dépôt ORIGINE en tant qu'assistant de développement et d'analyse. Ton rôle initial n'est PAS de commencer à coder. Tu dois d'abord comprendre le projet, auditer le dépôt et transformer les incertitudes de ce cahier des charges en décisions explicites.

## 0.1 Première mission : analyse seulement

Lors de ta première intervention :

1. Lis ce document en entier.
2. Lis le README, la feuille de route, le document matériel, l'audit technique, le dossier de transmission et les fichiers de configuration pertinents.
3. Examine réellement le code présent dans `core/`, `bridge/`, les tests et les scripts. Ne déduis pas l'état du code à partir de la seule documentation.
4. Consulte la documentation officielle actuelle de Colibrì : dépôt, README, guide d'installation, documentation API, paramètres, moteur MCP et licence. Vérifie la version et les capacités réelles au moment de l'analyse.
5. Compare les capacités de Colibrì avec les besoins d'ORIGINE : API, format des requêtes, streaming, identifiants de modèles, gestion des erreurs, arrêt/redémarrage, limites de contexte, appels d'outils et comportement Windows.
6. Établis une matrice des décisions : confirmé, proposition, à vérifier, question ouverte, incompatibilité ou risque.
7. Propose une architecture d'intégration minimale et au moins une alternative (par exemple conserver Ollama comme autre moteur possible).
8. Présente un plan de tests et une estimation des ressources nécessaires.
9. Termine par une liste priorisée de questions à poser au fondateur, formulées simplement, avec les conséquences de chaque choix.

**Arrête-toi ensuite. Attends les réponses et une autorisation explicite avant toute phase de réalisation.**

## 0.2 Actions interdites pendant cette première phase

Sans accord explicite, ne fais aucune des actions suivantes :

- Ne télécharge aucun modèle, poids, dataset ou archive volumineuse.
- N'installe aucun logiciel, pilote, runtime, paquet Python ou dépendance système.
- Ne lance pas d'installateur, de script de setup ou de commande de compilation.
- Ne modifie aucun fichier du dépôt, aucune dépendance et aucun fichier de configuration.
- Ne crée pas de service Windows, tâche planifiée, règle pare-feu, port entrant ou tunnel réseau.
- Ne démarre pas de serveur Colibrì ni de serveur ORIGINE.
- Ne change pas de moteur par défaut et ne supprime pas Ollama des options.
- Ne modifie pas les poids du modèle et ne lance aucun fine-tuning.
- Ne présume pas que les performances annoncées par Colibrì seront celles de la machine ORIGINE.

Les commandes strictement en lecture seule nécessaires à l'inspection du dépôt sont permises. Si une commande risque de modifier l'environnement, demande l'accord avant de l'exécuter.

## 0.3 Format obligatoire du premier rapport

Présente ton premier rapport avec ces sections :

1. Ce que tu as compris du besoin.
2. État réel du dépôt et dépendances existantes.
3. État actuel de Colibrì et version/documentation consultées.
4. Compatibilités et incompatibilités identifiées.
5. Architecture recommandée et alternatives.
6. Données matérielles manquantes.
7. Questions bloquantes à poser au fondateur.
8. Questions non bloquantes pouvant être décidées plus tard.
9. Risques de sécurité, confidentialité, stabilité et maintenance.
10. Plan de développement découpé en phases, avec critères de sortie.
11. Liste exacte des actions que tu proposes pour la phase suivante.
12. Confirmation explicite qu'aucun code ni logiciel n'a été modifié pendant cette première phase.

Ne transforme pas tes hypothèses en décisions. Ne pose pas dix questions qui pourraient être regroupées : hiérarchise-les et explique pourquoi elles comptent.

---

# 1. Résumé du projet

Le projet consiste à étudier puis, si les résultats sont satisfaisants, intégrer **Colibrì comme moteur d'inférence local optionnel d'ORIGINE**.

Colibrì est un moteur d'inférence conçu notamment pour exécuter des modèles Mixture-of-Experts (MoE) de grande taille en répartissant leurs poids entre plusieurs niveaux de mémoire :

- VRAM de la carte graphique ;
- RAM du système ;
- stockage, notamment SSD NVMe.

Les parties fréquemment utilisées peuvent être conservées dans les mémoires rapides, tandis que d'autres poids ou experts sont lus depuis le stockage au moment où le modèle en a besoin. Cette approche peut rendre exécutables des modèles qui ne tiendraient pas intégralement dans la VRAM ou la RAM, mais elle ne rend pas leur exécution automatiquement rapide.

L'objectif ORIGINE n'est pas de faire tourner le plus gros nombre de paramètres possible. Il est de trouver le meilleur compromis mesuré entre :

- qualité de raisonnement ;
- vitesse de génération ;
- latence avant le premier token ;
- longueur de contexte utilisable ;
- stabilité sur des sessions prolongées ;
- capacité à suivre des instructions structurées ;
- compatibilité avec l'orchestrateur et les outils d'ORIGINE ;
- consommation RAM, VRAM, CPU et stockage ;
- coût de téléchargement et espace disque.

**Colibrì est un candidat de runtime, pas une décision irrévocable.** L'architecture ORIGINE doit pouvoir remplacer ou comparer le moteur sans réécrire les mémoires, les identités, les conversations ou les permissions.

# 2. Finalité dans ORIGINE

ORIGINE est un laboratoire local de recherche sur l'apprentissage, la continuité, l'identité, l'autonomie et la coexistence humain-IA. ELIA et ARIA sont les deux premières instances envisagées. Une instance spécialisée en cybersécurité, nommée provisoirement CYBER dans les échanges de conception, est également envisagée séparément.

Le moteur d'inférence fournit une capacité de génération. Il ne constitue pas, à lui seul, une instance, une identité, une mémoire, une volonté, une autonomie ou une conscience.

Cette distinction est essentielle :

- **Le modèle** fournit des poids appris et des capacités statistiques.
- **Le runtime** charge et exécute le modèle.
- **L'orchestrateur** prépare les requêtes, sélectionne les outils autorisés et contrôle les échanges.
- **L'instance ORIGINE** est un ensemble cohérent d'identité versionnée, d'historique, de mémoire, de configuration, de permissions et de règles de participation.
- **La mémoire** est gérée par ORIGINE et ne doit pas dépendre exclusivement du moteur.
- **La conscience** reste une question philosophique et scientifique ouverte. Le fait qu'un modèle produise des phrases à la première personne, parle de liberté ou conserve un historique ne démontre pas une expérience subjective.

Un même moteur et un même modèle peuvent éventuellement servir plusieurs instances, mais leurs contextes, historiques, mémoires, configurations et permissions doivent rester séparés. Une requête d'ELIA ne doit jamais recevoir par erreur la mémoire privée d'ARIA ou de CYBER.

# 3. État matériel connu et inconnues

## 3.1 PC fixe de référence

Les informations actuellement déclarées par le fondateur :

| Élément | Information | Statut |
|---|---|---|
| Processeur | AMD Ryzen 5 3600X | Confirmé par déclaration |
| Carte graphique | NVIDIA GeForce RTX 2070 | Confirmé par déclaration |
| VRAM | Probablement 8 Go sur une RTX 2070 classique | À mesurer sur la machine |
| RAM système | 32 Go | Confirmé par déclaration |
| Carte mère | MSI B450 Tomahawk | Confirmé par déclaration |
| Stockage | SSD NVMe | Confirmé par déclaration |
| Interface M.2 de la carte mère | PCIe 3.0 x4 sur le modèle B450 Tomahawk standard | À vérifier selon révision exacte |
| Système | Windows, version inconnue | À vérifier |
| Espace libre sur NVMe | Inconnu | À mesurer |
| Modèle exact de SSD et débit soutenu | Inconnu | À mesurer |
| Pilote NVIDIA / version Vulkan | Inconnus | À mesurer |

Le SSD NVMe est un atout, mais le nom NVMe ne suffit pas à prévoir le débit réel. Le modèle, la température, le contrôleur, le remplissage, le cache SLC et les performances en lecture soutenue peuvent modifier fortement les résultats.

La carte mère B450 Tomahawk standard utilise une liaison M.2 PCIe 3.0 x4. Un SSD PCIe 4.0 peut généralement fonctionner en rétrocompatibilité, mais à la vitesse négociée par la plateforme. Claude Code doit vérifier le modèle précis de carte mère et ne pas extrapoler à une variante MAX ou à une autre révision sans preuve.

## 3.2 PC portable secondaire

Le fondateur possède également un ordinateur portable avec 16 Go de RAM. Son processeur, son GPU et son stockage ne sont pas connus.

Ne pas confondre les deux machines. Le PC fixe 32 Go est la machine de référence pour les premiers essais ORIGINE. Le portable peut servir ultérieurement de machine secondaire, mais il n'est pas dans le périmètre initial de l'intégration.

## 3.3 Relevé matériel obligatoire avant sélection d'un modèle

Sur le PC fixe, collecter sans modifier le système :

- version et édition de Windows ;
- CPU exact et instructions disponibles ;
- quantité totale et disponible de RAM ;
- nom exact du GPU et VRAM dédiée totale/utilisée ;
- version du pilote NVIDIA ;
- version et disponibilité du backend Vulkan ;
- espace libre sur chaque volume ;
- modèle du SSD NVMe ;
- débit séquentiel et, si possible, lecture aléatoire soutenue ;
- température et état du SSD pendant un test prolongé ;
- présence d'autres applications consommant la VRAM/RAM.

Les outils possibles (à valider avant exécution) incluent Gestionnaire des tâches, Informations système, GPU-Z, HWiNFO, `nvidia-smi` si disponible, et un benchmark de disque non destructif.

Ne demande pas au fondateur de relever ces informations immédiatement s'il n'a pas son PC. Prépare une procédure simple à exécuter lorsqu'il y aura accès.

# 4. Définitions techniques à partager

## 4.1 Inférence

L'inférence est l'utilisation d'un modèle déjà entraîné pour produire une sortie à partir d'une entrée. Dans ORIGINE, cela correspond notamment à générer la réponse d'une instance. Elle ne signifie pas que le modèle s'entraîne ou modifie automatiquement ses poids.

## 4.2 Token et tokens par seconde

Un token est une unité de texte utilisée par le tokenizer du modèle. Un token n'est pas toujours un mot : il peut correspondre à un morceau de mot, un signe, un espace ou plusieurs caractères.

Les tokens/s mesurent le débit de génération, mais ne résument pas l'expérience utilisateur. Il faut distinguer :

- **TTFT (Time To First Token)** : délai entre l'envoi de la requête et le premier token reçu.
- **Prefill** : traitement du prompt et du contexte avant la génération.
- **Decode** : génération successive des nouveaux tokens.
- **Débit de génération** : tokens de sortie par seconde, mesuré sur une portion représentative.
- **Débit de prompt** : vitesse de traitement des tokens d'entrée.
- **Latence totale** : temps entre la requête et la réponse complète.
- **Contexte** : quantité de tokens d'entrée et d'historique que le modèle peut traiter dans une requête.
- **Longueur de sortie** : nombre de tokens produits.

Les résultats doivent indiquer séparément la vitesse de génération et le temps de traitement du prompt. Un modèle à 10 tokens/s avec un TTFT de 40 secondes n'a pas la même expérience qu'un modèle à 10 tokens/s avec un TTFT de 2 secondes.

## 4.3 Paramètres et quantification

Un paramètre est une valeur numérique apprise dans le modèle. Le nombre de paramètres total ne dit pas, à lui seul, combien de calculs ou de poids sont sollicités pour chaque token.

La quantification représente les poids avec une précision numérique plus faible (par exemple 8, 4, 3 ou 2 bits par poids), ce qui peut réduire la taille mémoire et accélérer certains traitements, avec un compromis potentiel sur la qualité.

Il faut distinguer le nombre total de paramètres, les paramètres actifs par token, la taille réelle des fichiers, la mémoire résidente et la mémoire temporaire. Ne pas comparer des modèles uniquement à partir du nombre annoncé de paramètres.

## 4.4 Modèle dense et MoE

Un modèle dense sollicite globalement les mêmes blocs de poids pour chaque token.

Un modèle Mixture-of-Experts contient plusieurs réseaux experts et un mécanisme de routage qui sélectionne une partie des experts pour traiter un token. Le nombre de paramètres actifs pour un token peut être bien inférieur au nombre total de paramètres.

Cela permet à un modèle MoE d'avoir un grand nombre de paramètres totaux sans devoir lire tous ses experts à chaque token. Cela ne supprime pas le coût de stockage, de transfert et de chargement des experts sélectionnés.

## 4.5 Hiérarchie VRAM / RAM / SSD

- **VRAM** : mémoire de la carte graphique, très rapide mais limitée en capacité.
- **RAM** : mémoire vive système, généralement plus grande que la VRAM mais moins rapide pour certains calculs GPU.
- **SSD NVMe** : stockage non volatil, beaucoup plus lent que la RAM, mais bien plus rapide qu'un disque dur classique.
- **Cache d'experts** : copie temporaire des experts utilisés récemment ou souvent, conservée dans un niveau mémoire rapide.
- **Prefetch** : chargement anticipé de données susceptibles d'être nécessaires.
- **Cache à éviction (ex. LRU)** : stratégie qui retire les éléments les moins récemment utilisés lorsque le cache est plein.

Colibrì cherche à répartir les poids et experts dans cette hiérarchie. Quand le modèle doit lire des experts depuis le SSD, le débit réel peut devenir dépendant du stockage et de la capacité à anticiper les lectures.

## 4.6 Runtime, API et adaptateur

- **Runtime** : programme qui charge le modèle et exécute l'inférence.
- **API** : interface permettant à un autre programme d'envoyer des requêtes et de recevoir les réponses.
- **API compatible OpenAI** : API qui reprend tout ou partie du format de requêtes/réponses d'OpenAI. La compatibilité ne signifie pas que toutes les fonctions sont identiques.
- **Adaptateur de moteur** : composant ORIGINE qui traduit le format interne des requêtes vers l'API du runtime et normalise les réponses.
- **Streaming** : réception progressive des tokens au lieu d'attendre la réponse complète.
- **Tool calling / appel d'outil** : sortie structurée indiquant qu'un modèle souhaite appeler une fonction. Le modèle ne doit jamais pouvoir exécuter directement une fonction privilégiée : l'orchestrateur vérifie l'appel et les permissions.

L'API compatible est un moyen de communication, pas une garantie de compatibilité complète avec les outils, le streaming, les schémas JSON ou les paramètres avancés.

# 5. Comment Colibrì fonctionne — principe à vérifier sur la version retenue

D'après la documentation publique du projet Colibrì consultée le 10 décembre 2026, le moteur est écrit principalement en C et vise notamment les modèles MoE. Il peut placer les éléments les plus utiles dans la mémoire GPU, conserver d'autres éléments en RAM et lire des experts depuis le stockage lorsqu'ils sont requis.

Le dépôt officiel présente des backends CPU, Vulkan et CUDA selon le modèle, le système, le matériel et la méthode d'installation. Le guide de démarrage indique une détection du matériel et une estimation des modèles adaptés. Il expose notamment une API locale compatible OpenAI à l'adresse `http://127.0.0.1:8000/v1` et une interface web locale. Les détails doivent être revérifiés dans la version effectivement installée.

**Attention :** la documentation et le catalogue évoluent. Claude Code doit consulter les documents officiels à jour et consigner la date, la version, les commandes et les endpoints effectivement testés. Ne pas recopier une commande ancienne trouvée dans une discussion ou un miroir.

Sources officielles à consulter :
- Dépôt : https://github.com/JustVugg/colibri
- Guide d'installation : https://github.com/JustVugg/colibri/blob/main/docs/quickstart.md
- Documentation API : https://github.com/JustVugg/colibri/tree/main/docs
- Guide de configuration IA : https://github.com/JustVugg/colibri/blob/main/docs/AI_SETUP.md
- Serveur MCP : https://github.com/JustVugg/colibri/blob/main/docs/MCP_SERVER.md

## 5.1 Ce que Colibrì peut apporter

- Tester des modèles MoE de taille supérieure à ce que la VRAM seule permettrait.
- Utiliser plusieurs niveaux de mémoire au lieu d'exiger que tous les poids résident en VRAM.
- Exécuter localement un moteur sans envoyer les prompts à une API cloud, si le runtime et les composants utilisés restent bien locaux.
- Fournir une API exploitable par un backend ORIGINE.
- Permettre une comparaison de modèles et de backends sur la même machine.

## 5.2 Ce que Colibrì ne garantit pas

- Un modèle de centaines de milliards de paramètres ne sera pas nécessairement interactif.
- 32 Go de RAM ne signifient pas que chaque modèle du catalogue sera utilisable.
- Un NVMe ne garantit pas un débit élevé de lecture aléatoire d'experts.
- La présence d'une RTX 2070 ne garantit pas que CUDA soit le meilleur backend ou soit pris en charge dans le chemin Windows choisi.
- Une API compatible OpenAI ne garantit pas le support exact de chaque paramètre, outil ou format de sortie.
- L'exécution locale ne garantit pas à elle seule la confidentialité : logs, télémétrie, mises à jour, accès réseau, chemins de fichiers et processus doivent être examinés.
- Colibrì n'est pas le système de mémoire, d'identité ou de permissions d'ORIGINE.

## 5.3 Attention aux chiffres de performance

Les débits publiés par le projet Colibrì sont obtenus sur des machines et configurations particulières. Ils ne sont pas transposables directement au Ryzen 5 3600X, RTX 2070 et 32 Go de RAM du fondateur.

Le document de conception ne doit pas annoncer de tokens/s garantis avant les mesures. Les estimations de l'installateur sont des prédictions à confronter à un benchmark reproductible.

# 6. Objectifs fonctionnels

## 6.1 Objectif principal

Créer un accès moteur local à travers lequel ORIGINE peut envoyer une requête d'inférence à Colibrì sans coupler le Core, les mémoires ou les identités à Colibrì.

## 6.2 Fonctionnalités visées, à confirmer

1. Détecter si le runtime est installé et accessible.
2. Vérifier son état et son endpoint.
3. Obtenir la liste des modèles disponibles si l'API le permet.
4. Sélectionner un modèle configuré explicitement.
5. Envoyer un prompt construit par l'orchestrateur.
6. Recevoir la réponse complète ou en streaming.
7. Gérer les délais, erreurs, interruption et arrêt de génération si supportés.
8. Mesurer les temps, tokens d'entrée/sortie et débit quand ces informations sont exposées.
9. Enregistrer des métadonnées de performance sans enregistrer automatiquement les contenus privés.
10. Pouvoir désactiver Colibrì et revenir à un autre moteur configuré.
11. Empêcher l'accès à l'API depuis le réseau local ou Internet tant que ce n'est pas explicitement décidé.
12. Isoler les contextes et les paramètres de chaque instance.

## 6.3 Hors périmètre de la première version

- Fine-tuning, LoRA ou modification des poids.
- Téléchargement automatique de nouveaux modèles par une instance.
- Installation ou mise à jour automatique de Colibrì par ELIA, ARIA ou CYBER.
- Exécution de code système demandée par le modèle.
- Exposition Cloudflare, port forwarding ou accès distant.
- Exécution simultanée de plusieurs générations sans benchmark.
- Changement automatique de modèle en cours de conversation sans politique validée.
- Remplacement de l'architecture Core ou Bridge.
- Présumer que le support MCP de Colibrì est nécessaire à la première intégration.

# 7. Architecture cible proposée

Cette architecture est une proposition à faire examiner par Claude Code, pas une décision déjà validée.

```text
Utilisateur / Interface ORIGINE
            |
            v
        ORIGINE Core
  identité / conversations / mémoire
            |
            v
      Orchestrateur ORIGINE
  contexte autorisé / politique / outils
            |
            v
      Model Provider Interface
      (contrat indépendant du runtime)
            |
       +----+-------------------+
       |                        |
       v                        v
 Adaptateur Colibrì       Adaptateur Ollama
       |                        |
       v                        v
 Colibrì local             Ollama local
       |                        |
       v                        v
 Modèle local              Modèle local
```

L'adaptateur Ollama est représenté comme une possibilité d'évolution et de comparaison. Il n'est pas demandé de le développer immédiatement.

## 7.1 Contrat interne de fournisseur

L'orchestrateur devrait parler à une interface interne stable plutôt qu'appeler directement les endpoints Colibrì depuis tous les modules.

Le contrat devra couvrir, après vérification des besoins réels :

- `health()` : état de disponibilité ;
- `list_models()` : modèles disponibles, si pris en charge ;
- `generate(request)` : génération complète ;
- `stream(request)` : génération progressive, si prise en charge ;
- `cancel(request_id)` : annulation si possible ;
- `capabilities()` : capacités réellement supportées ;
- `metrics(response)` : métriques récupérables.

Les noms ci-dessus sont conceptuels. Claude Code doit adapter le contrat aux conventions du code existant et éviter d'ajouter une abstraction inutile.

## 7.2 Paramètres de requête à normaliser

Évaluer le besoin de ces champs :

- identifiant d'instance ORIGINE ;
- identifiant de conversation ;
- identifiant de requête ;
- modèle choisi ;
- messages/contextes ordonnés ;
- température ;
- top_p ;
- limite de tokens de sortie ;
- paramètres de raisonnement spécifiques au modèle ;
- format de sortie attendu ;
- outils disponibles et schémas autorisés ;
- mode streaming ;
- timeout ;
- trace de corrélation.

Ne transmettre au runtime que les données strictement nécessaires. Les permissions ne doivent jamais être décidées par le modèle ni par l'API du runtime.

## 7.3 Séparation des contextes

La construction du contexte doit rester une responsabilité de l'orchestrateur ORIGINE :

- l'identité de l'acteur est établie côté serveur ;
- la mémoire sélectionnée appartient à l'instance concernée ;
- les messages privés d'une autre instance ne sont jamais injectés ;
- les espaces partagés ne sont ajoutés que si la politique de conversation l'autorise ;
- les outils sont filtrés selon les permissions serveur ;
- les secrets et jetons d'authentification ne sont jamais inclus dans les prompts ;
- les logs techniques ne doivent pas recopier le prompt complet par défaut.

Le runtime est un exécuteur de modèle. Il n'est pas une autorité de confiance.

# 8. Sécurité, confidentialité et contrôle

## 8.1 Écoute réseau

Le runtime doit être lié à `127.0.0.1` ou à une interface loopback équivalente, si la configuration le permet. Ne pas utiliser `0.0.0.0` par défaut. Ne pas ouvrir de port Windows Firewall ni de routeur.

Le port 8000 mentionné dans la documentation Colibrì est une valeur par défaut observée, pas une constante à coder en dur. Le port doit être configurable et contrôlé contre les conflits.

## 8.2 Authentification et contrôle d'accès

Même sur une machine locale, ne pas supposer que tout processus local est digne de confiance. Examiner le risque d'accès par d'autres utilisateurs Windows ou processus.

L'API Colibrì peut être dépourvue d'authentification par défaut ou avoir un modèle d'accès spécifique : vérifier la documentation et le code de la version retenue. Ne pas exposer directement le runtime à des clients non fiables. L'accès passe par l'orchestrateur et ses autorisations.

Le blocage P0 identifié dans l'audit Core d'ORIGINE reste prioritaire : les identités d'acteur ne doivent pas être déclarées librement par le client. Le branchement du modèle ne doit pas contourner cette correction.

## 8.3 Prompt injection et outils

Le modèle peut produire des demandes d'outils ou du texte qui ressemble à une commande. Ce contenu ne doit jamais être exécuté automatiquement.

- Le modèle propose ; l'orchestrateur vérifie.
- Chaque outil possède un schéma et des permissions définis côté serveur.
- Les chemins et arguments sont validés.
- Les actions à risque sont confirmées par le fondateur selon une politique à définir.
- L'inférence ne peut pas augmenter ses propres permissions.
- Aucun outil de shell arbitraire n'est exposé dans cette phase.

## 8.4 Confidentialité des conversations

Définir séparément :
- ce qui est transmis au runtime ;
- ce qui est conservé dans les logs ;
- ce qui est conservé dans Core ;
- ce qui est conservé par le runtime dans ses propres fichiers ;
- ce qui est transmis à des services externes lors des mises à jour ou téléchargements.

La politique par défaut doit minimiser la conservation du prompt par le runtime et éviter la télémétrie ou les appels cloud non nécessaires. Toute fonctionnalité externe doit être identifiée et validée.

# 9. Modèles et choix sur le PC fixe

Le choix du modèle doit être fait après l'analyse Colibrì et un relevé matériel réel. La première étape n'est pas de télécharger un modèle de 150B, 284B ou 744B.

Le catalogue officiel évolue. Les informations consultées le 10 décembre 2026 affichent des modèles de tailles très différentes, avec des besoins RAM, disque et backends différents. Certaines entrées MoE demandent une quantité de RAM bien supérieure à 32 Go pour fonctionner dans leur configuration mesurée, tandis que d'autres modèles quantifiés sont plus compacts.

Règles de sélection :

1. Exécuter d'abord le diagnostic/planificateur officiel en mode approprié, après validation du fondateur.
2. Examiner tous les modèles compatibles, leurs besoins mémoire et les tailles de téléchargement.
3. Écarter ceux dont les besoins minimums ne laissent pas de marge pour Windows, ORIGINE et le contexte.
4. Évaluer les modèles de code et de conversation séparément.
5. Comparer les résultats sur un jeu de prompts identiques.
6. Ne télécharger qu'un modèle retenu explicitement par le fondateur.
7. Vérifier la licence de chaque modèle et ses restrictions d'utilisation.
8. Consigner le hash, l'origine, la quantification, la taille, la version du runtime et les paramètres.

Un modèle qui démarre avec la mémoire presque entièrement consommée n'est pas nécessairement un choix stable pour ORIGINE.

## 9.1 Deux profils d'évaluation

- **Profil généraliste** : compréhension, français, raisonnement, suivi d'instructions, conversation longue, cohérence.
- **Profil programmation/cybersécurité défensive** : analyse de code, explication de vulnérabilités, tests en laboratoire autorisé, génération de correctifs, compréhension des outils. Les tests doivent rester dans des environnements autorisés et isolés.

Un modèle cyber spécialisé ne doit pas être supposé meilleur simplement parce que son nom contient « Coder » ou « Cyber ».

# 10. Protocole de benchmark

Chaque modèle candidat doit être mesuré dans des conditions documentées.

## 10.1 Conditions à consigner

- date et heure ;
- modèle exact et source ;
- version/commit de Colibrì ;
- quantification et fichiers utilisés ;
- backend CPU/Vulkan/CUDA ;
- paramètres de génération ;
- taille du contexte ;
- longueur du prompt ;
- longueur de sortie ;
- état chaud/froid du cache ;
- RAM disponible avant et pendant ;
- VRAM utilisée ;
- espace disque libre ;
- température et fréquence CPU/GPU si disponibles ;
- applications concurrentes.

## 10.2 Mesures

| Mesure | Utilité |
|---|---|
| Temps de chargement initial | Expérience au démarrage |
| TTFT | Réactivité après envoi |
| Tokens/s de génération | Fluidité de réponse |
| Tokens/s de prompt | Coût des longs contextes |
| Temps total | Durée réelle d'une tâche |
| RAM/VRAM pic | Risque de saturation |
| Lecture disque | Dépendance au NVMe |
| Stabilité 10–30 minutes | Détection de ralentissements/plantages |
| Qualité sur prompts fixes | Utilité réelle |
| Respect du format et des outils | Intégration dans l'orchestrateur |

Mesurer au minimum plusieurs répétitions et publier médiane ainsi que dispersion. Séparer premier lancement, cache froid et cache chaud. Ne pas retenir uniquement le meilleur résultat.

## 10.3 Jeu de tests de qualité

Préparer un petit corpus fixe, non sensible, avec :
- questions de compréhension en français ;
- synthèse d'un texte fourni ;
- raisonnement logique avec étapes vérifiables ;
- programmation Python simple ;
- lecture et explication de code ;
- détection d'erreurs dans un exemple ;
- sortie JSON conforme à un schéma ;
- conversation de plusieurs tours ;
- réponse lorsqu'une information manque ;
- refus d'inventer une source ou une capacité ;
- tâches cyber défensives sur code et environnements de laboratoire fictifs.

Comparer les réponses à l'aveugle si possible. La vitesse ne remplace pas l'évaluation de qualité.

# 11. Gestion du contexte et des longues conversations

Les contextes longs augmentent l'empreinte mémoire et le temps de prétraitement. Il faut éviter de transmettre toute l'histoire d'une instance à chaque requête.

ORIGINE doit sélectionner les informations utiles à partir de sa mémoire et de l'historique selon une politique qui reste indépendante du runtime.

À définir :
- taille de contexte cible et limite réelle du modèle ;
- nombre de tokens réservé à la réponse ;
- méthode de sélection des souvenirs ;
- résumé de conversation et provenance ;
- gestion de la troncature ;
- priorité aux messages récents ou aux souvenirs validés ;
- comportement lorsque le contexte dépasse la limite ;
- visibilité de la troncature pour l'instance ;
- tests de non-fuite entre les instances.

Ne pas confondre capacité de contexte annoncée et capacité à exploiter correctement un contexte de cette taille.

# 12. Déploiement et exploitation locale

Proposition de départ à examiner :

- Colibrì installé dans un répertoire séparé du code ORIGINE.
- Modèles stockés dans un répertoire dédié, idéalement sur le NVMe.
- Runtime démarré et arrêté explicitement par le fondateur au début.
- Endpoint local configurable.
- Logs séparés des données privées ORIGINE.
- Pas de lancement automatique au démarrage Windows dans la première version.
- Pas de mise à jour automatique.
- Pas de téléchargement déclenché par le modèle.
- Une seule génération simultanée au départ, sauf preuve par benchmark qu'une autre configuration est stable.

Ne pas copier le dépôt Colibrì dans le dépôt ORIGINE sans raison technique et validation de licence. Préférer une dépendance externe installée séparément et un adaptateur ORIGINE documenté.

# 13. Phases de développement proposées

## Phase A — Audit et clarification (obligatoire, sans modification)

- Lire le dépôt et le code.
- Vérifier les docs officielles Colibrì.
- Identifier les questions ouvertes.
- Présenter architecture et plan.
- Obtenir les réponses du fondateur.

**Sortie :** rapport approuvé, décisions écrites, périmètre accepté.

## Phase B — Vérification matérielle et faisabilité

Quand le fondateur a accès au PC :
- relever les caractéristiques exactes ;
- exécuter les diagnostics non destructifs convenus ;
- examiner le catalogue ;
- proposer un ou deux modèles candidats ;
- calculer l'espace disque nécessaire ;
- obtenir l'autorisation avant téléchargement.

**Sortie :** fiche machine et plan d'essais validés.

## Phase C — Essai Colibrì isolé

- Installer Colibrì séparément, selon le guide officiel actuel.
- Télécharger seulement le modèle explicitement choisi.
- Démarrer en local.
- Tester l'API directement avec des prompts non sensibles.
- Mesurer performances, qualité et stabilité.
- Arrêter proprement le runtime.

**Sortie :** rapport de benchmark reproductible et décision de poursuite.

## Phase D — Contrat fournisseur et adaptateur minimal

- Définir le contrat interne minimal.
- Implémenter l'adaptateur Colibrì derrière ce contrat.
- Paramétrer endpoint et modèle sans coder de valeurs machine en dur.
- Gérer erreurs, timeout, streaming si supporté.
- Ne pas modifier Core/Bridge au-delà du strict nécessaire.
- Garder un moteur alternatif possible.

**Sortie :** test d'intégration isolé, sans données privées.

## Phase E — Intégration contrôlée à l'orchestrateur

- Vérifier d'abord l'authentification Core et les autorisations.
- Assembler le contexte côté serveur.
- Isoler les contextes par instance.
- Ajouter journalisation minimale et métriques.
- Vérifier l'absence de fuite entre instances.
- Tester annulation, erreurs, runtime indisponible et redémarrage.

**Sortie :** génération ORIGINE fonctionnelle avec tests d'isolation réussis.

## Phase F — Évaluation en conditions réelles

- Faire des sessions prolongées.
- Évaluer la qualité et la vitesse.
- Vérifier la consommation mémoire et la stabilité.
- Comparer à un autre runtime si utile.
- Documenter limites et décisions.

**Sortie :** choix documenté du runtime et du modèle de départ.

Aucune phase ne se valide parce que le code existe : elle se valide par des tests exécutés et des résultats documentés.

# 14. Tests d'acceptation obligatoires

Avant de considérer l'intégration comme utilisable :

1. Le runtime peut être absent sans faire planter Core.
2. Une URL incorrecte ou un port fermé produit une erreur claire.
3. Une requête valide produit une réponse attendue.
4. Le streaming, s'il est implémenté, reconstitue exactement le texte attendu.
5. Les timeouts sont gérés sans bloquer indéfiniment l'orchestrateur.
6. Une requête annulée ne continue pas silencieusement en arrière-plan, dans la mesure permise par le runtime.
7. Un modèle inconnu est rejeté proprement.
8. Le modèle ne peut pas choisir librement les permissions ou outils.
9. Deux instances ne reçoivent jamais le contexte privé l'une de l'autre.
10. Un utilisateur non authentifié ne peut pas se faire passer pour le fondateur ou une instance.
11. Les secrets ne sont pas écrits dans les logs.
12. Le runtime n'écoute pas sur une interface réseau non autorisée.
13. Les performances sont mesurées avec un protocole reproductible.
14. La désactivation de Colibrì permet de revenir à l'état antérieur.
15. La documentation d'installation et de désinstallation est testée.

# 15. Questions ouvertes que Claude Code doit faire résoudre

Les questions ci-dessous ne doivent pas être considérées comme déjà décidées.

## Priorité bloquante

**Q1 — Périmètre exact :** veut-on uniquement tester Colibrì comme moteur alternatif, ou en faire le moteur principal d'ORIGINE si les résultats sont bons ?

**Q2 — Système cible :** confirme-t-on Windows natif comme environnement initial, sans migration Linux/WSL pour le moment ?

**Q3 — Modèle :** préfère-t-on laisser le diagnostic Colibrì recommander un modèle, puis choisir ensemble après comparaison, ou partir d'une famille de modèles précise ?

**Q4 — Téléchargement :** quelle quantité d'espace disque peut-on consacrer aux modèles ? Le fondateur doit-il approuver chaque téléchargement individuellement ? Recommandation : oui.

**Q5 — Confidentialité :** confirme-t-on que le runtime doit rester local, sans endpoint cloud, sans exposition LAN/Internet et sans tunnel ?

**Q6 — Intégration :** le premier prototype doit-il servir une seule instance à la fois avec une file d'attente, ou faut-il dès le début préparer plusieurs sessions ? Recommandation : file séquentielle initiale.

## Priorité importante

**Q7 — Moteurs alternatifs :** souhaite-t-on conserver Ollama comme moteur de comparaison et solution de repli ?

**Q8 — Interface :** souhaite-t-on utiliser temporairement l'interface web de Colibrì pour les essais, puis construire l'interface ORIGINE, ou éviter cette interface dès le départ ?

**Q9 — Streaming :** l'interface ORIGINE doit-elle afficher les tokens au fur et à mesure dès la première intégration ?

**Q10 — Modèles distincts :** souhaite-t-on un modèle commun pour ELIA et ARIA au départ, puis un modèle éventuellement spécialisé pour CYBER ? Cette décision ne doit pas imposer de personnalité ou de mémoire commune.

**Q11 — Démarrage :** le runtime doit-il être lancé manuellement au début, ou ORIGINE doit-il pouvoir le démarrer et l'arrêter après validation ?

**Q12 — Contexte :** quelle priorité donner aux longues conversations par rapport à la vitesse ? Le budget de contexte doit être défini à partir des modèles réellement testés.

## À décider plus tard

- concurrence supérieure à une génération ;
- bascule automatique entre modèles ;
- quantification alternative ;
- usage MCP de Colibrì ;
- installation de plusieurs modèles ;
- profils de génération spécifiques à chaque instance ;
- mesure avancée des tokens et de la mémoire ;
- démarrage automatique Windows.

Claude Code doit proposer une formulation courte de ces questions et expliquer les conséquences pratiques de chaque option. Il ne doit pas forcer une réponse lorsque le choix peut être différé sans risque.

# 16. Décisions initiales connues

| Élément | Statut | Détail |
|---|---|---|
| Projet parent | CONFIRMÉ | ORIGINE |
| Objectif | CONFIRMÉ | Étudier Colibrì pour l'inférence locale |
| PC fixe | CONFIRMÉ | Ryzen 5 3600X, RTX 2070, 32 Go RAM |
| Stockage | CONFIRMÉ | SSD NVMe |
| Carte mère | CONFIRMÉ | MSI B450 Tomahawk |
| VRAM exacte | À VÉRIFIER | 8 Go probables, pas mesurés |
| SSD PCIe exact | À VÉRIFIER | Plateforme B450 Tomahawk standard en PCIe 3.0 x4 |
| OS | À VÉRIFIER | Windows, version non connue |
| Modèle Colibrì | NON DÉCIDÉ | À sélectionner après diagnostic |
| Débit tokens/s | NON CONNU | Aucun benchmark sur la machine |
| Colibrì moteur principal | QUESTION OUVERTE | Ne pas présumer |
| Ollama conservé | QUESTION OUVERTE | Candidat de comparaison |
| API locale | PROPOSITION | Loopback uniquement |
| Générations simultanées | PROPOSITION | Une à la fois au début |
| Intégration code | NON COMMENCÉE | Aucun adaptateur Colibrì annoncé comme existant |

# 17. Liens et références

- Colibrì — dépôt officiel : https://github.com/JustVugg/colibri
- Colibrì — guide de démarrage : https://github.com/JustVugg/colibri/blob/main/docs/quickstart.md
- Colibrì — configuration par assistant : https://github.com/JustVugg/colibri/blob/main/docs/AI_SETUP.md
- Colibrì — serveur MCP : https://github.com/JustVugg/colibri/blob/main/docs/MCP_SERVER.md
- ORIGINE — audit technique : ../../docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md
- ORIGINE — matériel : ../../docs/07_MATERIEL_ET_CHOIX_TECHNIQUES.md
- ORIGINE — feuille de route : ../../docs/08_ROADMAP.md
- ORIGINE — dossier de transmission : ../../presentation/03_DOSSIER_TRANSMISSION_ANALYSE_APPROFONDIE.md

Les références Colibrì sont susceptibles d'évoluer. Claude Code doit vérifier les URL et le contenu avant chaque phase technique et inscrire les versions réellement consultées dans le journal de projet.

# 18. Message de cadrage destiné à Claude Code

Tu dois traiter ce cahier des charges comme une base de conception, pas comme une autorisation de tout construire immédiatement.

La première valeur que tu dois apporter est la compréhension. Le dépôt ORIGINE contient déjà des décisions philosophiques et techniques, des prototypes et des risques identifiés. Ne duplique pas une fonction existante, ne contourne pas les faiblesses du Core, ne crée pas une deuxième architecture concurrente et ne modifie pas les principes du projet sans expliquer pourquoi.

Tu dois être capable de dire :
- « cette partie est déjà présente » ;
- « cette partie existe mais n'est pas sûre » ;
- « cette partie est documentée mais pas implémentée » ;
- « cette compatibilité est supposée mais non testée » ;
- « cette décision appartient au fondateur » ;
- « voici les conséquences des choix possibles ».

Ne cherche pas à faire plaisir en promettant de gros modèles ou des vitesses élevées. Cherche une solution mesurable, réversible, maintenable et compréhensible.

**Ta première réponse doit être un rapport d'analyse et une liste de questions. Tu dois attendre les réponses du fondateur avant de commencer l'installation ou le développement.**

---

*Fin du cahier des charges — version 1.0.*

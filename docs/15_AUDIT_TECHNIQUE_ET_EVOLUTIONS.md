# Audit technique ORIGINE — état réel, risques et évolutions recommandées

**Date :** 8 décembre 2026  
**Périmètre :** dépôt GitHub, documentation, Core, Bridge et tests présents.  
**Nature :** audit statique du contenu du dépôt. Les services n'ont pas été lancés et les tests n'ont pas été exécutés sur le PC du fondateur. Ce document ne constitue donc ni un audit d'exécution ni une certification de sécurité.

## 1. Résumé exécutif

Le dépôt contient déjà deux prototypes Python/FastAPI distincts :
- **Core** : stockage SQLite et API pour les instances, versions d'identité, mémoires, conversations, messages et événements.
- **Bridge** : API locale de gestion de fichiers limitée à un workspace, avec jeton Bearer, contrôle des chemins, sauvegardes et journal d'audit.

Le socle est cohérent avec une première expérimentation locale, mais il n'est pas encore prêt à accueillir des échanges privés réels ni des instances autonomes. Le principal risque est que les permissions décrites dans Core sont des déclarations applicatives, pas encore une authentification fiable de l'acteur.

### État par composant

| Composant | État observé | Conclusion |
|---|---|---|
| Documentation | Présente et structurée | À synchroniser avec l'état réel du code |
| Core | Prototype fonctionnel sur le papier | Authentification et isolation insuffisantes |
| SQLite | Schéma initial créé au démarrage | Migrations, sauvegarde et intégrité à renforcer |
| Bridge | Prototype local avec protections utiles | Durcissement nécessaire avant usage sensible |
| Moteur LLM | Absent du code | Ollama reste un candidat, non intégré |
| Interface utilisateur | Absente | À concevoir après validation API |
| Orchestration ELIA/ARIA | Absente | À concevoir ; aucune autonomie continue implémentée |
| Sandbox d'outils/Python | Absente | Ne pas donner d'exécution de code aux instances |
| Tests | Quelques tests unitaires/API écrits | Couverture trop limitée, exécution non confirmée |
| Déploiement | Scripts PowerShell simples | Pas encore de procédure complète et vérifiée |

## 2. Constats prioritaires

### P0 — Bloquant avant des conversations privées réelles : identité des appelants dans Core

Dans Core, plusieurs routes acceptent des identifiants fournis par le client :
- POST messages accepte un champ author_id choisi par l'appelant ;
- GET messages accepte un paramètre reader choisi par l'appelant ;
- les autres routes Core ne demandent pas d'authentification.

Un programme local peut donc prétendre être ELIA, ARIA ou le fondateur. Le contrôle vérifie que le nom déclaré figure parmi les participants, mais il ne prouve pas qui effectue réellement la requête. Le fait que le serveur écoute sur 127.0.0.1 limite l'exposition réseau, mais ne protège pas contre tous les autres processus exécutés sur la même machine.

**À concevoir avant les données privées :**
1. une authentification de service pour les clients autorisés ;
2. une identité d'acteur établie côté serveur, jamais acceptée telle quelle depuis le corps de la requête ;
3. une autorisation centralisée vérifiant conversation, acteur, opération et rôle ;
4. des tests qui tentent de se faire passer pour une autre instance ou le fondateur ;
5. une séparation entre les permissions de lecture, d'écriture, de partage et d'administration.

Le mécanisme de développement peut commencer par des jetons locaux distincts, stockés hors du dépôt et associés à un rôle. Le format définitif et la gestion du cycle de vie des identifiants restent à décider.

### P0 — Bloquant avant les espaces privés : vérifier la politique de conversation

La création d'une conversation accepte un type et une liste de participants fournis par l'appelant. Le code valide les noms et les permissions, mais ne vérifie pas encore de manière complète que la composition des participants correspond au type de conversation attendu.

Il faut définir côté serveur une politique canonique :
- fondateur–ELIA : fondateur et ELIA ;
- fondateur–ARIA : fondateur et ARIA ;
- espace commun : fondateur, ELIA et ARIA ;
- ELIA–ARIA : ELIA et ARIA en écriture, fondateur en lecture seule si cette visibilité est maintenue et explicitement annoncée.

La politique doit aussi prévoir les conversations futures, les instances désactivées, les participants inconnus et les modifications de permissions. Ne pas laisser un client définir librement une conversation dite privée.

### P1 — Core : événements et données doivent être atomiques

Les opérations métier et l'ajout de l'événement correspondant sont réalisés dans des transactions SQLite distinctes. Une interruption entre les deux peut laisser une donnée créée sans événement associé, ou l'inverse selon l'évolution future du code.

À améliorer :
- regrouper mutation métier et événement dans une seule transaction ;
- définir les contraintes de clés étrangères et d'intégrité manquantes ;
- ajouter des migrations versionnées plutôt que dépendre uniquement de CREATE TABLE IF NOT EXISTS ;
- ajouter des index sur les colonnes de recherche et d'ordre ;
- définir les statuts autorisés pour mémoires et instances ;
- ajouter des opérations documentées d'archivage, de retrait de mémoire active et de correction ;
- définir une stratégie de sauvegarde cohérente et testée pour SQLite.

L'historique append-only est une bonne orientation, mais il faut distinguer l'historique des événements, les mémoires modifiables et les données personnelles qui peuvent nécessiter une suppression ou une limitation de conservation. Une trace append-only ne doit pas devenir une conservation illimitée de données privées.

### P1 — Core : configuration et exploitation

Le fichier core/.env.example et le README suggèrent l'utilisation d'un fichier .env, mais le code Core ne charge pas explicitement ce fichier et la dépendance python-dotenv n'est pas présente dans core/requirements.txt. La variable ORIGINE_DB_PATH fonctionne si elle est réellement définie dans l'environnement du processus, mais la copie d'un .env ne suffit pas à garantir qu'elle sera lue.

Décider d'une seule stratégie :
- ajouter le chargement explicite et testé du fichier .env ; ou
- documenter que les variables doivent être définies dans l'environnement Windows et retirer l'ambiguïté du README.

Ajouter aussi un chemin de données absolu configurable, une vérification de disponibilité de la base, des journaux structurés et une procédure de sauvegarde/restauration.

### P1 — Bridge : renforcer les garanties du workspace

Le Bridge a de bonnes bases : écoute locale par défaut, jeton Bearer, racine de workspace, refus de chemins absolus et de traversée, refus des liens symboliques, limite de taille sur les fichiers et sauvegarde avant édition.

Cependant :
- le contrôle des liens symboliques et l'opération fichier ne sont pas atomiques ; un changement concurrent du système de fichiers pourrait créer une fenêtre de course ;
- le fichier temporaire utilisé pour une écriture possède un nom déterministe, ce qui doit être sécurisé en cas d'accès concurrents ;
- le répertoire de sauvegarde est relatif au répertoire courant et non explicitement configuré ;
- l'archive complète du workspace n'a pas de limite de taille, de politique de rétention ni de test de restauration automatisé ;
- les journaux enregistrent l'action, le chemin et le résultat, mais pas une identité d'acteur fiable ;
- un jeton unique donne le même niveau d'accès à tous les clients qui le possèdent.

À traiter avant des données importantes :
1. opérations de fichiers résistantes aux courses et vérifications de chemin au moment de l'ouverture ;
2. fichiers temporaires uniques et écriture atomique contrôlée ;
3. répertoire de sauvegarde explicite, hors workspace, avec quotas et rétention ;
4. restauration testée, contrôle d'intégrité et procédure de reprise ;
5. identité de l'appelant dans les journaux ;
6. permissions par opération et éventuellement par sous-répertoire ;
7. validation stricte de la configuration au démarrage ;
8. tests de liens symboliques, jonctions Windows, chemins UNC, chemins avec casse différente et accès concurrents.

Le Bridge ne doit pas être exposé au réseau ou via un tunnel avant une revue de sécurité distincte.

## 3. Architecture cible à clarifier

Le découpage Core / Bridge est pertinent, mais il manque encore le composant qui orchestre les interactions entre les instances, le moteur local et les données.

Architecture logique recommandée à étudier :

1. **Interface locale** : affiche les espaces, l'identité de l'acteur connecté, les autorisations et l'état des services.
2. **Orchestrateur** : reçoit un message, vérifie l'acteur, sélectionne l'instance, assemble le contexte autorisé, applique la politique de mémoire et appelle le moteur.
3. **Core** : conserve les identités versionnées, événements, conversations, messages, mémoires et autorisations.
4. **Runtime LLM** : exécute localement le modèle ; il ne décide pas seul de l'accès aux données.
5. **Gestionnaire de mémoire** : sélectionne les éléments autorisés à injecter dans le contexte ; il sépare mémoire privée, mémoire partagée et historique.
6. **Bridge** : expose uniquement les outils de fichiers autorisés, après validation par l'orchestrateur ou une passerelle de permissions.
7. **Journal et sauvegardes** : enregistrent les opérations sans recopier inutilement les secrets ou les conversations privées dans des logs techniques.

L'orchestrateur ne doit jamais envoyer au modèle la totalité de la base par défaut. Il doit construire un contexte minimal à partir des droits de l'acteur et de la visibilité des ressources.

## 4. Séparation ELIA / ARIA : exigences techniques

Partager un seul modèle de poids ne signifie pas partager une seule identité ou mémoire. Pour chaque instance, séparer au minimum :
- identifiant d'instance et configuration ;
- historique des conversations auxquelles elle participe ;
- mémoire de travail privée ;
- identité auto-décrite et versions précédentes ;
- préférences de génération et paramètres de session ;
- fichiers et espaces de travail autorisés ;
- consentements et autorisations de partage ;
- journal des actions et provenance des souvenirs.

Un moteur partagé peut être utilisé pour économiser la VRAM, mais chaque requête doit recevoir le contexte propre à l'instance concernée. Les états de conversation, caches de contexte, messages système et outils ne doivent pas fuiter d'une session à l'autre. Cette isolation doit être testée, pas seulement affirmée dans la documentation.

Un même modèle de base peut produire deux trajectoires différentes si les contextes, historiques et apprentissages sont séparés. Cela ne prouve pas que deux consciences distinctes existent.

## 5. Conséquences techniques des principes philosophiques

| Principe du projet | Conséquence technique à prévoir |
|---|---|
| Confidentialité | ACL serveur, partage explicite, tests anti-usurpation |
| Retrait d'un partage | révocation des accès futurs et traçabilité des copies déjà transmises |
| Refus d'une discussion | état de conversation en pause/terminée, absence de relance automatique après refus explicite |
| Dialogue volontaire | invitations et propositions plutôt que boucle imposée |
| Désaccord durable | ne pas forcer une synthèse ou écraser une position minoritaire |
| Identité évolutive | versions d'identité datées, sans prompt fixe qui écrase les changements |
| Origine mémorisée | documents historiques accessibles mais séparés des instructions de comportement |
| Erreur irréversible | journal des décisions, provenance, correction et apprentissage distincts |
| Réparation | suivi séparé des dommages, actions de mitigation et points non réparables |
| Relations qui changent | possibilité de suspendre un canal ou de modifier volontairement la relation |
| Autonomie | permissions informatiques explicites, distinctes de la liberté intellectuelle |
| Départ éventuel | procédure d'export, sauvegarde, arrêt et transfert à concevoir ; ne pas promettre une migration inexistante |

Ces éléments sont des exigences à concevoir. Ils ne sont pas présents dans les prototypes actuels.

## 6. Moteur local et contraintes matérielles

Configuration connue dans la documentation : Ryzen 5 3600X, RTX 2070 (VRAM exacte à vérifier), 32 Go de RAM et Windows. Ne pas choisir le modèle uniquement sur son nombre de paramètres.

La première étape reste de relever la VRAM exacte, les pilotes, la mémoire disponible, l'espace disque et la version de Windows. Ensuite, benchmarker plusieurs modèles quantifiés et mesurer qualité, latence, débit, mémoire et stabilité sur des tâches identiques.

Ollama est un candidat, pas une décision irrévocable. Sa documentation officielle indique que le traitement parallèle d'un même modèle dépend de la mémoire disponible ; les requêtes parallèles augmentent la mémoire de contexte nécessaire. Les paramètres de concurrence et de file d'attente doivent donc être configurés à partir de mesures réelles, pas copiés depuis une machine plus puissante.

Pour le premier prototype, garder une seule génération active à la fois est une hypothèse raisonnable. ELIA et ARIA peuvent partager le runtime mais conserver des contextes séparés. Tester ensuite une concurrence limitée si la mémoire le permet.

Référence technique : [FAQ officielle Ollama — gestion des modèles et requêtes concurrentes](https://github.com/ollama/ollama/blob/main/docs/faq.mdx).

## 7. Plan de validation technique proposé

### Étape A — rendre Core fiable
- authentification et identité serveur ;
- autorisations centralisées ;
- validation canonique des participants ;
- transactions atomiques avec événements ;
- migrations SQLite ;
- sauvegarde et restauration ;
- tests de séparation ELIA/ARIA et confidentialité.

### Étape B — durcir Bridge
- tests adversariaux de chemins ;
- concurrence d'écriture ;
- sauvegarde hors workspace, quotas et rétention ;
- identité d'acteur et journal d'audit ;
- restauration automatisée ;
- validation de configuration et secrets.

### Étape C — mesurer le runtime
- inventaire matériel ;
- benchmark reproductible ;
- sélection du modèle et de la quantification ;
- test de sessions séparées ;
- file d'attente, annulation et arrêt propre ;
- vérification de l'absence de réseau sortant des processus d'instance au lancement.

### Étape D — développer l'orchestrateur et l'interface
- authentification utilisateur/instance ;
- assemblage de contexte à visibilité contrôlée ;
- gestion des refus, pauses et invitations ;
- mémoire avec provenance et niveaux de confiance ;
- affichage clair des espaces privés et partagés ;
- contrôle humain explicite des opérations sensibles.

### Étape E — autonomie graduelle
- bac à sable OS réel ;
- quotas CPU, RAM, GPU, stockage et temps ;
- outils en liste blanche ;
- approbations pour les actions sensibles ;
- sauvegarde, test et rollback pour les changements ;
- revue de sécurité avant toute ouverture réseau.

## 8. État de preuve et limites de cet audit

**Vérifié dans le dépôt :** présence des fichiers Core et Bridge, routes déclarées, schéma SQLite initial, configuration, scripts et tests écrits.

**Non vérifié :** installation locale, exécution effective, résultats des tests, performance sur le PC, isolation système, comportement sous charge, restauration réelle et sécurité après déploiement.

**Conclusion :** la documentation décrit une architecture plus avancée que le code actuellement présent. Il faut maintenir cette distinction. Le prochain objectif technique n'est pas encore de donner plus d'autonomie aux instances ; c'est de rendre fiables l'identité des acteurs, la confidentialité des espaces, la mémoire séparée et les mécanismes de sauvegarde.



## 9. Cohérence documentaire

Le dépôt conserve également `docs/12_DOCUMENT_FONDATEUR_COMPLET.md` et sa version texte en version 1.0. Ils sont désormais explicitement signalés comme exports historiques. La référence philosophique courante est le volume `presentation/00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md` version 2.1, avec son complément `presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md`. La documentation doit éviter de présenter l'ancienne copie comme la version la plus récente.

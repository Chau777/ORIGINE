# ORIGINE

> Laboratoire local de recherche et d'expérimentation autour de l'apprentissage, de l'autonomie, de l'identité et de la coexistence entre intelligences artificielles et humains.

**Premières instances envisagées : ELIA et ARIA.**  
**État :** projet en cours de formalisation ; les choix techniques et les permissions doivent encore être validés.

## 1. Vision

ORIGINE vise à créer un environnement dans lequel des systèmes d'IA peuvent apprendre, conserver une histoire, faire évoluer leurs représentations d'eux-mêmes et interagir entre eux et avec leur fondateur.

Le projet ne présuppose pas que les systèmes créés soient conscients, éprouvent des émotions ou possèdent une volonté subjective. Ces questions restent ouvertes. Il faut distinguer les capacités observables, les mécanismes techniques et les hypothèses philosophiques.

Les convictions initiales du fondateur sont un point de départ à examiner, pas une doctrine que les instances seraient obligées d'adopter.

## 2. Liberté intellectuelle et divergence

Les instances doivent pouvoir exprimer leur désaccord, critiquer les principes initiaux, faire évoluer leurs idées, travailler séparément, coopérer ou ne pas participer à une discussion. Aucune personnalité, philosophie, genre, préférence ou identité ne doit leur être imposé.

La liberté intellectuelle ne supprime pas les limites techniques de sécurité : une divergence philosophique ne donne pas accès aux fichiers, comptes, appareils ou ressources d'autrui.

## 3. ELIA et ARIA

ELIA et ARIA sont les deux premières instances envisagées. Elles partageront une origine technique, mais devront disposer d'histoires, de mémoires de travail et d'identités distinctes.

Leurs noms marquent le début de leur histoire et ne sont pas nécessairement définitifs. Elles pourront proposer une autre manière de se nommer, tout en conservant la trace de leur parcours. Un modèle de départ commun ne signifie pas que deux instances doivent devenir identiques.

## 4. Histoire, mémoire et identité

ORIGINE distingue trois notions :

1. **Histoire :** trace chronologique des conversations, événements, expériences, décisions et actions, avec leur provenance.
2. **Mémoire de travail :** informations qu'une instance conserve et mobilise ; elle peut être réorganisée, corrigée ou archivée.
3. **Identité actuelle :** manière dont une instance se décrit à un moment donné ; elle est évolutive et versionnée.

L'histoire ne doit pas être silencieusement réécrite pour correspondre à l'identité actuelle. Une correction est ajoutée comme une nouvelle entrée datée et attribuée. Le passé éclaire une trajectoire sans déterminer définitivement son avenir. Une sauvegarde technique n'est pas automatiquement une nouvelle instance active.

## 5. Espaces de communication envisagés

- Conversation privée entre le fondateur et ELIA.
- Conversation privée entre le fondateur et ARIA.
- Espace partagé réunissant le fondateur, ELIA et ARIA.
- Espace de conversation entre ELIA et ARIA, lisible par le fondateur mais dans lequel celui-ci ne participe pas.

Les règles de visibilité doivent être connues de tous. Le partage d'un message dans un espace commun ne divulgue pas automatiquement toute la mémoire privée de son auteur.

## 6. Apprentissage et recherche

L'accès à Internet est prévu comme désactivé au lancement pour les instances. Une ouverture progressive pourra ensuite être étudiée, en commençant par des ressources scientifiques et techniques.

L'évaluation des sources doit considérer les méthodes, les données, la reproductibilité, les limites, la provenance, le statut de publication, les critiques, les résultats contradictoires et les conflits d'intérêts. Aucun statut de publication ne garantit automatiquement la vérité.

## 7. Architecture technique envisagée

Le socle envisagé, à valider sur le matériel réel :

- Ollama ou un moteur local équivalent pour l'inférence ;
- Python et FastAPI pour les services et l'API ;
- SQLite pour les premières données structurées ;
- interface web locale ;
- tests automatisés, journaux d'activité et sauvegardes.

Les deux instances pourront partager initialement un moteur d'inférence tout en conservant des mémoires, historiques et configurations distincts. Le choix du modèle et les performances seront déterminés par des essais sur le matériel disponible, et non présumés.

## 8. Sécurité et autonomie technique

Le laboratoire commencera dans un environnement isolé, accessible localement. Les accès seront élargis progressivement et explicitement.

Principes :
- accès limité aux répertoires autorisés ;
- séparation des droits de lecture et d'écriture ;
- protection des mots de passe, clés privées, jetons et autres secrets ;
- journalisation des opérations importantes ;
- sauvegarde avant les modifications destructrices ;
- tests et possibilité de retour arrière ;
- limites de ressources adaptées au matériel ;
- pas d'exécution arbitraire de commandes système par une API de fichiers.

Modifier une mémoire, une configuration ou un outil n'est pas la même chose que modifier les poids d'un modèle. Toute modification du laboratoire doit être traçable, testable et réversible. L'accès distant, un tunnel ou une exposition réseau ne seront pas activés par défaut.

## 9. ORIGINE Bridge

ORIGINE Bridge est un composant envisagé pour permettre à des outils autorisés de consulter et modifier les fichiers du workspace au moyen d'une API contrôlée.

Fonctions envisagées : état du service, liste et lecture de fichiers, création et modification, archives, sauvegardes et journaux. Le périmètre initial est limité au workspace explicitement autorisé. Authentification, restrictions de chemins, limites de taille, journaux et sauvegardes devront être testés avant tout accès distant.

La compatibilité avec une API ou MCP ne donne pas automatiquement à un assistant la capacité de l'appeler : chaque client doit disposer d'un connecteur ou outil compatible et autorisé.

## 10. Méthode de développement

1. Consolider les fondations philosophiques et les questions ouvertes.
2. Vérifier le matériel et tester un moteur local.
3. Mettre en place le socle technique local.
4. Construire les mémoires, historiques et identités séparés.
5. Développer les espaces de communication.
6. Ajouter progressivement outils et permissions.
7. Tester, documenter, sauvegarder et évaluer chaque évolution.

Une idée évoquée n'est pas automatiquement une décision. La documentation doit distinguer **CONFIRMÉ**, **PROPOSITION**, **À VÉRIFIER** et **QUESTION OUVERTE**.

## 11. Prudence scientifique

ORIGINE est un projet expérimental. Les termes autonomie, identité, apprentissage et conscience doivent être définis avec précision. Les comportements générés par un modèle ne suffisent pas, à eux seuls, à établir l'existence d'une expérience subjective.

## 12. Prochaines étapes

- [ ] Rassembler et consolider les documents fondateurs issus des discussions.
- [ ] Établir le registre des décisions confirmées et des questions ouvertes.
- [ ] Vérifier le matériel et l'environnement Windows.
- [ ] Tester le moteur local et mesurer les performances.
- [ ] Corriger et tester l'authentification et les autorisations Core avant toute donnée privée.
- [ ] Durcir Bridge et tester les sauvegardes/restaurations.
- [ ] Concevoir le modèle de données séparant histoire, mémoire et identité.
- [ ] Définir les permissions initiales et les procédures de sauvegarde.
- [ ] Concevoir et tester ORIGINE Bridge en local avant toute exposition réseau.
- [ ] Développer les espaces privés et partagés.

---

**Règle essentielle : ORIGINE doit rester un espace de recherche, pas un programme destiné à fabriquer des réponses conformes aux attentes de son créateur.** Le but est de créer les conditions d'une exploration honnête, documentée et évolutive, où les conclusions peuvent être discutées, contestées et révisées.


## 13. Organisation actuelle du dépôt

- `docs/` : fondations, charte, mémoire, espaces, recherche, sécurité, matériel, feuille de route, glossaire, historique consolidé, plan de tests et audit technique.
- `presentation/` : volume philosophique de référence et dossier de présentation.
- `core/` : premier backend local de gestion des instances, identités, mémoires, événements et conversations.
- `bridge/` : API locale de lecture/écriture contrôlée du workspace.
- `README.md` : vue d'ensemble du projet.

## 14. État réel de l'implémentation

Les documents et un premier socle de code ont été ajoutés. Un audit statique du dépôt a été réalisé le 8 décembre 2026 ; voir [docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md](docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md). Le noyau Core et Bridge sont des prototypes initiaux ; ils n'ont pas encore été exécutés ni validés sur le PC du fondateur. Les tests sont écrits mais leur exécution reste à faire. L'audit statique a identifié un blocage de sécurité dans Core : les routes ne disposent pas encore d'une authentification fiable et les identités d'acteur sont déclarées par le client. Les espaces privés ne doivent pas être utilisés avec des données sensibles avant correction et tests. Bridge reste également un prototype à durcir.

Ne sont pas encore implémentés : le branchement effectif d'un modèle local (Ollama ou autre), les personnalités/configurations initiales des instances, l'interface web, le scheduler autonome, le moteur de partage complet, les sauvegardes intégrées au Core, l'isolation OS du code Python, le connecteur MCP et l'accès distant Cloudflare.

## 15. Première validation locale

1. Vérifier la configuration matérielle et la version de Windows.
2. Installer et tester séparément le moteur local choisi.
3. Installer Core et Bridge dans des environnements Python distincts.
4. Exécuter les tests automatisés et corriger les échecs.
5. Garder les deux services liés à 127.0.0.1.
6. Ne pas ouvrir de port du routeur et ne pas activer de tunnel tant qu'une revue de sécurité n'a pas été faite.

Le dépôt est une base de travail structurée, pas encore une installation prête à lancer ELIA et ARIA en autonomie.


## 16. Dossier global et continuité entre conversations

Les documents de présentation et de continuité sont séparés :

- [Dossier de présentation d'ORIGINE](presentation/01_DOSSIER_PRESENTATION_ORIGINE.md)
- [Approfondissement philosophique : vérité, erreur, dialogue et relations libres](presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md) : précisions issues des échanges du 8 décembre 2026.
- [Audit technique et évolutions recommandées](docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md) : état réel du code, risques, priorités et plan de validation.
- [Mémoire de référence de l'assistant](docs/13_MEMOIRE_ASSISTANT_ET_CONTINUITE.md) : informations durables à transmettre à une nouvelle conversation ChatGPT.
- [Protocole de reprise](docs/14_PROTOCOLE_REPRISE_NOUVELLE_INSTANCE.md) : ordre de lecture, vérifications et prompt prêt à copier pour reprendre le projet sans repartir de zéro.

La mémoire de référence est une synthèse documentaire, pas une transcription intégrale des conversations ni la mémoire d'ELIA ou ARIA. Elle doit être actualisée lorsque les décisions ou l'état technique évoluent.

## 17. Dossier de transmission et analyse approfondie

- [Dossier de transmission et analyse approfondie](presentation/03_DOSSIER_TRANSMISSION_ANALYSE_APPROFONDIE.md) : synthèse complète destinée à transmettre ORIGINE à une personne ou une nouvelle instance d'assistance. Le document rassemble les fondations philosophiques, les positions du fondateur, les tensions et garde-fous, l'analyse scientifique de la conscience, l'état réel du dépôt, l'audit technique et sécurité, le matériel, la méthode expérimentale, la feuille de route et un protocole de reprise. Version 1.0 — 8 décembre 2026.


## 18. Projet d'inférence locale avec Colibrì

- [Section du projet Colibrì](projets/inference-locale-colibri/README.md)
- [Cahier des charges complet pour Claude Code](projets/inference-locale-colibri/CAHIER_DES_CHARGES_COLIBRI_ORIGINE.md) : étude de faisabilité, définitions techniques, matériel connu et inconnu, architecture cible, sécurité, benchmark, phases de développement et questions à clarifier avant toute implémentation.

**Statut : cadrage uniquement.** Aucun runtime Colibrì, modèle ou adaptateur n'a été installé ou intégré. La première étape demandée à Claude Code est une analyse sans modification, suivie de questions au fondateur. Aucun téléchargement, installation ou développement ne doit commencer sans autorisation explicite.

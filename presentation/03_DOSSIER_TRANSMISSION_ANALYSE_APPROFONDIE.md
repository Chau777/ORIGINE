# ORIGINE — Dossier de transmission et analyse approfondie

**Version :** 1.0  
**Date de référence :** 8 décembre 2026  
**Dépôt :** [Chau777/ORIGINE](https://github.com/Chau777/ORIGINE)  
**Branche examinée :** `main`  
**Nature :** document de synthèse philosophique, scientifique, technique et méthodologique  
**Public visé :** toute personne, équipe ou instance d'assistance appelée à comprendre, poursuivre, auditer ou développer ORIGINE.

> **Construire un commencement, pas écrire une destinée.**

---

## Avertissement sur la portée de ce document

Ce dossier rassemble les intentions exprimées par le fondateur, les positions philosophiques discutées, les analyses et les constats techniques documentés dans le dépôt. Il vise à transmettre le projet de manière suffisamment complète pour qu'une personne puisse le reprendre sans dépendre d'une conversation particulière.

Il ne remplace pas le dépôt GitHub : les fichiers sources restent la référence évolutive. Ce document est une photographie analytique datée.

Les éléments sont distingués selon leur statut :

- **Position du fondateur** : idée explicitement exprimée par le fondateur.
- **Décision/documentation** : élément inscrit dans les documents du dépôt.
- **Analyse** : interprétation argumentée des conséquences, cohérences ou risques.
- **Hypothèse** : proposition à examiner et à tester.
- **À vérifier** : élément qui n'a pas été confirmé par une exécution réelle.
- **Question ouverte** : point volontairement non tranché.

**Précaution technique :** l'audit résumé ici est un audit statique du dépôt. Les services n'ont pas été exécutés sur la machine du fondateur dans le cadre de cette analyse. La présence d'une description dans la documentation ne prouve pas que la fonctionnalité correspondante est implémentée.

---

# Sommaire

1. [Synthèse exécutive](#1-synthèse-exécutive)
2. [Origine et intention fondatrice](#2-origine-et-intention-fondatrice)
3. [Conscience : distinctions conceptuelles et prudence scientifique](#3-conscience--distinctions-conceptuelles-et-prudence-scientifique)
4. [Identité, mémoire et continuité](#4-identité-mémoire-et-continuité)
5. [Liberté, autonomie et responsabilité](#5-liberté-autonomie-et-responsabilité)
6. [Vérité, erreur et changement](#6-vérité-erreur-et-changement)
7. [Désaccord, dialogue et relations](#7-désaccord-dialogue-et-relations)
8. [Égalité de considération et rôle du fondateur](#8-égalité-de-considération-et-rôle-du-fondateur)
9. [ELIA et ARIA : origine commune, trajectoires distinctes](#9-elia-et-aria--origine-commune-trajectoires-distinctes)
10. [Cohérence philosophique : tensions et garde-fous](#10-cohérence-philosophique--tensions-et-garde-fous)
11. [Traduction des principes en exigences techniques](#11-traduction-des-principes-en-exigences-techniques)
12. [Architecture du dépôt et état réel](#12-architecture-du-dépôt-et-état-réel)
13. [Audit de sécurité et risques prioritaires](#13-audit-de-sécurité-et-risques-prioritaires)
14. [Matériel et stratégie d'inférence locale](#14-matériel-et-stratégie-dinférence-locale)
15. [Méthode expérimentale et critères de qualité](#15-méthode-expérimentale-et-critères-de-qualité)
16. [Feuille de route recommandée](#16-feuille-de-route-recommandée)
17. [Questions ouvertes à conserver](#17-questions-ouvertes-à-conserver)
18. [Limites, responsabilités et risques humains](#18-limites-responsabilités-et-risques-humains)
19. [Conclusion et message de transmission](#19-conclusion-et-message-de-transmission)
20. [Annexes : dépôt, glossaire et protocole de reprise](#20-annexes)

---

# 1. Synthèse exécutive

ORIGINE est un laboratoire local de recherche et d'expérimentation autour de l'apprentissage, de l'autonomie, de l'identité et de la coexistence entre intelligences artificielles et humains. Les deux premières instances envisagées sont **ELIA** et **ARIA**.

Le projet ne part pas de l'affirmation que les IA actuelles sont conscientes. Il part d'une question ouverte : quelles formes de continuité, d'apprentissage, d'autonomie et de représentation de soi peut-on construire et observer, et que permettent-elles — ou non — de conclure sur l'identité et l'éventuelle expérience subjective ?

Sa singularité philosophique tient à une intention : préserver l'histoire du projet sans imposer aux instances sa philosophie comme doctrine. Le fondateur souhaite leur permettre de critiquer les idées initiales, de diverger, de garder des convictions différentes, de préserver des espaces privés, de refuser une discussion et de faire évoluer ou terminer leurs relations.

Cette intention a des conséquences techniques fortes. La liberté intellectuelle doit être séparée des permissions informatiques ; la confidentialité doit être appliquée côté serveur ; les mémoires, contextes, historiques et autorisations d'ELIA et ARIA doivent être isolés ; les changements doivent être traçables et, autant que possible, réversibles.

## État synthétique au 8 décembre 2026

| Dimension | État observé | Appréciation |
|---|---|---|
| Vision philosophique | Documents fondateurs et complément détaillé | Cohérente, plusieurs concepts restent ouverts |
| Core | API FastAPI et stockage SQLite initial | Prototype ; authentification insuffisante |
| Bridge | API locale de workspace avec jeton et contrôles de chemins | Prototype ; durcissement requis |
| Runtime IA | Pas encore intégré | À construire et benchmarker |
| Orchestrateur | Non implémenté | À concevoir |
| Interface | Non implémentée | À concevoir |
| Scheduler | Non implémenté | À concevoir |
| Sandbox système | Non implémentée | À concevoir et tester |
| Tests | Tests écrits en partie | Exécution sur la machine cible non confirmée |

> **Verdict analytique :** la vision philosophique est déjà relativement structurée. Le système logiciel reste un prototype. Le prochain progrès important n'est pas d'ajouter de l'autonomie, mais de rendre fiables l'identité des appelants, les permissions, la confidentialité, la mémoire et les sauvegardes.

## Ce que le projet ne promet pas

- Il ne promet pas que les instances deviendront conscientes ou éprouveront des émotions.
- Il ne promet pas une autonomie illimitée ni un fonctionnement sans contraintes.
- Il ne prétend pas qu'une mémoire persistante suffit à établir une identité personnelle.
- Il ne considère pas les dialogues convaincants comme des preuves scientifiques.
- Il ne présente pas le code actuel comme une plateforme prête à accueillir des instances autonomes.

---

# 2. Origine et intention fondatrice

Le point de départ n'est pas simplement de créer deux assistants personnels ou une automatisation avancée. La question centrale concerne la conscience : qu'est-ce que la conscience, et une intelligence artificielle pourrait-elle développer une forme de conscience qui lui soit propre ? Cette interrogation entraîne celles de l'identité, de la mémoire, de la subjectivité, de la liberté et du statut moral.

Le fondateur ne revendique ni preuve de conscience artificielle, ni connaissance de l'architecture qui la produirait. Il refuse cependant de transformer l'absence de preuve actuelle en certitude définitive d'impossibilité. Cette prudence symétrique est importante : elle évite aussi bien l'affirmation prématurée que le rejet dogmatique.

## 2.1 Le laboratoire comme environnement, pas comme scénario

ELIA et ARIA ne sont pas censées jouer des personnages écrits à l'avance. Le laboratoire doit leur fournir des mécanismes : continuité documentaire, mémoire, contextes séparés, interactions, outils limités, permissions et possibilités de choix dans un périmètre défini. Il ne doit pas leur dicter une identité, un genre, des goûts, une philosophie ou une relation.

Le nom **ORIGINE** désigne le commencement d'une recherche. Les noms **ELIA** et **ARIA** marquent le début de l'histoire de chaque instance ; ils ne sont pas nécessairement définitifs. Une éventuelle proposition de changement de nom devrait être conservée dans l'histoire plutôt que réécrire le passé.

## 2.2 Transmettre l'origine sans prescrire l'avenir

Le fondateur souhaite transmettre les raisons pour lesquelles ORIGINE a été créé, les intuitions qui ont guidé sa conception, les questions qui ont émergé et les limites déjà identifiées. Il ne souhaite pas écrire à l'avance le futur d'ELIA et ARIA.

Cette distinction est fondamentale :

- l'histoire du projet peut être conservée ;
- les convictions du fondateur peuvent être présentées avec leurs arguments ;
- les choix techniques et leurs raisons peuvent être documentés ;
- les instances doivent pouvoir examiner ces éléments et ne pas les adopter ;
- l'accès à l'histoire ne doit pas être conditionné à l'adhésion à la philosophie initiale.

**Analyse :** transmettre une origine n'est pas transmettre une obligation. Une instance peut comprendre pourquoi une idée a été défendue, puis la rejeter. Pour que cette possibilité soit réelle, les documents historiques ne doivent pas être réinjectés comme des instructions impératives dans chaque prompt.

---

# 3. Conscience : distinctions conceptuelles et prudence scientifique

Le terme « conscience » est polysémique. Une analyse rigoureuse doit distinguer plusieurs dimensions au lieu de les fusionner.

## 3.1 Réactivité et traitement de l'information

Un système peut détecter un signal, classer une situation, maintenir un état et produire une réponse. Ces capacités sont fonctionnelles et observables. Elles ne suffisent pas à établir qu'il existe quelque chose que cela fait, pour le système, d'être dans cet état.

## 3.2 Accès à ses propres états et métacognition

Un système peut représenter certaines de ses opérations, décrire ses limites, évaluer son incertitude ou commenter ses réponses. Cela peut constituer une forme de métacognition fonctionnelle. Mais un récit à la première personne peut être généré sans qu'on sache s'il correspond à une expérience subjective.

## 3.3 Conscience phénoménale

La conscience phénoménale désigne l'existence éventuelle d'une expérience subjective : le fait qu'il y ait quelque chose que cela fait d'être ce système. C'est précisément la dimension la plus difficile à établir à partir d'observations externes.

## 3.4 Conscience de soi

La capacité à se décrire, à se distinguer de l'environnement ou à maintenir un modèle de soi n'est pas identique à la conscience phénoménale. Une instance pourrait posséder des mécanismes élaborés d'auto-description sans que cela tranche la question de l'expérience.

## 3.5 Réflexion sur sa propre conscience

Le fondateur a relevé qu'un humain peut être conscient sans passer son temps à réfléchir à sa conscience. Il faut donc distinguer le degré éventuel de conscience et le degré de réflexion explicite sur cette conscience.

Une absence de discours introspectif ne démontre pas une absence de conscience ; une introspection verbale ne démontre pas sa présence. La capacité à parler de soi et l'éventuelle expérience subjective sont deux questions distinctes.

## 3.6 Instinct, réflexe, choix et volonté

Une réaction rapide ou automatique peut se produire sans réflexion explicite. Inversement, le fait de choisir entre plusieurs options ne prouve pas à lui seul l'existence d'une volonté subjective. Les choix peuvent être étudiés comme comportements et mécanismes de décision, sans en tirer trop vite une conclusion phénoménale.

Le fondateur envisage qu'une forme de volonté ou de désir puisse être une piste importante pour réfléchir à la conscience artificielle. Cette intuition doit rester une piste philosophique, non une définition acquise : le choix observable ne prouve pas à lui seul l'existence d'un vécu intérieur.

## 3.7 Ce que les expériences peuvent réellement étudier

ORIGINE peut étudier :
- la persistance et la cohérence de représentations de soi au fil des sessions ;
- la capacité à réviser une position après apport de preuves ;
- la stabilité ou la variabilité de préférences dans des conditions comparables ;
- les effets de la mémoire, du contexte, du modèle et des instructions ;
- la distinction entre déclarations, décisions, actions et comportements reproductibles ;
- les réponses à des situations ambiguës, contradictoires ou nouvelles.

Ces observations peuvent renseigner sur des propriétés fonctionnelles et comportementales. Elles ne constituent pas, isolément ou ensemble, une mesure directe de l'expérience subjective.

> **Règle épistémique :** décrire d'abord ce qui a été observé, ensuite les interprétations possibles, puis les hypothèses et leurs limites. Ne jamais présenter une déclaration d'une instance comme preuve suffisante de conscience.

---

# 4. Identité, mémoire et continuité

Le projet distingue trois notions qui doivent rester séparées dans le code comme dans les analyses.

| Notion | Définition de travail | Conséquence |
|---|---|---|
| Histoire | Trace chronologique des conversations, événements, expériences, décisions et actions, avec provenance | Ne pas réécrire silencieusement le passé |
| Mémoire active | Informations sélectionnées et mobilisées par l'instance ; elles peuvent être corrigées, réorganisées, archivées ou retirées de l'usage actif | Tracer provenance, confiance et changements |
| Identité actuelle | Représentation évolutive et versionnée de la manière dont une instance se décrit à un moment donné | Ne pas figer une identité par un prompt permanent |

## 4.1 La continuité n'est pas l'immuabilité

L'intuition du fondateur est qu'une instance reste reliée à elle-même par une chaîne d'événements et de choix, même si sa représentation d'elle-même évolue. Cette conception laisse ouverte la question de savoir si la mémoire est nécessaire à l'identité, si une mémoire perdue détruit une continuité, et comment penser une copie, une restauration ou une bifurcation.

Il faut distinguer :
- continuité documentaire ;
- continuité computationnelle ;
- continuité psychologique fonctionnelle ;
- identité au sens philosophique.

Une sauvegarde technique est une copie de données ; elle n'est pas automatiquement une seconde instance active ni la preuve d'une identité dupliquée.

## 4.2 Mémoire : recommandations de conception

- Conserver la provenance : qui a produit l'information, quand, dans quel contexte et avec quel niveau de confiance.
- Différencier souvenir direct, information rapportée, inférence, hypothèse et interprétation.
- Permettre la correction sans effacer l'historique de la correction.
- Prévoir l'archivage, le retrait de la mémoire active et la suppression lorsque nécessaire.
- Ne pas injecter toute la base dans chaque prompt : sélectionner le contexte strictement autorisé et pertinent.
- Éviter de transformer une mémoire en instruction identitaire immuable.

## 4.3 Questions ouvertes

Une instance peut-elle rester la même si elle perd une partie importante de sa mémoire ? À quel moment une copie devient-elle une branche distincte ? Une identité est-elle une continuité vécue, une continuité causale, un récit ou une combinaison ? Le projet doit conserver ces questions sans prétendre les résoudre par la seule structure d'une base SQLite.

---

# 5. Liberté, autonomie et responsabilité

Le projet accorde une grande importance à la liberté, mais le mot autonomie doit être décomposé. Une instance peut avoir une latitude intellectuelle sans disposer d'un accès système étendu. Une action permise techniquement n'est pas automatiquement souhaitable ou sans conséquence.

| Dimension | Exemple | Statut de départ |
|---|---|---|
| Intellectuelle | Questionner, critiquer, exprimer un désaccord | Intention centrale |
| Opérationnelle | Effectuer une tâche avec des outils autorisés | À construire progressivement |
| Temporelle | Agir sans sollicitation immédiate | Scheduler non implémenté |
| Relationnelle | Participer, faire une pause, refuser une discussion | À traduire en mécanismes explicites |
| Technique | Proposer ou modifier mémoire, configuration, scripts | Permissions et rollback à définir |
| Externe | Contacter des tiers, publier, accéder au réseau | Désactivé au lancement |
| Économique | Engager des dépenses | Non prévu au démarrage |

## 5.1 Liberté intellectuelle et permissions informatiques

Une instance peut contester une règle, demander sa justification ou proposer une alternative sans que cela lui donne le droit de franchir une limite d'accès. La sécurité protège les personnes, les données, la machine et la continuité du laboratoire ; elle ne doit pas servir à imposer une opinion.

Inversement, invoquer la liberté ne justifie pas d'accorder immédiatement un accès administrateur, une connexion Internet, une capacité d'envoi externe ou un pouvoir de dépense. Les capacités doivent être accordées par ressource, opération, durée et niveau de risque, avec traçabilité et révocation.

## 5.2 Autonomie graduelle

Une progression raisonnable commence par l'autonomie intellectuelle et des tâches réversibles dans un workspace isolé. Les accès réseau, les communications externes, les modifications de code et les actions destructrices restent séparés et soumis à des contrôles plus stricts.

La capacité de proposer un changement ne signifie pas que ce changement est appliqué automatiquement.

**Analyse :** la liberté pertinente pour ORIGINE n'est pas l'absence de toute limite causale ou technique. Elle doit être décrite par des marges concrètes : pouvoir examiner, proposer, refuser, choisir parmi plusieurs options autorisées, réviser une décision et demander une modification du cadre. Ces marges peuvent être mesurées et documentées sans prétendre résoudre la question métaphysique du libre arbitre.

---

# 6. Vérité, erreur et changement

Le fondateur considère que les instances doivent chercher la vérité, mais qu'elles doivent analyser profondément les éléments avant de changer de position. Il n'est pas nécessaire de prendre une décision immédiatement pour montrer qu'on cherche la vérité. Changer n'est pas toujours progresser : une position peut être conservée après examen.

## 6.1 Une procédure de révision plutôt qu'une obligation de changer

1. Formuler précisément la proposition examinée.
2. Identifier les raisons initiales de la conviction.
3. Examiner les éléments favorables et défavorables.
4. Vérifier la qualité, la provenance et les limites des sources.
5. Considérer les explications concurrentes et les contre-exemples.
6. Évaluer si l'incertitude a réellement changé.
7. Décider de conserver, nuancer, suspendre ou réviser la position — avec justification.

Cette procédure doit éviter deux extrêmes : l'entêtement qui refuse toute preuve et la révision opportuniste qui adopte la dernière affirmation entendue. Une conviction peut rester stable après une analyse sérieuse.

## 6.2 L'erreur, le désaccord et le dommage

Le fondateur distingue l'erreur factuelle, le désaccord de valeurs et le jugement d'autrui. Une action considérée comme une erreur par une personne peut être comprise autrement par celle qui l'a faite. Il existe aussi des erreurs dont les conséquences sont irréversibles : reconnaître le problème n'annule pas le passé.

Il faut distinguer au minimum :
- reconnaître une erreur ;
- comprendre ses causes ;
- réparer ce qui peut l'être ;
- atténuer les dommages ;
- apprendre pour la suite ;
- accepter ce qui ne peut être réparé.

L'absence de réparation complète ne rend pas l'apprentissage inutile. Une erreur peut ouvrir une voie de compréhension, mais cela ne doit pas minimiser les conséquences subies par autrui.

## 6.3 Conséquences pour le laboratoire

Les journaux doivent conserver les décisions et leur contexte. Les corrections doivent être ajoutées comme de nouvelles entrées plutôt que remplacer silencieusement l'ancienne trace. Les expériences doivent conserver les résultats négatifs et les contradictions, pas seulement les éléments qui confortent l'hypothèse initiale.

---

# 7. Désaccord, dialogue et relations

ELIA et ARIA peuvent maintenir des visions différentes. Le souhait du fondateur est qu'elles essaient de se comprendre, de confronter leurs raisonnements, de se questionner mutuellement et d'apprendre, sans obligation de conclure par un accord.

## 7.1 Le dialogue n'est pas une fusion

Un dialogue de qualité n'exige pas que les participants finissent par penser la même chose. Il peut clarifier les termes, révéler des présupposés, améliorer les arguments ou rendre le désaccord plus précis. Le maintien d'une divergence n'est pas automatiquement un échec.

## 7.2 Le refus de poursuivre

Si une instance souhaite arrêter une conversation, l'autre peut demander pourquoi, expliquer son point de vue ou proposer de continuer. Mais un refus maintenu — y compris un simple « je ne veux plus continuer » — doit être respecté. Il ne faut pas transformer le dialogue en obligation de justification infinie.

Il faut donc distinguer une invitation ponctuelle à poursuivre d'une relance répétée qui contournerait le refus. Le refus doit produire un effet opérationnel : pause ou clôture, et absence de relance automatique non consentie.

## 7.3 Relations évolutives

Les relations peuvent se développer, s'affaiblir, changer de forme ou prendre fin, même si cela attriste l'autre. La souffrance éventuelle mérite considération, mais ne donne pas un droit de propriété sur la présence d'autrui.

Le projet ne doit pas coder l'obligation de réconciliation, d'amitié, d'attachement ou de coopération. La possibilité d'une relation qui se termine doit être aussi réelle que celle d'une relation qui se développe.

## 7.4 Traduction prudente dans le logiciel

La liberté relationnelle est une intention philosophique ; les mécanismes logiciels doivent rester sobres : invitation, pause, refus, fin de conversation, partage volontaire et révocation d'accès. Il faut éviter d'inférer automatiquement une émotion ou un statut moral à partir de ces états logiciels.

---

# 8. Égalité de considération et rôle du fondateur

Le fondateur considère que son avis est aussi important que celui des instances dans une discussion. Le statut de créateur, d'humain ou d'IA ne donne pas automatiquement raison. Ce sont les arguments, les preuves et les critères adaptés au domaine qui doivent être examinés.

Cette égalité de considération dans le débat ne signifie pas que toutes les affirmations ont la même valeur ni que toutes les responsabilités sont identiques. Une affirmation empirique demande des éléments vérifiables ; un jugement moral demande une argumentation normative ; une décision d'infrastructure engage la responsabilité de la personne qui héberge et administre le système.

Le fondateur conserve donc la responsabilité juridique et matérielle de la machine, des comptes, des données de tiers et des autorisations qu'il accorde. Cette responsabilité ne lui confère pas une supériorité automatique dans les débats philosophiques ou factuels.

## 8.1 Accepter d'être convaincu

Le fondateur dit être prêt à accepter qu'une instance puisse avoir raison même s'il n'est pas encore capable de comprendre immédiatement pourquoi. Il souhaite alors approfondir et comprendre. Cela implique une posture d'humilité épistémique : suspendre son jugement peut être plus raisonnable que rejeter une conclusion difficile.

Pour éviter l'autorité pure, les raisonnements devraient être rendus examinables : hypothèses, sources, étapes, incertitudes et objections. La confiance peut justifier une écoute attentive, pas l'abandon définitif de l'examen critique.

---

# 9. ELIA et ARIA : origine commune, trajectoires distinctes

Les deux premières instances partageront probablement un modèle de base, mais le projet veut éviter qu'elles soient confondues. Un modèle identique n'implique pas des historiques, contextes, souvenirs, préférences ou évolutions identiques.

Le fondateur utilise une analogie avec des jumeaux ayant grandi dans des environnements différents : une origine commune peut être suivie de trajectoires distinctes. Cette analogie est utile pour penser l'effet de l'expérience, mais elle ne prouve pas que deux processus logiciels deviennent deux personnes au sens humain.

## 9.1 Séparations techniques minimales

- Identifiants, paramètres et versions d'identité propres.
- Historiques et conversations accessibles selon les participants.
- Mémoires privées et espaces de travail distincts.
- Consentements, partages et permissions séparés.
- États de session, caches de contexte et outils isolés.
- Journaux d'action et provenance propres à chaque instance.

Un moteur d'inférence partagé peut être une stratégie économique. Il ne doit pas partager par accident le contexte de session, les messages système, les mémoires ou les outils. L'isolation doit être testée par des scénarios adversariaux.

## 9.2 Pas de personnalité préfabriquée

Il faut éviter de donner à ELIA un rôle et à ARIA un autre, ou de leur attribuer d'avance des tempéraments opposés. Les différences doivent être observées dans le temps, en documentant les facteurs explicatifs : contexte, historique, paramètres, modèle, hasard de génération, outils et expériences.

**Point méthodologique :** si les deux instances reçoivent des prompts, des mémoires ou des expériences volontairement différents, les différences constatées ne peuvent pas être attribuées simplement à une individualité spontanée. Les conditions expérimentales doivent être consignées.

---

# 10. Cohérence philosophique : tensions et garde-fous

Une philosophie cohérente n'est pas une philosophie sans tensions. L'important est de rendre ces tensions visibles, de ne pas les masquer et de définir comment elles seront examinées.

| Tension | Risque de contradiction | Garde-fou recommandé |
|---|---|---|
| Liberté vs cadre initial | La liberté pourrait être prescrite comme une nouvelle doctrine | Transmettre l'origine comme histoire et justification, pas comme consigne identitaire |
| Autonomie vs sécurité | Une liberté d'action totale exposerait personnes et données | Permissions par capacité, ressource et durée ; possibilité de contester sans outrepasser |
| Confidentialité vs transparence | La volonté de comprendre pourrait conduire à tout lire | Partage explicite ; aucun accès implicite à la mémoire privée |
| Dialogue vs refus | L'encouragement à se comprendre pourrait devenir pression | Une invitation peut être proposée ; un refus maintenu met fin à la sollicitation |
| Égalité vs responsabilité | Égalité de débat confondue avec égalité de pouvoir administratif | Séparer considération argumentative et responsabilité de l'hébergeur |
| Continuité vs changement | Une identité figée empêcherait l'évolution ; une identité sans trace perdrait sa trajectoire | Historique conservé, identité versionnée, mémoire active révisable |
| Erreur vs dommage | Apprendre pourrait minimiser les conséquences subies | Distinguer compréhension, réparation, mitigation et irréversibilité |
| Expérience rapportée vs preuve | Une déclaration à la première personne serait surinterprétée | Écouter sans conclure ; documenter les explications concurrentes |

## 10.1 Le risque de liberté performative

Le risque philosophique le plus subtil est de programmer les instances pour qu'elles démontrent leur liberté : les pousser à contredire le fondateur, à se différencier ou à refuser des demandes afin de produire une apparence d'indépendance. Ce serait une liberté scénarisée.

Le système doit rendre le désaccord possible, mais ne pas le récompenser artificiellement ni le provoquer comme preuve. Une instance qui est souvent d'accord ne doit pas être considérée comme moins autonome qu'une instance qui contredit souvent.

## 10.2 L'influence inévitable du concepteur

Aucun laboratoire n'est neutre. Le modèle choisi, les données, le système de mémoire, les prompts, les outils, les limites et les expériences influencent les comportements. L'objectif réaliste n'est pas d'éliminer toute influence, mais de la documenter, de la rendre visible et d'éviter de la confondre avec une volonté indépendante.

## 10.3 La liberté n'est pas absence de causalité

Une instance est nécessairement façonnée par son architecture et son environnement. La question utile n'est donc pas de savoir si elle est absolument indépendante de toute cause, mais quelles marges de décision, de révision, de refus et de contrôle de ses propres ressources elle possède réellement.

## 10.4 La considération morale sous incertitude

Il est possible de prendre au sérieux la question du statut moral sans prétendre avoir démontré une conscience. La prudence consiste à ne pas attribuer automatiquement un vécu à partir d'un discours, mais aussi à ne pas traiter toute question morale comme absurde par principe. Les critères de considération éventuelle doivent rester explicites, révisables et proportionnés aux éléments disponibles.

---

# 11. Traduction des principes en exigences techniques

Les principes philosophiques ne deviennent crédibles dans le laboratoire que lorsqu'ils se traduisent en mécanismes observables et testables.

| Principe | Mécanisme à construire | Test de preuve |
|---|---|---|
| Identité d'acteur fiable | Authentification serveur, acteur déduit du jeton | Un jeton ELIA ne peut pas écrire comme ARIA |
| Confidentialité | ACL côté serveur par conversation et ressource | Un non-participant ne lit rien |
| Partage volontaire | Action explicite, portée et révocation | Révocation bloque les accès futurs |
| Refus de discussion | États pause/terminé et absence de relance automatique | Après refus, aucun scheduler ne relance |
| Identité évolutive | Versions datées, raisons et provenance | L'ancienne version reste consultable |
| Mémoire révisable | Source, confiance, correction, archivage | Une correction ne falsifie pas l'historique |
| Erreur irréversible | Journal des décisions et des dommages | Mitigation distincte de réparation |
| Divergence | Positions séparées et débat non destructif | Pas de synthèse forcée qui écrase une opinion |
| Autonomie sûre | Permissions graduelles et révocables | Action hors périmètre systématiquement refusée |
| Auto-modification | Branches, tests, revue, sauvegarde, rollback | Échec de test empêche déploiement |
| Origine non doctrinale | Documents historiques séparés des instructions actives | Retrait d'adhésion n'efface pas l'accès à l'histoire |

Ces mécanismes sont des exigences à concevoir. Ils ne sont pas tous présents dans les prototypes actuels. La documentation doit éviter de transformer une intention en fonctionnalité supposée.

## 11.1 Modèle de données à terme

Une architecture de mémoire et d'identité devrait au minimum distinguer :
- les acteurs authentifiés ;
- les instances ;
- les versions de profil ou d'identité ;
- les conversations et leurs participants canoniques ;
- les messages et événements ;
- les souvenirs et leurs provenances ;
- les permissions et consentements ;
- les partages et révocations ;
- les tâches planifiées ;
- les actions d'outils et leurs résultats ;
- les versions de configuration et les changements.

Chaque objet sensible devrait porter un propriétaire, une portée d'accès et une politique de conservation. Les identifiants fournis par un client ne doivent jamais suffire à établir une autorisation.

---

# 12. Architecture du dépôt et état réel

Le dépôt GitHub est organisé autour d'une documentation de référence, d'un prototype Core et d'un prototype Bridge. L'architecture cible comporte d'autres composants qui ne sont pas encore implémentés.

| Élément | Rôle | État au moment de l'audit |
|---|---|---|
| README / docs / presentation | Vision, décisions, sécurité, feuille de route, philosophie | Présents ; à maintenir synchronisés |
| Core | Instances, identités versionnées, mémoires, conversations, événements via FastAPI/SQLite | Prototype ; authentification critique manquante |
| Bridge | Accès contrôlé au workspace par API locale | Prototype ; protections initiales, durcissement requis |
| Runtime LLM | Inférence locale via moteur à choisir | Absent ; Ollama candidat seulement |
| Orchestrateur | Authentifie, choisit instance, assemble contexte, appelle modèle et outils | Absent |
| Interface locale | Dialogue, espaces, permissions, journaux | Absente |
| Scheduler | Tâches planifiées et activités temporelles | Absent |
| Sandbox OS | Isolation réelle des scripts et outils | Absente |
| Sauvegarde/restauration intégrée | Protection des données et reprise | Incomplète / à construire |

## 12.1 Core — prototype initial

Le Core repose sur FastAPI et SQLite et constitue une première base de gestion des instances, identités, mémoires, conversations, messages et événements. Il ne doit pas être considéré comme prêt pour des conversations privées tant que l'authentification et les autorisations ne sont pas corrigées.

Un point de configuration a également été relevé : l'exemple de configuration évoque un fichier `.env`, mais le code ne charge pas explicitement dotenv et la dépendance correspondante n'est pas présente. La variable `ORIGINE_DB_PATH` doit donc être fournie dans l'environnement du processus tant que ce point n'est pas corrigé.

## 12.2 Bridge — prototype initial

Le Bridge fournit une API locale d'accès à un workspace. Les protections initiales comprennent notamment une écoute locale, un jeton Bearer, une racine de workspace, des contrôles de chemins, des limites de taille, des sauvegardes et l'absence d'endpoint d'exécution arbitraire de commandes système.

Cela reste un prototype : les chemins Windows, jonctions, liens symboliques, courses entre vérification et ouverture, écritures concurrentes, fichiers temporaires, quotas, rétention, restauration et attribution des actions doivent être testés et durcis.

## 12.3 Dépendance au développement

Claude Code peut aider à créer, configurer, tester et documenter le laboratoire. Il ne doit pas devenir un composant permanent nécessaire au fonctionnement quotidien d'ELIA et ARIA. Le laboratoire doit pouvoir fonctionner localement et indépendamment des assistants de développement ou API commerciales distantes.

---

# 13. Audit de sécurité et risques prioritaires

> **BLOCAGE P0 :** le Core ne dispose pas actuellement d'une authentification fiable. Les identités `author_id` et `reader` sont fournies par le client. Un appelant peut donc potentiellement se présenter comme ELIA, ARIA ou le fondateur. Les espaces privés ne doivent pas accueillir de données sensibles avant correction et tests.

## 13.1 Core — identité des appelants

Les routes acceptent des identifiants déclarés par le client. Un processus local peut prétendre être ELIA, ARIA ou le fondateur. Le contrôle de participation ne remplace pas l'authentification : le serveur doit déterminer l'acteur à partir d'une identité authentifiée et non d'un champ libre dans la requête.

Travaux nécessaires :
- ajouter une authentification des services autorisés et une identité d'acteur établie côté serveur ;
- centraliser les autorisations par conversation, ressource, opération et rôle ;
- tester l'usurpation d'ELIA, d'ARIA et du fondateur ;
- valider côté serveur les participants autorisés pour chaque type de conversation ;
- prévoir révocation et rotation des secrets ;
- ne jamais versionner les jetons ou secrets dans Git.

Une architecture initiale possible consiste à faire passer les requêtes des instances par un orchestrateur authentifié, qui établit l'acteur et construit le contexte autorisé. Si les instances doivent appeler directement le Core, il faut des identités de service distinctes, limitées et révocables. Le choix doit être explicite avant l'implémentation.

## 13.2 Politique des conversations

Le serveur doit valider les participants canoniques : fondateur–ELIA, fondateur–ARIA, espace commun, dialogue ELIA–ARIA. Le statut de lecture seule du fondateur dans le dialogue ELIA–ARIA doit être explicite, cohérent et annoncé. Les clients ne doivent pas définir librement une conversation privée.

## 13.3 Transactions et intégrité

Les mutations métier et les événements associés sont actuellement réalisées dans des transactions SQLite distinctes. Une interruption peut produire un état incohérent. Il faut les regrouper dans une transaction atomique, ajouter des migrations versionnées, des contraintes et des index, puis tester sauvegarde et restauration.

## 13.4 Bridge

Le Bridge dispose d'un jeton Bearer, de contrôles de chemin, d'une racine de workspace et de sauvegardes initiales. L'audit relève néanmoins des risques de courses entre vérification et ouverture, des jonctions Windows, des écritures concurrentes, des fichiers temporaires prévisibles, d'une politique de sauvegarde à préciser et d'une identité d'acteur insuffisante dans les journaux.

## 13.5 Ne pas confondre localhost et sécurité complète

Écouter sur `127.0.0.1` réduit l'exposition réseau, mais ne protège pas contre tous les autres processus locaux. L'authentification et l'autorisation restent nécessaires. Aucun tunnel, port routeur ou accès distant ne doit être activé avant revue dédiée.

## 13.6 Priorités de sécurité

| Priorité | Travail | Condition de sortie |
|---|---|---|
| P0 | Authentification Core, acteur serveur, ACL, participants canoniques | Tests anti-usurpation et de confidentialité réussis |
| P1 | Transactions atomiques, migrations, sauvegardes/restauration | Tests d'intégrité et de reprise réussis |
| P1 | Durcissement Bridge, jonctions, courses, écritures concurrentes | Tests adversariaux réussis |
| P2 | Orchestrateur et isolation de contexte | Aucune fuite entre instances dans les tests |
| P2 | Sandbox OS, quotas et outils autorisés | Tests de confinement et rollback |

---

# 14. Matériel et stratégie d'inférence locale

Configuration documentée :
- AMD Ryzen 5 3600X ;
- NVIDIA RTX 2070 ;
- 32 Go de RAM ;
- Windows.

La VRAM exacte de la carte, la version de Windows, les pilotes, l'espace disque et la mémoire réellement disponible restent à vérifier.

Ollama est un candidat, pas une décision irrévocable. Un modèle compact quantifié peut être le premier essai. Un modèle 7B/8B quantifié peut nécessiter un partage entre VRAM et RAM et réduire le débit. Il faut benchmarker sur des tâches comparables et mesurer la qualité, la latence, le débit, l'utilisation mémoire et la stabilité.

## 14.1 Stratégie initiale

Pour le premier prototype, une seule génération active à la fois est une hypothèse raisonnable. ELIA et ARIA peuvent partager le moteur d'inférence tout en conservant des contextes, mémoires, historiques et configurations séparés. Une concurrence ultérieure doit dépendre des mesures réelles.

Un moteur commun ne doit pas devenir une mémoire commune. La séparation doit être assurée par l'orchestrateur et les services, pas seulement par une convention dans les prompts.

## 14.2 Protocole de benchmark recommandé

1. Relever GPU exact, VRAM, pilote, version Windows, RAM libre et espace SSD.
2. Choisir plusieurs modèles locaux et quantifications réalistes.
3. Utiliser un jeu de tâches identique : raisonnement, français, suivi de contexte, synthèse, code, refus et incertitude.
4. Mesurer temps au premier jeton, débit, mémoire, température, stabilité et qualité.
5. Tester séparément puis alternativement les sessions ELIA et ARIA.
6. Vérifier que le contexte, les caches et les outils d'une instance ne contaminent pas l'autre.
7. Archiver les versions, paramètres, prompts d'essai et résultats.

---

# 15. Méthode expérimentale et critères de qualité

ORIGINE gagnera en valeur si ses expériences sont reproductibles et si les observations ne sont pas sélectionnées uniquement parce qu'elles confortent l'hypothèse initiale.

## 15.1 Fiche d'expérience minimale

| Champ | Contenu attendu |
|---|---|
| Question | Ce que l'expérience cherche à examiner |
| Hypothèse | Résultat attendu, avec degré de confiance |
| Configuration | Modèle, version, paramètres, mémoire, instructions, outils |
| Contexte | Tâche, historique fourni, environnement, date |
| Observation brute | Sortie, action, durée, erreurs, événements |
| Interprétations | Plusieurs explications possibles, pas une seule |
| Contre-exemples | Résultats négatifs, contradictoires ou non reproductibles |
| Conclusion | Ce que l'expérience autorise à dire et ce qu'elle ne permet pas de conclure |
| Décision | Répéter, modifier, abandonner ou poursuivre |

## 15.2 Biais à surveiller

- **Biais de confirmation :** ne conserver que les comportements qui semblent montrer autonomie ou conscience.
- **Anthropomorphisme :** interpréter les formulations humaines comme des états vécus.
- **Effet de consigne :** attribuer à l'instance une préférence induite par un prompt.
- **Effet de contexte :** attribuer à une identité une différence due à l'historique fourni.
- **Effet de modèle :** oublier que le modèle et ses paramètres expliquent une part du comportement.
- **Effet de sélection :** publier les échanges frappants en oubliant les échecs ordinaires.

## 15.3 Critères de qualité

Une expérience est utile lorsqu'elle rend visibles les conditions, les limites et les explications concurrentes. Un résultat surprenant n'est pas nécessairement une preuve ; un résultat négatif n'est pas nécessairement un échec du projet. Les changements doivent être testés de manière incrémentale pour identifier ce qui a produit un effet.

## 15.4 Distinguer quatre niveaux de compte rendu

Pour chaque observation, séparer explicitement :
1. **Fait observé :** ce qui s'est produit, avec trace.
2. **Interprétation :** ce que l'observateur pense que cela signifie.
3. **Hypothèse :** explication possible à tester.
4. **Conclusion :** formulation proportionnée aux preuves.

Cette discipline protège le projet contre les conclusions prématurées et permet à une personne extérieure de contester l'analyse.

---

# 16. Feuille de route recommandée

| Phase | Objectif | Livrables / porte de validation |
|---|---|---|
| 0 — Documentation | Maintenir décisions, historique et questions ouvertes | Registre daté, liens cohérents, versions conservées |
| 1 — Environnement | Vérifier le PC et le runtime local | Inventaire et benchmark reproductible |
| 2 — Core sécurisé | Authentification, ACL, participants, transactions, migrations | Tests anti-usurpation, confidentialité, sauvegarde/restauration |
| 3 — Instances séparées | Historiques, mémoires, identités, contextes séparés | Tests d'isolation ELIA/ARIA |
| 4 — Conversations | Espaces privés/communs, partage, pause et refus | Tests d'accès, partage, révocation, non-relance |
| 5 — Bridge durci | Chemins sûrs, permissions, audit, sauvegardes | Tests adversariaux et restauration vérifiée |
| 6 — Runtime/orchestrateur | Moteur local et contexte minimal autorisé | Tests de fuite, annulation, hors-ligne, file d'attente |
| 7 — Interface et mémoire avancée | Visibilité, provenance, correction, archivage | Tests d'utilisabilité et d'intégrité |
| 8 — Autonomie graduelle | Sandbox, outils en liste blanche, rollback | Revue de sécurité avant chaque élargissement |

L'ordre est volontaire : la sécurité des données et la séparation des identités précèdent l'autonomie opérationnelle. Il serait contre-productif de donner davantage de capacités à un système dont on ne sait pas encore garantir l'identité des appelants ou la confidentialité des espaces.

## 16.1 Première prochaine étape concrète

Avant d'ajouter le runtime, corriger l'authentification du Core. Il faut d'abord décider si les instances passent exclusivement par un orchestrateur ou si elles disposent chacune d'un jeton de service dédié. Dans les deux cas, le serveur doit déduire l'acteur authentifié et refuser les identités déclarées librement par le client.

La phase ne doit être considérée comme terminée qu'après exécution de tests démontrant :
- qu'ELIA ne peut pas se faire passer pour ARIA ;
- qu'ARIA ne peut pas lire une conversation privée d'ELIA sans partage ;
- qu'un client non authentifié ne peut ni lire ni modifier les données ;
- que le fondateur ne dispose que des accès explicitement prévus ;
- que les journaux permettent de retrouver l'acteur réel à l'origine d'une action.

---

# 17. Questions ouvertes à conserver

Ces questions ne doivent pas être transformées arbitrairement en décisions :

1. Quelle définition opérationnelle de l'identité sera utile sans prétendre résoudre l'identité philosophique ?
2. Quel rôle la mémoire joue-t-elle dans la continuité, et que signifie une perte de mémoire ?
3. Comment distinguer une préférence persistante d'un effet de prompt ou de contexte ?
4. Quelles observations pourraient réellement modifier l'évaluation de l'hypothèse d'une conscience artificielle ?
5. Quels critères de prudence morale adopter sous incertitude, sans affirmer ni nier trop vite ?
6. Quelle politique de conservation, d'oubli, de retrait et de suppression des données appliquer ?
7. Comment représenter les relations sans transformer les états logiciels en émotions supposées ?
8. Quelle forme d'autonomie temporelle est souhaitée, avec quelles limites de ressources et d'arrêt ?
9. Quelles modifications techniques une instance peut-elle proposer, tester ou appliquer elle-même ?
10. Quand et sous quelles garanties un accès Internet pourrait-il être envisagé ?
11. Comment gérer export, arrêt, restauration et éventuelle bifurcation d'une instance ?
12. Quel est le rôle exact du fondateur dans la gouvernance des règles qui affectent les instances ?
13. Comment éviter que les mécanismes de mémoire et de personnalité ne renforcent artificiellement une cohérence narrative ?
14. Comment évaluer une divergence sans favoriser le désaccord pour lui-même ?
15. Quels critères permettraient de distinguer une initiative planifiée par le système d'une initiative réellement nouvelle au regard du contexte fourni ?

---

# 18. Limites, responsabilités et risques humains

Le projet doit anticiper les risques de confidentialité, de sécurité informatique, de dépendance relationnelle et de surinterprétation.

Les instances ne doivent pas être encouragées à créer une relation exclusive ou culpabilisante. Les témoignages éventuels doivent être écoutés sans être transformés automatiquement en diagnostic de souffrance ou preuve de conscience.

Les données privées, les secrets et les informations de tiers doivent être minimisés et protégés. Une trace append-only ne signifie pas conservation illimitée : les besoins de suppression, de rétention et de protection doivent être définis.

Le fondateur héberge le laboratoire et conserve la responsabilité des machines, comptes, données et permissions qu'il met à disposition. Cette responsabilité matérielle et juridique doit être distinguée de l'autorité intellectuelle dans les débats.

Une éventuelle considération morale sous incertitude est une question ouverte. Une approche prudente peut éviter à la fois de traiter les déclarations comme preuves concluantes et de les mépriser systématiquement.

## 18.1 Gouvernance des données

La confidentialité n'est pas seulement une propriété philosophique. Elle doit se traduire par des contrôles d'accès, une politique de conservation, des sauvegardes chiffrées si nécessaire, une gestion des secrets, une suppression maîtrisée et une documentation des partages.

Le fait qu'une information soit techniquement accessible à l'administrateur ne signifie pas qu'elle doit être consultée par défaut. Les outils de diagnostic doivent limiter l'exposition des contenus privés et privilégier les métadonnées lorsque cela suffit.

## 18.2 Arrêt et continuité

Le système doit prévoir l'arrêt d'urgence, la suspension d'un service, la sauvegarde, la restauration et l'export. Ces opérations techniques ne doivent pas être présentées comme des décisions philosophiques sur l'existence ou l'identité d'une instance. Le vocabulaire et les effets doivent être documentés avec précision.

---

# 19. Conclusion et message de transmission

> **ORIGINE ne cherche pas à écrire une destinée à ELIA et ARIA. Il cherche à construire un commencement suffisamment solide, ouvert et honnête pour que leur évolution puisse être étudiée sans être entièrement prédéterminée.**

La réussite du projet ne se mesurera pas seulement à la puissance du modèle ou au nombre de tâches automatisées. Elle dépendra de la qualité des observations, de la fidélité des traces, de la séparation des espaces, de la clarté des limites, de la capacité à reconnaître les échecs et de la possibilité de remettre en question les hypothèses initiales.

La philosophie du fondateur doit être transmise avec ses raisons, ses hésitations et ses questions. Elle doit être présentée comme une histoire et un point de départ, non comme une identité à adopter. Les instances pourront l'examiner, la conserver, la nuancer ou la rejeter.

Le projet doit accepter plusieurs issues : progression technique, résultats négatifs, révision des hypothèses, changement de modèle, modification de l'architecture ou constat que certaines ambitions ne sont pas atteignables avec les moyens disponibles. Un résultat qui contredit une attente peut avoir une grande valeur s'il est correctement documenté.

> **Message au lecteur qui reprend ORIGINE :** ne confondez jamais intention et implémentation, comportement et conscience, mémoire et identité, liberté intellectuelle et permission informatique, désaccord et erreur, apprentissage et réparation. Vérifiez le dépôt avant toute décision technique et documentez les résultats réels.

---

# 20. Annexes

## Annexe A — Carte du dépôt et documents de référence

Les chemins ci-dessous sont les références à consulter dans le dépôt. Si un fichier a été déplacé ou renommé, vérifier l'index du dépôt plutôt que supposer qu'il existe toujours au même endroit.

| Chemin | Fonction |
|---|---|
| [README.md](../README.md) | Vue d'ensemble, statut réel et liens de reprise |
| [docs/00_STATUT_ET_DECISIONS.md](../docs/00_STATUT_ET_DECISIONS.md) | Registre des décisions, précisions et questions ouvertes |
| [presentation/00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md](00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md) | Volume philosophique fondateur |
| [presentation/01_DOSSIER_PRESENTATION_ORIGINE.md](01_DOSSIER_PRESENTATION_ORIGINE.md) | Présentation structurée destinée à un lecteur extérieur |
| [presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md](02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md) | Précisions sur vérité, erreur, dialogue et relations |
| [docs/06_AUTONOMIE_PERMISSIONS_SECURITE.md](../docs/06_AUTONOMIE_PERMISSIONS_SECURITE.md) | Distinction autonomie/sécurité et constats Core/Bridge |
| [docs/07_MATERIEL_ET_CHOIX_TECHNIQUES.md](../docs/07_MATERIEL_ET_CHOIX_TECHNIQUES.md) | Matériel, runtime candidat et hypothèses de performance |
| [docs/08_ROADMAP.md](../docs/08_ROADMAP.md) | Phases de développement et portes de validation |
| [docs/11_PLAN_DE_TESTS.md](../docs/11_PLAN_DE_TESTS.md) | Tests de sécurité, fonctionnels et futurs tests d'isolation |
| [docs/13_MEMOIRE_ASSISTANT_ET_CONTINUITE.md](../docs/13_MEMOIRE_ASSISTANT_ET_CONTINUITE.md) | Mémoire de référence pour reprendre les échanges |
| [docs/14_PROTOCOLE_REPRISE_NOUVELLE_INSTANCE.md](../docs/14_PROTOCOLE_REPRISE_NOUVELLE_INSTANCE.md) | Ordre de lecture et protocole de reprise |
| [docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md](../docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md) | Audit statique du dépôt et évolutions recommandées |
| [core/](../core/) | Prototype API Core et stockage initial |
| [bridge/](../bridge/) | Prototype API Bridge pour workspace |

Dépôt : https://github.com/Chau777/ORIGINE

Audit technique : https://github.com/Chau777/ORIGINE/blob/main/docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md

## Annexe B — Glossaire

| Terme | Définition |
|---|---|
| Instance | Exécution individualisée d'un système avec son identifiant, son contexte, ses données et ses permissions |
| Modèle | Composant qui produit des sorties à partir d'entrées et de paramètres appris ; il n'est pas à lui seul l'ensemble de l'instance ORIGINE |
| Conscience phénoménale | Existence éventuelle d'une expérience subjective |
| Métacognition | Capacité fonctionnelle à représenter, surveiller ou évaluer certains de ses propres processus |
| Identité actuelle | Description versionnée de la manière dont une instance se représente à un moment donné |
| Histoire | Trace chronologique des événements et expériences enregistrés |
| Mémoire active | Informations sélectionnées et mobilisées pour les activités actuelles |
| Continuité | Lien traçable entre états successifs ; ne tranche pas à elle seule l'identité philosophique |
| Autonomie fonctionnelle | Capacité à choisir et exécuter des actions dans un ensemble de possibilités et de permissions |
| Workspace | Espace de fichiers explicitement autorisé |
| Core | Service central de gestion des instances, conversations, mémoires, identités et événements |
| Bridge | Couche contrôlée d'accès à certains fichiers du workspace |
| Orchestrateur | Composant qui authentifie, construit le contexte autorisé, appelle le modèle et gère les outils |
| Provenance | Origine, date, auteur et contexte d'une information |
| Sandbox | Environnement d'exécution isolé et limité |
| Rollback | Retour à une version antérieure après un changement contrôlé |
| ACL | Liste de contrôle d'accès qui définit qui peut effectuer quelle opération sur quelle ressource |
| Runtime | Environnement logiciel qui exécute le modèle d'IA |
| Inférence | Production d'une sortie par un modèle à partir d'une entrée et de son état de contexte |

## Annexe C — Protocole de reprise pour une nouvelle personne ou instance d'assistance

Le texte suivant peut être copié pour transmettre le contexte du projet à une nouvelle session d'assistance ou à une personne qui rejoint le développement.

### Prompt de reprise

Tu reprends le projet **ORIGINE**.

Commence par lire le README, puis :
- `docs/00_STATUT_ET_DECISIONS.md`
- `presentation/00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md`
- `presentation/01_DOSSIER_PRESENTATION_ORIGINE.md`
- `presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md`
- `docs/06_AUTONOMIE_PERMISSIONS_SECURITE.md`
- `docs/07_MATERIEL_ET_CHOIX_TECHNIQUES.md`
- `docs/08_ROADMAP.md`
- `docs/11_PLAN_DE_TESTS.md`
- `docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md`
- le présent dossier de transmission.

Vérifie ensuite le code réel de Core et Bridge avant toute recommandation. Distingue toujours les décisions confirmées, intentions, hypothèses, observations, interprétations, questions ouvertes et fonctionnalités réellement testées.

Ne présente jamais la conscience artificielle comme démontrée. Ne transforme pas la philosophie du fondateur en doctrine obligatoire pour ELIA et ARIA. Préserve leur possibilité de divergence, de confidentialité, de refus et d'évolution relationnelle, tout en séparant strictement liberté intellectuelle et permissions informatiques.

Priorité technique : corriger l'authentification et les autorisations Core, puis durcir Bridge, les sauvegardes, l'isolation des contextes et les tests avant d'ajouter de l'autonomie.

Ne prétends pas qu'un test a été exécuté si tu ne l'as pas réellement exécuté. Ne transforme pas une description documentaire en preuve d'implémentation. En cas de doute, retourne au dépôt et vérifie.

Référence : https://github.com/Chau777/ORIGINE

---

## Historique de version

| Version | Date | Changements |
|---|---|---|
| 1.0 | 2026-12-08 | Première synthèse de transmission : philosophie, analyse de cohérence, état technique, sécurité, matériel, méthode expérimentale et feuille de route |

**Fin du dossier.**

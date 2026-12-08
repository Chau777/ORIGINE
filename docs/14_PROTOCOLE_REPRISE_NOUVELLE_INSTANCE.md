# Protocole de reprise d'ORIGINE dans une nouvelle conversation

**Version :** 1.0  
**Date :** 8 décembre 2026

## 1. Principe

Le dépôt GitHub est la source documentaire de référence du projet. La mémoire interne d'un assistant est un confort supplémentaire, jamais la seule source de vérité.

Une nouvelle conversation doit pouvoir retrouver la vision, les intentions du fondateur, les principes philosophiques, les décisions confirmées, les propositions, les questions ouvertes, l'état technique, les raisons des choix et les prochaines étapes.

## 2. Documents à lire

Ordre recommandé :
1. README.md
2. docs/00_STATUT_ET_DECISIONS.md
3. presentation/00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md
4. presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md
5. presentation/01_DOSSIER_PRESENTATION_ORIGINE.md
6. docs/13_MEMOIRE_ASSISTANT_ET_CONTINUITE.md
7. ce protocole
8. docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md
9. les autres documents de docs/
10. core/README.md et bridge/README.md
11. le code et les tests réellement présents.

Si un fichier mentionné n'existe pas, le signaler. Ne pas prétendre l'avoir lu.

## 3. Contrôle de fraîcheur

Après lecture :
- vérifier la branche courante ;
- relever le dernier commit et sa date ;
- repérer les fichiers modifiés récemment ;
- comparer les informations de statut avec le code ;
- identifier les affirmations non vérifiées ;
- demander au fondateur s'il existe des décisions prises après le dernier commit.

Le dépôt réel prime sur les références anciennes de ce document.

## 4. Format de l'état de reprise

La nouvelle conversation doit produire :

### Vision comprise
Résumé bref de ce qu'est ORIGINE et de ce que le fondateur cherche à explorer.

### Décisions confirmées
Liste des choix explicitement acceptés.

### Questions ouvertes
Liste des points qui n'ont pas encore été tranchés.

### État technique vérifié
Pour chaque composant : présent, absent, testé, non testé, partiellement fonctionnel ou bloqué.

### Changements depuis la dernière reprise
Commits, fichiers et décisions nouvelles.

### Risques et précautions
Sécurité, données, permissions, sauvegardes, limites matérielles et incertitudes.

### Prochaine étape proposée
Une seule étape logique, concrète et vérifiable, avec sa raison.

## 5. Règles de vérité

- Un fichier présent n'est pas nécessairement fonctionnel.
- Un test écrit n'est pas un test exécuté.
- Un test exécuté n'est pas une preuve de sécurité complète.
- Une proposition de l'assistant n'est pas une décision du fondateur.
- Une idée évoquée n'est pas automatiquement une décision.
- Une mémoire résumée n'est pas une transcription intégrale.
- Une réponse convaincante ne prouve pas une conscience.
- Une connexion GitHub ne donne pas accès à l'ordinateur local.
- Une API documentée n'est pas nécessairement accessible à cette conversation.

## 6. Préserver la continuité sans figer le projet

Les mises à jour documentaires doivent être datées et versionnées. Les décisions modifiées doivent conserver leur ancienne trace. Les erreurs peuvent être corrigées, mais la correction ne doit pas effacer l'existence d'une erreur lorsque cette information est utile.

Conserver les désaccords et les incertitudes. Le protocole ne doit pas pousser une nouvelle conversation à défendre aveuglément les décisions passées : elle doit les comprendre, les vérifier et pouvoir signaler leurs limites.

## 7. Prompt prêt à copier

« Nous reprenons ORIGINE depuis le dépôt https://github.com/Chau777/ORIGINE.

Lis d'abord README.md, docs/00_STATUT_ET_DECISIONS.md, le volume philosophique fondateur dans presentation/00_QUESTION_FONDATRICE_CONSCIENCE_LIBERTE_IDENTITE.md, son complément presentation/02_APPROFONDISSEMENT_VERITE_ERREUR_DIALOGUE_RELATIONS.md, le dossier presentation/01_DOSSIER_PRESENTATION_ORIGINE.md, docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md, docs/13_MEMOIRE_ASSISTANT_ET_CONTINUITE.md et ce protocole. Ensuite, lis les autres documents pertinents, les README de Core et Bridge, puis vérifie le code réel.

Je veux que tu retrouves le contexte humain, la philosophie, les intentions, les décisions, les questions ouvertes et l'état technique. Ne repars pas de zéro. Ne transforme pas les propositions en décisions. Ne prétends pas avoir lu, testé ou modifié quelque chose si ce n'est pas vrai.

Fais un état de reprise avec : vision comprise, décisions confirmées, questions ouvertes, état technique vérifié, changements récents, risques et prochaine étape proposée. Puis attends ma validation avant d'entreprendre une réorientation importante du projet. »

## 8. Mise à jour à chaque session importante

1. Mettre à jour le statut.
2. Consigner les décisions confirmées.
3. Ajouter les nouvelles questions ouvertes.
4. Actualiser l'état technique.
5. Ajouter une entrée au journal des modifications.
6. Mettre à jour la mémoire de référence si le contexte durable a changé.
7. Vérifier que les liens et chemins cités existent.

La documentation doit être mise à jour dans le même changement que le code lorsqu'une modification technique change les capacités réelles du laboratoire.

## 9. Limite importante

Ce protocole transmet le contexte du projet, pas une conscience, une identité personnelle ou une continuité subjective d'un assistant à l'autre. Une nouvelle conversation peut reprendre les informations et la méthode de travail, mais elle ne devient pas pour autant l'assistant précédent.

La continuité recherchée est documentaire, opérationnelle et de collaboration.

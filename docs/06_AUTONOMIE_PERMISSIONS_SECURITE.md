# Autonomie, permissions et sécurité

L'autonomie intellectuelle et les permissions informatiques sont distinctes. Une instance peut défendre une idée sans obtenir de nouveaux accès système. Les accès sont accordés par ressource, opération et durée, avec possibilité de révocation.

## Démarrage prudent
- Environnement de laboratoire séparé du système personnel.
- Pas d'accès général au disque.
- Aucun mot de passe, cookie, clé privée ou jeton dans prompts, journaux ou dépôts.
- Internet désactivé pour les instances au lancement.
- Pas d'exécution de commandes arbitraires via l'API Bridge.
- Quotas CPU, RAM, GPU, stockage et temps à définir après mesure.
- Sauvegarde avant toute modification importante.

| Ressource | Proposition initiale | Statut |
|---|---|---|
| Workspace ORIGINE | lecture/écriture contrôlée | périmètre à confirmer |
| Fichiers personnels | aucun accès implicite | sélection explicite requise |
| Secrets et identifiants | interdit | règle de sécurité |
| Internet | désactivé au lancement | évolution à décider |
| Installation logicielle | laboratoire seulement | à confirmer |
| Python | sandbox isolée | paramètres à tester |
| Commandes système hôte | non | toute extension à examiner |
| Envoi à des tiers | désactivé par défaut | règles ouvertes |
| Dépenses | aucun budget initial | règles ouvertes |

Distinguer édition de mémoire, configuration, scripts/outils, et modification des poids d'un modèle par fine-tuning. Les changements de code passent par sauvegarde, environnement de test, tests automatisés, revue et retour arrière possible.

Les opérations à risque élevé ou critique (exposition réseau, données personnelles, commandes hôte, communication externe, dépenses) exigent une autorisation explicite jusqu'à décision documentée.

## 9. Constats issus de l'audit statique du 8 décembre 2026

Le rapport détaillé se trouve dans [docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md](15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md).

### Blocage avant données privées
Core ne dispose actuellement d'aucune authentification. Les routes de messages acceptent author_id et reader depuis la requête : un client local peut donc usurper l'identité déclarée d'une instance ou du fondateur. Le contrôle de participation ne remplace pas l'authentification. Ajouter une identité établie côté serveur et des autorisations centralisées avant d'utiliser les conversations privées.

La création de conversation doit également vérifier côté serveur que les participants correspondent au type demandé, notamment pour l'espace ELIA–ARIA et la lecture seule du fondateur.

### Renforcement Bridge
Le jeton Bearer unique, les contrôles de chemins et les sauvegardes constituent un premier niveau, pas une garantie suffisante. Durcir les contrôles contre les courses sur le système de fichiers, les écritures concurrentes, les jonctions Windows, la gestion des sauvegardes, les permissions par opération et l'identité de l'acteur dans les journaux. Ne pas exposer le service à distance avant revue dédiée.

### Principe
L'autonomie intellectuelle et les permissions système restent séparées. La confidentialité promise par ORIGINE doit être appliquée par le serveur, et non reposer sur le fait que les instances se déclarent honnêtes ou respectueuses.

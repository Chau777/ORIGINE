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
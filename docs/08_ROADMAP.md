# Feuille de route ORIGINE

## Phase 0 — Documentation
Consolider les fondations, questions ouvertes et documents historiques avec provenance. Sortie : documentation cohérente.

## Phase 1 — Environnement
Relever les caractéristiques exactes de la machine, installer Python dans un environnement dédié, tester le runtime et des modèles locaux, mesurer les performances. Sortie : benchmark reproductible.

## Phase 2 — Noyau logiciel
Backend et stockage SQLite ; instances, conversations, messages, événements et mémoires ; tests et sauvegardes ; aucun accès Internet des instances.

## Phase 3 — Deux instances
Espaces ELIA et ARIA séparés ; histoire append-only et mémoire de travail ; versions d'identité ; tests des frontières de confidentialité.

## Phase 4 — Conversations
Espaces privés et partagés ; contrôle d'accès par conversation ; journal des messages et partages explicites ; interface de participation du fondateur.

## Phase 5 — Bridge
Tester l'API locale ; valider chemins, authentification, sauvegardes et audit ; connecter un client compatible ; étudier le tunnel distant après revue de sécurité.

## Phase 6 — Autonomie graduelle
Python sandboxé ; installation confinée au laboratoire ; modifications par branche, tests et rollback ; recherche scientifique contrôlée ; évaluer les permissions une par une.
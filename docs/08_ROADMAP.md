# Feuille de route ORIGINE

## Phase 0 — Documentation
Consolider les fondations, questions ouvertes et documents historiques avec provenance. Sortie : documentation cohérente.

## Phase 1 — Environnement
Relever les caractéristiques exactes de la machine, installer Python dans un environnement dédié, tester le runtime et des modèles locaux, mesurer les performances. Sortie : benchmark reproductible.

## Phase 2 — Noyau logiciel sécurisé
Backend et stockage SQLite ; authentification des acteurs ; autorisations serveur ; participants canoniques ; transactions atomiques entre données et événements ; migrations versionnées ; instances, conversations, messages et mémoires ; tests de confidentialité et sauvegardes/restauration ; aucun accès Internet des instances.

## Phase 3 — Deux instances
Espaces ELIA et ARIA séparés ; histoire append-only et mémoire de travail ; versions d'identité ; tests des frontières de confidentialité.

## Phase 4 — Conversations
Espaces privés et partagés ; contrôle d'accès par conversation vérifié côté serveur ; identité non usurpable ; partage explicite et révocation ; gestion des pauses et refus ; journal des messages et provenance ; interface de participation du fondateur.

## Phase 5 — Bridge
Durcir les contrôles de chemins contre les courses et les jonctions Windows ; gérer les écritures concurrentes ; sauvegardes hors workspace avec quotas, rétention et restauration testée ; audit avec identité d'acteur ; connecter un client compatible ; aucune exposition distante avant revue de sécurité.

## Phase 6 — Autonomie graduelle
Python sandboxé ; installation confinée au laboratoire ; modifications par branche, tests et rollback ; recherche scientifique contrôlée ; évaluer les permissions une par une.

## Phase 7 — Runtime et orchestration
Sélectionner un modèle après benchmark reproductible ; intégrer le runtime local ; construire un orchestrateur qui assemble uniquement le contexte autorisé ; isoler les sessions et mémoires ELIA/ARIA ; file d'attente et annulation ; vérifier l'absence de fuite de contexte.

## Phase 8 — Interface et mémoire avancée
Créer l'interface locale ; afficher les espaces, droits, partages et états de conversation ; gestion de provenance, confiance, corrections, archivage et retrait de mémoire active ; mécanismes de refus et de pause sans relance automatique.

## Portes de validation
Aucune étape ne doit être déclarée terminée uniquement parce que son code existe. Chaque phase exige des tests exécutés, résultats consignés, procédure de sauvegarde/restauration vérifiée et limites connues documentées. Le rapport [Audit technique](15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md) détaille les blocages actuels.

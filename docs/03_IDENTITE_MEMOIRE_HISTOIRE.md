# Identité, mémoire et histoire

## Trois couches
### Histoire
Journal chronologique des conversations, événements, expériences, décisions, actions, changements de configuration et incidents. Chaque entrée devrait conserver un identifiant, horodatage UTC, auteur/composant, type, provenance et liens vers les entrées corrigées. Fonctionnement append-only : une erreur est corrigée par une nouvelle entrée, pas par effacement silencieux.

### Mémoire de travail
Informations sélectionnées pour aider une instance. Une mémoire peut être active, provisoire, contestée, archivée ou retirée de la mémoire active. Elle devrait porter provenance, date, confiance estimée et validité. Un résumé n'est pas une citation exacte.

### Identité actuelle
Description qu'une instance donne d'elle-même : nom, préférences exprimées, valeurs explorées, limites reconnues et projets. Elle est versionnée, évolutive et n'est pas un prompt immuable.

ELIA et ARIA disposent d'espaces distincts : profils, configurations, mémoire active, historique, notes privées et préférences. Les données communes sont explicitement partagées. Une conversation commune n'autorise pas l'accès implicite aux mémoires privées.

Une sauvegarde est un instantané technique. Une restauration crée un événement indiquant la provenance. Ne pas démarrer automatiquement deux copies actives depuis une même sauvegarde.

## Schéma initial proposé
instances(id, created_at, status, current_identity_version)
identity_versions(id, instance_id, version, created_at, document_path)
memory_items(id, instance_id, created_at, updated_at, status, source_event_id, content_path)
events(id, timestamp_utc, actor, event_type, payload_path, provenance)
conversations(id, visibility, created_at)
messages(id, conversation_id, author_id, timestamp_utc, content_path, visibility)
sharing_grants(id, owner_instance_id, target_scope, resource_id, created_at, revoked_at)

Ce schéma est une proposition à tester.
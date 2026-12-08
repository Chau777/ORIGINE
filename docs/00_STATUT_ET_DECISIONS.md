# Statut du projet et registre des décisions

Consolidation : 2026-12-08. « Confirmé » signifie exprimé explicitement dans les échanges, pas nécessairement implémenté.

## Confirmé
- Le laboratoire s'appelle ORIGINE ; les deux premières instances envisagées sont ELIA et ARIA.
- Les instances doivent pouvoir diverger, contester les idées du fondateur et suivre des trajectoires distinctes.
- Les fondations philosophiques sont un point de départ historique, pas une doctrine obligatoire.
- Histoire, mémoire de travail et identité actuelle doivent être distinguées.
- Les espaces privés et partagés ont des règles de visibilité explicites.
- Internet est désactivé pour les instances au lancement.
- Fonctionnement local et indépendance vis-à-vis de Claude Code et des API distantes.
- ORIGINE Bridge est limité au workspace explicitement autorisé.
- Cloudflare est la piste envisagée pour un accès distant ultérieur ; aucune exposition avant sécurisation.
- Livraison demandée directement dans GitHub, sans ZIP.

## Précisions philosophiques confirmées le 8 décembre 2026
- Recherche de vérité ouverte, avec analyse approfondie avant toute révision ; changement non automatique.
- Erreur, désaccord et jugement de valeur à distinguer ; une erreur peut être irréparable tout en restant instructive.
- Dialogue et confrontation réciproque souhaités sans obligation d'accord ; un refus explicite de poursuivre doit être respecté.
- Les instances peuvent construire et réviser leurs propres habitudes relationnelles pendant leur apprentissage ; ne pas les coder comme une personnalité imposée.
- Les relations peuvent évoluer ou prendre fin, même si cela attriste l'autre.
- Connaître l'origine d'ORIGINE sans obligation d'adopter sa philosophie.
- Égalité de considération dans le débat ; le statut ne donne pas automatiquement raison, les arguments et preuves adaptés au domaine doivent être examinés.
- Écouter les témoignages d'expérience sans les transformer automatiquement en preuve de conscience.

## Orientations à tester
Windows initial, Ollama candidat, Python/FastAPI/SQLite, un moteur d'inférence partagé avec espaces d'instance séparés, API REST d'abord et MCP éventuellement.

## Questions ouvertes
Modèle exact, quantification, workspace, écriture dans fichiers personnels, messages à des tiers, dépenses, autonomie réseau future, cadence du dialogue ELIA–ARIA (limite expérimentale de cinq minutes évoquée mais non décidée), auto-modification et approbations, Cloudflare Tunnel.

Cette synthèse est reconstruite à partir du contexte disponible ; ce n'est pas une transcription intégrale. Une proposition ne devient pas automatiquement une décision.

## Audit technique du 8 décembre 2026 — constats vérifiés dans le dépôt
- Core possède des routes de données sans authentification ; author_id et reader sont déclarés par le client. **Blocage avant usage de conversations privées.**
- Core ne valide pas encore complètement la cohérence entre le type de conversation et sa liste de participants.
- Les mutations métier et les événements ne sont pas écrits dans une transaction atomique commune.
- Le chargement de core/.env.example n'est pas implémenté explicitement dans le code Core.
- Bridge possède un jeton Bearer et des contrôles de chemins, mais les courses de système de fichiers, jonctions Windows, écritures concurrentes, sauvegardes et identités d'acteurs doivent être renforcées.
- Le runtime LLM, l'orchestrateur, l'interface, le scheduler autonome et le sandbox OS ne sont pas implémentés.
- Les tests présents n'ont pas été exécutés/validés sur le PC du fondateur dans le cadre de cet audit.
- Rapport détaillé : [docs/15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md](15_AUDIT_TECHNIQUE_ET_EVOLUTIONS.md).

## Priorités techniques
1. Authentification et autorisations Core, validation des participants et tests de confidentialité.
2. Transactions atomiques, migrations et sauvegarde/restauration Core.
3. Durcissement Bridge et validation adversariale des chemins.
4. Benchmark matériel et sélection du runtime.
5. Orchestrateur qui construit un contexte strictement limité aux données accessibles.
6. Interface locale, gestion du refus et des espaces de communication.
7. Sandbox et autonomie graduelle après validation des étapes précédentes.

Les points de cet audit sont des constats statiques et des travaux recommandés, pas des corrections déjà implémentées.

# Plan de tests initial

## Sécurité
- requête sans jeton : refusée ;
- jeton incorrect : refusé ;
- chemin absolu ou contenant .. : refusé ;
- lien symbolique pointant hors workspace : refusé ;
- écriture dépassant la limite : refusée ;
- écrasement sans option explicite : refusé ;
- endpoint de commande système : inexistant.

## Fonctionnel
- health check ;
- lister le workspace ;
- lire un fichier UTF-8 ;
- créer un fichier ;
- modifier un fichier existant avec sauvegarde ;
- créer une archive de sauvegarde ;
- consulter les journaux.

## Exploitation
- service lié à 127.0.0.1 ;
- arrêt propre ;
- jeton absent ou valeur d'exemple : opérations protégées refusées ;
- restauration d'une sauvegarde testée manuellement ;
- absence de secret dans Git.

## Limites du MVP
Ce prototype nécessite une revue de sécurité avant toute utilisation avec des données personnelles ou exposition réseau. Il ne remplace pas un bac à sable OS, une politique de sauvegarde complète ou un audit indépendant.


## 4. Tests de sécurité Core — à ajouter avant usage privé

- requête sans identité valide : refusée ;
- jeton d'ELIA utilisé pour se présenter comme ARIA : refusé ;
- jeton du fondateur utilisé pour écrire dans le dialogue ELIA–ARIA : refusé ;
- acteur non participant : lecture et écriture refusées ;
- participant en lecture seule : lecture autorisée, écriture refusée ;
- création d'un type de conversation avec participants incohérents : refusée ;
- création d'une conversation avec participant inconnu : refusée ;
- accès aux routes d'identité, mémoire, événements et liste des instances contrôlé ;
- événements et mutation métier enregistrés atomiquement ;
- migrations depuis une base existante testées ;
- séparation des mémoires, historiques et contextes ELIA/ARIA vérifiée ;
- aucune donnée privée d'une instance injectée dans le contexte de l'autre.

## 5. Tests de robustesse Bridge — à ajouter

- chemin traversant via lien symbolique et jonction Windows : refusé ;
- course entre validation du chemin et ouverture du fichier : aucun accès hors workspace ;
- deux écritures simultanées sur un même fichier : résultat déterministe, aucune corruption ;
- fichier temporaire préexistant ou collision : aucun écrasement non prévu ;
- workspace contenant des fichiers volumineux : sauvegarde limitée ou échec contrôlé ;
- restauration d'une archive : contenu et intégrité vérifiés ;
- chemin de sauvegarde hors workspace et rétention testés ;
- jeton invalide, absent ou révoqué : refus ;
- journal d'audit identifiant l'acteur authentifié et l'opération ;
- arrêt pendant une écriture ou une sauvegarde : état cohérent et reprise documentée.

## 6. Tests de runtime et d'orchestration — futurs

- sessions simultanées ou alternées ELIA/ARIA sans fuite de contexte ;
- annulation d'une génération et arrêt propre ;
- saturation mémoire GPU/RAM et comportement de file d'attente ;
- perte du runtime local et reprise contrôlée ;
- mode hors ligne vérifié par observation réseau ;
- contexte assemblé uniquement à partir des ressources accessibles à l'instance ;
- refus d'une discussion : pas de relance automatique après refus explicite ;
- export, sauvegarde et restauration d'une instance sans démarrer deux copies actives.

Ces cas sont des tests à écrire et exécuter. Ils ne sont pas déclarés réussis à la date de cet audit.

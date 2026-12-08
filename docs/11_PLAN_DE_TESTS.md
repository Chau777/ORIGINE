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

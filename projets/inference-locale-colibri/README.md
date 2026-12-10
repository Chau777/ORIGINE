# Inférence locale avec Colibrì

Cette section du dépôt documente l'étude d'intégration de [Colibrì](https://github.com/JustVugg/colibri) comme moteur d'inférence local optionnel pour ORIGINE.

## Document de référence

- [Cahier des charges complet et protocole de clarification pour Claude Code (Markdown)](CAHIER_DES_CHARGES_COLIBRI_ORIGINE.md)
- [Version texte simple à transmettre](CAHIER_DES_CHARGES_COLIBRI_ORIGINE.txt)

## Statut

**Cadrage uniquement — aucune intégration Colibrì n'est implémentée à ce stade.**

Le cahier des charges demande explicitement à Claude Code de commencer par une analyse du dépôt et des capacités réelles de Colibrì, puis de poser les questions nécessaires au fondateur. Il lui interdit de commencer à coder, installer des composants ou télécharger des modèles avant une autorisation explicite.

## Périmètre

- évaluer Colibrì sur le PC fixe ORIGINE (Ryzen 5 3600X, RTX 2070, 32 Go RAM, SSD NVMe, MSI B450 Tomahawk) ;
- vérifier les caractéristiques matérielles encore inconnues ;
- comparer les modèles et les performances sur des mesures reproductibles ;
- définir un adaptateur indépendant du runtime ;
- préserver la séparation des identités, mémoires, historiques et permissions d'ELIA, ARIA et des futures instances ;
- garder la possibilité d'utiliser un autre moteur local.

## Principe

Le moteur d'inférence ne constitue pas l'identité d'une instance et ne gère pas sa mémoire ou ses permissions. ORIGINE reste responsable de l'orchestration, du contexte et de la sécurité.

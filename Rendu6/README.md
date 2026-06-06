# Adaptation du modèle relationnel vers un modèle NoSQL

## Objectif

L'objectif de cette seconde phase du projet est d'adapter la base de données relationnelle conçue lors de la première partie du semestre vers un modèle non relationnel orienté document. Le modèle retenu est inspiré du fonctionnement de MongoDB et repose sur l'utilisation de collections et de documents imbriqués.

Cette adaptation vise à réduire le nombre de jointures nécessaires à l'exécution des requêtes les plus fréquentes et à regrouper dans un même document les données qui sont généralement consultées ensemble.

---

# Principes de modélisation retenus

## Conservation des entités principales

Les entités suivantes ont été conservées sous forme de collections indépendantes :

* Projet
* Membre
* Contributeur
* ONG
* Incubateur_partenaire

Ces entités possèdent une existence propre dans le système et peuvent être partagées ou référencées par plusieurs documents.

Par exemple :

* un même incubateur peut soutenir plusieurs projets ;
* une même ONG peut être associée à plusieurs projets ;
* un même membre peut participer à plusieurs projets ;
* un même contributeur peut financer plusieurs projets.

Le maintien de ces entités sous forme de collections évite les duplications excessives de données.

---

# Suppression des spécialisations de Projet

Dans le modèle relationnel, les projets étaient représentés par trois sous-classes :

* Technologique
* Artistique
* Social

Dans un modèle orienté document, la création de plusieurs collections ou sous-classes pour représenter ces variantes n'est pas nécessaire.

Nous avons donc remplacé cet héritage par un attribut :

* type_projet

dont les valeurs possibles sont :

* technologique
* artistique
* social

Les attributs spécifiques ont été intégrés directement dans le document Projet :

* type_innovation
* medium_principal
* region_cible

Des contraintes garantissent que seuls les champs correspondant au type choisi doivent être renseignés.

Cette solution réduit le nombre de structures à maintenir et correspond davantage à la philosophie des bases documentaires.

---

# Suppression des spécialisations de Contrepartie

Dans le modèle relationnel, les contreparties étaient spécialisées en :

* Numerique
* Physique

Nous avons remplacé cet héritage par un attribut :

* type

dont les valeurs possibles sont :

* numerique
* physique

Les attributs propres à chaque type sont conservés dans le document Contrepartie :

Pour les contreparties numériques :

* format
* taille

Pour les contreparties physiques :

* poids
* frais
* transporteur_nom
* transporteur_delai

Cette approche simplifie la structure des données tout en conservant les informations nécessaires.

---

# Intégration des rôles dans les projets

Dans le modèle relationnel, l'association entre un projet et un membre était matérialisée par une classe Role.

Dans le modèle NoSQL, cette information est stockée directement dans le document Projet sous la forme d'un sous-document :

RoleProjet

contenant :

* membre_id
* role

Le rôle d'un membre n'ayant de sens que dans le contexte d'un projet donné, il est plus cohérent de l'embarquer directement dans le document Projet.

Cette solution permet également de récupérer l'ensemble de l'équipe d'un projet sans effectuer de jointure supplémentaire.

---

# Intégration des contributions dans les projets

Dans le modèle relationnel, les contributions étaient stockées dans une table indépendante.

Dans le modèle NoSQL, les contributions deviennent des sous-documents embarqués dans Projet.

Chaque contribution contient :

* contributeur_id
* montant
* date
* contrepartie_id

Ce choix permet de consulter directement depuis un projet :

* le nombre de contributions ;
* le montant total collecté ;
* l'historique des financements ;
* les contreparties associées.

Les données les plus fréquemment consultées sont ainsi regroupées dans un même document.

---

# Intégration des évaluations dans les projets

Les évaluations sont également devenues des sous-documents du projet.

Chaque évaluation contient :

* contributeur_id
* description
* note
* date

Une évaluation n'existe que pour un projet donné et n'est généralement consultée qu'en lien avec celui-ci.

Son intégration dans le document Projet permet donc de limiter les recherches dans plusieurs collections.

---

# Suppression de l'entité Transporteur

Dans le modèle relationnel, une entité Transporteur était utilisée pour gérer l'expédition des contreparties physiques.

Après analyse, nous avons considéré que les informations relatives à un transporteur ne possédaient pas d'existence propre dans notre application et étaient uniquement utilisées lors de l'expédition d'une contrepartie physique.

Nous avons donc supprimé cette collection et intégré directement les informations suivantes dans la contrepartie :

* transporteur_nom
* transporteur_delai

Cette solution réduit encore le nombre de références et simplifie la consultation des données.

---

# Utilisation des références

Certaines informations restent stockées dans des collections indépendantes et sont référencées depuis les projets.

C'est notamment le cas de :

* Membre
* Contributeur
* ONG
* Incubateur_partenaire

Ces données sont susceptibles d'être partagées entre plusieurs projets et doivent donc être centralisées.

Les références sont réalisées au moyen des identifiants ObjectId.

---

# Avantages du modèle obtenu

Cette nouvelle modélisation présente plusieurs avantages :

* réduction du nombre de collections ;
* diminution du nombre de jointures nécessaires ;
* meilleure cohérence avec le modèle documentaire MongoDB ;
* accès plus rapide aux données d'un projet ;
* regroupement dans un même document des informations consultées simultanément ;
* simplification des requêtes applicatives.

Le document Projet constitue désormais le centre du modèle de données et contient directement les informations relatives à son équipe, ses contributions, ses évaluations et ses contreparties.

Cette organisation est particulièrement adaptée aux usages de la plateforme de financement participatif étudiée dans ce projet.

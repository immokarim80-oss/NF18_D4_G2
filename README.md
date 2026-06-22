# NF18_D4_G2

Les Bases de données (tuxa) sont présentes sur le compte nf18p090


Tous les Attributs sont NON NULL par défaut

On essaye d'avoir le moins de répétitions de noms d'attributs entre les classes.

Exemple: La classe d'énumeration membre_role et la classe role 

(L'intérêt d'avoir fait une classe d'énumeration avec (chef de projet, développeur, designer, community manager) est d'interdire d'autres éventuels rôles)

Les dates sont de type 'YYYY-MM-DD' et les heures sont de type 'hh:mm:ss'

---

## Projet

* On considère que le titre est une clé primaire car chaque projet à un titre différent

* Un projet est obligatoirement soit un projet Technologique, un projet Artistique ou un projet Social. Ce sont ses classes filles. Projet est donc une classe abstraite

* L'objectif financier est un réel positif exprimé en euros

* L'incubateur partenaire est optionnel, un projet peut avoir 0 ou 1 incubateur partenaire

* Un incubateur peut être partenaire de 1 à plusieurs projets

* Un projet est porté par 1 ou plusieurs membres d'équipe

* Un projet peut posséder 0 à plusieurs contributeurs

* Un projet peut être évalué par 0 ou plusieurs contributeurs

* Pour limiter le nombre de contraintes, on a choisi une modélisation par référence au lieu de classe mère à cause de l'association N:M entre Social et ONG

## Membre

* Chaque membre d'un projet à obligatoirement un rôle unique parmi {chef de projet, développeur, designer, community manager} dans un projet, mais peut avoir des rôles différents selon le projet

* La date de naissance d'un membre doit être dans le passé par rapport à la date actuelle

* Un membre d'équipe peut participer à plusieurs projets

## Membre_role

* Membre_role est une classe d'énumeration

* La valeur est une parmi {chef de projet, développeur, designer, community manager}

## Incubateur_partenaire

* L'année de création d'un Incubateur_partenaire est de type int et non de type Date

* L'année de création d'un incubateur ne doit pas être dans le futur par rapport à la date actuelle

* Le budget d'accompagnement d'un incubateur est un réel positif

* On considère qu'il n'y a pas d'incubateur partenaire créer avant 1800

## Projet Technologique

* Classe fille de la classe Projet

* La clé primaire de Projet Technologique doit également être une clé primaire dans la classe Projet

## Projet Artistique

* Classe fille de la classe Projet

* La clé primaire de Projet Artistique doit également être une clé primaire dans la classe Projet

## Projet Social

* Classe fille de la classe Projet

* La clé primaire de Projet Social doit également être une clé primaire dans la classe Projet

* Un Projet Social peut-être soutenu par une ONG (ou plusieurs), donc c'est une possibilité et non une obligation

## ONG

* Le numéro d'enregistrement de l'ONG est unique, elle est la clé primaire de la classe

* Une ONG soutient 0 à plusieurs Projets Sociaux

## Contributeur

* Le pseudo du contributeur est unique. Il s'agit de la clé primaire de la classe

* L'adresse mail du contributeur est également unique. Il s'agit d'une clé candidate

* La date de naissance du contributeur doit être dans le passé par rapport à la date actuelle

* Un contributeur peut contribuer à 0 ou plusieurs projets

* Un contributeur peut contribuer plusieurs fois au même projet

* Un contributeur peut évaluer 0 à plusieurs projets

* Les aides financières des contributeurs pour un projet précis se retrouvent depuis la classe Contribution. Il n'y a pas de lien direct pour signifier les dons entre Projet et Contributeur.

## Contribution

* La relation en N:M entre Projet et Contributeur nous amène à créer cette classe d'association reliant ces 2 classes

* La date de la contribution doit être dans le passé par rapport à la date actuelle

* La clé primaire de Contribution ne doit pas contenir seulement les clés étrangères de Contributeur et Projet car on peut contribuer plusieurs fois au même projet. C'est pour cela que la date est une clé locale.

* L'attribut date est de type Datetime pour pouvoir distinguer deux contributions faites le même jour par le même contributeur sur le même projet

* Le montant de la contribution est un réel positif non nul

* Une contribution peut inclure 0 ou 1 contrepartie

* Une contribution n'existe pas sans projet, on ajoute donc une composition de Contribution vers Projet

## Contrepartie

* Une contrepartie est obligatoirement soit une contrepartie numérique ou une contrepartie physique. Ce sont ses classes filles. Contrepartie est donc une classe abstraite. 

* Une contrepartie peut être demandée dans 0 ou plusieurs contributions

* On représente Contrepartie par référence dans le relationnel car il y a une relation entre Contribution et Contrepartie qui complexifie la référence par classe fille

* On utilise une clé artificielle car la classe Contrepartie ne possède aucun attribut propre.
 
## Contrepartie numérique

* Classe fille de la classe Contrepartie

* La taille du fichier est un réel positif

* La taille du fichier est en Mo

## Contrepartie physique

* Classe fille de la classe Contrepartie

* Le poids estimé est un réel positif

* Les frais de livraison est un réel positif

* Une contrepartie physique est expédiée par un unique transporteur partenaire

## Transporteur

* On considère que le nom du transporteur est une clé primaire car les entreprises de livraison ont des noms différents

* Le délai de livraison moyen est un entier positif

* Le délai de livraison moyen est en jours

* Un transporteur peut expédier 1 à plusieurs Contreparties physiques

## Evaluation

* La date de l'évaluation doit être dans le passé par rapport à la date actuelle

* La note de l'évaluation est un entier entre 1 et 5

* On n'autorise qu'un seul avis par utilisateur pour un projet donné. La clé primaire de Evaluation est donc composée des clés étrangères des classes Projet et Contributeur

* L'avis textuel est représenté par l'attribut Description

* Seuls les contributeurs ayant contribué au projet peuvent évaluer le projet

## Travaille_sur

* La relation en N:M entre Projet et Membre nous amène à créer cette classe reliant ces 2 classes

* La clé primaire sera composée des clés étrangères des classes Membre et Projet

## Soutenu_par

* La relation en N:M entre ONG et Projet Social nous amène à créer cette classe reliant ces 2 classes

* La clé primaire sera composée des clés étrangères des classes ONG et Projet Social

## Personne

* On ajoute la classe mère Personne pour éviter la redondance avec les attributs de Membre et Contributeur

* On représente Personne par ses classes filles dans le relationnel car c'est une classe Abstract et que l'héritage est exclusif

## Role

* On crée la classe d'association Role entre Membre et Projet car un membre peut avoir différents rôles selon le projet

* La clé primaire de Role est composée des clés primaires de Membre et Projet


---

Utilisation de l'IA :

| rendu  | oui/non | prompt |
| ------ | ------  | -----  |
| README |   non   |        |
|   UML  |   non   |        |
|   MLD  |   non   |        |
|   SQL  |   non   |        |
| Python |   oui   |        |


Prompt 1:

"Adapte mon projet Python existant pour créer uniquement un fichier main.py, qui sera le point d’entrée de l’application en ligne de commande.

Je ne veux pas recréer les tables, car elles existent déjà dans ma base de données. Je ne veux pas non plus créer de classes.

Mon projet possède déjà une base de données et des fichiers/fonctions pour interagir avec la base, par exemple : connexion à la base de données, INSERT, SELECT, UPDATE, DELETE, affichage des données.

Objectif : Créer un main.py simple, clair et organisé, avec un menu principal permettant de choisir un rôle au démarrage :

1 - Utilisateur
2 - Admin
3 - Quitter

Pour le menu Utilisateur, proposer Consulter les données, Ajouter des données et Retour

Pour le menu Admin, proposer INSERT, UPDATE, DELETE, SELECT, Afficher toutes les données et Retour. L’Admin doit avoir accès aux opérations CRUD.

Ne pas créer les tables dans main.py et ne pas ajouter d’option “Créer les tables”. Réutiliser les fonctions déjà existantes du projet autant que possible. Adapter uniquement ce qui est nécessaire et garder un code simple, clair et adapté à un niveau étudiant."

Prompt 2:

"Fais un README pour mon projet Python"


Contribution des membres :

| rendu  | Ibrahim | Karim  | Vivian |
| ------ | ------  | -----  | -----  |
| README |   80%   |    10%  |    10%  |
|   UML  |    2%   |   50%  |   48%  |
|   MLD  |   34%   |   34%  |   32%  |
|   SQL  |   32%   |   38%  |   30%  |
| Python |   16%   |   35%  |   49%  |
| NoSQL |   33%   |   33%  |   34%  |


# Pourcentage du projet: 100%


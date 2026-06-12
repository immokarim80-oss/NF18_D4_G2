# Projet NF18 — Application de gestion de base de données

Application en ligne de commande (CLI) Python permettant d'interagir avec la base de données PostgreSQL du projet NF18.

---

## Prérequis

- Python 3.8 ou supérieur
- Accès au réseau UTC (ou VPN si hors campus)
- Les bibliothèques Python suivantes :

```bash
pip install psycopg2-binary python-dotenv
```

---

## Structure du projet

```
Project/
├── .env               # Variables d'environnement (connexion BDD) — ne pas versionner
├── main.py            # Point d'entrée et menus de l'application
└── db/
    ├── server.py          # Connexion à la base de données (psycopg2 + dotenv)
    ├── utils.py           # Utilitaires partagés (liste des tables, clés primaires, colonnes)
    ├── create.py          # Création des tables
    ├── insert.py          # Insertion des données (démo + dynamique + contributions/contreparties)
    ├── select_table.py    # Requêtes SELECT (fixes + dynamiques)
    ├── update_record.py   # Modification des données (UPDATE)
    ├── delete.py          # Suppression de lignes ou de toutes les tables
    └── afficher_donnees.py# Affichage complet de la base
```

---

## Configuration du fichier `.env`

Le fichier `.env` contient les identifiants de connexion à la base de données PostgreSQL hébergée sur les serveurs de l'UTC. **Il ne doit jamais être partagé publiquement ni commité sur Git.**

Créez un fichier `.env` à la racine du projet avec le contenu suivant :

```env
DB_NAME=dbnf18pXXX
USER_DB=nf18pXXX
HOST=tuxa.sme.utc
PORT=5432
PWD_DB=votre_mot_de_passe
```

### Détail des variables

| Variable  | Description                                      | Exemple           |
|-----------|--------------------------------------------------|-------------------|
| `DB_NAME` | Nom de la base de données PostgreSQL             | `dbnf18pXXX`      |
| `USER_DB` | Nom d'utilisateur PostgreSQL                     | `nf18pXXX`        |
| `HOST`    | Adresse du serveur de base de données (UTC)      | `tuxa.sme.utc`    |
| `PORT`    | Port PostgreSQL (5432 par défaut)                | `5432`            |
| `PWD_DB`  | Mot de passe de connexion à la base de données   | `****`            |

> **Note :** Le serveur `tuxa.sme.utc` n'est accessible que depuis le réseau interne de l'UTC. Si vous êtes hors campus, connectez-vous d'abord au VPN de l'UTC.

Ces variables sont lues automatiquement au démarrage via `python-dotenv` dans [db/server.py](db/server.py).

---

## Lancer l'application

```bash
python main.py
```

Au démarrage, choisissez votre rôle : **Contributeur** ou **Admin**.

---

## Fonctionnalités

### Menu Contributeur
Saisie du pseudonyme, puis accès à :
- **Mes contributions** : consulter, ajouter, supprimer, modifier ses propres contributions
- **Mes contreparties** : consulter, ajouter, supprimer, modifier ses propres contreparties (numériques)
- **Consulter les données** : sélection dynamique filtrée sur son pseudo (Contributeur, Projet, Contrepartie, Numerique, Contribution, Evaluation)

### Menu Admin
- **Créer les tables** : initialisation complète du schéma
- **Insérer les données de démo** : jeu de données de test
- **INSERT dynamique** : insertion ligne par ligne dans n'importe quelle table
- **SELECT** :
  - Projets artistiques financés à 100 % avec deux membres au choix (défaut : Kojima & Shinkawa) — requête avec `INTERSECT`
  - Moyenne des notes pour les projets sociaux d'une ONG au-dessus d'un montant minimum (défaut : Amnesty International, 50 €)
  - Projets avec incubateur et nb de contributeurs distincts par transporteur (défaut : Chronopost)
  - Sélection dynamique sur toutes les tables (vue complète, sans filtre pseudo)
- **UPDATE** : modification d'un enregistrement existant dans n'importe quelle table
- **DELETE** :
  - Suppression d'une ligne ciblée
  - Suppression de toutes les tables (confirmation obligatoire)
- **Afficher toutes les données** : vue complète de la base

---

## Sécurité

- Ne commitez **jamais** le fichier `.env` sur Git.
- Ajoutez `.env` à votre `.gitignore` si ce n'est pas déjà fait :

```bash
echo ".env" >> .gitignore
```

# Projet NF18 — CrowdFundr avec MongoDB

Application en ligne de commande développée en Python pour gérer les données de la plateforme de financement participatif **CrowdFundr** avec MongoDB.

Le projet permet de créer les collections, insérer des données de démonstration, consulter les données, exécuter les requêtes demandées, modifier des documents et supprimer des données.

---

## Prérequis

- Python 3.10 ou supérieur
- MongoDB Community Server installé localement
- MongoDB Shell (`mongosh`)
- Un environnement virtuel Python
- Les bibliothèques Python suivantes :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pymongo python-dotenv
```

---

## Démarrer MongoDB localement

Le client `mongosh` ne démarre pas le serveur. Le processus `mongod` doit être lancé avant l'application.

Si MongoDB a été installé manuellement, créez un dossier pour les données :

```bash
mkdir -p ~/mongodata
```

Puis démarrez le serveur :

```bash
mongod --dbpath ~/mongodata
```

Laissez ce terminal ouvert. Dans un autre terminal, vérifiez la connexion :

```bash
mongosh
```

La connexion doit être établie sur :

```text
mongodb://127.0.0.1:27017
```

---

## Structure du projet

```text
Project MongoDB/
├── .env                    # Configuration locale — ne pas versionner
├── .gitignore
├── main.py                 # Point d'entrée et menu principal
├── README.md
└── db/
    ├── server.py           # Connexion à MongoDB avec PyMongo
    ├── create.py           # Création des collections, validateurs et index
    ├── insert.py           # Insertion dynamique et données de démonstration
    ├── select_table.py     # Requêtes MongoDB et agrégations
    ├── update_record.py    # Modification de documents
    ├── delete.py           # Suppression de documents et collections
    └── afficher_donnees.py # Affichage de toutes les collections
```

---

## Configuration du fichier `.env`

Créez un fichier `.env` à la racine du projet :

```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=
COLLECTION_NAME=
```

### Variables utilisées

| Variable | Description | Exemple |
|---|---|---|
| `MONGODB_URI` | Adresse de connexion au serveur MongoDB | `mongodb://localhost:27017` |
| `DATABASE_NAME` | Nom de la base de données | `g2` |
| `COLLECTION_NAME` | Collection principale configurée dans `server.py` | `Projet` |

Le fichier `.env` ne doit jamais être envoyé au dépôt Git.

Ajoutez-le au `.gitignore` :

```gitignore
.env
.venv/
__pycache__/
```

---

## Collections du projet

Le projet utilise les collections suivantes :

- `Incubateur_partenaire`
- `ONG`
- `Membre`
- `Contributeur`
- `Transporteur`
- `Projet`

La collection `Projet` contient plusieurs tableaux de documents intégrés :

- `roles`
- `contributions`
- `evaluations`
- `contreparties`

Elle contient également des références vers les autres collections, par exemple :

- `incubateur_partenaire`
- `ongs_soutien`
- `roles.idMembre`
- `contributions.pseudoContributeur`
- `contreparties.idTransporteur`

MongoDB ne possède pas de clés étrangères automatiques comme PostgreSQL. Les références entre collections doivent donc être vérifiées par l'application.

---

## Création des collections et validation

Le fichier `db/create.py` crée les collections avec :

- validateurs `$jsonSchema` ;
- champs obligatoires ;
- types BSON ;
- contraintes numériques ;
- valeurs `enum` ;
- validation des documents intégrés ;
- index uniques.

Exemples de contraintes :

- `annee_creation > 1800` ;
- `budget > 0` ;
- `objectif_financier > 0` ;
- `montant > 0` ;
- `note` entre 1 et 5 ;
- unicité des identifiants et des adresses e-mail ;
- spécialisation exclusive des projets technologiques, artistiques et sociaux ;
- validation des contreparties numériques et physiques.

---

## Ordre recommandé d'exécution

Exécutez d'abord :

```bash
python db/create.py
```

Puis :

```bash
python db/insert.py
```

### Pourquoi cet ordre est-il important ?

MongoDB est différent d'une base SQL : lorsqu'un document est inséré dans une collection inexistante, MongoDB crée automatiquement la collection et, si nécessaire, la base de données.

Ainsi, cette commande peut fonctionner même si la collection n'existe pas encore :

```python
collection.insert_one(document)
```

Cependant, si `insert.py` est exécuté avant `create.py`, les collections sont créées sans :

- validateurs `$jsonSchema` ;
- contraintes de types ;
- champs obligatoires ;
- index uniques.

Les documents insérés avant l'ajout des validateurs ne sont pas automatiquement corrigés, supprimés ou rejetés. De plus, la création ultérieure d'un index unique peut échouer si des doublons existent déjà.

Pour cette raison, l'ordre recommandé reste :

```text
create.py → insert.py
```

---

## Lancer l'application

À la racine du projet :

```bash
source .venv/bin/activate
python main.py
```

Le menu principal propose :

```text
1 - Créer les collections et les index
2 - Insérer les données de démonstration
3 - Insérer un document
4 - Consulter les données
5 - Modifier un document
6 - Supprimer des données
7 - Afficher toutes les données
0 - Quitter
```

---

## Fonctionnalités

### Création

`create_collections()` crée ou met à jour les collections, leurs validateurs et leurs index uniques.

### Insertion

`insert_demo_data()` insère les données de démonstration dans les collections.

`admin_insert()` permet de choisir une collection et d'insérer un document JSON manuellement.

Pour les champs de type date, utilisez le format ISO :

```text
2026-01-01
2026-01-01T10:00:00
```

### Consultation

Le projet implémente les trois besoins demandés :

1. Identifier les projets artistiques auxquels participent Hideo Kojima et Yoji Shinkawa et dont la somme des contributions dépasse l'objectif financier.
2. Calculer la moyenne des notes des projets sociaux soutenus par Amnesty International, uniquement pour les utilisateurs ayant contribué plus de 50 euros.
3. Compter, pour chaque projet accompagné par un incubateur, les utilisateurs distincts ayant choisi une contrepartie physique expédiée par Chronopost.

Ces requêtes utilisent le framework d'agrégation MongoDB avec des opérateurs comme :

- `$match`
- `$set`
- `$map`
- `$filter`
- `$group`
- `$project`
- `$unwind`
- `$setUnion`

`select_dynamique()` permet également d'afficher les documents d'une collection choisie.

### Modification

`admin_update_document()` permet de :

- choisir une collection ;
- choisir un document ;
- sélectionner un champ ;
- modifier sa valeur avec `update_one()` et `$set`.

Les valeurs peuvent être des chaînes, nombres, booléens, objets, tableaux, dates ou `null`.

Les champs intégrés peuvent être modifiés avec la notation par points de MongoDB, par exemple :

```python
{
    "$set": {
        "evaluations.$.note": 5
    }
}
```

### Suppression

Le fichier `db/delete.py` permet de :

- supprimer un document par sa clé principale ;
- supprimer une collection ;
- supprimer toutes les collections.

La suppression de toutes les collections demande une confirmation dans le menu principal.

### Affichage complet

`afficher_toutes_les_donnees()` parcourt toutes les collections et affiche leurs documents.

---

## Données de démonstration

Les données fournies permettent d'obtenir au moins un résultat pour chaque besoin :

- `ProjetCinema1` est artistique, implique Hideo Kojima et Yoji Shinkawa, et dépasse son objectif financier ;
- `ProjetSyrie1` est social et soutenu par Amnesty International ;
- `ProjetCinema1` est accompagné par `Incub1` et possède une contrepartie physique expédiée par Chronopost.

---

## Commandes utiles

Vérifier si le serveur MongoDB est installé :

```bash
mongod --version
```

Vérifier le client MongoDB :

```bash
mongosh --version
```

Démarrer MongoDB manuellement :

```bash
mongod --dbpath ~/mongodata
```

Tester la connexion :

```bash
mongosh "mongodb://localhost:27017"
```

Créer les collections :

```bash
python db/create.py
```

Insérer les données :

```bash
python db/insert.py
```

Afficher toutes les données :

```bash
python db/afficher_donnees.py
```

Lancer l'application complète :

```bash
python main.py
```

---

## Sécurité et bonnes pratiques

- Ne commitez jamais le fichier `.env`.
- N'utilisez pas `--break-system-packages` pour installer PyMongo.
- Utilisez toujours l'environnement virtuel `.venv`.
- Lancez `create.py` avant `insert.py`.
- Vérifiez les références entre collections dans le backend Python.
- Utilisez les index uniques pour garantir l'unicité des identifiants.
- Évitez de stocker des tableaux sans limite dans un seul document MongoDB pour les projets de grande taille.
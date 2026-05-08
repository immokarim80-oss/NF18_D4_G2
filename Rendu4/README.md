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

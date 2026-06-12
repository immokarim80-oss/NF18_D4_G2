import json
from datetime import datetime
from json import JSONDecodeError

from pymongo.errors import DuplicateKeyError, PyMongoError

try:
    from .server import get_database
except ImportError:
    from server import get_database


DATE_FIELDS = {"date", "date_naissance", "date_lancement"}


def convert_iso_dates(value, field_name=None):
    """Convertit récursivement les dates ISO d'un document JSON en datetime."""
    if isinstance(value, dict):
        return {
            key: convert_iso_dates(item, key)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [convert_iso_dates(item, field_name) for item in value]

    if field_name in DATE_FIELDS and isinstance(value, str):
        try:
            return datetime.fromisoformat(value)
        except ValueError as error:
            raise ValueError(
                f"La valeur du champ '{field_name}' doit être une date ISO valide."
            ) from error

    return value


def admin_insert():
    """Permet à l'administrateur d'insérer un document dans une collection MongoDB."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collections = sorted(database.list_collection_names())

        if not collections:
            print("Aucune collection disponible.")
            return

        print("\n--- Collections disponibles ---")
        for index, collection_name in enumerate(collections, 1):
            print(f"  {index} - {collection_name}")

        choice = input("Choisissez une collection : ").strip()

        try:
            selected_index = int(choice) - 1

            if selected_index < 0 or selected_index >= len(collections):
                raise ValueError

        except ValueError:
            print("Choix invalide.")
            return

        collection_name = collections[selected_index]

        print(
            f"\nSaisissez le document JSON à insérer dans {collection_name}."
        )
        print(
            "Les dates doivent utiliser le format ISO, par exemple "
            '"2026-01-01" ou "2026-01-01T10:00:00".'
        )

        raw_document = input("Document JSON : ").strip()
        document = json.loads(raw_document)

        if not isinstance(document, dict):
            print("Erreur : le document doit être un objet JSON.")
            return

        document = convert_iso_dates(document)
        result = database[collection_name].insert_one(document)

        print("Document inséré avec succès.")
        print(f"_id : {result.inserted_id}")

    except JSONDecodeError as error:
        print(f"JSON invalide : {error}")

    except DuplicateKeyError as error:
        print(f"Erreur : une valeur unique existe déjà : {error}")

    except (ValueError, PyMongoError) as error:
        print(f"Erreur lors de l'insertion : {error}")


def insert_demo_document(collection, document):
    """Insère un document de démonstration dans une collection."""
    collection.insert_one(document)


def insert_demo_data():
    """Insère les données de démonstration dans le nouveau modèle MongoDB."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    contributeurs = [
        {
            "pseudo": "user1",
            "nom": "Alice",
            "date_naissance": datetime(2000, 1, 1),
            "mail": "mail1@gmail.com",
        },
        {
            "pseudo": "user2",
            "nom": "Bob",
            "date_naissance": datetime(2006, 11, 1),
            "mail": "mail2@gmail.com",
        },
        {
            "pseudo": "user3",
            "nom": "Carol",
            "date_naissance": datetime(1986, 4, 25),
            "mail": "mail3@gmail.com",
        },
        {
            "pseudo": "user4",
            "nom": "Diana",
            "date_naissance": datetime(1995, 7, 12),
            "mail": "mail4@gmail.com",
        },
        {
            "pseudo": "user5",
            "nom": "Ethan",
            "date_naissance": datetime(1988, 9, 30),
            "mail": "mail5@gmail.com",
        },
    ]

    transporteurs = [
        {"idTransporteur": 1, "nom": "DHL", "delai": 5},
        {"idTransporteur": 2, "nom": "Chronopost", "delai": 3},
        {"idTransporteur": 3, "nom": "Amazon", "delai": 3},
        {"idTransporteur": 4, "nom": "Colissimo", "delai": 4},
        {"idTransporteur": 5, "nom": "La Poste", "delai": 6},
    ]

    membres = [
        {
            "idMembre": 1,
            "nom": "Kojima",
            "prenom": "Hideo",
            "date_naissance": datetime(1963, 8, 24),
            "pays": "Japon",
        },
        {
            "idMembre": 2,
            "nom": "Shinkawa",
            "prenom": "Yoji",
            "date_naissance": datetime(1971, 12, 25),
            "pays": "Japon",
        },
        {
            "idMembre": 3,
            "nom": "Nom1",
            "prenom": "Prenom1",
            "date_naissance": datetime(1980, 1, 1),
            "pays": "France",
        },
        {
            "idMembre": 4,
            "nom": "Nom2",
            "prenom": "Prenom2",
            "date_naissance": datetime(1985, 2, 2),
            "pays": "Suisse",
        },
        {
            "idMembre": 5,
            "nom": "Nom3",
            "prenom": "Prenom3",
            "date_naissance": datetime(1990, 3, 3),
            "pays": "Danemark",
        },
        {
            "idMembre": 6,
            "nom": "Nom4",
            "prenom": "Prenom4",
            "date_naissance": datetime(1975, 4, 4),
            "pays": "France",
        },
        {
            "idMembre": 7,
            "nom": "Nom5",
            "prenom": "Prenom5",
            "date_naissance": datetime(1988, 5, 5),
            "pays": "Royaume-Uni",
        },
        {
            "idMembre": 8,
            "nom": "Nom6",
            "prenom": "Prenom6",
            "date_naissance": datetime(1992, 6, 6),
            "pays": "Canada",
        },
        {
            "idMembre": 9,
            "nom": "Nom7",
            "prenom": "Prenom7",
            "date_naissance": datetime(1978, 7, 7),
            "pays": "France",
        },
        {
            "idMembre": 10,
            "nom": "Nom8",
            "prenom": "Prenom8",
            "date_naissance": datetime(1995, 8, 8),
            "pays": "France",
        },
    ]

    ongs = [
        {
            "numero": "A1",
            "nom": "Amnesty International",
            "pays": "Royaume-Uni",
        },
        {
            "numero": "A2",
            "nom": "Medecins Sans Frontieres",
            "pays": "France",
        },
        {
            "numero": "A3",
            "nom": "Croix-Rouge",
            "pays": "Suisse",
        },
    ]

    incubateurs = [
        {"nom": "Incub1", "annee_creation": 2005, "budget": 1000000},
        {"nom": "Incub2", "annee_creation": 2017, "budget": 300000},
        {"nom": "Incub3", "annee_creation": 2020, "budget": 500000},
        {"nom": "Incub4", "annee_creation": 1990, "budget": 80000},
        {"nom": "Incub5", "annee_creation": 2010, "budget": 600000},
        {"nom": "Incub6", "annee_creation": 2000, "budget": 250000},
        {"nom": "Incub7", "annee_creation": 2015, "budget": 150000},
        {"nom": "Incub8", "annee_creation": 2008, "budget": 900000},
    ]

    projets = [
        {
            "idProjet": 1,
            "titre": "ProjetMusique1",
            "description": "projet de musique",
            "objectif_financier": 100000,
            "date_lancement": datetime(2026, 1, 1),
            "type_projet": "artistique",
            "type_innovation": None,
            "medium_principal": "musique",
            "region_cible": None,
            "incubateur_partenaire": None,
            "ongs_soutien": [],
            "roles": [],
            "contreparties": [
                {
                    "idContrepartie": 1,
                    "type_contrepartie": "numerique",
                    "format": "pdf",
                    "taille": 5.0,
                },
                {
                    "idContrepartie": 5,
                    "type_contrepartie": "numerique",
                    "format": "epub",
                    "taille": 2.5,
                },
            ],
            "contributions": [
                {
                    "pseudoContributeur": "user1",
                    "date": datetime(2026, 2, 1, 10, 0),
                    "montant": 50,
                    "idContrepartie": 1,
                },
                {
                    "pseudoContributeur": "user1",
                    "date": datetime(2026, 3, 15, 10, 0),
                    "montant": 60000,
                    "idContrepartie": 5,
                },
            ],
            "evaluations": [
                {
                    "pseudoContributeur": "user1",
                    "description": "note projet musique",
                    "note": 5,
                    "date": datetime(2026, 2, 11),
                }
            ],
        },
        {
            "idProjet": 2,
            "titre": "ProjetPeinture1",
            "description": "projet de peinture",
            "objectif_financier": 500000,
            "date_lancement": datetime(2020, 11, 12),
            "type_projet": "artistique",
            "type_innovation": None,
            "medium_principal": "peinture",
            "region_cible": None,
            "incubateur_partenaire": None,
            "ongs_soutien": [],
            "roles": [],
            "contreparties": [
                {
                    "idContrepartie": 2,
                    "type_contrepartie": "numerique",
                    "format": "mp3",
                    "taille": 25.0,
                }
            ],
            "contributions": [
                {
                    "pseudoContributeur": "user2",
                    "date": datetime(2020, 2, 1, 10, 0),
                    "montant": 100,
                    "idContrepartie": 2,
                }
            ],
            "evaluations": [
                {
                    "pseudoContributeur": "user2",
                    "description": "note projet peinture",
                    "note": 5,
                    "date": datetime(2021, 12, 5),
                }
            ],
        },
        {
            "idProjet": 3,
            "titre": "ProjetSyrie1",
            "description": "projet humanitaire syrie",
            "objectif_financier": 20000,
            "date_lancement": datetime(2008, 5, 18),
            "type_projet": "social",
            "type_innovation": None,
            "medium_principal": None,
            "region_cible": "Syrie",
            "incubateur_partenaire": None,
            "ongs_soutien": ["A1"],
            "roles": [],
            "contreparties": [
                {
                    "idContrepartie": 3,
                    "type_contrepartie": "numerique",
                    "format": "mp4",
                    "taille": 512.0,
                }
            ],
            "contributions": [
                {
                    "pseudoContributeur": "user2",
                    "date": datetime(2010, 2, 1, 10, 0),
                    "montant": 25,
                    "idContrepartie": 3,
                },
                {
                    "pseudoContributeur": "user1",
                    "date": datetime(2010, 1, 15, 9, 0),
                    "montant": 80,
                    "idContrepartie": None,
                },
                {
                    "pseudoContributeur": "user5",
                    "date": datetime(2010, 2, 20, 11, 0),
                    "montant": 60,
                    "idContrepartie": None,
                },
            ],
            "evaluations": [
                {
                    "pseudoContributeur": "user2",
                    "description": "pas convaincu",
                    "note": 2,
                    "date": datetime(2010, 12, 11),
                },
                {
                    "pseudoContributeur": "user1",
                    "description": "cause juste",
                    "note": 4,
                    "date": datetime(2010, 2, 15),
                },
            ],
        },
        {
            "idProjet": 4,
            "titre": "ProjetBDD1",
            "description": "projet de base de donnees",
            "objectif_financier": 150000,
            "date_lancement": datetime(2025, 1, 3),
            "type_projet": "technologique",
            "type_innovation": "base de donnees",
            "medium_principal": None,
            "region_cible": None,
            "incubateur_partenaire": None,
            "ongs_soutien": [],
            "roles": [],
            "contreparties": [],
            "contributions": [
                {
                    "pseudoContributeur": "user3",
                    "date": datetime(2025, 2, 1, 10, 0),
                    "montant": 10,
                    "idContrepartie": None,
                }
            ],
            "evaluations": [
                {
                    "pseudoContributeur": "user3",
                    "description": "note projet bdd",
                    "note": 5,
                    "date": datetime(2025, 11, 1),
                }
            ],
        },
        {
            "idProjet": 5,
            "titre": "ProjetCinema1",
            "description": "projet de cinema",
            "objectif_financier": 60000,
            "date_lancement": datetime(2024, 2, 20),
            "type_projet": "artistique",
            "type_innovation": None,
            "medium_principal": "cinema",
            "region_cible": None,
            "incubateur_partenaire": "Incub1",
            "ongs_soutien": [],
            "roles": [
                {
                    "idMembre": 1,
                    "nom_role": "chef_projet",
                },
                {
                    "idMembre": 2,
                    "nom_role": "designer",
                },
            ],
            "contreparties": [
                {
                    "idContrepartie": 4,
                    "type_contrepartie": "numerique",
                    "format": "zip",
                    "taille": 100.0,
                },
                {
                    "idContrepartie": 6,
                    "type_contrepartie": "physique",
                    "poids": 1.5,
                    "frais": 8.0,
                    "idTransporteur": 2,
                },
            ],
            "contributions": [
                {
                    "pseudoContributeur": "user4",
                    "date": datetime(2024, 3, 1, 10, 0),
                    "montant": 70000,
                    "idContrepartie": 4,
                },
                {
                    "pseudoContributeur": "user4",
                    "date": datetime(2024, 4, 1, 10, 0),
                    "montant": 100,
                    "idContrepartie": 6,
                },
            ],
            "evaluations": [
                {
                    "pseudoContributeur": "user4",
                    "description": "bien",
                    "note": 4,
                    "date": datetime(2024, 5, 1),
                }
            ],
        },
    ]

    try:
        collections_data = {
            "Contributeur": contributeurs,
            "Transporteur": transporteurs,
            "Membre": membres,
            "ONG": ongs,
            "Incubateur_partenaire": incubateurs,
            "Projet": projets,
        }

        for collection_name, documents in collections_data.items():
            collection = database[collection_name]

            for document in documents:
                insert_demo_document(collection, document)

            print(
                f"{collection_name} : "
                f"{len(documents)} document(s) inséré(s)."
            )

        print("Données de démonstration insérées avec succès.")

    except DuplicateKeyError as error:
        print(
            "Erreur : une donnée existe déjà. "
            "Supprimez les collections avant de relancer le script."
        )
        print(error)

    except PyMongoError as error:
        print(f"Erreur lors de l'insertion des données : {error}")


if __name__ == "__main__":
    insert_demo_data()
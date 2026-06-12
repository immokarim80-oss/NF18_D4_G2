from pprint import pprint
from typing import Optional

from pymongo.errors import PyMongoError

try:
    from .server import get_database
except ImportError:
    from server import get_database


def select_projets_artistiques():
    """
    Affiche les projets artistiques qui impliquent les deux membres indiqués
    et dont la somme des contributions dépasse l'objectif financier.
    """
    print("\n--- Projets artistiques financés et membres d'équipe ---")
    nom1 = input("Nom du membre 1 (défaut : Kojima) : ").strip() or "Kojima"
    prenom1 = input("Prénom du membre 1 (défaut : Hideo) : ").strip() or "Hideo"
    nom2 = input("Nom du membre 2 (défaut : Shinkawa) : ").strip() or "Shinkawa"
    prenom2 = input("Prénom du membre 2 (défaut : Yoji) : ").strip() or "Yoji"

    database = get_database()
    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        membre1 = database["Membre"].find_one({"nom": nom1, "prenom": prenom1})
        membre2 = database["Membre"].find_one({"nom": nom2, "prenom": prenom2})

        if membre1 is None or membre2 is None:
            print("Un ou plusieurs membres sont introuvables.")
            return

        pipeline = [
            {
                "$match": {
                    "type_projet": "artistique",
                    "roles.idMembre": {
                        "$all": [membre1["idMembre"], membre2["idMembre"]]
                    },
                }
            },
            {
                "$set": {
                    "total_contributions": {
                        "$sum": {
                            "$map": {
                                "input": "$contributions",
                                "as": "contribution",
                                "in": "$$contribution.montant",
                            }
                        }
                    }
                }
            },
            {
                "$match": {
                    "$expr": {
                        "$gt": ["$total_contributions", "$objectif_financier"]
                    }
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "idProjet": 1,
                    "titre": 1,
                    "objectif_financier": 1,
                    "total_contributions": 1,
                }
            },
            {"$sort": {"idProjet": 1}},
        ]

        projets = list(database["Projet"].aggregate(pipeline))

        if not projets:
            print("Aucun résultat trouvé.")
            return

        print(
            f"\n{'idProjet':<10} | {'titre':<30} | "
            f"{'objectif':<12} | {'contributions':<15}"
        )
        print("-" * 76)

        for projet in projets:
            print(
                f"{projet['idProjet']:<10} | "
                f"{projet['titre']:<30} | "
                f"{projet['objectif_financier']:<12} | "
                f"{projet['total_contributions']:<15}"
            )

    except PyMongoError as error:
        print(f"Erreur lors de l'exécution de la requête : {error}")


def select_moyenne_amnesty():
    """
    Affiche la moyenne des notes des projets sociaux soutenus par l'ONG indiquée,
    en ne conservant que les évaluations des contributeurs ayant versé plus que
    le montant minimum sur le même projet.
    """
    print("\n--- Moyenne des évaluations des projets sociaux ---")
    nom_ong = (
        input("Nom de l'ONG (défaut : Amnesty International) : ").strip()
        or "Amnesty International"
    )
    montant_str = (
        input("Montant minimum de contribution (défaut : 50) : ").strip()
        or "50"
    )

    try:
        montant_min = float(montant_str)
    except ValueError:
        print("Erreur : valeur invalide pour le montant.")
        return

    database = get_database()
    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        ong = database["ONG"].find_one({"nom": nom_ong})

        if ong is None:
            print("ONG introuvable.")
            return

        pipeline = [
            {
                "$match": {
                    "type_projet": "social",
                    "ongs_soutien": ong["numero"],
                }
            },
            {
                "$set": {
                    "contributeurs_eligibles": {
                        "$setUnion": [
                            {
                                "$map": {
                                    "input": {
                                        "$filter": {
                                            "input": "$contributions",
                                            "as": "contribution",
                                            "cond": {
                                                "$gt": [
                                                    "$$contribution.montant",
                                                    montant_min,
                                                ]
                                            },
                                        }
                                    },
                                    "as": "contribution",
                                    "in": "$$contribution.pseudoContributeur",
                                }
                            },
                            [],
                        ]
                    }
                }
            },
            {
                "$set": {
                    "evaluations_eligibles": {
                        "$filter": {
                            "input": "$evaluations",
                            "as": "evaluation",
                            "cond": {
                                "$in": [
                                    "$$evaluation.pseudoContributeur",
                                    "$contributeurs_eligibles",
                                ]
                            },
                        }
                    }
                }
            },
            {"$unwind": "$evaluations_eligibles"},
            {
                "$group": {
                    "_id": None,
                    "moyenne": {"$avg": "$evaluations_eligibles.note"},
                    "nombre_evaluations": {"$sum": 1},
                }
            },
            {"$project": {"_id": 0, "moyenne": 1, "nombre_evaluations": 1}},
        ]

        resultat = next(database["Projet"].aggregate(pipeline), None)

        print(f"\n{'moyenne':<15} | {'évaluations':<12}")
        print("-" * 30)

        if resultat is None:
            print(f"{'NULL':<15} | {0:<12}")
        else:
            print(
                f"{resultat['moyenne']:<15.2f} | "
                f"{resultat['nombre_evaluations']:<12}"
            )

    except PyMongoError as error:
        print(f"Erreur lors de l'exécution de la requête : {error}")


def select_projets_incubateur():
    """
    Pour chaque projet accompagné par un incubateur, affiche le nombre de
    contributeurs distincts ayant choisi une contrepartie physique expédiée
    par le transporteur indiqué.
    """
    print("\n--- Projets accompagnés par un incubateur ---")
    nom_transporteur = (
        input("Nom du transporteur (défaut : Chronopost) : ").strip()
        or "Chronopost"
    )

    database = get_database()
    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        transporteur = database["Transporteur"].find_one(
            {"nom": nom_transporteur}
        )

        if transporteur is None:
            print("Transporteur introuvable.")
            return

        pipeline = [
            {
                "$match": {
                    "incubateur_partenaire": {
                        "$exists": True,
                        "$ne": None,
                    }
                }
            },
            {
                "$set": {
                    "contreparties_physiques": {
                        "$map": {
                            "input": {
                                "$filter": {
                                    "input": "$contreparties",
                                    "as": "contrepartie",
                                    "cond": {
                                        "$and": [
                                            {
                                                "$eq": [
                                                    "$$contrepartie.type_contrepartie",
                                                    "physique",
                                                ]
                                            },
                                            {
                                                "$eq": [
                                                    "$$contrepartie.idTransporteur",
                                                    transporteur["idTransporteur"],
                                                ]
                                            },
                                        ]
                                    },
                                }
                            },
                            "as": "contrepartie",
                            "in": "$$contrepartie.idContrepartie",
                        }
                    }
                }
            },
            {
                "$set": {
                    "utilisateurs": {
                        "$setUnion": [
                            {
                                "$map": {
                                    "input": {
                                        "$filter": {
                                            "input": "$contributions",
                                            "as": "contribution",
                                            "cond": {
                                                "$in": [
                                                    "$$contribution.idContrepartie",
                                                    "$contreparties_physiques",
                                                ]
                                            },
                                        }
                                    },
                                    "as": "contribution",
                                    "in": "$$contribution.pseudoContributeur",
                                }
                            },
                            [],
                        ]
                    }
                }
            },
            {
                "$project": {
                    "_id": 0,
                    "idProjet": 1,
                    "titre": 1,
                    "incubateur_partenaire": 1,
                    "nb_users": {"$size": "$utilisateurs"},
                }
            },
            {"$sort": {"idProjet": 1}},
        ]

        projets = list(database["Projet"].aggregate(pipeline))

        if not projets:
            print("Aucun résultat trouvé.")
            return

        print(
            f"\n{'idProjet':<10} | {'titre':<30} | "
            f"{'incubateur':<15} | {'nb_users':<10}"
        )
        print("-" * 75)

        for projet in projets:
            print(
                f"{projet['idProjet']:<10} | "
                f"{projet['titre']:<30} | "
                f"{projet['incubateur_partenaire']:<15} | "
                f"{projet['nb_users']:<10}"
            )

    except PyMongoError as error:
        print(f"Erreur lors de l'exécution de la requête : {error}")


def select_dynamique(pseudo: Optional[str] = None):
    """
    Affiche les documents d'une collection choisie.

    Lorsqu'un pseudo est fourni, la sélection personnelle est disponible pour
    Contributeur et Projet, car les contributions sont intégrées aux projets.
    """
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collections = sorted(database.list_collection_names())

        if not collections:
            print("Aucune collection disponible.")
            return

        print("\n--- Sélection dynamique ---")
        for index, collection_name in enumerate(collections, 1):
            print(f"{index} - {collection_name}")
        print("0 - Annuler")

        choice = input("Collection : ").strip()

        if choice == "0":
            return

        if not choice.isdigit() or not (1 <= int(choice) <= len(collections)):
            print("Choix invalide.")
            return

        collection_name = collections[int(choice) - 1]
        collection = database[collection_name]

        query = {}
        if pseudo is not None:
            if collection_name == "Contributeur":
                query = {"pseudo": pseudo}
            elif collection_name == "Projet":
                query = {"contributions.pseudoContributeur": pseudo}
            else:
                print(
                    "La sélection par contributeur est disponible uniquement "
                    "pour Contributeur et Projet."
                )
                return

        documents = list(collection.find(query))

        if not documents:
            print("Aucun résultat.")
            return

        print(f"\n--- {collection_name} ---")
        for document in documents:
            pprint(document, sort_dicts=False)
            print("-" * 60)

    except PyMongoError as error:
        print(f"Erreur lors de la sélection : {error}")


if __name__ == "__main__":
    select_projets_artistiques()
    select_moyenne_amnesty()
    select_projets_incubateur()

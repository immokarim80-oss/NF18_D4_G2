from pprint import pprint

from pymongo.errors import PyMongoError

try:
    from .server import get_database
except ImportError:
    from server import get_database


def afficher_toutes_les_donnees():
    """Parcourt toutes les collections MongoDB et affiche leurs documents."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collections = sorted(database.list_collection_names())

        if not collections:
            print("Aucune collection trouvée dans la base de données.")
            return

        for collection_name in collections:
            print(f"\n=== {collection_name} ===")

            collection = database[collection_name]
            documents = list(collection.find())

            if not documents:
                print("Collection vide.")
                continue

            for document in documents:
                pprint(document, sort_dicts=False)
                print("-" * 60)

    except PyMongoError as error:
        print(f"Erreur lors de la récupération des données : {error}")


if __name__ == "__main__":
    afficher_toutes_les_donnees()

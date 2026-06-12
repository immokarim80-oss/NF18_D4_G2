from pymongo.errors import PyMongoError

try:
    from .server import get_database
except ImportError:
    from server import get_database


PRIMARY_KEYS = {
    "Contributeur": ("pseudo", str),
    "Projet": ("idProjet", int),
    "Incubateur_partenaire": ("nom", str),
    "ONG": ("numero", str),
    "Membre": ("idMembre", int),
    "Transporteur": ("idTransporteur", int),
}


def delete_document():
    """Permet à l'administrateur de supprimer un document par sa clé principale."""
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

        if collection_name not in PRIMARY_KEYS:
            print(
                f"Aucune clé principale configurée pour la collection "
                f"'{collection_name}'."
            )
            return

        key_name, key_type = PRIMARY_KEYS[collection_name]
        raw_value = input(f"{key_name} : ").strip()

        try:
            key_value = key_type(raw_value)
        except ValueError:
            print(f"Valeur invalide pour {key_name}.")
            return

        result = database[collection_name].delete_one(
            {key_name: key_value}
        )

        if result.deleted_count == 0:
            print("Aucun document trouvé avec cette clé.")
        else:
            print("Document supprimé avec succès.")

    except PyMongoError as error:
        print(f"Erreur lors de la suppression : {error}")


def drop_collection(collection_name: str):
    """Supprime une collection MongoDB spécifique."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collections = database.list_collection_names()

        if collection_name not in collections:
            print(f"Collection '{collection_name}' introuvable.")
            return

        database.drop_collection(collection_name)
        print(f"Collection '{collection_name}' supprimée avec succès.")

    except PyMongoError as error:
        print(f"Erreur lors de la suppression de la collection : {error}")


def drop_all_collections():
    """Supprime toutes les collections de la base de données MongoDB."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collections = database.list_collection_names()

        if not collections:
            print("Aucune collection trouvée dans la base de données.")
            return

        for collection_name in collections:
            database.drop_collection(collection_name)
            print(f"Collection '{collection_name}' supprimée.")

        print("Toutes les collections ont été supprimées avec succès.")

    except PyMongoError as error:
        print(f"Erreur lors de la suppression des collections : {error}")


if __name__ == "__main__":
    drop_all_collections()
    
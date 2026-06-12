import json
from datetime import datetime
from json import JSONDecodeError
from pprint import pprint

from pymongo.errors import DuplicateKeyError, PyMongoError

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

DATE_FIELDS = {"date", "date_naissance", "date_lancement"}


def convert_iso_dates(value, field_name=None):
    """Convertit récursivement les dates ISO en objets datetime."""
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


def parse_value(raw_value, field_name):
    """Convertit une valeur saisie en valeur Python compatible avec MongoDB."""
    if raw_value == "":
        return None

    try:
        parsed_value = json.loads(raw_value)
    except JSONDecodeError:
        parsed_value = raw_value

    return convert_iso_dates(parsed_value, field_name)


def select_collection(database):
    """Affiche les collections et retourne celle choisie par l'administrateur."""
    collections = sorted(database.list_collection_names())

    if not collections:
        print("Aucune collection disponible.")
        return None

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
        return None

    return collections[selected_index]


def select_document(collection, collection_name):
    """Affiche les documents et retourne celui choisi par l'administrateur."""
    documents = list(collection.find())

    if not documents:
        print(f"Aucun document dans la collection '{collection_name}'.")
        return None

    print(f"\n--- Documents de {collection_name} ---")
    for index, document in enumerate(documents, 1):
        print(f"\nDocument {index}")
        pprint(document, sort_dicts=False)

    choice = input("\nNuméro du document à modifier : ").strip()

    try:
        selected_index = int(choice) - 1
        if selected_index < 0 or selected_index >= len(documents):
            raise ValueError
    except ValueError:
        print("Choix invalide.")
        return None

    return documents[selected_index]


def admin_update_document():
    """Permet à l'administrateur de modifier un champ d'un document MongoDB."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        collection_name = select_collection(database)
        if collection_name is None:
            return

        collection = database[collection_name]
        document = select_document(collection, collection_name)
        if document is None:
            return

        print("\nChamps disponibles :")
        editable_fields = [field for field in document if field != "_id"]

        for field in editable_fields:
            print(f"  - {field}")

        field_name = input("Champ à modifier : ").strip()

        if field_name not in editable_fields:
            print(f"Erreur : champ '{field_name}' invalide.")
            return

        primary_key = PRIMARY_KEYS.get(collection_name)
        if primary_key is not None and field_name == primary_key[0]:
            print("Impossible de modifier la clé principale du document.")
            return

        print(
            "Saisissez une valeur JSON lorsque nécessaire : nombre, booléen, "
            "tableau, objet ou null. Une chaîne simple peut être saisie sans guillemets."
        )
        print(
            "Pour une date, utilisez le format ISO, par exemple "
            '"2026-01-01" ou "2026-01-01T10:00:00".'
        )

        raw_value = input(f"Nouvelle valeur pour '{field_name}' : ").strip()
        new_value = parse_value(raw_value, field_name)

        result = collection.update_one(
            {"_id": document["_id"]},
            {"$set": {field_name: new_value}},
        )

        if result.matched_count == 0:
            print("Aucun document trouvé.")
        elif result.modified_count == 0:
            print("Le document a été trouvé, mais la valeur est inchangée.")
        else:
            print("Document modifié avec succès.")

    except DuplicateKeyError as error:
        print(f"Erreur : une valeur unique existe déjà : {error}")
    except (ValueError, PyMongoError) as error:
        print(f"Erreur lors de la modification : {error}")


if __name__ == "__main__":
    admin_update_document()

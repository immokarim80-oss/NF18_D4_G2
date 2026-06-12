import os

from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.collection import Collection
from pymongo.database import Database
from pymongo.errors import PyMongoError

# Chargement des variables d'environnement depuis le fichier .env
load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI")
DATABASE_NAME = os.getenv("DATABASE_NAME")
COLLECTION_NAME = os.getenv("COLLECTION_NAME")


def get_connection() -> MongoClient | None:
    """Établit et retourne une connexion au serveur MongoDB."""
    try:
        client = MongoClient(
            MONGODB_URI,
            serverSelectionTimeoutMS=5000,
        )
        client.admin.command("ping")
        print("Connexion à MongoDB établie avec succès.")
        return client
    except PyMongoError as error:
        print(f"Erreur de connexion à MongoDB : {error}")
        return None


def get_database() -> Database | None:
    """Retourne la base de données configurée dans le fichier .env."""
    client = get_connection()

    if client is None:
        return None

    return client[DATABASE_NAME]


def get_project_collection() -> Collection | None:
    """Retourne la collection configurée dans le fichier .env."""
    database = get_database()

    if database is None:
        return None

    return database[COLLECTION_NAME]

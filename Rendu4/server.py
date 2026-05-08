import os

import psycopg2
from dotenv import load_dotenv

# Chargement des variables d'environnement depuis le fichier .env
load_dotenv()


def get_connection():
    """Établit et retourne une connexion PostgreSQL depuis les variables d'environnement."""
    try:
        conn = psycopg2.connect(
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("USER_DB"),
            host=os.getenv("HOST"),
            port=int(os.getenv("PORT")),
            password=os.getenv("PWD_DB"),
        )
        print("Connexion à la base de données établie avec succès.")
        return conn
    except psycopg2.OperationalError as e:
        print(f"Erreur de connexion à la base de données : {e}")
        return None

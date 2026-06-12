import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "db"))

from afficher_donnees import afficher_toutes_les_donnees
from create import create_collections
from delete import delete_document, drop_all_collections, drop_collection
from insert import admin_insert, insert_demo_data
from select_table import (
    select_dynamique,
    select_moyenne_amnesty,
    select_projets_artistiques,
    select_projets_incubateur,
)
from update_record import admin_update_document


def menu_select():
    """Affiche le menu des consultations MongoDB."""
    while True:
        print("\n--- Consulter les données ---")
        print("1 - Projets artistiques avec Kojima et Shinkawa")
        print("2 - Moyenne des notes des projets soutenus par Amnesty")
        print("3 - Projets incubés avec contreparties Chronopost")
        print("4 - Afficher une collection")
        print("0 - Retour")

        choice = input("Votre choix : ").strip()

        if choice == "1":
            select_projets_artistiques()
        elif choice == "2":
            select_moyenne_amnesty()
        elif choice == "3":
            select_projets_incubateur()
        elif choice == "4":
            select_dynamique()
        elif choice == "0":
            return
        else:
            print("Choix invalide.")


def menu_delete():
    """Affiche le menu des suppressions MongoDB."""
    while True:
        print("\n--- Supprimer des données ---")
        print("1 - Supprimer un document")
        print("2 - Supprimer une collection")
        print("3 - Supprimer toutes les collections")
        print("0 - Retour")

        choice = input("Votre choix : ").strip()

        if choice == "1":
            delete_document()
        elif choice == "2":
            collection_name = input(
                "Nom de la collection à supprimer : "
            ).strip()

            if collection_name:
                drop_collection(collection_name)
            else:
                print("Nom de collection invalide.")
        elif choice == "3":
            confirmation = input(
                "ATTENTION : toutes les collections seront supprimées. "
                "Confirmer ? (oui/non) : "
            ).strip().lower()

            if confirmation == "oui":
                drop_all_collections()
            else:
                print("Opération annulée.")
        elif choice == "0":
            return
        else:
            print("Choix invalide.")


def main():
    """Lance le menu principal de l'application CrowdFundr."""
    while True:
        print("\n=== CrowdFundr - MongoDB ===")
        print("1 - Créer les collections et les index")
        print("2 - Insérer les données de démonstration")
        print("3 - Insérer un document")
        print("4 - Consulter les données")
        print("5 - Modifier un document")
        print("6 - Supprimer des données")
        print("7 - Afficher toutes les données")
        print("0 - Quitter")

        choice = input("Votre choix : ").strip()

        if choice == "1":
            create_collections()
        elif choice == "2":
            insert_demo_data()
        elif choice == "3":
            admin_insert()
        elif choice == "4":
            menu_select()
        elif choice == "5":
            admin_update_document()
        elif choice == "6":
            menu_delete()
        elif choice == "7":
            afficher_toutes_les_donnees()
        elif choice == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()

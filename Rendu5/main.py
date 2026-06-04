import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "db"))

from select_table import (
    select_projets_artistiques,
    select_moyenne_amnesty,
    select_projets_incubateur,
    select_dynamique,
    select_mes_contributions,
    select_mes_contreparties,
)
from create import create_tables
from insert import admin_insert_row, insert_demo_data, insert_ma_contribution, insert_ma_contrepartie
from update_record import admin_update_record, update_ma_contribution, update_ma_contrepartie
from delete import drop_all_tables, delete_ligne, delete_ma_contribution, delete_ma_contrepartie
from afficher_donnees import afficher_toutes_les_donnees


def _menu_crud(titulo: str, ops: dict):
    while True:
        print(f"\n--- {titulo} ---")
        print("1 - Consulter")
        print("2 - Ajouter")
        print("3 - Supprimer")
        print("4 - Modifier")
        print("0 - Retour")
        choix = input("Votre choix : ").strip()
        if choix in ops:
            ops[choix]()
        elif choix == "0":
            break
        else:
            print("Choix invalide.")


def menu_contributions(pseudo: str):
    _menu_crud("Mes contributions", {
        "1": lambda: select_mes_contributions(pseudo),
        "2": lambda: insert_ma_contribution(pseudo),
        "3": lambda: delete_ma_contribution(pseudo),
        "4": lambda: update_ma_contribution(pseudo),
    })


def menu_contreparties(pseudo: str):
    _menu_crud("Mes contreparties", {
        "1": lambda: select_mes_contreparties(pseudo),
        "2": lambda: insert_ma_contrepartie(pseudo),
        "3": lambda: delete_ma_contrepartie(pseudo),
        "4": lambda: update_ma_contrepartie(pseudo),
    })


def menu_select():
    print("\n--- Consulter les données ---")
    print("1 - Projets artistiques financés avec Kojima & Shinkawa")
    print("2 - Moyenne des notes (Amnesty International)")
    print("3 - Projets par incubateur (avec nb contributeurs Chronopost)")
    print("4 - Sélection dynamique (toutes les tables)")
    print("0 - Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        select_projets_artistiques()
    elif choix == "2":
        select_moyenne_amnesty()
    elif choix == "3":
        select_projets_incubateur()
    elif choix == "4":
        select_dynamique()
    elif choix == "0":
        return
    else:
        print("Choix invalide.")


def menu_admin_delete():
    print("\n--- Suppression ---")
    print("1 - Supprimer une ligne")
    print("2 - Supprimer toutes les tables")
    print("0 - Retour")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        delete_ligne()
    elif choix == "2":
        confirmation = input(
            "ATTENTION : cela supprimera toutes les tables. Confirmer ? (oui/non) : "
        ).strip().lower()
        if confirmation == "oui":
            drop_all_tables()
        else:
            print("Opération annulée.")
    elif choix == "0":
        return
    else:
        print("Choix invalide.")


def menu_contributeur():
    pseudo = input("Entrez votre pseudonyme : ").strip()
    if not pseudo:
        print("Pseudonyme invalide.")
        return
    print(f"\nBienvenue, {pseudo} !")
    while True:
        print("\n=== Menu Contributeur ===")
        print("1 - Mes contributions")
        print("2 - Mes contreparties")
        print("3 - Consulter les données")
        print("4 - Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            menu_contributions(pseudo)
        elif choix == "2":
            menu_contreparties(pseudo)
        elif choix == "3":
            select_dynamique(pseudo=pseudo)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


def menu_admin():
    print("\nBienvenue, Admin !")
    while True:
        print("\n=== Menu Admin ===")
        print("1 - Créer les tables")
        print("2 - Insérer les données de démo")
        print("3 - INSERT (dynamique)")
        print("4 - SELECT")
        print("5 - UPDATE")
        print("6 - DELETE")
        print("7 - Afficher toutes les données")
        print("8 - Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "1":
            create_tables()
        elif choix == "2":
            insert_demo_data()
        elif choix == "3":
            admin_insert_row()
        elif choix == "4":
            menu_select()
        elif choix == "5":
            admin_update_record()
        elif choix == "6":
            menu_admin_delete()
        elif choix == "7":
            afficher_toutes_les_donnees()
        elif choix == "8":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


def main():
    print("=== Bienvenue ===")
    print("1 - Contributeur")
    print("2 - Admin")
    choix = input("Votre choix : ").strip()
    if choix == "1":
        menu_contributeur()
    elif choix == "2":
        menu_admin()
    else:
        print("Choix invalide.")


if __name__ == "__main__":
    main()

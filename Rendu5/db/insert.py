from server import get_connection
from utils import ALL_TABLES, get_columns


def admin_insert_row():
    """Permet à l'administrateur d'insérer interactivement une ligne dans n'importe quelle table."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()

        print("\n--- Tables disponibles ---")
        for i, t in enumerate(ALL_TABLES, 1):
            print(f"  {i} - {t}")

        choix = input("Choisissez une table : ").strip()
        try:
            idx = int(choix) - 1
            if idx < 0 or idx >= len(ALL_TABLES):
                raise ValueError
        except ValueError:
            print("Choix invalide.")
            return

        table = ALL_TABLES[idx]
        columns = get_columns(cur, table)
        if not columns:
            print(f"Table '{table}' introuvable ou sans colonnes.")
            return

        print(f"\nRemplissez les champs de {table} (laisser vide = NULL) :")
        valeurs = []
        for col in columns:
            val = input(f"  {col} : ").strip()
            valeurs.append(val if val != "" else None)

        cols_str = ", ".join(columns)
        placeholders = ", ".join(["%s"] * len(columns))
        sql = f"INSERT INTO {table} ({cols_str}) VALUES ({placeholders});"
        cur.execute(sql, valeurs)
        conn.commit()
        print("Ligne insérée avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de l'insertion : {e}")
    finally:
        cur.close()
        conn.close()


def insert_demo_data():
    """Insère un jeu de données de démonstration dans les 6 tables du schéma simplifié."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()

        cur.executemany(
            "INSERT INTO Contributeur VALUES (%s, %s, %s, %s) ON CONFLICT DO NOTHING;",
            [
                ("user1", "Alice",  "2000-01-01", "mail1@gmail.com"),
                ("user2", "Bob",    "2006-11-01", "mail2@gmail.com"),
                ("user3", "Carol",  "1986-04-25", "mail3@gmail.com"),
                ("user4", "Diana",  "1995-07-12", "mail4@gmail.com"),
                ("user5", "Ethan",  "1988-09-30", "mail5@gmail.com"),
            ],
        )

        cur.executemany(
            "INSERT INTO Projet (idProjet, titre, description, objectif_financier, date_lancement)"
            " VALUES (%s, %s, %s, %s, %s) ON CONFLICT DO NOTHING;",
            [
                (1, "ProjetMusique1",  "projet de musique",         100000, "2026-01-01"),
                (2, "ProjetPeinture1", "projet de peinture",        500000, "2020-11-12"),
                (3, "ProjetSyrie1",    "projet humanitaire syrie",   20000, "2008-05-18"),
                (4, "ProjetBDD1",      "projet de base de donnees", 150000, "2025-01-03"),
                (5, "ProjetCinema1",   "projet de cinema",           60000, "2024-02-20"),
            ],
        )

        cur.executemany(
            "INSERT INTO Contrepartie VALUES (%s) ON CONFLICT DO NOTHING;",
            [(1,), (2,), (3,), (4,), (5,)],
        )

        cur.executemany(
            "INSERT INTO Numerique VALUES (%s, %s, %s) ON CONFLICT DO NOTHING;",
            [
                (1, "pdf",  5.0),
                (2, "mp3",  25.0),
                (3, "mp4",  512.0),
                (4, "zip",  100.0),
                (5, "epub", 2.5),
            ],
        )

        cur.executemany(
            "INSERT INTO Contribution VALUES (%s, %s, %s, %s, %s) ON CONFLICT DO NOTHING;",
            [
                ("user1", 1, "2026-02-01 10:00:00",  50,     1),
                ("user2", 2, "2020-02-01 10:00:00", 100,     2),
                ("user2", 3, "2010-02-01 10:00:00",  25,     3),
                ("user3", 4, "2025-02-01 10:00:00",  10,  None),
                ("user1", 3, "2010-01-15 09:00:00",  80,  None),
                ("user5", 3, "2010-02-20 11:00:00",  60,  None),
                ("user4", 5, "2024-03-01 10:00:00", 70000,   4),
                ("user1", 1, "2026-03-15 10:00:00", 60000,   5),
            ],
        )

        cur.executemany(
            "INSERT INTO Evaluation VALUES (%s, %s, %s, %s, %s) ON CONFLICT DO NOTHING;",
            [
                (1, "user1", "note projet musique",   5, "2026-02-11"),
                (2, "user2", "note projet peinture",  5, "2021-12-05"),
                (3, "user2", "pas convaincu",          2, "2010-12-11"),
                (3, "user1", "cause juste",            4, "2010-02-15"),
                (4, "user3", "note projet bdd",        5, "2025-11-01"),
                (5, "user4", "bien",                   4, "2024-05-01"),
            ],
        )

        conn.commit()
        print("Données de démonstration insérées avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de l'insertion des données : {e}")
    finally:
        cur.close()
        conn.close()


def insert_ma_contribution(pseudo: str):
    """Ajoute une contribution pour l'utilisateur identifié par pseudo."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        id_projet = input("  idProjet : ").strip()
        date = input("  date_contribution (YYYY-MM-DD HH:MM:SS) : ").strip()
        montant = input("  montant : ").strip()
        contrepartie = input("  contrepartie (laisser vide = NULL) : ").strip() or None
        cur.execute(
            "INSERT INTO Contribution"
            " (pseudoContributeur, idProjet, date, montant, contrepartie)"
            " VALUES (%s, %s, %s, %s, %s);",
            (pseudo, id_projet, date, montant, contrepartie),
        )
        conn.commit()
        print("Contribution ajoutée.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


def insert_ma_contrepartie(pseudo: str):
    """Crée une nouvelle contrepartie numérique et la lie à une contribution existante de l'utilisateur."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        cur.execute("SELECT COALESCE(MAX(idContrepartie), 0) + 1 FROM Contrepartie;")
        new_id = cur.fetchone()[0]
        print(f"  Nouvel idContrePhy : {new_id}")
        cur.execute("INSERT INTO Contrepartie VALUES (%s);", (new_id,))
        fmt = input("  format (ex: pdf, mp3, zip) : ").strip()
        taille = input("  taille : ").strip()
        cur.execute(
            "INSERT INTO Numerique VALUES (%s, %s, %s);",
            (new_id, fmt, taille),
        )
        id_projet = input("  Lier à idProjet : ").strip()
        date = input("  date_contribution : ").strip()
        cur.execute(
            "UPDATE Contribution SET contrepartie = %s"
            " WHERE pseudoContributeur = %s AND idProjet = %s AND date = %s;",
            (new_id, pseudo, id_projet, date),
        )
        conn.commit()
        print(f"Contrepartie {new_id} ajoutée et liée.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    insert_demo_data()

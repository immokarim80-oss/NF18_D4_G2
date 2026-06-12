from server import get_connection
from select_table import select_mes_contributions, select_mes_contreparties
from utils import ALL_TABLES

_PK = {
    "Incubateur_partenaire":  ["nom"],
    "Projet":                 ["idProjet"],
    "Artistique":             ["idProjet"],
    "Technologique":          ["idProjet"],
    "Social":                 ["idProjet"],
    "ONG":                    ["numero"],
    "ONGSoutientProjetSocial":["numero", "idProjet"],
    "Contributeur":           ["pseudo"],
    "Membre":                 ["idMembre"],
    "Evaluation":             ["idProjet", "pseudo"],
    "Contrepartie":           ["idContrepartie"],
    "Transporteur":           ["idTransporteur"],
    "Physique":               ["idContrePhy"],
    "Numerique":              ["idContreNum"],
    "Contribution":           ["pseudoContributeur", "idProjet", "date"],
    "Role":                   ["idProjet", "idMembre"],
}


def delete_ligne():
    """Permet à l'admin de supprimer une ligne d'une table par condition."""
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
        pk_cols = _PK[table]

        print(f"Clé primaire : {', '.join(pk_cols)}")
        valeurs = [input(f"  {col} : ").strip() for col in pk_cols]
        where_clause = " AND ".join(f"{col} = %s" for col in pk_cols)
        cur.execute(f"DELETE FROM {table} WHERE {where_clause};", valeurs)
        if cur.rowcount == 0:
            print("Aucune ligne trouvée avec cette condition.")
        else:
            conn.commit()
            print(f"{cur.rowcount} ligne(s) supprimée(s).")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de la suppression : {e}")
    finally:
        cur.close()
        conn.close()


def drop_table(table_name: str):
    """Supprime une table spécifique du schéma public avec CASCADE."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()

        # Vérification de l'existence de la table avant suppression
        cur.execute(
            """
            SELECT tablename
            FROM pg_tables
            WHERE schemaname = 'public' AND tablename = %s;
            """,
            (table_name,),
        )
        if not cur.fetchone():
            print(f"Erreur : table '{table_name}' introuvable dans le schéma public.")
            return

        cur.execute(f'DROP TABLE IF EXISTS "{table_name}" CASCADE;')
        conn.commit()
        print(f"Table '{table_name}' supprimée avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de la suppression de la table : {e}")
    finally:
        cur.close()
        conn.close()


def drop_all_tables():
    """Supprime toutes les tables du schéma public avec CASCADE."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()

        cur.execute(
            """
            SELECT tablename
            FROM pg_tables
            WHERE schemaname = 'public'
            ORDER BY tablename;
            """
        )
        tables = [row[0] for row in cur.fetchall()]

        if not tables:
            print("Aucune table trouvée dans le schéma public.")
            return

        for table in tables:
            cur.execute(f'DROP TABLE IF EXISTS "{table}" CASCADE;')
            print(f"  Table '{table}' supprimée.")

        conn.commit()
        print("Toutes les tables ont été supprimées avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de la suppression des tables : {e}")
    finally:
        cur.close()
        conn.close()


def delete_ma_contribution(pseudo: str):
    """Supprime une contribution appartenant à l'utilisateur identifié par pseudo."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        select_mes_contributions(pseudo)
        id_projet = input("  idProjet de la contribution à supprimer : ").strip()
        date = input("  date_contribution : ").strip()
        cur.execute(
            "DELETE FROM Contribution WHERE pseudoContributeur = %s AND idProjet = %s AND date_contribution = %s;",
            (pseudo, id_projet, date),
        )
        if cur.rowcount == 0:
            print("Aucune contribution trouvée avec ces critères.")
        else:
            conn.commit()
            print(f"{cur.rowcount} contribution(s) supprimée(s).")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


def delete_ma_contrepartie(pseudo: str):
    """Supprime une contrepartie numérique appartenant à l'utilisateur et annule le lien dans Contribution."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        select_mes_contreparties(pseudo)
        id_contre = input("  idContrePhy à supprimer : ").strip()
        cur.execute(
            "SELECT 1 FROM Contribution WHERE pseudoContributeur = %s AND contrepartie = %s;",
            (pseudo, id_contre),
        )
        if not cur.fetchone():
            print("Cette contrepartie n'appartient pas à vos contributions.")
            return
        cur.execute("DELETE FROM Numerique WHERE idContreNum = %s;", (id_contre,))
        cur.execute("UPDATE Contribution SET contrepartie = NULL WHERE contrepartie = %s;", (id_contre,))
        cur.execute("DELETE FROM Contrepartie WHERE idContrepartie = %s;", (id_contre,))
        conn.commit()
        print("Contrepartie supprimée.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    table = input("Nom de la table à supprimer : ").strip()
    drop_table(table)

from server import get_connection
from utils import ALL_TABLES, get_columns, get_primary_keys


def admin_update_record():
    """Permet à l'administrateur de choisir un enregistrement et de modifier une de ses valeurs."""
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

        cur.execute(f"SELECT * FROM {table};")
        rows = cur.fetchall()
        if not rows:
            print(f"Aucun enregistrement dans '{table}'.")
            return

        print(f"\n--- Enregistrements de {table} ---")
        header = " | ".join(columns)
        print(f"   # | {header}")
        print(f"  ---+-{'-' * len(header)}")
        for i, row in enumerate(rows, 1):
            vals = " | ".join("NULL" if v is None else str(v) for v in row)
            print(f"  {i:>3} | {vals}")

        choix_ligne = input("\nNuméro de l'enregistrement à modifier : ").strip()
        try:
            ligne_idx = int(choix_ligne) - 1
            if ligne_idx < 0 or ligne_idx >= len(rows):
                raise ValueError
        except ValueError:
            print("Choix invalide.")
            return

        row_dict = dict(zip(columns, rows[ligne_idx]))

        pk_cols = get_primary_keys(cur, table)
        if not pk_cols:
            print("Impossible de déterminer la clé primaire de cette table.")
            return

        print(f"\nColonnes disponibles : {', '.join(columns)}")
        col_update = input("Colonne à modifier : ").strip()
        if col_update not in columns:
            print(f"Erreur : colonne '{col_update}' invalide.")
            return
        if col_update in pk_cols:
            print("Impossible de modifier une colonne de la clé primaire.")
            return

        nouvelle_valeur = input(f"Nouvelle valeur pour '{col_update}' (vide = NULL) : ").strip() or None

        where_clause = " AND ".join(f"{col} = %s" for col in pk_cols)
        where_values = [row_dict[col] for col in pk_cols]

        cur.execute(
            f"UPDATE {table} SET {col_update} = %s WHERE {where_clause};",
            [nouvelle_valeur] + where_values,
        )

        if cur.rowcount == 0:
            print("Aucune ligne modifiée.")
        else:
            conn.commit()
            print(f"{cur.rowcount} enregistrement(s) modifié(s) avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de la modification : {e}")
    finally:
        cur.close()
        conn.close()


def update_ma_contribution(pseudo: str):
    """Met à jour montant ou contrepartie d'une contribution appartenant à l'utilisateur."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT * FROM Contribution WHERE pseudoContributeur = %s;",
            (pseudo,),
        )
        rows = cur.fetchall()
        if not rows:
            print("Aucune contribution trouvée.")
            return
        cols = [desc[0] for desc in cur.description]
        print("\n" + " | ".join(cols))
        print("-" * 60)
        for row in rows:
            print(" | ".join(str(v) for v in row))

        id_projet = input("  idProjet de la contribution à modifier : ").strip()
        date = input("  date_contribution : ").strip()
        col = input("  Colonne à modifier (montant / contrepartie) : ").strip()
        if col not in ("montant", "contrepartie"):
            print("Colonne invalide.")
            return
        valeur = input(f"  Nouvelle valeur pour '{col}' (vide = NULL) : ").strip() or None
        cur.execute(
            f"UPDATE Contribution SET {col} = %s"
            " WHERE pseudoContributeur = %s AND idProjet = %s AND date_contribution = %s;",
            (valeur, pseudo, id_projet, date),
        )
        if cur.rowcount == 0:
            print("Aucune contribution modifiée.")
        else:
            conn.commit()
            print(f"{cur.rowcount} contribution(s) modifiée(s).")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


def update_ma_contrepartie(pseudo: str):
    """Met à jour le format ou la taille d'une contrepartie numérique appartenant à l'utilisateur."""
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT c.contrepartie AS idContrePhy, n.format, n.taille
            FROM Contribution c
            JOIN Numerique n ON n.idContrePhy = c.contrepartie
            WHERE c.pseudoContributeur = %s AND c.contrepartie IS NOT NULL;
            """,
            (pseudo,),
        )
        rows = cur.fetchall()
        if not rows:
            print("Aucune contrepartie trouvée.")
            return
        print(f"\n{'idContrePhy':<12} | {'format':<10} | {'taille':<8}")
        print("-" * 36)
        for row in rows:
            print(" | ".join(str(v) if v is not None else "NULL" for v in row))

        id_contre = input("  idContrePhy à modifier : ").strip()
        cur.execute(
            "SELECT 1 FROM Contribution WHERE pseudoContributeur = %s AND contrepartie = %s;",
            (pseudo, id_contre),
        )
        if not cur.fetchone():
            print("Cette contrepartie n'appartient pas à vos contributions.")
            return
        col = input("  Colonne à modifier (format / taille) : ").strip()
        if col not in ("format", "taille"):
            print("Colonne invalide.")
            return
        val = input("  Nouvelle valeur : ").strip()
        cur.execute(f"UPDATE Numerique SET {col} = %s WHERE idContrePhy = %s;", (val, id_contre))
        conn.commit()
        print("Contrepartie modifiée.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    admin_update_record()

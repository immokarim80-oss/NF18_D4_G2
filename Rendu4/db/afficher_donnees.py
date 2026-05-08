from server import get_connection


def afficher_toutes_les_donnees():
    """Parcourt toutes les tables du schéma public et affiche leur contenu."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()

        # Récupération de la liste des tables dans le schéma public
        cur.execute(
            """
            SELECT tablename
            FROM pg_tables
            WHERE schemaname = 'public'
            ORDER BY tablename;
            """
        )
        tables = [row[0] for row in cur.fetchall()]

        for table in tables:
            try:
                cur.execute(f'SELECT * FROM "{table}";')
                rows = cur.fetchall()
                cols = [desc[0] for desc in cur.description]

                print(f"\n=== {table} ===")
                print(" | ".join(cols))
                print("-" * 60)
                for row in rows:
                    print(" | ".join(str(v) for v in row))
            except Exception as e:
                print(f"Erreur lors de la lecture de la table '{table}' : {e}")
    except Exception as e:
        print(f"Erreur lors de la récupération des tables : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    afficher_toutes_les_donnees()

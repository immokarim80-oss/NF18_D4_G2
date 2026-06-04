from typing import Optional

from server import get_connection
from utils import ALL_TABLES


def select_projets_artistiques():
    """
    Affiche les projets artistiques financés à 100 % par les deux membres spécifiés
    (intersection entre projets atteignant leur objectif et projets impliquant les deux membres).
    """
    print("\n--- Filtrage des projets artistiques par membres ---")
    nom1    = input("Nom du membre 1    (défaut : Kojima)   : ").strip() or "Kojima"
    prenom1 = input("Prénom du membre 1 (défaut : Hideo)    : ").strip() or "Hideo"
    nom2    = input("Nom du membre 2    (défaut : Shinkawa) : ").strip() or "Shinkawa"
    prenom2 = input("Prénom du membre 2 (défaut : Yoji)     : ").strip() or "Yoji"

    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()
        sql = """
            SELECT p.idProjet
            FROM Artistique a
            INNER JOIN Projet p       ON a.idProjet = p.idProjet
            INNER JOIN Contribution c ON c.idProjet = p.idProjet
            GROUP BY p.idProjet, p.objectif_financier
            HAVING SUM(c.montant) > p.objectif_financier

            INTERSECT

            SELECT a.idProjet
            FROM Artistique a
            INNER JOIN Role r   ON r.idProjet = a.idProjet
            INNER JOIN Membre m ON m.idMembre = r.idMembre
            WHERE (m.nom = %s AND m.prenom = %s)
               OR (m.nom = %s AND m.prenom = %s)
            GROUP BY a.idProjet
            HAVING COUNT(DISTINCT m.idMembre) = 2
        """
        cur.execute(sql, (nom1, prenom1, nom2, prenom2))
        rows = cur.fetchall()

        if not rows:
            print("Aucun résultat trouvé.")
            return

        print(f"\n{'idProjet':<10}")
        print("-" * 10)
        for row in rows:
            print(f"{row[0]:<10}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de la requête : {e}")
    finally:
        cur.close()
        conn.close()


def select_moyenne_amnesty():
    """
    Affiche la note moyenne des évaluations pour les projets sociaux soutenus par une ONG,
    filtrées sur les contributeurs ayant dépassé un montant minimum de contribution.
    """
    print("\n--- Filtrage des évaluations par ONG ---")
    nom_ong     = input("Nom de l'ONG (défaut : Amnesty International) : ").strip() or "Amnesty International"
    montant_str = input("Montant minimum de contribution (défaut : 50) : ").strip() or "50"
    try:
        montant_min = float(montant_str)
    except ValueError:
        print("Erreur : valeur invalide pour le montant.")
        return

    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()
        sql = """
            SELECT AVG(e.note) AS moyenne
            FROM Evaluation e
            INNER JOIN Social                 s  ON s.idProjet  = e.idProjet
            INNER JOIN ONGSoutientProjetSocial os ON os.idProjet = s.idProjet
            INNER JOIN ONG                    o  ON o.numero    = os.numero
            WHERE o.nom = %s
              AND EXISTS (
                    SELECT 1
                    FROM Contribution c
                    WHERE c.pseudoContributeur = e.pseudo
                      AND c.idProjet           = e.idProjet
                      AND c.montant            > %s
              )
        """
        cur.execute(sql, (nom_ong, montant_min))
        row = cur.fetchone()

        print(f"\n{'moyenne':<15}")
        print("-" * 15)
        moyenne = row[0] if row and row[0] is not None else "NULL"
        print(f"{str(moyenne):<15}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de la requête : {e}")
    finally:
        cur.close()
        conn.close()


def select_projets_incubateur():
    """
    Affiche les projets rattachés à un incubateur avec le nombre de contributeurs
    distincts ayant utilisé un transporteur donné.
    """
    print("\n--- Filtrage des projets par transporteur ---")
    nom_transporteur = input("Nom du transporteur (défaut : Chronopost) : ").strip() or "Chronopost"

    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()
        sql = """
            SELECT
                p.idProjet,
                p.titre,
                (
                    SELECT COUNT(DISTINCT c.pseudoContributeur)
                    FROM Contribution c
                    INNER JOIN Physique     ph ON ph.idContrePhy    = c.contrepartie
                    INNER JOIN Transporteur t  ON t.idTransporteur  = ph.idTransporteur
                    WHERE c.idProjet = p.idProjet
                      AND t.nom      = %s
                ) AS nb_users
            FROM Projet p
            WHERE p.incubateur_partenaire IS NOT NULL
        """
        cur.execute(sql, (nom_transporteur,))
        rows = cur.fetchall()

        if not rows:
            print("Aucun résultat trouvé.")
            return

        print(f"\n{'idProjet':<10} | {'titre':<30} | {'nb_users':<10}")
        print("-" * 55)
        for row in rows:
            print(f"{row[0]:<10} | {row[1]:<30} | {row[2]:<10}")
    except Exception as e:
        print(f"Erreur lors de l'exécution de la requête : {e}")
    finally:
        cur.close()
        conn.close()


# (query_admin, query_contributeur)
# Pour les tables sans lien direct avec un contributeur, la vue contributeur = vue admin.
_QUERIES = {
    "Incubateur_partenaire": (
        "SELECT * FROM Incubateur_partenaire",
        "SELECT * FROM Incubateur_partenaire",
    ),
    "Projet": (
        "SELECT * FROM Projet",
        "SELECT DISTINCT p.* FROM Projet p"
        " JOIN Contribution c ON c.idProjet = p.idProjet"
        " WHERE c.pseudoContributeur = %s",
    ),
    "Artistique": (
        "SELECT * FROM Artistique",
        "SELECT * FROM Artistique",
    ),
    "Technologique": (
        "SELECT * FROM Technologique",
        "SELECT * FROM Technologique",
    ),
    "Social": (
        "SELECT * FROM Social",
        "SELECT * FROM Social",
    ),
    "ONG": (
        "SELECT * FROM ONG",
        "SELECT * FROM ONG",
    ),
    "ONGSoutientProjetSocial": (
        "SELECT * FROM ONGSoutientProjetSocial",
        "SELECT * FROM ONGSoutientProjetSocial",
    ),
    "Contributeur": (
        "SELECT * FROM Contributeur",
        "SELECT * FROM Contributeur WHERE pseudo = %s",
    ),
    "Membre": (
        "SELECT * FROM Membre",
        "SELECT * FROM Membre",
    ),
    "Evaluation": (
        "SELECT * FROM Evaluation",
        "SELECT * FROM Evaluation WHERE pseudo = %s",
    ),
    "Contrepartie": (
        "SELECT * FROM Contrepartie",
        "SELECT DISTINCT cp.* FROM Contrepartie cp"
        " JOIN Contribution c ON c.contrepartie = cp.idContrepartie"
        " WHERE c.pseudoContributeur = %s",
    ),
    "Transporteur": (
        "SELECT * FROM Transporteur",
        "SELECT * FROM Transporteur",
    ),
    "Physique": (
        "SELECT * FROM Physique",
        "SELECT * FROM Physique",
    ),
    "Numerique": (
        "SELECT * FROM Numerique",
        "SELECT DISTINCT n.* FROM Numerique n"
        " JOIN Contribution c ON c.contrepartie = n.idContreNum"
        " WHERE c.pseudoContributeur = %s",
    ),
    "Contribution": (
        "SELECT * FROM Contribution",
        "SELECT * FROM Contribution WHERE pseudoContributeur = %s",
    ),
    "Role": (
        "SELECT * FROM Role",
        "SELECT * FROM Role",
    ),
}


def select_dynamique(pseudo: Optional[str] = None):
    print("\n--- Sélection dynamique ---")
    for i, t in enumerate(ALL_TABLES, 1):
        print(f"{i} - {t}")
    print("0 - Annuler")

    choix = input("Table : ").strip()
    if choix == "0":
        return
    if not choix.isdigit() or not (1 <= int(choix) <= len(ALL_TABLES)):
        print("Choix invalide.")
        return

    table = ALL_TABLES[int(choix) - 1]
    query_admin, query_contrib = _QUERIES[table]

    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()
        if pseudo is None:
            cur.execute(query_admin)
        else:
            cur.execute(query_contrib, (pseudo,))

        rows = cur.fetchall()
        cols = [desc[0] for desc in cur.description]

        header = " | ".join(f"{c:<15}" for c in cols)
        print(f"\n{header}")
        print("-" * len(header))

        if not rows:
            print("Aucun résultat.")
            return
        for row in rows:
            print(" | ".join(f"{str(v) if v is not None else 'NULL':<15}" for v in row))
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


def select_mes_contributions(pseudo: str):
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
        cols = [desc[0] for desc in cur.description]
        print("\n" + " | ".join(cols))
        print("-" * 60)
        for row in rows:
            print(" | ".join(str(v) for v in row))
        if not rows:
            print("Aucune contribution trouvée.")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


def select_mes_contreparties(pseudo: str):
    conn = get_connection()
    if not conn:
        return
    try:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT c.contrepartie AS idContrePhy, n.format, n.taille
            FROM Contribution c
            JOIN Numerique n ON n.idContreNum = c.contrepartie
            WHERE c.pseudoContributeur = %s AND c.contrepartie IS NOT NULL;
            """,
            (pseudo,),
        )
        rows = cur.fetchall()
        print(f"\n{'idContrePhy':<12} | {'format':<10} | {'taille':<8}")
        print("-" * 36)
        for row in rows:
            print(" | ".join(str(v) if v is not None else "NULL" for v in row))
        if not rows:
            print("Aucune contrepartie trouvée.")
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    select_projets_artistiques()
    select_moyenne_amnesty()
    select_projets_incubateur()

from server import get_connection

_DDL = [
    """
    CREATE TABLE IF NOT EXISTS Contributeur (
        pseudo         VARCHAR(50) PRIMARY KEY,
        nom            VARCHAR(100) NOT NULL,
        date_naissance DATE NOT NULL,
        mail           VARCHAR(100) UNIQUE NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Projet (
        idProjet           INT PRIMARY KEY,
        titre              VARCHAR(100),
        description        VARCHAR(200),
        objectif_financier DECIMAL NOT NULL CHECK (objectif_financier > 0),
        date_fin           DATE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Contrepartie (
        idContrePhy INT PRIMARY KEY
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Numerique (
        idContrePhy INT PRIMARY KEY,
        format      VARCHAR(50) NOT NULL,
        taille      DECIMAL NOT NULL CHECK (taille > 0),
        FOREIGN KEY (idContrePhy) REFERENCES Contrepartie(idContrePhy) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Contribution (
        pseudoContributeur VARCHAR(50),
        idProjet           INT,
        date_contribution  TIMESTAMP NOT NULL,
        montant            DECIMAL NOT NULL CHECK (montant > 0),
        contrepartie       INT,
        PRIMARY KEY (pseudoContributeur, idProjet, date_contribution),
        FOREIGN KEY (pseudoContributeur) REFERENCES Contributeur(pseudo) ON DELETE CASCADE,
        FOREIGN KEY (idProjet)           REFERENCES Projet(idProjet) ON DELETE CASCADE,
        FOREIGN KEY (contrepartie)       REFERENCES Contrepartie(idContrePhy) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Evaluation (
        idProjet    INT,
        pseudo      VARCHAR(50),
        description VARCHAR(100),
        note        INT NOT NULL CHECK (note BETWEEN 1 AND 5),
        date        DATE NOT NULL,
        PRIMARY KEY (idProjet, pseudo),
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
        FOREIGN KEY (pseudo)   REFERENCES Contributeur(pseudo) ON DELETE CASCADE
    )
    """,
]


def create_tables():
    """Crée les tables Contributeur, Projet, Contrepartie, Numerique, Contribution, Evaluation."""
    conn = get_connection()
    if not conn:
        print("Erreur : impossible de se connecter à la base de données.")
        return
    try:
        cur = conn.cursor()
        for sql in _DDL:
            cur.execute(sql)
        conn.commit()
        print("Tables créées avec succès.")
    except Exception as e:
        conn.rollback()
        print(f"Erreur lors de la création des tables : {e}")
    finally:
        cur.close()
        conn.close()


if __name__ == "__main__":
    create_tables()

from server import get_connection

_DDL = [
    """
    CREATE TABLE IF NOT EXISTS Incubateur_partenaire (
        nom            VARCHAR(50) PRIMARY KEY,
        annee_creation INT NOT NULL CHECK (annee_creation > 1800),
        budget         DECIMAL NOT NULL CHECK (budget > 0)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Projet (
        idProjet              INT PRIMARY KEY,
        titre                 VARCHAR(50),
        description           VARCHAR(100) NOT NULL,
        objectif_financier    DECIMAL NOT NULL CHECK (objectif_financier > 0),
        date_lancement        DATE NOT NULL,
        incubateur_partenaire VARCHAR(50),
        FOREIGN KEY (incubateur_partenaire) REFERENCES Incubateur_partenaire(nom) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Artistique (
        idProjet         INT PRIMARY KEY,
        medium_principal VARCHAR(50) NOT NULL,
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Technologique (
        idProjet        INT PRIMARY KEY,
        type_innovation VARCHAR(50) NOT NULL,
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Social (
        idProjet     INT PRIMARY KEY,
        region_cible VARCHAR(50) NOT NULL,
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS ONG (
        numero VARCHAR(50) PRIMARY KEY,
        nom    VARCHAR(50) NOT NULL,
        pays   VARCHAR(50) NOT NULL
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS ONGSoutientProjetSocial (
        numero   VARCHAR(50),
        idProjet INT,
        PRIMARY KEY (numero, idProjet),
        FOREIGN KEY (numero)   REFERENCES ONG(numero) ON DELETE CASCADE,
        FOREIGN KEY (idProjet) REFERENCES Social(idProjet) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Contributeur (
        pseudo         VARCHAR(50) PRIMARY KEY,
        nom            VARCHAR(50) NOT NULL,
        date_naissance DATE NOT NULL,
        mail           VARCHAR(50) NOT NULL UNIQUE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Membre (
        idMembre       INT PRIMARY KEY,
        nom            VARCHAR(50) NOT NULL,
        prenom         VARCHAR(50) NOT NULL,
        date_naissance DATE NOT NULL,
        pays           VARCHAR(50) NOT NULL,
        UNIQUE (nom, prenom, date_naissance)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Evaluation (
        idProjet    INT,
        pseudo      VARCHAR(50),
        description VARCHAR(50) NOT NULL,
        note        INT NOT NULL CHECK (note BETWEEN 1 AND 5),
        date        DATE NOT NULL,
        PRIMARY KEY (pseudo, idProjet),
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
        FOREIGN KEY (pseudo)   REFERENCES Contributeur(pseudo) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Contrepartie (
        idContrepartie INT PRIMARY KEY
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Transporteur (
        idTransporteur INT PRIMARY KEY,
        nom            VARCHAR(50) NOT NULL,
        delai          INT NOT NULL CHECK (delai >= 0)
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Physique (
        idContrePhy    INT PRIMARY KEY,
        poids          DECIMAL NOT NULL CHECK (poids > 0),
        frais          DECIMAL NOT NULL CHECK (frais >= 0),
        idTransporteur INT NOT NULL,
        FOREIGN KEY (idContrePhy)    REFERENCES Contrepartie(idContrepartie) ON DELETE CASCADE,
        FOREIGN KEY (idTransporteur) REFERENCES Transporteur(idTransporteur) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Numerique (
        idContreNum INT PRIMARY KEY,
        format      VARCHAR(50) NOT NULL,
        taille      DECIMAL NOT NULL CHECK (taille > 0),
        FOREIGN KEY (idContreNum) REFERENCES Contrepartie(idContrepartie) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Contribution (
        pseudoContributeur VARCHAR(50),
        idProjet           INT,
        date               TIMESTAMP,
        montant            DECIMAL NOT NULL CHECK (montant > 0),
        contrepartie       INT,
        PRIMARY KEY (pseudoContributeur, idProjet, date),
        FOREIGN KEY (pseudoContributeur) REFERENCES Contributeur(pseudo) ON DELETE CASCADE,
        FOREIGN KEY (idProjet)           REFERENCES Projet(idProjet) ON DELETE CASCADE,
        FOREIGN KEY (contrepartie)       REFERENCES Contrepartie(idContrepartie) ON DELETE CASCADE
    )
    """,
    """
    CREATE TABLE IF NOT EXISTS Role (
        idProjet INT,
        idMembre INT,
        nom      VARCHAR(50) CHECK (nom IN ('chef_projet','developpeur','designer','community_manager')),
        PRIMARY KEY (idProjet, idMembre),
        FOREIGN KEY (idProjet) REFERENCES Projet(idProjet),
        FOREIGN KEY (idMembre) REFERENCES Membre(idMembre)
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

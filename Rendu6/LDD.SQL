CREATE TABLE Incubateur_partenaire (
    nom VARCHAR(50) PRIMARY KEY,
    annee_creation INT NOT NULL CHECK (annee_creation > 1800),
    budget DECIMAL NOT NULL CHECK (budget > 0)
);

CREATE TABLE Projet (
    idProjet INT PRIMARY KEY,
    titre VARCHAR(50) NOT NULL,
    description VARCHAR(100) NOT NULL,
    objectif_financier DECIMAL NOT NULL CHECK (objectif_financier > 0),
    date_lancement DATE NOT NULL,
    type_projet VARCHAR(20) NOT NULL CHECK (type_projet IN ('technologique','artistique','social')),
    type_innovation VARCHAR(50),
    medium_principal VARCHAR(50),
    region_cible VARCHAR(50),
    incubateur_partenaire VARCHAR(50),

    FOREIGN KEY (incubateur_partenaire) REFERENCES Incubateur_partenaire(nom) ON DELETE CASCADE,
    CHECK (type_projet <> 'technologique' OR type_innovation IS NOT NULL),
    CHECK (type_projet <> 'artistique'    OR medium_principal IS NOT NULL),
    CHECK (type_projet <> 'social'        OR region_cible IS NOT NULL)
);

CREATE TABLE ONG (
    numero VARCHAR(50) PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    pays VARCHAR(50) NOT NULL
);

CREATE TABLE ONGSoutientProjetSocial (
    numero VARCHAR(50),
    idProjet INT,

    PRIMARY KEY (numero, idProjet),
    FOREIGN KEY (numero) REFERENCES ONG(numero) ON DELETE CASCADE,
    FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE
);

CREATE TABLE Contributeur (
    pseudo VARCHAR(50) PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    mail VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Membre (
    idMembre INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    pays VARCHAR(50) NOT NULL,

    UNIQUE (nom, prenom, date_naissance)
);

CREATE TABLE Evaluation (
    idProjet INT,
    pseudo VARCHAR(50),
    description VARCHAR(50) NOT NULL,
    note INT NOT NULL CHECK (note BETWEEN 1 AND 5),
    date DATE NOT NULL,

    PRIMARY KEY (pseudo, idProjet),
    FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
    FOREIGN KEY (pseudo) REFERENCES Contributeur(pseudo) ON DELETE CASCADE
);

CREATE TABLE Transporteur (
    idTransporteur INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    delai INT NOT NULL CHECK (delai >= 0)
);

CREATE TABLE Contrepartie (
    idContrepartie INT PRIMARY KEY,
    idProjet INT NOT NULL,
    type_contrepartie VARCHAR(20) NOT NULL CHECK (type_contrepartie IN ('numerique','physique')),
    format VARCHAR(50),
    taille DECIMAL,
    poids DECIMAL,
    frais DECIMAL,
    idTransporteur INT,

    FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
    FOREIGN KEY (idTransporteur) REFERENCES Transporteur(idTransporteur) ON DELETE CASCADE,
    CHECK (type_contrepartie <> 'numerique' OR (format IS NOT NULL AND taille IS NOT NULL AND taille > 0)),
    CHECK (type_contrepartie <> 'physique'  OR (poids > 0 AND frais >= 0 AND idTransporteur IS NOT NULL))
);

CREATE TABLE Contribution (
    pseudoContributeur VARCHAR(50),
    idProjet INT,
    date TIMESTAMP,
    montant DECIMAL NOT NULL CHECK (montant > 0),
    contrepartie INT,

    PRIMARY KEY (pseudoContributeur, idProjet, date),

    FOREIGN KEY (pseudoContributeur) REFERENCES Contributeur(pseudo) ON DELETE CASCADE,
    FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
    FOREIGN KEY (contrepartie) REFERENCES Contrepartie(idContrepartie) ON DELETE CASCADE
);

CREATE TABLE Role (
    idProjet INT,
    idMembre INT,
    nom VARCHAR(50) CHECK (nom IN ('chef_projet','developpeur','designer','community_manager')),

    PRIMARY KEY (idProjet, idMembre),

    FOREIGN KEY (idProjet) REFERENCES Projet(idProjet) ON DELETE CASCADE,
    FOREIGN KEY (idMembre) REFERENCES Membre(idMembre) ON DELETE CASCADE
);
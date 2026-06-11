CREATE TABLE Incubateur_partenaire (
    nom VARCHAR(50) PRIMARY KEY,
    annee_creation INT NOT NULL CHECK (annee_creation > 1800),
    budget DECIMAL NOT NULL CHECK (budget > 0)
);

CREATE TABLE ONG (
    numero VARCHAR(50) PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    pays VARCHAR(50) NOT NULL
);

CREATE TABLE Membre (
    idMembre INT PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    pays VARCHAR(50) NOT NULL,

    UNIQUE (nom, prenom, date_naissance)
);

CREATE TABLE Contributeur (
    pseudo VARCHAR(50) PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    date_naissance DATE NOT NULL,
    mail VARCHAR(50) NOT NULL UNIQUE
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

    ongs_ids      JSONB,
    roles         JSONB NOT NULL,
    contributions JSONB,
    evaluations   JSONB,
    contreparties JSONB,

    FOREIGN KEY (incubateur_partenaire) REFERENCES Incubateur_partenaire(nom) ON DELETE CASCADE,

    CHECK (type_projet <> 'technologique' OR type_innovation IS NOT NULL),
    CHECK (type_projet <> 'artistique'    OR medium_principal IS NOT NULL),
    CHECK (type_projet <> 'social'        OR region_cible IS NOT NULL),

    CHECK (ongs_ids IS NULL OR type_projet = 'social'),
);
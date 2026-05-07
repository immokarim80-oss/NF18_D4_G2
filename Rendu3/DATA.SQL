INSERT INTO Incubateur_partenaire VALUES
('Incub1', 2005, 1000000),
('Incub2', 2017, 300000),
('Incub3', 2020, 500000),
('Incub4', 1990, 80000),
('Incub5', 2010, 600000),
('Incub6', 2000, 250000),
('Incub7', 2015, 150000),
('Incub8', 2008, 900000);

INSERT INTO Projet VALUES
(1, 'ProjetMusique1', 'projet de musique', 100000, '2026-01-01', 'Incub3'),
(2, 'ProjetPeinture1', 'projet de peinture', 500000, '2020-11-12', 'Incub2'),
(3, 'ProjetSyrie1', 'projet humanitaire syrie', 20000, '2008-05-18', 'Incub1'),
(4, 'ProjetSoudan1', 'projet humanitaire soudan', 2000000, '2018-06-24', 'Incub2'),
(5, 'ProjetBDD1', 'projet de base de donnees', 150000, '2025-01-03', 'Incub3'),
(6, 'ProjetIA1', 'projet ia', 32000, '2009-10-18', 'Incub4'),
(7, 'ProjetCinema1', 'projet de cinema', 60000, '2024-02-20', 'Incub5'),
(8, 'ProjetYemen1', 'projet humanitaire yemen', 40000, '2022-03-10', NULL),
(9, 'ProjetSculpture1', 'projet de sculpture', 25000, '2023-04-05', 'Incub6'),
(10, 'ProjetCrypto1', 'projet crypto', 90000, '2025-05-01', 'Incub7');

INSERT INTO Artistique VALUES
(1, 'musique'),
(2, 'peinture'),
(7, 'cinema'),
(9, 'sculpture');

INSERT INTO Technologique VALUES
(5, 'BDD'),
(6, 'IA'),
(10, 'crypto');

INSERT INTO Social VALUES
(3, 'Syrie'),
(4, 'Soudan'),
(8, 'Yemen');

INSERT INTO ONG VALUES
('A1', 'Amnesty International', 'Royaume-Uni'),
('A2', 'Medecins Sans Frontieres', 'France'),
('A3', 'Croix-Rouge', 'Suisse');

INSERT INTO ONGSoutientProjetSocial VALUES
('A1', 3),
('A1', 4),
('A2', 8),
('A3', 3);

INSERT INTO Contributeur VALUES
('user1', 'A', '2000-01-01', 'mail1@gmail.com'),
('user2', 'B', '2006-11-01', 'mail2@gmail.com'),
('user3', 'B', '1986-04-25', 'mail3@gmail.com'),
('user4', 'C', '1995-07-12', 'mail4@gmail.com'),
('user5', 'D', '1988-09-30', 'mail5@gmail.com'),
('user6', 'E', '1992-02-14', 'mail6@gmail.com'),
('user7', 'F', '1999-12-20', 'mail7@gmail.com'),
('user8', 'G', '1985-06-08', 'mail8@gmail.com'),
('user9', 'H', '2001-03-17', 'mail9@gmail.com'),
('user10', 'I', '1990-10-05', 'mail10@gmail.com');

INSERT INTO Membre VALUES
(1, 'Kojima', 'Hideo', '1963-08-24', 'Japon'),
(2, 'Shinkawa', 'Yoji', '1971-12-25', 'Japon'),
(3, 'Nom1', 'Prenom1', '1980-01-01', 'France'),
(4, 'Nom2', 'Prenom2', '1985-02-02', 'Suisse'),
(5, 'Nom3', 'Prenom3', '1990-03-03', 'Danemark'),
(6, 'Nom4', 'Prenom4', '1975-04-04', 'France'),
(7, 'Nom5', 'Prenom5', '1988-05-05', 'Royaume-Uni'),
(8, 'Nom6', 'Prenom6', '1992-06-06', 'Canada'),
(9, 'Nom7', 'Prenom7', '1978-07-07', 'France'),
(10, 'Nom8', 'Prenom8', '1995-08-08', 'France');

INSERT INTO Evaluation VALUES
(1, 'user1', 'note projet musique', 5, '2026-02-11'),
(2, 'user2', 'note projet peinture', 5, '2021-12-05'),
(3, 'user2', 'moyen', 2, '2010-12-11'),
(3, 'user1', 'pas mal', 4, '2010-02-15'),
(3, 'user5', 'correct', 3, '2010-03-01'),
(4, 'user2', 'note projet soudan', 4, '2020-06-01'),
(4, 'user6', 'tres bien', 5, '2020-07-01'),
(5, 'user3', 'note projet bdd', 5, '2025-11-01'),
(6, 'user3', 'note projet ia', 5, '2010-10-22'),
(7, 'user7', 'note projet cinema', 5, '2024-04-01'),
(7, 'user4', 'bien', 4, '2024-05-01'),
(8, 'user8', 'note projet yemen', 4, '2022-05-01'),
(9, 'user9', 'note projet sculpture', 5, '2023-06-01'),
(10, 'user10', 'note projet crypto', 4, '2025-07-01');

INSERT INTO Contrepartie VALUES
(1),(2),(3),(4),(5),(6),(7),(8),(9),(10),(11),(12);

INSERT INTO Transporteur VALUES
(1, 'DHL', 5),
(2, 'Chronopost', 3),
(3, 'Amazon', 3),
(4, 'Colissimo', 4),
(5, 'La Poste', 6);

INSERT INTO Physique VALUES
(1, 10.5, 10, 1),
(2, 1, 5, 2),
(5, 2, 2, 2),
(6, 1, 5, 3),
(7, 3, 8, 4),
(8, 0.5, 4, 2),
(9, 2.5, 7, 5),
(10, 1.2, 6, 1);

INSERT INTO Numerique VALUES
(3, 'pdf', 0.5),
(4, 'MP4', 512),
(11, 'mp3', 25),
(12, 'zip', 100);

INSERT INTO Contribution VALUES
('user1', 1, '2026-02-01 10:00:00', 50, 1),
('user2', 2, '2026-02-01 10:00:00', 100, 2),
('user2', 3, '2010-02-01 10:00:00', 25, 3),
('user2', 4, '2020-02-01 10:00:00', 50, 4),
('user3', 5, '2025-02-01 10:00:00', 10, 5),
('user3', 6, '2010-02-01 10:00:00', 500, 6),
('user1', 3, '2010-01-15 09:00:00', 80, NULL),
('user5', 3, '2010-02-20 11:00:00', 60, NULL),
('user6', 4, '2020-05-10 10:00:00', 70, NULL),
('user7', 7, '2024-03-01 10:00:00', 70000, 7),
('user4', 7, '2024-04-01 10:00:00', 5000, NULL),
('user8', 8, '2022-04-01 10:00:00', 200, 8),
('user9', 9, '2023-05-01 10:00:00', 30000, 9),
('user10', 10, '2025-06-01 10:00:00', 100000, 10),
('user1', 1, '2026-03-15 10:00:00', 60000, 11),
('user2', 1, '2026-03-20 10:00:00', 50000, 12);

INSERT INTO Role VALUES
(1, 1, 'chef_projet'),
(1, 2, 'developpeur'),
(2, 1, 'designer'),
(2, 5, 'developpeur'),
(3, 1, 'chef_projet'),
(3, 2, 'designer'),
(4, 1, 'chef_projet'),
(5, 2, 'developpeur'),
(5, 6, 'chef_projet'),
(6, 1, 'chef_projet'),
(6, 7, 'developpeur'),
(7, 1, 'chef_projet'),
(7, 2, 'designer'),
(8, 9, 'chef_projet'),
(9, 8, 'designer'),
(9, 10, 'chef_projet'),
(10, 3, 'chef_projet'),
(10, 4, 'developpeur');
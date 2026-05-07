DELETE FROM Contribution

WHERE pseudoContributeur = 'user1'

  AND idProjet = 1

  AND date = '2026-02-01 10:00:00';

DELETE FROM Evaluation

WHERE idProjet = 7

  AND pseudo = 'user4';

DELETE FROM Role

WHERE idProjet = 1

  AND idMembre = 2;

DELETE FROM Physique

WHERE idContrePhy = 10;

DELETE FROM Numerique

WHERE idContreNum = 12;

DELETE FROM Contrepartie;
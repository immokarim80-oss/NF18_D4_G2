UPDATE Contribution
SET montant = 150000
WHERE pseudoContributeur = 'user1'
  AND idProjet = 1
  AND date = '2026-02-01 10:00:00';

UPDATE Contribution
SET montant = 2000
WHERE pseudoContributeur = 'user2'
  AND idProjet = 3
  AND date = '2010-02-01 10:00:00';

UPDATE Projet
SET incubateur_partenaire = 'Incub5'
WHERE idProjet = 6;

UPDATE Role
SET nom = 'community_manager'
WHERE idProjet = 2
AND idMembre = 5;
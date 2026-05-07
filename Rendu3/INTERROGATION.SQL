
SELECT p.idProjet FROM Artistique a
INNER JOIN projet p ON a.idProjet = p.idProjet
INNER JOIN contribution c ON c.idProjet = p.idProjet
GROUP BY p.idProjet, objectif_financier
HAVING sum(c.montant) > p.objectif_financier

INTERSECT

SELECT a.idProjet FROM Artistique a
INNER JOIN role r ON r.idProjet = a.idProjet
INNER JOIN membre m ON m.idMembre = r.idMembre
WHERE (m.nom = 'Kojima' AND m.prenom = 'Hideo')
    OR (m.nom = 'Shinkawa' AND m.prenom = 'Yoji')
GROUP BY a.idProjet
HAVING COUNT(DISTINCT m.idMembre) = 2;

SELECT AVG(e.note) AS moyenne
FROM Evaluation e
INNER JOIN Social s ON s.idProjet = e.idProjet
INNER JOIN ONGSoutientProjetSocial os ON os.idProjet = s.idProjet
INNER JOIN ONG o ON o.numero = os.numero
WHERE o.nom = 'Amnesty International'
    AND EXISTS (
        SELECT 1
        FROM Contribution c
        WHERE c.pseudoContributeur = e.pseudo
        AND c.idProjet = e.idProjet
        AND c.montant > 50. 
    );

SELECT p.idProjet, p.titre,
    (SELECT COUNT(DISTINCT c.pseudoContributeur)
    FROM Contribution c
    INNER JOIN Physique ph ON ph.idContrePhy = c.contrepartie
    INNER JOIN Transporteur t ON t.idTransporteur = ph.idTransporteur
    WHERE c.idProjet = p.idProjet
    AND t.nom = 'Chronopost'
    ) AS nb_users
FROM Projet p
WHERE p.incubateur_partenaire IS NOT NULL;


db.incubateur_partenaire.insertMany([
  {
    nom: "Incub1",
    annee_creation: 2005,
    budget: 1000000
  },
  {
    nom: "Incub2",
    annee_creation: 2020, 
    budget: 500000
  }
])

db.membre.insertMany([
  {
    _id: 1,
    prenom: "Hideo",
    nom: "Kojima",
    date_naissance: ISODate("1963-08-24"),
    pays: "Japon"
  },
  {
    _id: 2,
    prenom: "Shinkawa",
    nom: "Yoji",
    date_naissance: ISODate("1971-12-25"),
    pays: "Japon"
  },
  {
    _id: 3,
    prenom: "Nom1",
    nom: "Prenom1",
    date_naissance: ISODate("1980-01-01"),
    pays: "France"
  }
])

db.ong.insertMany([
  {
    numero: "A1",
    nom: "Amnesty International",
    pays: "Royaume-Uni"
  }
])

db.contributeur.insertMany([
  {
    pseudo: "user1",
    nom: "A",
    date_naissance: "2000-01-01",
    mail: "mail1@gmail.com"
  },
  {
    pseudo: "user2",
    nom: "B",
    date_naissance: "2006-11-01",
    mail: "mail2@gmail.com"
  }
])

db.projet.insertMany([
  {
    _id: 1,
    titre: "ProjetMusique1",
    description: "projet de musique",
    objectif_financier: 100000,
    date_lancement: ISODate("2026-01-01"),
    type_projet: "artistique",
    medium_principal: "musique",
    incubateur_partenaire: ["Incub2"],
    roleProjet: [
      {membre: 1, role: "chef_projet"},
      {membre: 2, role: "developpeur"}
    ],
    evaluation: [
      {contributeur: "user1", description: "note projet musique", note: 5, date: ISODate("2026-02-11")}
    ],
    contribution: [
      {contributeur: "user1", date: ISODate("2026-02-01T10:00:00Z"), montant: 60000, id_contrepartie: 1},
      {contributeur: "user2", date: ISODate("2026-02-02T10:00:00Z"), montant: 70000 }
    ],
    contrepartie: [
      {id_contrepartie: 1, type_contrepartie: "physique", poids: 1, frais: 5, transporteur_nom: "Chronopost", transporteur_delai: 3}
    ]
  },
  {
    _id: 2,
    titre: "ProjetSyrie1",
    description: "projet humanitaire syrie",
    objectif_financier: 20000,
    date_lancement: ISODate("2008-05-18"),
    type_projet: "social",
    region_cible: "Syrie",
    ong: ["A1"],
    incubateur_partenaire: ["Incub1"],
    roleProjet: [
      {membre: 1, role: "designer"},
      {membre: 3, role: "developpeur"}
    ],
    evaluation: [
      {contributeur: "user2", description: "note projet peinture", note: 4, date: ISODate("2026-02-11")}
    ],
    contribution: [
      {contributeur: "user2", date: ISODate("2026-02-01T10:00:00Z"), montant: 100}
    ],
    contrepartie: [
      {id_contrepartie: 2, type_contrepartie: "numerique", format: "pdf", taille: 0.5}
    ]
  },
  {
    _id: 3,
    titre: "ProjetBDD1",
    description: "projet de base de donnees",
    objectif_financier: 150000,
    date_lancement: ISODate("2025-01-03"),
    type_projet: "technologique",
    type_innovation: "BDD",
    incubateur_partenaire: ["Incub2"],
    roleProjet: [
      {membre: 1, role: "chef_projet"},
      {membre: 2, role: "designer"}
    ],
    contribution: [
      { contributeur: "user1", date: ISODate("2025-10-02T10:00:00Z"), montant: 80 },
      { contributeur: "user2", date: ISODate("2025-10-02T10:00:00Z"), montant: 60 }
    ],
    evaluation: [
      {contributeur: "user1", description: "note projet BDD", note: 2, date: ISODate("2025-11-01")},
      {contributeur: "user2", description: "Bien", note: 4, date: ISODate("2025-11-01")}
    ]
  }
]);


db.projet.aggregate([
    { $match: { type_projet: "artistique", "roleProjet.membre": { $all: [1, 2] } } },
    { $addFields: { total: { $sum: "$contribution.montant" } } },
    { $match: { $expr: { $gt: ["$total", "$objectif_financier"] } } },
    { $project: { titre: 1, total: 1, objectif_financier: 1 } }
])

db.projet.aggregate([
  { $match: { type_projet: "social", ong: "A1" } },
  { $unwind: "$evaluation" },
  { $unwind: "$contribution" },
  { $match: { $expr: { $eq: ["$evaluation.contributeur", "$contribution.contributeur"] }, "contribution.montant": { $gt: 50 } } },
  { $group: { _id: null, moyenne: { $avg: "$evaluation.note" } } }
])

db.projet.aggregate([
  { $match: { incubateur_partenaire: { $exists: true }, "contrepartie.transporteur_nom": "Chronopost" } },
  { $project: { titre: 1, nb_users: { $size: { $setUnion: "$contribution.contributeur" } } } }
])



// Exemple d'insertion

db.projet.insertOne({
  _id: 4,
  titre: "ProjetMusique2",
  description: "deuxieme projet de musique",
  objectif_financier: 80000,
  date_lancement: ISODate("2026-04-01"),
  type_projet: "artistique",
  medium_principal: "musique",
  incubateur_partenaire: ["Incub3"],
  roleProjet: [ {membre: 1, role: "chef_projet"} ],
  evaluation: [],
  contribution: []
})

db.projet.find({ _id: 4 })


// Exemple de modification

db.projet.updateOne(
  { _id: 1 },
  { $set: { objectif_financier: 120000 } }
)

db.projet.find({ _id: 1 }, { titre: 1, objectif_financier: 1 })

// Exemple de supression

db.projet.deleteOne({ _id: 4 })

db.projet.find({ _id: 4 })



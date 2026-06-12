
from pymongo.errors import CollectionInvalid, OperationFailure, PyMongoError

try:
    from .server import get_database
except ImportError:
    from server import get_database


NUMBER_TYPES = ["int", "long", "double", "decimal"]
INTEGER_TYPES = ["int", "long"]


COLLECTIONS = {
    "Incubateur_partenaire": {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["nom", "annee_creation", "budget"],
            "properties": {
                "nom": {"bsonType": "string", "maxLength": 50},
                "annee_creation": {
                    "bsonType": INTEGER_TYPES,
                    "minimum": 1801,
                },
                "budget": {
                    "bsonType": NUMBER_TYPES,
                    "minimum": 0,
                    "exclusiveMinimum": True,
                },
            },
        }
    },
    "ONG": {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["numero", "nom", "pays"],
            "properties": {
                "numero": {"bsonType": "string", "maxLength": 50},
                "nom": {"bsonType": "string", "maxLength": 50},
                "pays": {"bsonType": "string", "maxLength": 50},
            },
        }
    },
    "Membre": {
        "$jsonSchema": {
            "bsonType": "object",
            "required": [
                "idMembre",
                "nom",
                "prenom",
                "date_naissance",
                "pays",
            ],
            "properties": {
                "idMembre": {"bsonType": INTEGER_TYPES},
                "nom": {"bsonType": "string", "maxLength": 50},
                "prenom": {"bsonType": "string", "maxLength": 50},
                "date_naissance": {"bsonType": "date"},
                "pays": {"bsonType": "string", "maxLength": 50},
            },
        }
    },
    "Contributeur": {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["pseudo", "nom", "date_naissance", "mail"],
            "properties": {
                "pseudo": {"bsonType": "string", "maxLength": 50},
                "nom": {"bsonType": "string", "maxLength": 50},
                "date_naissance": {"bsonType": "date"},
                "mail": {"bsonType": "string", "maxLength": 50},
            },
        }
    },
    "Transporteur": {
        "$jsonSchema": {
            "bsonType": "object",
            "required": ["idTransporteur", "nom", "delai"],
            "properties": {
                "idTransporteur": {"bsonType": INTEGER_TYPES},
                "nom": {"bsonType": "string", "maxLength": 50},
                "delai": {
                    "bsonType": INTEGER_TYPES,
                    "minimum": 0,
                },
            },
        }
    },
    "Projet": {
        "$and": [
            {
                "$jsonSchema": {
                    "bsonType": "object",
                    "required": [
                        "idProjet",
                        "titre",
                        "description",
                        "objectif_financier",
                        "date_lancement",
                        "type_projet",
                        "ongs_soutien",
                        "roles",
                        "contributions",
                        "evaluations",
                        "contreparties",
                    ],
                    "properties": {
                        "idProjet": {"bsonType": INTEGER_TYPES},
                        "titre": {"bsonType": "string", "maxLength": 50},
                        "description": {
                            "bsonType": "string",
                            "maxLength": 100,
                        },
                        "objectif_financier": {
                            "bsonType": NUMBER_TYPES,
                            "minimum": 0,
                            "exclusiveMinimum": True,
                        },
                        "date_lancement": {"bsonType": "date"},
                        "type_projet": {
                            "enum": ["technologique", "artistique", "social"]
                        },
                        "type_innovation": {
                            "bsonType": ["string", "null"],
                            "maxLength": 50,
                        },
                        "medium_principal": {
                            "bsonType": ["string", "null"],
                            "maxLength": 50,
                        },
                        "region_cible": {
                            "bsonType": ["string", "null"],
                            "maxLength": 50,
                        },
                        "incubateur_partenaire": {
                            "bsonType": ["string", "null"],
                            "maxLength": 50,
                        },
                        "ongs_soutien": {
                            "bsonType": "array",
                            "items": {"bsonType": "string"},
                            "uniqueItems": True,
                        },
                        "roles": {
                            "bsonType": "array",
                            "items": {
                                "bsonType": "object",
                                "required": ["idMembre", "nom_role"],
                                "additionalProperties": False,
                                "properties": {
                                    "idMembre": {"bsonType": INTEGER_TYPES},
                                    "nom_role": {
                                        "enum": [
                                            "chef_projet",
                                            "developpeur",
                                            "designer",
                                            "community_manager",
                                        ]
                                    },
                                },
                            },
                        },
                        "contributions": {
                            "bsonType": "array",
                            "items": {
                                "bsonType": "object",
                                "required": [
                                    "pseudoContributeur",
                                    "date",
                                    "montant",
                                ],
                                "additionalProperties": False,
                                "properties": {
                                    "pseudoContributeur": {
                                        "bsonType": "string"
                                    },
                                    "date": {"bsonType": "date"},
                                    "montant": {
                                        "bsonType": NUMBER_TYPES,
                                        "minimum": 0,
                                        "exclusiveMinimum": True,
                                    },
                                    "idContrepartie": {
                                        "bsonType": INTEGER_TYPES + ["null"]
                                    },
                                },
                            },
                        },
                        "evaluations": {
                            "bsonType": "array",
                            "items": {
                                "bsonType": "object",
                                "required": [
                                    "pseudoContributeur",
                                    "description",
                                    "note",
                                    "date",
                                ],
                                "additionalProperties": False,
                                "properties": {
                                    "pseudoContributeur": {
                                        "bsonType": "string"
                                    },
                                    "description": {
                                        "bsonType": "string",
                                        "maxLength": 100,
                                    },
                                    "note": {
                                        "bsonType": INTEGER_TYPES,
                                        "minimum": 1,
                                        "maximum": 5,
                                    },
                                    "date": {"bsonType": "date"},
                                },
                            },
                        },
                        "contreparties": {
                            "bsonType": "array",
                            "items": {
                                "bsonType": "object",
                                "required": [
                                    "idContrepartie",
                                    "type_contrepartie",
                                ],
                                "additionalProperties": False,
                                "properties": {
                                    "idContrepartie": {
                                        "bsonType": INTEGER_TYPES
                                    },
                                    "type_contrepartie": {
                                        "enum": ["numerique", "physique"]
                                    },
                                    "format": {
                                        "bsonType": ["string", "null"]
                                    },
                                    "taille": {
                                        "bsonType": NUMBER_TYPES + ["null"]
                                    },
                                    "poids": {
                                        "bsonType": NUMBER_TYPES + ["null"]
                                    },
                                    "frais": {
                                        "bsonType": NUMBER_TYPES + ["null"]
                                    },
                                    "idTransporteur": {
                                        "bsonType": INTEGER_TYPES + ["null"]
                                    },
                                },
                            },
                        },
                    },
                }
            },
            {
                "$or": [
                    {
                        "$and": [
                            {"type_projet": "technologique"},
                            {"type_innovation": {"$type": "string"}},
                            {
                                "$or": [
                                    {"medium_principal": {"$exists": False}},
                                    {"medium_principal": None},
                                ]
                            },
                            {
                                "$or": [
                                    {"region_cible": {"$exists": False}},
                                    {"region_cible": None},
                                ]
                            },
                            {"ongs_soutien": {"$size": 0}},
                        ]
                    },
                    {
                        "$and": [
                            {"type_projet": "artistique"},
                            {"medium_principal": {"$type": "string"}},
                            {
                                "$or": [
                                    {"type_innovation": {"$exists": False}},
                                    {"type_innovation": None},
                                ]
                            },
                            {
                                "$or": [
                                    {"region_cible": {"$exists": False}},
                                    {"region_cible": None},
                                ]
                            },
                            {"ongs_soutien": {"$size": 0}},
                        ]
                    },
                    {
                        "$and": [
                            {"type_projet": "social"},
                            {"region_cible": {"$type": "string"}},
                            {
                                "$or": [
                                    {"type_innovation": {"$exists": False}},
                                    {"type_innovation": None},
                                ]
                            },
                            {
                                "$or": [
                                    {"medium_principal": {"$exists": False}},
                                    {"medium_principal": None},
                                ]
                            },
                        ]
                    },
                ]
            },
            {
                "$nor": [
                    {
                        "contreparties": {
                            "$elemMatch": {
                                "type_contrepartie": "numerique",
                                "$or": [
                                    {"format": {"$exists": False}},
                                    {"format": None},
                                    {"taille": {"$exists": False}},
                                    {"taille": None},
                                    {"taille": {"$lte": 0}},
                                ],
                            }
                        }
                    },
                    {
                        "contreparties": {
                            "$elemMatch": {
                                "type_contrepartie": "physique",
                                "$or": [
                                    {"poids": {"$exists": False}},
                                    {"poids": None},
                                    {"poids": {"$lte": 0}},
                                    {"frais": {"$exists": False}},
                                    {"frais": None},
                                    {"frais": {"$lt": 0}},
                                    {"idTransporteur": {"$exists": False}},
                                    {"idTransporteur": None},
                                ],
                            }
                        }
                    },
                ]
            },
            {
                "$expr": {
                    "$and": [
                        {
                            "$eq": [
                                {"$size": "$roles"},
                                {
                                    "$size": {
                                        "$setUnion": [
                                            {
                                                "$map": {
                                                    "input": "$roles",
                                                    "as": "role",
                                                    "in": "$$role.idMembre",
                                                }
                                            },
                                            [],
                                        ]
                                    }
                                },
                            ]
                        },
                        {
                            "$eq": [
                                {"$size": "$evaluations"},
                                {
                                    "$size": {
                                        "$setUnion": [
                                            {
                                                "$map": {
                                                    "input": "$evaluations",
                                                    "as": "evaluation",
                                                    "in": "$$evaluation.pseudoContributeur",
                                                }
                                            },
                                            [],
                                        ]
                                    }
                                },
                            ]
                        },
                        {
                            "$eq": [
                                {"$size": "$contreparties"},
                                {
                                    "$size": {
                                        "$setUnion": [
                                            {
                                                "$map": {
                                                    "input": "$contreparties",
                                                    "as": "contrepartie",
                                                    "in": "$$contrepartie.idContrepartie",
                                                }
                                            },
                                            [],
                                        ]
                                    }
                                },
                            ]
                        },
                        {
                            "$setIsSubset": [
                                {
                                    "$map": {
                                        "input": "$evaluations",
                                        "as": "evaluation",
                                        "in": "$$evaluation.pseudoContributeur",
                                    }
                                },
                                {
                                    "$map": {
                                        "input": "$contributions",
                                        "as": "contribution",
                                        "in": "$$contribution.pseudoContributeur",
                                    }
                                },
                            ]
                        },
                        {
                            "$setIsSubset": [
                                {
                                    "$filter": {
                                        "input": {
                                            "$map": {
                                                "input": "$contributions",
                                                "as": "contribution",
                                                "in": {
                                                    "$ifNull": [
                                                        "$$contribution.idContrepartie",
                                                        None,
                                                    ]
                                                },
                                            }
                                        },
                                        "as": "idContrepartie",
                                        "cond": {
                                            "$ne": ["$$idContrepartie", None]
                                        },
                                    }
                                },
                                {
                                    "$map": {
                                        "input": "$contreparties",
                                        "as": "contrepartie",
                                        "in": "$$contrepartie.idContrepartie",
                                    }
                                },
                            ]
                        },
                    ]
                }
            },
        ]
    },
}


INDEXES = {
    "Incubateur_partenaire": [([("nom", 1)], {"unique": True})],
    "ONG": [([("numero", 1)], {"unique": True})],
    "Membre": [
        ([("idMembre", 1)], {"unique": True}),
        (
            [("nom", 1), ("prenom", 1), ("date_naissance", 1)],
            {"unique": True},
        ),
    ],
    "Contributeur": [
        ([("pseudo", 1)], {"unique": True}),
        ([("mail", 1)], {"unique": True}),
    ],
    "Transporteur": [([("idTransporteur", 1)], {"unique": True})],
    "Projet": [([("idProjet", 1)], {"unique": True})],
}


def create_or_update_collection(database, collection_name, validator):
    """Crée une collection ou met à jour son validateur si elle existe déjà."""
    try:
        database.create_collection(
            collection_name,
            validator=validator,
            validationLevel="strict",
            validationAction="error",
        )
        print(f"Collection {collection_name} créée.")
    except CollectionInvalid:
        database.command(
            {
                "collMod": collection_name,
                "validator": validator,
                "validationLevel": "strict",
                "validationAction": "error",
            }
        )
        print(f"Validateur de {collection_name} mis à jour.")


def create_indexes(database, collection_name):
    """Crée les index uniques associés à une collection."""
    collection = database[collection_name]

    for keys, options in INDEXES.get(collection_name, []):
        collection.create_index(keys, **options)


def create_collections():
    """Crée les collections MongoDB, leurs validateurs et leurs index."""
    database = get_database()

    if database is None:
        print("Erreur : impossible de se connecter à la base de données.")
        return

    try:
        for collection_name, validator in COLLECTIONS.items():
            create_or_update_collection(database, collection_name, validator)
            create_indexes(database, collection_name)

        print("Collections et index créés avec succès.")
    except (OperationFailure, PyMongoError) as error:
        print(f"Erreur lors de la création des collections : {error}")


if __name__ == "__main__":
    create_collections()

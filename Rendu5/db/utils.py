ALL_TABLES = [
    "Incubateur_partenaire",
    "Projet",
    "Artistique",
    "Technologique",
    "Social",
    "ONG",
    "ONGSoutientProjetSocial",
    "Contributeur",
    "Membre",
    "Evaluation",
    "Contrepartie",
    "Transporteur",
    "Physique",
    "Numerique",
    "Contribution",
    "Role",
]


def get_primary_keys(cur, table: str) -> list[str]:
    cur.execute(
        """
        SELECT kcu.column_name
        FROM information_schema.table_constraints tc
        JOIN information_schema.key_column_usage kcu
          ON tc.constraint_name = kcu.constraint_name
         AND tc.table_name = kcu.table_name
        WHERE tc.constraint_type = 'PRIMARY KEY'
          AND tc.table_name = %s
        ORDER BY kcu.ordinal_position
        """,
        (table.lower(),),
    )
    return [row[0] for row in cur.fetchall()]


def get_columns(cur, table: str) -> list[str]:
    """Retourne la liste ordonnée des colonnes d'une table via information_schema."""
    cur.execute(
        """
        SELECT column_name
        FROM information_schema.columns
        WHERE table_name = %s
        ORDER BY ordinal_position
        """,
        (table.lower(),),
    )
    return [row[0] for row in cur.fetchall()]

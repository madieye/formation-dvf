"""CI, track DuckDB : crée les tables brutes, vides, que lit ton projet dbt.

La CI n'a pas tes données (data/ n'est pas dans git). Pour que `dbt build --empty` puisse tout construire,
il suffit que chaque table brute existe, avec ses colonnes, même vide.

Une table par nom que ta source peut porter au fil de la formation (module 01, data loader, P7), toutes avec
les colonnes du DVF, plus les deux colonnes du data loader. Tu as fait P0 ? Ajoute ta table
valeurs_foncieres_dgfip_idf, avec ses propres colonnes.
"""
import duckdb

COLONNES = [
    "id_mutation",
    "date_mutation",
    "numero_disposition",
    "nature_mutation",
    "valeur_fonciere",
    "adresse_numero",
    "adresse_suffixe",
    "adresse_nom_voie",
    "adresse_code_voie",
    "code_postal",
    "code_commune",
    "nom_commune",
    "code_departement",
    "ancien_code_commune",
    "ancien_nom_commune",
    "id_parcelle",
    "ancien_id_parcelle",
    "numero_volume",
    "lot1_numero",
    "lot1_surface_carrez",
    "lot2_numero",
    "lot2_surface_carrez",
    "lot3_numero",
    "lot3_surface_carrez",
    "lot4_numero",
    "lot4_surface_carrez",
    "lot5_numero",
    "lot5_surface_carrez",
    "nombre_lots",
    "code_type_local",
    "type_local",
    "surface_reelle_bati",
    "nombre_pieces_principales",
    "code_nature_culture",
    "nature_culture",
    "code_nature_culture_speciale",
    "nature_culture_speciale",
    "surface_terrain",
    "longitude",
    "latitude",
    "nom_fichier",
    "date_insertion",
]   # les 40 colonnes du DVF, puis nom_fichier et date_insertion (data loader)

TABLES = ["valeurs_foncieres_idf", "valeurs_foncieres_idf_chargements", "valeurs_foncieres_france"]

con = duckdb.connect("data/immo.duckdb")   # « immo » : le nom de ta base dans sources.yml
con.execute("CREATE SCHEMA IF NOT EXISTS immo_raw")
definition = ", ".join(f'"{c}" VARCHAR' for c in COLONNES)
for table in TABLES:
    con.execute(f"CREATE OR REPLACE TABLE immo_raw.{table} ({definition})")
    print(f"immo_raw.{table} : vide, {len(COLONNES)} colonnes")

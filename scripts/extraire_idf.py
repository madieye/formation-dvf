"""Extrait l'Île-de-France d'un fichier DVF national — sans rien transformer.

Pourquoi ne pas tout charger ? Le fichier national fait ~3,5 millions de lignes
par année. En Sandbox BigQuery, chaque octet chargé est décompté À VIE de ton
quota de 10 Gio, même si tu supprimes la table ensuite. On ne charge donc que
ce dont on a besoin. (La France entière, ce sera pour le module P7.)

Usage, depuis la racine de ton repo :

    uv run python scripts/extraire_idf.py data/raw/full-2024.csv.gz
    → écrit data/raw/idf-2024.csv.gz

Ce script ne convertit RIEN : chaque valeur ressort telle qu'elle est entrée.
Donner un type à chaque colonne, c'est ton travail (défi 0 du module Exploration).
"""

import csv
import gzip
import sys
from pathlib import Path

DEPARTEMENTS = {"75", "77", "78", "91", "92", "93", "94", "95"}


def extraire(source: Path) -> Path:
    if not source.name.startswith("full-"):
        sys.exit(f"❌ {source.name} : j'attends un fichier national nommé full-ANNEE.csv.gz")
    cible = source.with_name(source.name.replace("full-", "idf-", 1))

    lues = gardees = 0
    with gzip.open(source, "rt", encoding="utf-8", newline="") as entree, \
         gzip.open(cible, "wt", encoding="utf-8", newline="") as sortie:
        # Un vrai parseur CSV, pas un `grep` : il sait qu'une virgule entre
        # guillemets ("Pierraille, pierrier") n'est pas un séparateur.
        lecteur = csv.reader(entree)
        ecrivain = csv.writer(sortie, lineterminator="\n")

        entete = next(lecteur)
        position = entete.index("code_departement")
        ecrivain.writerow(entete)

        for ligne in lecteur:
            lues += 1
            if ligne[position] in DEPARTEMENTS:
                ecrivain.writerow(ligne)
                gardees += 1

    def milliers(n: int) -> str:
        return f"{n:,}".replace(",", " ")

    print(f"✅ {source.name} : {milliers(lues)} lignes lues, {milliers(gardees)} gardées → {cible}")
    return cible


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage : uv run python scripts/extraire_idf.py data/raw/full-2024.csv.gz [autres fichiers…]")
    for chemin in sys.argv[1:]:
        extraire(Path(chemin))

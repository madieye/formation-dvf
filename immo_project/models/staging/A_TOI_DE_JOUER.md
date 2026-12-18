# Bronze : la source, typée et rangée

Ce dossier est vide, et c'est voulu : tout ce qui y entre, c'est toi qui l'écris (module [Exploration](https://github.com/mon-senior-data/formation-immobilier/tree/main/01-exploration), défi 0).

- `sources.yml` : tu présentes ta table brute à dbt.
- `stg_valeurs_foncieres/stg_valeurs_foncieres.sql` : la même donnée, à la même granularité, avec le bon type pour chaque colonne, seulement les colonnes utiles, chacune sous son nom de la source.
- `stg_valeurs_foncieres/stg_valeurs_foncieres.yml` : sa description et ses tests.

Un dossier par modèle, à son nom : le SQL et le YAML d'un modèle vivent ensemble. `sources.yml`, lui, reste à la racine de `staging/`.

dbt construit ce dossier dans le dataset `immo_staging`.

*La règle de la couche* : ici on type et on range, on ne décide rien. Pas de dédoublonnage, pas de nettoyage, pas d'agrégat : une ligne du fichier reste une ligne.

La carte des trois couches est dans le [module Setup](https://github.com/mon-senior-data/formation-immobilier/blob/main/00-setup/README.md#ton-projet-dbt-couche-par-couche).

# Silver : la donnée fiable

Ce dossier est vide, et c'est voulu : tout ce qui y entre, c'est toi qui l'écris.

## `int_ventes_nettoyees/int_ventes_nettoyees.sql`, le modèle clé

C'est la table de confiance de tout ton projet (module [Exploration](https://github.com/mon-senior-data/formation-immobilier/tree/main/01-exploration), défis 17-18). dbt la construit dans le dataset `immo_intermediate` :

- *une ligne par mutation* (dédoublonnée)
- *tes règles d'exclusion* des aberrations, documentées en commentaire
- *le prix au m²*, calculé sans division par zéro ni par NULL
- *les colonnes attendues* par la suite du parcours : le tableau est dans la partie 4a du module

Et son YAML, dans le même dossier (`int_ventes_nettoyees.yml`), avec, au minimum : `unique` + `not_null` sur `id_mutation`.

Au module P5, tu lui ajouteras les unit tests des pièges du DVF. Ils te diront si tu as bien travaillé ici.

*La règle de la couche* : c'est ici, et seulement ici, que vivent tes règles métier. Le silver lit le bronze (`stg_valeurs_foncieres`), jamais la table brute.

La carte des trois couches est dans le [module Setup](https://github.com/mon-senior-data/formation-immobilier/blob/main/00-setup/README.md#ton-projet-dbt-couche-par-couche).

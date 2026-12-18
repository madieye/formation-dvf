# Gold : les réponses

Ce dossier est vide, et c'est voulu : tout ce qui y entre, c'est toi qui l'écris.

- Un mart par problématique : `mart_prix_m2_commune` (P1), `mart_evolution_prix` (P2), `mart_simulateur_budget` (P3), `mart_opportunites` (P4).
- Chacun dans son dossier, à son nom, avec son YAML : `mart_prix_m2_commune/mart_prix_m2_commune.sql` et `mart_prix_m2_commune/mart_prix_m2_commune.yml`.

Tes marts ne sont pas rangés avec le reste : dbt les construit dans `immo_marts`, le seul dataset que tu exposes à ton dashboard.

*La règle de la couche* : un mart répond à une question, à la granularité de cette question (une commune, un trimestre…). Il lit le silver (`int_ventes_nettoyees`) ou un autre mart, jamais la table brute. Et il ne nettoie rien : si un mart a besoin d'une règle de nettoyage, sa place est dans le silver, où tous les autres en profiteront.

La carte des trois couches est dans le [module Setup](https://github.com/mon-senior-data/formation-immobilier/blob/main/00-setup/README.md#ton-projet-dbt-couche-par-couche).

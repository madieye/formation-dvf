# Mon projet Data : immobilier DVF

[![Formé avec Mon Senior Data](https://img.shields.io/badge/Form%C3%A9_avec-Mon_Senior_Data-1E3A5F?style=for-the-badge&labelColor=E8590C)](https://github.com/mon-senior-data)

> Repo de travail de la [Formation Data DVF](https://github.com/mon-senior-data/formation-immobilier). Remplace ce README par ta vitrine au fil de la formation : le module P8 t'explique comment.

## Démarrer

1. *Ce repo vient du template `immobilier-starter`* (bouton *Use this template*, pas un fork : c'est ton repo, ton historique, ton portfolio).
2. Suis le [module Setup](https://github.com/mon-senior-data/formation-immobilier/tree/main/00-setup) de la formation (track BigQuery ou DuckDB).
3. Installe dbt, puis configure ta connexion :
   ```bash
   uv init --bare --python 3.12 && uv add dbt-core dbt-bigquery   # ou dbt-duckdb
   cd immo_project
   cp profiles.yml.example profiles.yml    # ta connexion : elle reste sur ta machine, jamais dans git
   # édite profiles.yml : mets ton project id (🦆 DuckDB : remplace target: dev par target: duckdb)
   uv run dbt debug                        # tout vert ?
   ```

## Le workflow

- *Une branche par module* : `01-exploration`, `p1-prix-m2`, `p2-tendances`...
- *Une PR vers ton propre `main`* par livrable : le template de PR te guide.
- `uv run dbt build` **vert avant d'ouvrir la PR** (colle la sortie dedans).
- Demande ta review dans les [Discussions de la formation](https://github.com/mon-senior-data/formation-immobilier/discussions) → 🔍 Code Review, après avoir relu la PR de quelqu'un d'autre.
- Une question, un blocage ? La [discussion Q&A](https://github.com/orgs/mon-senior-data/discussions/2) est là pour ça.

## Mon avancement

Coche au fil de tes PR mergées : remplace ⬜ par ✅. Tout ce qui reste en ⬜, c'est ce qu'il te reste à faire. Les « Aller plus loin » de chaque module n'y sont pas : ce sont des pistes, pas des étapes.

| Étape | Fait | Défis de review | Mon post (facultatif) |
|---|---|---|---|
| [00 · Setup](https://github.com/mon-senior-data/formation-immobilier/tree/main/00-setup) | ⬜ | | |
| [01 · Exploration](https://github.com/mon-senior-data/formation-immobilier/tree/main/01-exploration) : défi 0, 25 défis SQL, silver | ⬜ | ⬜ 1 · ⬜ 2 | |
| [P1 · Le vrai prix du m²](https://github.com/mon-senior-data/formation-immobilier/tree/main/02-p1-prix-m2) | ⬜ | ⬜ 3 | |
| [P2 · Les tendances](https://github.com/mon-senior-data/formation-immobilier/tree/main/03-p2-tendances) | ⬜ | ⬜ 4 · ⬜ 5 | |
| [P0 · Le fichier d'origine](https://github.com/mon-senior-data/formation-immobilier/tree/main/p0-fichier-origine) *(hors-série, facultatif)* | ⬜ | ⬜ 11 | |
| [P3 · Le simulateur](https://github.com/mon-senior-data/formation-immobilier/tree/main/04-p3-simulateur-budget) | ⬜ | ⬜ 6 · ⬜ 7 | |
| [P4 · Les bonnes affaires](https://github.com/mon-senior-data/formation-immobilier/tree/main/05-p4-bonnes-affaires) | ⬜ | ⬜ 8 · ⬜ 9 | |
| [P5 · Industrialiser](https://github.com/mon-senior-data/formation-immobilier/tree/main/06-p5-industrialiser) | ⬜ | ⬜ 10 *(facultatif)* | |
| [P6 · Le data loader](https://github.com/mon-senior-data/formation-immobilier/tree/main/07-p6-data-loader) | ⬜ | | |
| [P7 · La France entière](https://github.com/mon-senior-data/formation-immobilier/tree/main/08-p7-france-entiere) | ⬜ | ⬜ 12 | |
| [P8 · Le dashboard final](https://github.com/mon-senior-data/formation-immobilier/tree/main/09-p8-dashboard-final) | ⬜ | | |

Un post publié ? Mets son lien dans la dernière colonne. Publier reste un choix : le [module 10](https://github.com/mon-senior-data/formation-immobilier/tree/main/10-linkedin) t'explique ce que ça peut t'apporter.

*Mon dashboard* : _lien à venir (P8)_

## Structure

```
immo_project/
├── dbt_project.yml        # la configuration du projet (fournie)
├── profiles.yml.example   # le modèle de ta connexion : à copier en profiles.yml (fourni)
├── models/
│   ├── staging/           # bronze : la source, typée et rangée (stg_valeurs_foncieres)
│   ├── intermediate/      # silver : la donnée fiable (int_ventes_nettoyees, le modèle clé)
│   └── marts/             # gold : un mart par problématique
├── analyses/              # tes requêtes d'exploration (les 25 défis du module 01), et defis-review/ : tes corrections des défis de review
└── tests/                 # tes tests singuliers (à partir de P2)
scripts/extraire_idf.py    # extrait l'Île-de-France d'un fichier DVF national (fourni)
docs/carnet/               # ton carnet : un fichier par module, tes réponses et tes décisions
docs/visuels/              # une capture par graphique demandé, glissée aussi dans ta PR
docs/posts/                # tes brouillons de posts, si tu publies
data/                      # données brutes + base DuckDB : ignoré par git, jamais commité
```

Ce starter te donne la structure et la plomberie : la configuration dbt, le script d'extraction, le template de PR, la CI. **Les trois dossiers de `models/` ne contiennent aucun modèle : tout le SQL et tout le YAML de ce repo seront les tiens.**

Chaque dossier a sa note `A_TOI_DE_JOUER.md`, qui rappelle le rôle de la couche et ce que tu y écriras. La carte complète est dans le [module Setup](https://github.com/mon-senior-data/formation-immobilier/blob/main/00-setup/README.md#ton-projet-dbt-couche-par-couche).


## Le Showcase

Tu as terminé P1 → P4 ? Ajoute ton projet au [Showcase de la formation](https://github.com/mon-senior-data/formation-immobilier/blob/main/SHOWCASE.md) : une ligne dans un tableau, une PR, et c'est ta première contribution à un projet public.

## Licence

Ce template est sous licence [MIT-0](LICENSE) : tu en fais ce que tu veux, sans rien devoir mentionner. Le repo que tu en tires est le tien : garde ce fichier, mets-y ton nom, ou choisis une autre licence.

La formation elle-même (ses modules, ses défis, ses exercices) n'est pas dans ce template : elle est gratuite pour qui apprend, et ne se vend pas. Qui peut s'en servir, et quand demander : [UTILISATION.md](https://github.com/mon-senior-data/formation-immobilier/blob/main/UTILISATION.md).

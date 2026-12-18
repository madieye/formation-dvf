## La problématique

<!-- En une phrase : à quelle question ce livrable répond-il ? -->

## Mes choix (et pourquoi)

<!-- Les 2-3 décisions non évidentes : médiane vs moyenne ? seuils d'exclusion ?
     granularité ? Un reviewer doit pouvoir challenger tes choix, pas les deviner.
     L'essentiel ici ; le détail reste dans ton carnet (docs/carnet/). -->

-
-

## Mon insight

<!-- Le résultat en une phrase, comme tu le dirais à ton client.
     Si tu publies, c'est aussi la matière de ton post. -->

## Le défi de review du module

<!-- Si le module en propose un (section « Le défi de review »). Écris-la comme
     une vraie review : un reviewer doit pouvoir la suivre sans ouvrir le défi. -->

- *Le bug* :
- *Son impact* :
- *Le test qui l'attrape* :

## Checklist

- [ ] `uv run dbt build` est **vert** en local (sortie collée ci-dessous)
- [ ] Chaque nouveau modèle a au moins un test (`not_null` + `unique` sur la clé)
- [ ] Les colonnes calculées sont documentées dans le YAML
- [ ] J'ai passé le [quiz-me](https://github.com/mon-senior-data/formation-immobilier/blob/main/prompts/quiz-me.md) (bilan ci-dessous)
- [ ] J'ai reviewé la PR de quelqu'un d'autre avant de demander la mienne

<details>
<summary>Sortie de <code>dbt build</code></summary>

```
(colle ici)
```

</details>

## 🤖 Part de l'IA

<!-- Le champ le plus important : dire ce que l'IA a fait et ce que tu en as gardé, c'est une compétence à part entière.
     Pas d'IA sur ce module ? Écris-le, avec ta raison : c'est une réponse tout aussi valable. -->

- *Ce que l'IA a généré* :
- *Ce que j'ai corrigé ou refusé (et pourquoi)* :
- *Le prompt qui a le mieux marché* :
- *Bilan du quiz-me* : ce que je maîtrise / ce que j'ai consolidé avant cette PR

## Pour mon reviewer

<!-- Où veux-tu un œil en particulier ? Quel choix te semble le plus discutable ? -->

- *Où j'ai bloqué, ce que je n'ai pas encore compris* :
  <!-- C'est attendu, pas un aveu : c'est souvent là que la review t'apporte le plus. -->

# Note d'impact : lot C-Requetes-SQL-2 — classement lecture/écriture

## Contexte

Suite de C-Requetes-SQL-1 (C8/C9/C11, mergé PR #99). Reprend **C10** — classement lecture/écriture
des requêtes, pastille « écrit » sur la carte, filtres « Toutes »/« Lecture »/« Écriture »/
« Inutilisées » dans la bibliothèque.

**C7** (indicateur « modifiée, non enregistrée » en haut à droite de l'éditeur + repère `accent`
dans la marge des lignes modifiées + confirmation avant de quitter une requête modifiée) reste hors
périmètre de ce lot : en relisant la maquette de près, le repère en marge demande de suivre quelles
lignes ont changé depuis le dernier enregistrement — `QTextBlock.revision()` de Qt (compte une
révision de document par bloc, déjà l'outil documenté par Qt pour ce cas précis dans son exemple
"Code Editor") rend ça possible sans diff fait main, mais ça touche la gouttière de
`ui/sql_editor.py` (peinture personnalisée, zone plus sensible que le reste de cet écran) — à
traiter dans sa propre slice plutôt que mélangé à C10, sans rapport.

## Ce que le lot change

- Nouvelle fonction `classify_sql(sql_text: str) -> str` (`ui/sql_editor.py`, utilise `sqlparse`,
  déjà une dépendance du projet) : « READ » si le texte est une seule instruction SELECT (CTE
  `WITH … SELECT` compris — `sqlparse` la classe déjà SELECT, vérifié), « WRITE » sinon (plusieurs
  instructions, INSERT/UPDATE/DELETE/CREATE/…, ou texte non reconnu). Même règle d'acceptation que
  la règle 1 de C1 (aperçu des résultats), simplement reclassée plutôt que rejetée — C1 lui-même
  n'est pas construit, seule cette analyse est reprise, de façon autonome (pas d'appel à
  `SqlConnector`, pas de connexion).
- **Choix non précisé par la fiche, documenté ici** : une requête vide (fraîchement créée) est
  classée « READ » — neutre, elle n'écrit rien, et ne mérite pas la pastille « écrit » avant même
  d'avoir été remplie. Cohérent avec la carte "NOUVELLE_REQUETE_2" de la maquette, qui ne montre
  aucune pastille lecture/écriture.
- Une pastille « écrit » (bordure/texte `warning`/`border_warning`, correspondance la plus proche
  du `#5a4416`/`#E8B339` de la maquette dans `COLORS`) apparaît sur la carte d'une requête classée
  « WRITE », entre son nom et la pastille d'usage (`_QueryCard`). Aucune pastille pour une requête
  « READ » (comme la maquette, où seule « Purge staging ventes » en a une).
- Une rangée de 4 pastilles filtrantes (« Toutes » / « Lecture » / « Écriture » / « Inutilisées »)
  apparaît dans la bibliothèque, entre la recherche et le bouton « + Nouvelle requête » (ordre de
  la maquette). Se combine avec la recherche déjà existante (une carte doit satisfaire les deux).
  « Inutilisées » filtre sur le compte d'usage déjà calculé (`usage_count == 0`), pas une nouvelle
  donnée.

## Fichiers touchés

| Fichier | Nature du changement |
|---|---|
| `ui/sql_editor.py` | nouvelle fonction `classify_sql` |
| `ui/main_window/queries_view.py` | `_QueryCard` : pastille « écrit » ; `_build_sidebar` : rangée de filtres ; `_apply_search_filter` étendu |
| `tests/test_sql_editor_widget.py` | tests ajoutés (`classify_sql`) |
| `tests/test_queries_view_workshop.py` | tests ajoutés (pastille, filtres, combinaison avec la recherche) |

Aucune nouvelle dépendance (`sqlparse` déjà utilisé par `format_sql`).

## Base de données
Aucun changement de schéma — la classification est calculée à l'affichage, jamais stockée.

## Format d'export
Aucun changement.

## Heures affichées
Aucune heure affichée par ce lot.

## Noms publics
Aucun changement de nom public existant. `classify_sql` est une nouvelle fonction publique du
module `ui/sql_editor.py`.

## Tests
- Tests existants concernés : `tests/test_queries_view_workshop.py`, `tests/test_sql_editor_widget.py`
  (doivent rester verts sans modification — aucune structure ni texte déjà figé n'est touché).
- Tests ajoutés : `classify_sql` sur SELECT/WITH…SELECT/INSERT/DELETE/plusieurs instructions/vide ;
  pastille « écrit » présente/absente selon la classification ; filtre Lecture/Écriture/Inutilisées
  isole les bonnes cartes ; combinaison filtre + recherche.

## Dépendances et build
Aucune.

## Risques et retour arrière
Risque faible : calcul en lecture seule sur du texte déjà chargé, aucune écriture. Retour arrière :
revert du commit.

## Questions ouvertes
Le choix de couleur (`warning`/`border_warning` au lieu d'une clé dédiée pour `#5a4416`/`#E8B339`)
et le classement d'une requête vide en « READ » sont des choix d'implémentation documentés
ci-dessus, pas des questions bloquantes.

# Note d'impact : lot C-Requetes-SQL-3 — mention « lecture seule (SELECT) »

## Ce que le lot change
- Complète C10 (déjà mergé, lot C-Requetes-SQL-2) : la barre d'état de l'atelier SQL affiche
  « lecture seule (SELECT) » quand la requête ouverte est classée « READ » par `classify_sql`
  — mention présente dans la maquette (`SQL.html`, pied de page : « ligne 12, col 31 » ·
  « 14 lignes » · « lecture seule (SELECT) ») mais oubliée lors de l'implémentation initiale de
  C10, qui ne couvrait que la pastille « écrit » et les 4 filtres.
- Rien n'est affiché quand la requête est classée « WRITE » (la pastille « écrit » sur la carte
  suffit, pas de redondance dans la barre d'état — la maquette ne montre pas d'équivalent pour
  une requête d'écriture).
- La mention se met à jour en direct avec le texte de l'éditeur, comme `lbl_position` et
  `lbl_line_count` (même connexion `textChanged`).

## Fichiers touchés
| Fichier | Nature du changement |
|---|---|
| `ui/main_window/queries_view.py` | Nouveau `QLabel` `lbl_readonly` dans la barre d'état de l'atelier (après `lbl_line_count`) ; mis à jour dans `_update_editor_status` via `classify_sql(self.editor.text())` |
| `tests/test_queries_view_workshop.py` | Tests ajoutés pour la mention |

## Base de données
Aucun changement de schéma.

## Format d'export
Aucun changement.

## Heures affichées
Aucune heure affichée par ce lot.

## Noms publics
Aucun renommage. Ajout pur : `self.lbl_readonly` sur `QueriesView`.

## Tests
- Tests existants concernés : `tests/test_queries_view_workshop.py` (barre d'état de l'atelier,
  `test_editor_status_bar_shows_cursor_position_and_line_count`, tests de couleur/fond des
  labels de statut) — aucun ne fixe le contenu de `lbl_readonly`, donc aucune assertion à
  modifier.
- Tests ajoutés : mention affichée pour une requête SELECT, absente pour une requête
  d'écriture (INSERT/UPDATE/DELETE/CREATE), mise à jour en direct quand le texte de l'éditeur
  change de nature (SELECT → DELETE et inversement).

## Dépendances et build
Aucune nouvelle dépendance (`classify_sql` existe déjà dans `ui/sql_editor.py`, lot
C-Requetes-SQL-2).

## Risques et retour arrière
Changement d'affichage pur, aucun risque pour la base ou l'export. Retour arrière : revert du
commit du lot.

## Questions ouvertes
Aucune — la maquette donne le texte exact et la fonction de classement existe déjà.

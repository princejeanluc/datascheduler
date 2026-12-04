# Note d'impact : lot C-Historique-4 — recherche dans le journal des modifications

## Ce que le lot change
- **C12** de la fiche Historique : un champ de recherche « Nom, détail… » au-dessus du tableau
  de l'onglet « Journal des modifications », placé comme sur la maquette
  (`Historique-modifications.html`) — à gauche de l'emplacement des filtres par catégorie (C13,
  « pastille », bloqué par B6, non construit ici).
- Filtre les lignes déjà chargées (`db.get_audit_events(limit=200)`) par sous-chaîne insensible
  à la casse, sur la colonne « Élément » (`event.pipeline_name`) et la colonne « Ce qui a
  changé » (texte déjà traduit par `_translate_audit_detail`) — correspond au placeholder
  « Nom, détail… ». Pas de nouvelle requête `db.*` : même filtrage client que le reste de
  l'écran (`_apply_filters`, `_set_usage_filter` côté Requêtes SQL).
- Le message « Aucun événement enregistré pour l'instant. » reste affiché seulement quand la
  liste chargée est vide ; une recherche sans résultat laisse le tableau vide sans ce message
  (il parlerait d'absence de données, pas d'absence de correspondance) — à vérifier à l'usage,
  sinon un second message « Aucun résultat » sera ajouté.

## Fichiers touchés
| Fichier | Nature du changement |
|---|---|
| `ui/main_window/history_view.py` | Nouveau `QLineEdit` `self.inp_mod_search` dans `mod_page` ; `_refresh_audit_log` filtre `events` avant de construire la table |
| `tests/test_history_audit_log.py` | Tests ajoutés |

## Base de données
Aucun changement de schéma — lecture seule sur une requête déjà existante.

## Format d'export
Aucun changement.

## Heures affichées
Aucune heure nouvelle ; la colonne « Quand » existante continue de passer par `fmt_datetime`.

## Noms publics
Aucun renommage. Ajout pur : `self.inp_mod_search` sur `HistoryView`.

## Tests
- Tests existants concernés : `tests/test_history_audit_log.py` (construction/traduction/
  couleur de `_build_audit_table`, rafraîchissement) — aucune assertion ne fixe un nombre de
  lignes affichées par défaut qui serait cassé par un filtre vide.
- Tests ajoutés : la recherche isole une ligne par son élément, isole une ligne par un mot du
  détail, une recherche sans correspondance vide le tableau, une recherche effacée restaure
  toutes les lignes.

## Dépendances et build
Aucune.

## Risques et retour arrière
Changement d'affichage pur côté client, aucun risque pour la base ou l'export. Retour arrière :
revert du commit du lot.

## Questions ouvertes
Aucune contradiction fiche/code/maquette — C12 est listé « sans pastille, absente du code »,
sans dépendance.

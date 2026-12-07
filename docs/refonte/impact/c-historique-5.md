# Note d'impact : lot c-historique-5 — Période et pagination du tableau Exécutions (B4 + C1 + C2)

## Origine
Signalement utilisateur : la visibilité devient « invivable » quand les pipelines et l'historique
s'accumulent. Cause identifiée : `HistoryView.refresh()` charge `db.get_recent_runs(limit=100)` —
les 100 runs les plus récents, tous pipelines confondus, sans filtre de période ni pagination.
Plus il y a de pipelines actifs, plus cette fenêtre de 100 lignes couvre une période courte, et un
pipeline peu fréquent peut disparaître de la vue sans aucun signal (pas de « voir plus »). La
recherche et les filtres de statut/pipeline ne portent que sur ce qui est déjà chargé : un run plus
ancien que la fenêtre est introuvable, pas juste absent.

C'est le besoin **B4** de la fiche Historique, qui débloque **C1** (sélecteur de période) et **C2**
(pied de pagination « charger les suivantes »).

## Ce que le lot change
- Le tableau « Exécutions » se charge désormais par **période** (24 h / 7 j / 30 j / 90 j, bouton
  actif par défaut « 7 j », comme la maquette) au lieu d'un flux brut des 100 derniers runs tous
  pipelines confondus.
- Un pied sous le tableau affiche « N exécutions sur <période> » et un lien « charger les
  suivantes » qui ajoute la page suivante (100 runs) sans recharger ni dupliquer les lignes déjà
  affichées, visible seulement s'il reste des runs au-delà de ce qui est chargé.
- Les filtres de statut, de pipeline et la recherche libre restent **inchangés** : toujours
  appliqués côté client sur ce qui est chargé (comme aujourd'hui), simplement sur un ensemble
  borné par la période plutôt que par un compte fixe de 100.
- `db.get_recent_runs` n'est pas modifié (toujours utilisé par `dashboard_view.py` et
  `core/scheduler.py`, hors périmètre) : deux nouvelles fonctions s'ajoutent à côté.

## Écart volontaire avec la maquette
- Le bouton « Période… » (sélecteur de dates libre) n'est **pas construit** dans ce lot : aucun
  composant de sélection de date/plage n'existe encore ailleurs dans l'application, et en créer un
  dépasse la correction du problème signalé. Seuls 24 h / 7 j / 30 j / 90 j sont construits. Je le
  note ici plutôt que de bloquer le lot dessus — à reprendre séparément si besoin.
- Sur la maquette, le sélecteur de période est sur sa propre ligne, sous la ligne recherche +
  filtre pipeline + statut. Même simplification déjà faite pour cette ligne de filtres (statut +
  pipeline + recherche tenus sur une seule `QHBoxLayout`) : le sélecteur de période est ajouté en
  une seconde ligne juste au-dessus de la carte « Fréquence d'exécution », pas recomposé pixel
  pour pixel.
- Le texte du pied de maquette mélange la légende de C10 (« Le trait pointillé… ») avec le compte
  et le lien de pagination sur une seule ligne. C10 dépend de B5 (non fait) et n'est pas dans ce
  lot : seul « N exécutions sur <période> · charger les suivantes » est repris.

## Fichiers touchés
| Fichier | Nature du changement |
|---|---|
| `database/db_manager.py` | `_migrate` : index `ix_pipeline_runs_started_at` (additif). Deux nouvelles fonctions : `get_runs_page(since, offset, limit)`, `count_runs_since(since)` — nommée `_since` pour ne pas entrer en collision avec `count_runs(pipeline_id)`, déjà existante (nombre total d'exécutions d'UN pipeline, lot A-Pipelines) et silencieusement écrasée lors d'un premier essai, détecté par `test_db_manager.py::test_count_runs`. |
| `ui/main_window/history_view.py` | Sélecteur de période (nouveau, pattern repris de `resources_view.py::_set_active_range`), pied de pagination, `refresh()` découpé pour charger la première page bornée par la période, `_append_runs()` extrait pour réutiliser la construction des lignes/en-têtes de jour entre le premier chargement et « charger les suivantes ». |
| `tests/test_history_status_filter_and_navigation.py` | Tests ajoutés pour le sélecteur de période et la pagination. |
| `tests/test_db_manager.py` | Tests ajoutés pour `get_runs_page` et `count_runs`. |

## Base de données
- Changement de schéma : un **index** seulement (`CREATE INDEX IF NOT EXISTS
  ix_pipeline_runs_started_at ON pipeline_runs(started_at)`), pas de colonne, pas de table. Un
  index ne change ni le contenu ni la forme des lignes.
- Une base 0.45.0 s'ouvre sans erreur : `CREATE INDEX IF NOT EXISTS` est sans effet si l'index
  existe déjà, et ne touche à aucune donnée existante — vérifié par les tests `test_db_manager.py`
  existants qui ouvrent une base migrée.
- L'ancien worker tolère le nouveau schéma : oui, un index est invisible à tout code qui ne fait
  pas de `PRAGMA index_list` explicitement ; aucun comportement de lecture/écriture ne change pour
  l'ancien worker.

## Format d'export
Aucun changement (les runs ne sont pas exportés, `CURRENT_SCHEMA_VERSION` reste 3).

## Heures affichées
Le sélecteur de période calcule `since = datetime.utcnow() - timedelta(hours=...)` — une fenêtre
glissante en UTC (temps de stockage), pas un découpage par jour calendaire : aucune conversion de
fuseau à faire ici, contrairement à B7 (hors périmètre, jours calendaires). Les heures affichées
dans le tableau (colonne Heure) continuent de passer par `fmt_time` (A13), inchangé.

## Noms publics
Aucun renommage. `get_recent_runs` reste tel quel (appelants : `dashboard_view.py`,
`core/scheduler.py`) ; `get_runs_page`/`count_runs_since` sont de nouvelles fonctions, aucun
appelant existant à adapter. `count_runs(pipeline_id)` (lot A-Pipelines) n'est pas touchée.

## Tests
- Tests existants concernés (grep sur `history_view.py`, `db_manager.py` côté runs) :
  `test_history_status_filter_and_navigation.py`, `test_history_audit_log.py`,
  `test_history_run_panel.py`, `test_history_view_graph_link.py`, `test_db_manager.py`,
  `test_activity_stats.py`. Tous créent des runs avec un `started_at` implicite (« maintenant »),
  donc dans la fenêtre par défaut de 7 jours : aucune assertion à assouplir.
- Tests ajoutés : sélecteur de période actif par défaut sur « 7 j » et qui change la requête ;
  pied « N exécutions sur … » avec le bon compte ; « charger les suivantes » ajoute la page
  suivante sans doublon ni perte des lignes déjà affichées ; `get_runs_page`/`count_runs` avec et
  sans `since`, pagination par `offset`/`limit` sans doublon.

## Dépendances et build
Aucune.

## Risques et retour arrière
- Un utilisateur qui cherche un run plus ancien que la période active (par défaut 7 j) doit élargir
  la période (90 j) ou cliquer « charger les suivantes » plusieurs fois — net progrès par rapport
  à aujourd'hui (impossible d'aller au-delà des 100 derniers runs, point final), mais la recherche
  reste locale à ce qui est chargé, pas une recherche serveur plein historique. Documenté comme
  limite connue plutôt que résolu entièrement.
- Retour arrière : l'index est inoffensif à laisser même si le lot est annulé ; revenir en arrière
  reviendrait à restaurer l'ancien `refresh()` (un seul `git revert`), sans migration à défaire.

## Questions ouvertes
Aucune contradiction fiche/code/maquette au-delà de l'écart volontaire déjà noté plus haut
(« Période… », regroupement de lignes, texte de pied partagé avec C10).

## Addendum : défilement imbriqué des tableaux (même lot, même branche)
Retour utilisateur sur une capture du lot : même en filtrant, un tableau qui renvoie beaucoup de
lignes laissait peu de place visible — le `QTableWidget` ("Exécutions" comme "Journal des
modifications") gardait son `sizeHint` par défaut (quelques lignes) et affichait sa **propre**
barre de défilement, imbriquée dans le défilement global de la page (`QScrollArea`, point 12 de
« À garder tel quel » de la fiche).

Corrigé par un helper partagé `ui/main_window/widgets.py::_size_table_to_rows(table, max_rows=20)`
à deux régimes, discuté et choisi avec l'utilisateur :
- **jusqu'à 20 lignes visibles** : le tableau grandit exactement à la hauteur de son contenu, sans
  barre de défilement propre — la page entière défile pour voir le reste (comportement du premier
  correctif, conservé pour les petites listes).
- **au-delà** : la hauteur se plafonne à 20 lignes et le tableau retrouve sa propre barre de
  défilement, pour éviter qu'une liste nombreuse pousse la page à une hauteur démesurée. Voir plus
  que ce qui est chargé se fait alors en paginant explicitement ("charger les suivantes", C2), pas
  en laissant le tableau grandir sans fin.
- `_RUNS_PAGE_SIZE` (B4/C2) passe de 100 à 50 : une page entière du tableau "Exécutions" reste
  consultable par défilement interne sans avoir à recharger. `get_audit_events(limit=200)` reste
  inchangée (plafond déjà existant, hors de ce correctif).

Recalculé à chaque `_apply_filters()` (Exécutions) ou reconstruction (`_build_audit_table`,
Journal des modifications). Aucun impact base/export/heures. Tests ajoutés :
`test_exec_table_has_no_internal_scrollbar_and_grows_with_visible_rows`,
`test_exec_table_caps_height_and_scrolls_internally_beyond_the_row_limit`,
`test_audit_table_has_no_internal_scrollbar_and_grows_with_rows`,
`test_audit_table_caps_height_and_scrolls_internally_beyond_the_row_limit`.

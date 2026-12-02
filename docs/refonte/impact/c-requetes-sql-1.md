# Note d'impact : lot C-Requetes-SQL-1 — Ctrl S, confirmation d'import, barre d'état

## Contexte

Premier lot Lot C de l'écran Requêtes SQL (`docs/refonte/ecrans/Requetes-SQL.md`), après son Lot A
(mergé). `LOTS.md` étape 4 place C-Requetes-SQL en 3e position (après C-Historique, C-Aujourdhui —
ce dernier bloqué par P9 « à trancher »), gatée par `DECISIONS.md::P12` (« par défaut », ne bloque
pas). Reprend les trois items Lot C de la fiche qui ne dépendent d'aucun lot B ni d'un autre item C
et n'introduisent aucune nouvelle fonction `core`/`database` :

- **C8** — Ctrl S enregistre, affiché dans le bouton « Enregistrer ».
- **C9** — Confirmation avant « Importer .sql » quand l'éditeur n'est pas vide.
- **C11** — Barre d'état « ligne 12, col 31 » et « 14 lignes ».

**C7** (indicateur « modifiée, non enregistrée » + repère en marge + confirmation avant de quitter
une requête modifiée) et **C10** (classement lecture/écriture, pastille « écrit », filtres, besoin
d'une nouvelle fonction `classify_sql`) restent hors périmètre : tous deux plus larges (état de
modification suivi à travers tout l'écran pour C7 ; nouvelle fonction d'analyse + UI de la carte
et de la bibliothèque pour C10) — prochaine slice. C1/C2/C3/C4/C5/C6/C12 dépendent de B1-B4 (pas
faits) ou de C1 lui-même : hors périmètre, cf. fiche.

## Ce que le lot change

- **C8** : `Ctrl+S`, le focus étant dans l'éditeur, appelle `_on_save_query` (même fonction que le
  bouton) — `QShortcut` posé directement sur `self.editor.editor` (le `_CodeEditor` sous-jacent,
  déjà documenté comme exposé pour cet usage : « .editor expose le QPlainTextEdit sous-jacent pour
  un appelant qui a besoin d'un accès direct »), depuis `queries_view.py` — aucun changement dans
  `sql_editor.py`, aucune nouvelle Signal/API publique. Même patron que `pipelines_view.py`
  (`QShortcut(QKeySequence("Ctrl+N"), ...)`). Un petit label muet « Ctrl S » apparaît à côté du
  bouton « Enregistrer » — même patron visuel que `settings_view.py` (`ctrl_s_hint`), pas la
  variante deux-graisses-dans-le-bouton de la maquette (`QPushButton` ne supporte pas un texte à
  mise en forme mixte sans widget personnalisé ; écart mineur documenté, cohérent avec un autre
  écran déjà livré).
- **C9** : si `self.editor.text().strip()` n'est pas vide au moment de cliquer « Importer un
  .sql », une boîte de confirmation (Oui/Non) précède le remplacement. Texte proposé (la fiche ne
  donne pas de texte précis, seul `SQL` est cité comme frame) : « Le contenu actuel de l'éditeur
  sera remplacé par le fichier importé. Continuer ? ».
- **C11** : deux labels Mono dans la barre d'état (avant `lbl_usage`, à gauche, dans l'ordre de la
  maquette) : « ligne N, col M » (1-indexé, `textCursor().blockNumber()+1`/`columnNumber()+1`) et
  « N lignes » (`document().blockCount()`), mis à jour sur `cursorPositionChanged` et
  `textChanged` (le nombre de lignes change aussi sans déplacer le curseur, ex. un collage en fin
  de texte).

## Fichiers touchés

| Fichier | Nature du changement |
|---|---|
| `ui/main_window/queries_view.py` | `_build_workshop` : labels C11, label `Ctrl S`, `QShortcut("Ctrl+S")` sur `self.editor.editor`, confirmation C9 dans `_on_import_sql` |
| `tests/test_queries_view_workshop.py` | tests ajoutés (C8, C9, C11) |

Aucune nouvelle fonction `database`/`core`.

## Base de données
Aucun changement de schéma.

## Format d'export
Aucun changement.

## Heures affichées
Aucune heure affichée par ce lot.

## Noms publics
Aucun changement de nom public existant.

## Tests
- Tests existants concernés : `tests/test_queries_view_workshop.py`, `tests/test_sql_editor_widget.py`,
  `tests/test_sql_query_dialog.py` (doivent rester verts sans modification — aucun des trois items
  ne change une structure, un nom de colonne ou un texte déjà figé par un test).
- Tests ajoutés (`tests/test_queries_view_workshop.py`) : import confirmé/annulé selon le contenu
  de l'éditeur (C9) ; ligne/colonne et nombre de lignes mis à jour après frappe (C11) ; `Ctrl+S`
  déclenche l'enregistrement (C8).

## Dépendances et build
Aucune. `QShortcut`/`QKeySequence` déjà importés et utilisés ailleurs (`pipelines_view.py`,
`sql_editor.py`).

## Risques et retour arrière
Risque faible : raccourci clavier scopé au widget éditeur (pas un raccourci global qui
intercepterait Ctrl+S ailleurs dans l'appli), confirmation supplémentaire avant une action
destructive existante, deux labels d'affichage. Retour arrière : revert du commit.

## Questions ouvertes
Aucune contradiction fiche/code/maquette bloquante. Le texte de confirmation C9 et le rendu du
raccourci C8 (label séparé plutôt que texte à deux graisses dans le bouton) sont des choix
d'implémentation documentés ci-dessus, pas des questions ouvertes de la fiche.

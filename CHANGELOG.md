# Changelog

Tous les changements notables de DataScheduler sont documentés dans ce fichier.

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), numérotation selon
[SemVer](https://semver.org/lang/fr/) : `MAJOR.MINOR.PATCH`.

## Politique de version

- **PATCH** (`0.2.x`) — correctif de bug, sans nouvelle fonctionnalité ni changement de
  comportement visible (ex : un chevauchement visuel, une donnée mal résolue).
- **MINOR** (`0.x.0`) — nouvelle fonctionnalité rétrocompatible : nouveau type d'étape, nouvel
  écran, nouvelle option de configuration. Les pipelines et exports existants continuent de
  fonctionner sans modification.
- **MAJOR** (`x.0.0`) — changement de paradigme ou rupture de compatibilité : un format d'export
  qui ne se relit plus tel quel, une étape ou un profil supprimé, un changement du modèle
  d'exécution qui demande une action de l'utilisateur.

Ce fichier est mis à jour à chaque commit qui change un comportement visible par l'utilisateur
(nouvelle fonctionnalité, correctif, dépréciation) — pas pour du refactoring pur ou des tests.
Les entrées s'accumulent sous **[Non publié]** jusqu'à ce que `version.py` soit incrémentée ; à
ce moment la section est renommée avec le numéro et la date de version.

`CURRENT_SCHEMA_VERSION` (`database/export_import.py`) est un numéro **indépendant** de
`__version__` : il ne suit que la structure du bundle `.dspipeline` exporté (voir sa docstring),
pas l'ensemble des types d'étape/profil qu'il peut référencer à l'intérieur. Ce deuxième aspect
est couvert séparément par une vérification de compatibilité au moment de l'import (voir plus
bas pour son introduction).

## [Non publié]

### Documentation
- **Livre de KULU** (`docs/livre/`) — 13 planches illustrées qui expliquent le fonctionnement de
  l'application d'après le code de la version 0.64.0 : pipelines, écrans, Atelier, types
  d'étapes, variables et expressions, passerelles, connexions et secrets, planification, moteur,
  mode arrière-plan, suivi et partage, architecture. Captures réelles de l'application.
- README et `docs/*.md` remis à jour (18 types d'étapes, signature `run()` avec
  `cancel_event`, moteur en graphe, dépendances) ; les documents de cadrage d'origine et
  `docs/documentation.html` sont marqués comme historiques.

## [0.67.0] - 2026-12-07

### Ajouté
- **Refonte, lot C-Historique-5** — le tableau « Exécutions » de l'Historique se charge
  maintenant par période (24 h / 7 j / 30 j / 90 j, 7 j par défaut) plutôt qu'un flux brut des
  100 derniers runs tous pipelines confondus, qui pouvait rendre un pipeline peu actif invisible
  sans aucun signal quand les pipelines et l'historique s'accumulent. Un pied « N exécutions sur
  <période> · charger les suivantes » permet de paginer au-delà de la première page.
- Les tableaux « Exécutions » et « Journal des modifications » de l'Historique grandissent
  maintenant avec le nombre de lignes visibles jusqu'à 20 lignes (c'est alors la page entière qui
  défile, un seul défilement au lieu de deux imbriqués), puis se plafonnent et retrouvent leur
  propre défilement au-delà — pour voir plus, on pagine (« charger les suivantes »).

## [0.66.0] - 2026-12-07

### Ajouté
- **Refonte, lot C-Historique-4** — dans l'onglet « Journal des modifications » de
  l'Historique : un champ de recherche « Nom, détail… » filtre les lignes par élément ou par
  texte du changement, combiné à aucune autre recherche (filtre client, même patron que les
  autres recherches de l'écran).

## [0.65.0] - 2026-12-06

### Ajouté
- **Refonte, lot C-Historique-3** — un bouton « Tous les pipelines ▾ » dans les filtres de
  l'Historique ouvre un menu de tous les pipelines ; en choisir un filtre le tableau à ses seuls
  runs et remplace le bouton par une puce « Pipeline : *Nom* × », qui revient à « Tous les
  pipelines » en un clic. Se combine avec le filtre de statut et la recherche libre déjà
  existants.

## [0.64.1] - 2026-12-02

### Corrigé
- **Refonte, lot C-Requetes-SQL-3** — la barre d'état de l'atelier Requêtes SQL affiche
  « lecture seule (SELECT) » quand la requête ouverte est classée lecture par `classify_sql`,
  comme prévu par la maquette (oublié dans le lot C-Requetes-SQL-2).

## [0.64.0] - 2026-12-02

### Ajouté
- **Refonte, lot C-Requetes-SQL-2** — dans l'atelier Requêtes SQL : chaque requête est classée
  lecture ou écriture (nouvelle fonction `classify_sql`, même analyse que le futur aperçu des
  résultats) ; une pastille « écrit » apparaît sur la carte d'une requête qui modifie des
  données ; des filtres « Toutes »/« Lecture »/« Écriture »/« Inutilisées » permettent d'isoler
  les requêtes de la bibliothèque, combinés à la recherche déjà existante.

## [0.63.0] - 2026-12-02

### Ajouté
- **Refonte, lot C-Requetes-SQL-1** — dans l'atelier Requêtes SQL : `Ctrl+S` enregistre la requête
  active depuis l'éditeur (indice « Ctrl S » à côté du bouton « Enregistrer ») ; importer un
  fichier `.sql` demande confirmation si l'éditeur n'est pas vide ; la barre d'état affiche la
  position du curseur (« ligne N, col M ») et le nombre de lignes.

## [0.62.0] - 2026-11-17

### Ajouté
- **Refonte, lot C-Historique-2** — le panneau latéral d'une exécution (lot C-Historique-1) gagne
  un champ de recherche dans le journal (filtre par sous-chaîne, combiné au filtre Tout/Erreurs)
  et deux boutons, Copier et Exporter le journal, qui agissent tous les deux sur le texte
  actuellement affiché (déjà filtré).

## [0.61.0] - 2026-11-16

### Modifié
- **Refonte, Lot A-Requetes-SQL** — l'atelier Requêtes SQL (`ui/main_window/queries_view.py`,
  `ui/sql_editor.py`, `ui/dialogs/sql_query_dialog.py`) est aligné sur sa maquette validée :
  en-tête de la bibliothèque avec surtitre dynamique (« N dans la bibliothèque », aide en italique
  retirée), bouton « + Nouvelle requête » en secondaire bordé accent pleine largeur, carte de
  requête restylée (tailles de police, bord gauche accent sur la carte active), Formater/
  Dupliquer/Importer/Exporter passés en boutons à icône seule avec infobulle, couleurs de
  l'éditeur SQL reprises dans `COLORS` (mots-clés, nouvelle catégorie fonctions, commentaires,
  nombres — plus aucune couleur en dur), jetons `{…}` surlignés (y compris dans une chaîne SQL
  ordinaire), liste de jetons de la barre d'état complétée avec l'ensemble réellement résolu par
  `StepContext.resolve_tokens` (manquement « Jetons incomplets »), barre rechercher/remplacer
  restylée, modale de création rapide enrichie d'un surtitre contextuel optionnel (« NOUVELLE
  REQUÊTE · POUR L'ÉTAPE « X » DE Y ») câblé depuis les 3 dialogues d'étape concernés (DB_EXTRACT,
  DB_EXECUTE, SPARK_SQL).

## [0.60.0] - 2026-11-15

### Ajouté
- **Refonte, lot C-Historique-1** — le panneau latéral d'une exécution (déjà atteignable depuis
  la bulle du jour) s'ouvre désormais aussi depuis un double-clic sur le tableau principal, et
  montre en plus : son origine (planifiée, manuelle, déclenchée par un autre pipeline — avec le
  numéro du run parent, rattrapée ou reprise), une section « Étapes » (durée, tentatives, lignes
  de chaque étape du run), et un filtre Tout/Erreurs avec une couleur par niveau dans le journal.
  Une nouvelle colonne « Déclenchement » apparaît aussi dans le tableau. Un run resté en cours
  pendant que le panneau est ouvert se met à jour tout seul, comme l'ancien dialogue qu'il
  remplace sur ce point d'entrée.
- Le journal à niveaux (lot D2-D4) ne gardait jusqu'ici que les lignes de cadrage d'une étape
  (démarrage, échec, tentative) : ce qu'une étape raconte elle-même pendant son exécution (hôte
  contacté, commande lancée, résultat...) n'y apparaissait pas, seulement dans le journal texte.
  C'est corrigé — invisible tant qu'aucun écran ne filtrait par niveau, visible dès ce lot.

## [0.59.1] - 2026-11-13

### Corrigé
- L'arrêt du scheduler à la fermeture de l'application (mode « dans l'application ») n'était
  jamais atteint — `run()` se termine par `sys.exit()`, qui sautait directement par-dessus ce
  code. Sans conséquence visible en usage normal (le process se terminait quand même), mais le
  scheduler ne recevait jamais l'occasion de s'arrêter proprement.

## [0.59.0] - 2026-11-13

### Ajouté
- **Refonte, lot D2-D4 (données)** — préparation de données pour les prochains écrans, sans
  changement visible pour l'instant : chaque run garde désormais son origine (planifié, manuel,
  déclenché par un autre pipeline, rattrapé ou repris, avec le run parent pour un déclenchement
  en chaîne), un journal à niveaux en plus du journal texte existant (inchangé), et la dernière
  fermeture de l'application est désormais enregistrée.

## [0.58.0] - 2026-10-26

### Ajouté
- **Refonte, lot atelier-suivi-execution** — la vue d'un run dans l'Atelier (C9) n'est plus
  réservée au diagnostic d'un échec : « Voir dans le graphe » (Historique, ligne ou panneau
  latéral) ouvre désormais la même vue annotée pour un run réussi comme pour un échec. Un run
  encore en cours s'y met à jour tout seul (statuts des nœuds, chronogramme) jusqu'à son
  terminaison, en réutilisant le sondage déjà existant pour le traçage lumineux.
- Chaque run garde désormais une photo figée de la structure du pipeline (étapes et liaisons)
  telle qu'elle était à son lancement (`pipeline_runs.graph_snapshot_json`). La vue d'un run
  reste ainsi fidèle à ce qui a réellement tourné même si le pipeline est modifié — ou une étape
  supprimée — après coup ; une étape sans photo (runs antérieurs à cette version) qui n'existe
  plus dans le pipeline actuel est désormais signalée explicitement plutôt que silencieusement
  ignorée.

## [0.57.2] - 2026-10-26

### Corrigé
- Le lien « Ouvrir dans l'Atelier » du panneau d'échec d'Aujourd'hui ouvrait l'ancien surlignage
  à un seul nœud, alors que le même lien depuis l'Historique ouvre déjà la vue riche d'un run
  (A9 + C9) : même échec, expérience différente selon l'écran de départ. Les deux ouvrent
  maintenant la même vue.
- En édition normale, un pipeline avec un run reprenable n'offrait aucun accès direct au détail
  de son échec sans repasser par l'Historique. Un badge d'échec cliquable apparaît maintenant à
  côté du titre et ouvre la vue du run concerné.
- « Enregistrer le graphe » et « Enregistrer les paramètres » s'affichaient tous les deux en
  plein orange (style du bouton principal) une fois le correctif de cascade QSS de la version
  précédente appliqué, entrant en concurrence visuelle avec « Exécuter ». Passés en style
  secondaire.

## [0.57.1] - 2026-10-26

### Corrigé
- Deux boutons principaux (fond orange plein attendu par défaut) s'affichaient sans aucun fond
  visible : « Exécuter »/« Reprendre depuis l'échec » dans l'Atelier, « + Nouveau pipeline » sur
  Aujourd'hui. Cause : un style QSS posé sans sélecteur sur un conteneur ancêtre (l'en-tête de
  l'Atelier, la zone de défilement d'Aujourd'hui) coupait la cascade du style global pour tout
  bouton descendant sans `objectName` — même piège déjà rencontré et corrigé une fois sur l'écran
  Requêtes SQL (REGLES.md section 3). Audit du reste de l'application : aucune autre occurrence
  trouvée.

## [0.57.0] - 2026-10-26

### Ajouté
- **Refonte, A9 + C9 (Atelier-echec)** — vue en lecture seule d'un run passé dans l'Atelier,
  atteinte depuis « Voir dans le graphe » (Historique) : canevas montrant l'état réel de chaque
  nœud (réussi/échoué/non exécuté/atteint via le port d'erreur) et de chaque liaison (empruntée,
  non empruntée, chemin d'erreur déclenché), bandeau résumé, en-tête basculé (badge + « Relancer
  tout »/« Reprendre depuis l'échec » quand le run est reprenable, sinon les boutons habituels),
  panneau de diagnostic (message d'erreur, tentatives horodatées, ce qui s'est passé ensuite,
  piste de connexion jamais testée pour les types FTP/SMTP/SSH, carte de reprise) et compartiment
  bas Chronogramme/Journal. Lecture seule de `pipeline_run_steps` (B1) — aucun changement de
  schéma. Un run sans lignes d'étape (ancien worker) retombe sur l'ancien comportement à un seul
  nœud surligné, sans erreur.

### Corrigé
- Un écart important entre l'horodatage d'une étape et le début d'un run (horloges
  désynchronisées entre l'application et le worker en arrière-plan) pouvait faire planter
  l'Atelier en vue d'un run (dépassement d'entier dans le rendu du chronogramme) — positions
  désormais bornées à [0, 1].

## [0.56.0] - 2026-10-26

### Ajouté
- **Refonte, C7 (Atelier-ajout)** — panneau « Ajouter » flottant sur le canevas de l'Atelier,
  remplaçant le dialogue modal pour l'ajout d'étape : recherche, Mes modèles (renommer/supprimer
  repris), passerelles en losange, catégories — sélection au clic avec aperçu à droite (Reçoit/
  Produit/Connexion/Port d'erreur, depuis `get_step_requirements`/`step_produces_output_file`/
  `get_step_output_ports`), insertion par bouton, Entrée ou glisser-déposer. Une arête sélectionnée
  (ou survolée pendant un glisser) devient le point de greffe — l'étape s'insère dedans, liaisons
  refaites automatiquement ; sinon un nœud sélectionné devient le point « après » ; sinon
  insertion flottante. Le dialogue de compatibilité (`PipelineGraphEditorDialog`) garde son flux
  modal `StepTypeChooserDialog` inchangé.

## [0.55.0] - 2026-10-23

### Modifié
- **Refonte, Lot A-Atelier-main** — cadre principal de l'Atelier : en-tête en fil d'Ariane
  « Pipelines / <nom> » avec « Valider à blanc » et « Exécuter » (même chemin que depuis la
  liste des pipelines, logique désormais factorisée dans `pipeline_actions.run_pipeline_now`) ;
  recherche de nœud en surimpression du canevas au lieu d'une barre au-dessus ; panneau de
  paramètres restylé (surtitre + case Actif, planification en boutons segmentés, déclenchement en
  phrase, section Exécution séparée, variables en police Mono avec les variables écrites par une
  étape du canevas affichées en lecture seule). Le bouton Pipelines de la navigation reste
  surligné pendant qu'on est dans l'Atelier.
- `DECISIONS.md::P11` tranché : le point de couleur de famille (lot Grammaire) est définitif,
  l'icône de type n'est pas réintroduite. `DECISIONS.md::P1` tranché pour l'Atelier : son Lot C
  peut démarrer avant le Lot A des autres écrans.

## [0.54.0] - 2026-10-23

### Ajouté
- **Refonte, B1 (DONNEES.md::D1)** — nouvelle table `pipeline_run_steps` : une ligne par étape
  exécutée ou sautée pendant un run (statut, tentatives horodatées, lignes traitées, fichier
  produit, port de passerelle emprunté), écrite par les 3 moteurs d'exécution (linéaire, graphe
  séquentiel, graphe parallèle) et lors d'une reprise. Prérequis de donnée pour les futurs écrans
  Atelier (historique par étape, chronogramme, vue d'un run en échec) — aucun écran ne la
  consomme encore dans ce lot, aucun changement de comportement d'exécution.

## [0.53.0] - 2026-10-23

### Modifié
- **Refonte, Lot A-Atelier-grammaire** — rendu des nœuds et liaisons du canevas de l'Atelier
  (frame « Grammaire ») aligné sur la maquette : carte d'étape en 3 lignes (surtitre « FAMILLE ·
  MOTEUR », titre, objet principal), point de famille à la place du badge d'icône, puces lues/
  écrites en signal_pale/accent_pale, nœuds de routage en losange avec leur symbole (« ? », « + »,
  « ET »/« OU ») et leur nom désormais au-dessus, liaisons colorées/pointillées selon leur port de
  départ (erreur en pointillé ambre, vrai/faux avec le mot entier sur la liaison). Aucun
  changement de donnée ni de comportement d'exécution.
- Corrections relevées en comparant une capture à la maquette : coins du losange arrondis (étaient
  des pointes nettes), symbole central agrandi et mieux centré, points de port en anneau (bordure
  colorée, intérieur sombre) au lieu d'un disque plein, valeur longue du contenu déplié tronquée
  avec « … » au lieu d'être coupée net en plein milieu d'un caractère. A4 (sélection) implémenté :
  bordure accent sur le nœud sélectionné, les autres nœuds atténués, ses liaisons en accent (son
  propre chemin d'erreur en warning).

## [0.52.1] - 2026-10-21

### Corrigé
- **Paramètres** (écarts relevés en comparant la capture à la maquette après coup) : le menu
  « Mode d'exécution » ne revenait pas visuellement sur « Dans l'application seulement » après un
  échec d'activation du mode arrière-plan, alors que la base, elle, y revenait bien — l'utilisateur
  voyait un mode différent de celui réellement actif. Le texte du pied de page dupliquait « contactez
  votre support informatique », déjà présent dans le bandeau d'échec. Le glyphe de succès (✓) n'a
  pas de variante grasse dans la police embarquée : Qt retombait sur une police système plus fine
  pour ce seul caractère, désaccordé du reste du texte en gras — remplacé par une icône. Le libellé
  du champ « Jour » portait un « (si hebdomadaire) » inventé, absent de la maquette.

## [0.52.0] - 2026-10-20

### Modifié
- **Refonte, Lot A-Connexions** — l'écran Connexions et ses 9 dialogues sont alignés sur leur
  maquette validée : en-tête avec surtitre dynamique (« N connexions · N en échec · N jamais
  testées »), les 6 tableaux (Bases de données, FTP, SMTP, SSH, Kerberos, Élévation — les 3
  onglets actuels sont gardés) réordonnés en 6 colonnes uniformes (icône de famille, Connexion à
  deux niveaux, Cible à deux niveaux, Dernier test avec heure relative visible au lieu d'une
  infobulle et avertissement « à retester » au-delà de 30 jours, Utilisée par, Actions), cible
  SSH avec le lien « via Bastion »/« bastion de » quand un profil passe par un autre, les 7
  formulaires de profil restylés (en-tête avec icône de type et surtitre, bandeau de résultat de
  test avec l'heure et le message en Mono au lieu d'un simple texte, pied avec une note sur la
  portée du test), bilan de santé passé de 4 à 5 colonnes (icône, nom, statut, message en clair,
  heure relative), nouvelle confirmation de suppression dédiée remplaçant la fenêtre de message
  générique.

### Ajouté
- `ui/dialogs/connection_delete_dialog.py::ConnectionDeleteDialog` — confirmation de
  suppression d'un profil de connexion, même patron que `PipelineDeleteDialog`.
- `COLORS` : `family_files`, `family_notification`, `family_bigdata` — couleurs de famille des
  icônes de type de connexion, réutilisables telles quelles par le futur lot A-Atelier.

## [0.51.0] - 2026-10-20

### Modifié
- **Refonte, Lot A-Historique** — l'écran Historique est aligné sur sa maquette validée :
  en-tête avec surtitre dynamique (« N exécutions sur 7 jours · N échecs ») et deux onglets
  « Exécutions »/« Journal des modifications » remplaçant l'ancien bouton+fenêtre, recherche
  étendue au message d'erreur, filtre de statut en boutons segmentés (remplace la liste
  déroulante), carte de fréquence à 4 niveaux de couleur avec légende et repères de mois,
  tableau principal réordonné (Heure en premier) et groupé par jour (AUJOURD'HUI/HIER/date),
  statuts affichés en français, actions de ligne sans la loupe (le double-clic ouvre) avec
  « Reprendre depuis l'échec » ajouté, bulle ancrée pour le détail d'un jour du calendrier,
  panneau latéral pour le détail d'une exécution (journal avec horodatages reconvertis à
  l'affichage), journal des modifications avec types traduits et colorés et note de bas de page.

### Ajouté
- `ui/components/bubble.py::Bubble` — composant partagé « ancrée à un élément, avec une
  flèche », se ferme par Échap ou clic en dehors (`Qt.Popup`). Premier écran à l'utiliser :
  Historique (jour cliqué du calendrier de fréquence).

## [0.50.0] - 2026-10-19

### Modifié
- **Refonte, Lot A-Pipelines** — l'écran Pipelines est aligné sur sa maquette validée : en-tête
  avec surtitre dynamique (« N pipelines · M actifs ») et bouton « + Nouveau pipeline » affichant
  son raccourci Ctrl N, colonne Pipeline avec description, colonne État enrichie d'une ligne de
  détail par état (échec, réussi, en cours, manqué, inactif), colonne Forme avec les 8 dernières
  exécutions, colonne Planification montrant la relation de déclenchement, colonne Prochaine au
  format relatif (« demain HH:MM »), premier bouton de ligne qui s'adapte à l'état (reprendre,
  interrompre ou lancer), menu « ⋯ » réordonné et complété (« Exécuter depuis le début »), pied de
  liste avec légende et horodatage relatif, validation à blanc déplacée dans un panneau latéral,
  fenêtre d'import avec bandeau à 4 étapes, nouvelle fenêtre de suppression avec dépendants et
  historique, état vide en trois cartes.

### Ajouté
- `database/db_manager.py::count_runs` — nombre d'exécutions d'un pipeline, utilisé par la
  nouvelle fenêtre de suppression.
- `ui/dialogs/pipeline_delete_dialog.py` — fenêtre de confirmation de suppression dédiée.
- `SidePanel.set_close_guard` — garde-fou optionnel bloquant la fermeture du panneau latéral
  pendant un traitement en cours (validation à blanc).

## [0.49.0] - 2026-10-19

### Ajouté
- **Refonte, Lot A-Aujourd'hui** — composant partagé `SidePanel` (glisse depuis la droite,
  ombre, se ferme par Échap), premier écran à l'utiliser.

### Modifié
- **Refonte, Lot A-Aujourd'hui** — l'écran Aujourd'hui (Dashboard) est aligné sur sa maquette
  validée : en-tête restructuré (surtitre date/heure en français, bouton « + Nouveau pipeline »),
  rail en deux groupes MAINTENANT/ENSUITE avec libellé d'étape en cours, nouvelle colonne
  « À traiter » qui remplace le bandeau des pipelines manqués par une carte par pipeline en
  échec ou manqué (triées par urgence, actions groupées en mini-barre à partir de 2 cartes
  manquées), bloc santé recomposé (anneau au-dessus d'une rangée de 4 cartes), bloc à onglets
  « Dernières exécutions »/« Dépendances entre pipelines », panneaux latéraux de détail pour une
  exécution en échec et pour une exécution en cours (journal en direct, arrêt), fenêtre de
  rattrapage restylée (cartes, retard affiché en jours), accueil « premier pipeline » en trois
  cartes et deux liens vers Connexions/Requêtes SQL/Pipelines/Aide.

## [0.48.0] - 2026-10-19

### Modifié
- **Refonte, Lot A-Ressources** — l'écran Ressources est aligné sur sa maquette validée :
  en-tête avec surtitre dynamique sur l'intervalle d'échantillonnage, graduations et grille sur
  les 3 graphiques, axe du temps commun avec heure survolée affichée, titre de graphique qui
  montre la valeur à l'instant survolé (sinon la dernière, « maintenant »), ligne pointillée du
  plafond d'exécutions simultanées sur le graphique « Pipelines en cours », heure du pic sur la
  carte Pic CPU, ligne de résumé (pipelines actifs/CPU/mémoire) au survol, état vide dédié.
  Aucun changement de base.

### Ajouté
- `ui/main_window/widgets.py::_make_empty_label` : variante icône + titre (rétrocompatible),
  pour un état vide plus riche qu'un simple message centré.

## [0.47.0] - 2026-10-19

### Modifié
- **Refonte, Lot A-Paramètres (écran pilote)** — l'écran Paramètres est aligné sur sa maquette
  validée : rail de gauche restylé (icône, nom, sous-titre par catégorie), interrupteurs à la
  place des cases à cocher sur les réglages booléens, panneau de contenu en carte à bord arrondi,
  pastille de prise d'effet sur chaque réglage (immédiat / à la prochaine ouverture / au
  redémarrage), recherche enrichie (compteur par catégorie, catégories sans résultat estompées,
  terme cherché surligné), bandeau persistant en cas d'échec d'activation du mode arrière-plan
  (remplace la disparition automatique après 10s). Aucun changement de base.

### Ajouté
- Composants partagés de la refonte : pastille d'information, bandeau, interrupteur
  (`ui/components/`).

## [0.46.7] - 2026-10-18

### Corrigé
- **Correctif K6** — la carte "Pipelines actifs" du Dashboard comptait tous les pipelines
  (actifs et inactifs confondus), malgré son libellé. Elle ne compte désormais que les
  pipelines actifs.

## [0.46.6] - 2026-10-18

### Corrigé
- **Correctif K5** — interrompre un run en cours depuis Pipelines n'avait aucun effet quand
  l'application tournait en mode arrière-plan : la commande d'arrêt local ne concerne que le
  process qui exécute réellement le pipeline, jamais l'appli desktop dans ce mode. L'interruption
  est désormais déléguée au worker détaché, comme c'était déjà le cas pour l'arrêt avant relance.

## [0.46.5] - 2026-10-18

### Corrigé
- **Correctif K4** — le champ "Dossier distant" du profil FTP n'était ni enregistré ni relu
  (`FtpProfile` ne stocke pas cette donnée) : la valeur saisie était silencieusement perdue à
  chaque fois. Le champ est retiré du formulaire plutôt qu'enregistré, pour ne pas changer le
  format d'export (le mécanisme équivalent au niveau de l'étape FTP, lui fonctionnel, n'est pas
  concerné).

## [0.46.4] - 2026-10-18

### Corrigé
- **Correctif K3** — `list_all_db_profiles` (sélecteurs de profil de base de données, bilan de
  santé des connexions) n'exposait pas `last_tested_at`, pourtant déjà stocké pour chaque profil
  Oracle/base de données : l'ancienneté du dernier test ne pouvait jamais s'afficher pour ces
  profils, contrairement à FTP/SMTP/SSH/Kerberos/Élévation.

## [0.46.3] - 2026-10-18

### Corrigé
- **Correctif K2** — après "+ Nouvelle requête SQL" depuis un dialogue d'étape (DB_EXTRACT,
  DB_EXECUTE, Spark SQL), la requête sélectionnée dans la liste n'était pas forcément celle qui
  venait d'être créée : la liste est triée par nom, pas par création, et le code sélectionnait
  le dernier élément de cette liste. La requête créée est désormais toujours celle sélectionnée.

## [0.46.2] - 2026-10-18

### Corrigé
- **Correctif K1** — supprimer un profil Oracle utilisé uniquement par une étape Sqoop (Export
  ou Import Sqoop) ne prévenait jamais l'utilisateur, contrairement aux étapes DB_EXTRACT/
  DB_EXECUTE/DB_LOAD qui l'utiliseraient. Le pipeline concerné est désormais listé dans
  l'avertissement avant suppression, comme pour les autres types d'étape.

## [0.46.1] - 2026-10-18

### Corrigé
- **Refonte, lot 0b (heures affichées)** — les heures de run (Historique, détail de pipeline,
  bilan de santé des connexions, Ressources, Dashboard) s'affichaient en UTC brut quel que soit
  le fuseau réglé dans les Paramètres. Elles sont désormais converties vers ce fuseau avant
  affichage. Les heures déjà dans le fuseau réglé (prochaine exécution planifiée, rattrapage
  manqué) ne changent pas — elles ne l'étaient jamais en UTC.

### Ajouté
- `ui/time_display.py` — conversion et formatage partagés des heures affichées, nouveau point
  central pour tout futur écran de la refonte.

## [0.46.0] - 2026-10-18

### Modifié
- **Refonte, lot 0a (fondations)** — les 18 couleurs par type d'étape (canevas graphique,
  vignettes de pipeline, sélecteur de type) sont remplacées par 7 couleurs de famille (Extraction
  & chargement, Transfert & diffusion, Exécution & scripts, Big Data, Notification, Variables,
  Passerelles) : « la couleur dit la famille, le texte dit le moteur ». Les sections du sélecteur
  de type d'étape ne changent pas.

### Ajouté
- 17 nouvelles clés de couleur (`COLORS`) et 3 nouveaux paliers de taille de police
  (`FONT_SIZES`) posés pour les écrans à venir de la refonte — sans effet visible sur les écrans
  actuels.
- Premier composant partagé de la refonte : `ui/components/make_page_header()` (en-tête de page
  avec surtitre, titre, sous-titre optionnel et zone d'actions), pas encore utilisé par un écran
  existant.
- `scripts/capture_views.py` — outil de développement interne qui produit une capture d'écran de
  chaque vue, pour comparer visuellement une PR de la refonte à sa maquette.

## [0.45.0] - 2026-10-11

### Ajouté
- **Bibliothèque d'étapes réutilisables** — enregistrer la configuration complète d'une étape
  déjà configurée (profil, chemin, requête…) comme "modèle" nommé, pour l'insérer dans n'importe
  quel autre pipeline sans tout ressaisir. Clic-droit sur un nœud → "Enregistrer comme modèle..." ;
  une nouvelle section "Mes modèles" apparaît en tête du sélecteur de type d'étape ("+ Ajouter une
  étape") pour les réutiliser, avec renommage/suppression directement depuis cette liste. Un
  modèle est un instantané figé — l'étape créée à partir de lui est ensuite indépendante,
  modifier ou supprimer le modèle n'affecte jamais les étapes déjà insérées.

## [0.44.1] - 2026-10-11

### Corrigé
- Les boutons "+ Artefact" et "+ Variable" du dialogue Condition / Routeur inséraient une
  syntaxe (`{artifact:nom}`/`{var:nom}`, avec accolades) que l'expression d'une condition ne sait
  pas évaluer — elle attend la forme sans accolades (`artifact:nom`/`var:nom`), déjà celle
  documentée dans l'aide du dialogue. Toute expression construite avec ces boutons échouait donc
  systématiquement à l'exécution. L'enregistrement valide désormais aussi la syntaxe de
  l'expression (comme c'était déjà le cas pour Définir une variable) plutôt que de la laisser
  passer silencieusement jusqu'à l'exécution réelle du pipeline.

## [0.44.0] - 2026-10-11

### Ajouté
- **Relooking des nœuds** — chaque étape du canevas graphique peut désormais se déplier sur
  place (chevron ▾/▸, ou le bouton "Tout déplier/replier" du rail d'outils) pour révéler ses
  détails de configuration (profil utilisé, source, chemin, requête…) sans ouvrir son dialogue —
  le double-clic continue d'ouvrir la configuration complète, inchangé. Les variables lues
  (`↳ lit var:nom`) et écrites (`↳ écrit nom`) par l'étape sont mises en évidence par des puces
  dédiées, remplaçant le besoin d'un panneau de repérage des variables séparé. Nouveau badge
  d'icône rond coloré par type (remplace l'ancien glyphe géométrique des nœuds de routage —
  croix/plus/cercle) et hiérarchie de texte inversée : le libellé donné à l'étape devient le
  texte principal, le type d'étape redescend en second plan.

### Corrigé
- L'accrochage aux guides d'alignement pendant le glissé d'un nœud utilisait une hauteur
  partagée par tous les nœuds plutôt que la hauteur réelle de chacun — un nœud de routage
  (losange) ou un nœud déplié pouvait donc s'accrocher légèrement de travers par rapport à ses
  voisins.

## [0.43.0] - 2026-10-11

### Ajouté
- **Atelier Pipelines** — l'édition d'un pipeline (étapes/connexions + paramètres) n'ouvre plus
  deux dialogues modaux imbriqués : un nouvel écran non-modal, intégré à la fenêtre principale,
  réunit une sidebar de pipelines repliable à gauche, le canevas graphique (toolbar, minimap,
  rail d'outils, zoom, recherche — inchangés) au centre, et un panneau de paramètres (Général,
  Planification, Déclenchement, Variables) à droite, avec deux boutons "Enregistrer" explicites
  et indépendants (graphe / paramètres). Atteint depuis la liste des pipelines ("Ouvrir
  l'éditeur", "Paramètres du pipeline…", "+ Nouveau pipeline") ou depuis l'historique ("Voir
  dans le graphe" sur un run en échec) — jamais une entrée de la navigation latérale. La
  vignette "Étapes" de la liste des pipelines montre désormais un mini-schéma par rangs
  (branches/embranchements réels, losanges pour les nœuds de routage CONDITION/GATEWAY) au lieu
  d'une simple chaîne de points dans l'ordre de création.

### Changé
- Le lien "Voir dans le graphe" d'une ligne d'historique en échec ouvre désormais l'Atelier
  Pipelines (voir ci-dessus) plutôt qu'un dialogue modal séparé — en sortir ramène à l'écran
  "Pipelines" (gestion rapide), pas à l'Historique, puisque l'Atelier n'a qu'une seule sortie.

## [0.42.0] - 2026-10-11

### Ajouté
- **Variables de pipeline** — déclarer des variables nommées au niveau du pipeline (type
  "paramètre" Azure Data Factory), chacune avec une expression de valeur par défaut, dans une
  nouvelle section ④ des Paramètres du pipeline. Amorcées dans `ctx.variables` avant la première
  étape — plus besoin d'une étape `SET_VARIABLE` juste pour fixer une base. L'ordre de
  déclaration compte : la valeur par défaut d'une variable peut référencer `var:nom` d'une
  variable déclarée plus haut dans la liste. Un échec d'évaluation au moment réel de l'exécution
  fait échouer le run immédiatement, avant toute étape — aucune ligne d'historique pour un run
  jamais vraiment démarré. Validation syntaxique dès la fermeture du dialogue et au dry-run.
  Le bouton "+ Variable" (déjà dans Condition) liste désormais aussi ces variables, pas
  seulement celles d'Extraction de variables.

### Corrigé
- Dans les trois dialogues à liste dynamique (Extraction de variables, Définir une variable,
  Variables de pipeline), l'en-tête du tableau et une ligne sélectionnée (par exemple en cours
  d'édition) partageaient la même couleur — les deux se confondaient visuellement en un seul
  bloc, rendant la zone de saisie réelle minuscule et difficile à distinguer. Signalé par un
  utilisateur, capture à l'appui. La ligne sélectionnée a désormais sa propre couleur, distincte
  de l'en-tête.
- Même trois dialogues : une fois la couleur corrigée, le texte de l'éditeur de cellule en cours
  de saisie restait visuellement coupé — le padding vertical de `QTableWidget::item` (règle du
  style global) est retranché de la ligne pour placer l'éditeur, en plus du padding propre du
  champ de saisie lui-même ; les deux se cumulent. Une première hauteur de ligne (38px) ne
  suffisait pas encore et laissait le texte coupé — confirmé en mesurant la géométrie réelle de
  l'éditeur, corrigé avec une hauteur de ligne (52px) qui tient compte des deux paddings
  cumulés, verrouillé par un test qui échoue bien sur la valeur insuffisante.

## [0.41.0] - 2026-10-11

### Ajouté
- **Dupliquer un nœud** dans l'éditeur graphique — jusqu'ici aucun moyen de copier une étape
  pour éviter de retaper des paramètres identiques. Le doublon reprend la configuration
  complète (copie profonde), atterrit décalé et sans aucune arête (comme un nœud neuf ajouté
  via « + »), avec un nom de sortie vidé s'il en avait un (évite une collision de sauvegarde
  garantie). Trois façons d'y accéder : bouton dans le rail de l'éditeur, raccourci `Ctrl+D`,
  et premier **menu contextuel** (clic-droit) de l'éditeur graphique — pensé comme point
  d'extension réutilisable pour de futures actions ciblées sur un nœud.

### Corrigé
- Tout `QMenu` de l'application (menu "⋯" de la liste des pipelines, bouton "+ Artefact", et le
  nouveau menu contextuel ci-dessus) s'affichait avec l'apparence par défaut de Qt — aucun
  arrondi, aucune bordure, aucun retour visuel au survol ou sur une entrée désactivée — hérité
  silencieusement de la seule règle `QWidget` générale du style global. Repéré sur le nouveau
  menu contextuel, corrigé une seule fois pour tous les menus de l'app via une règle `QMenu`
  dédiée dans le style global.
- Le panneau du rail de l'éditeur graphique (fond sombre arrondi) ne s'affichait pas sur la
  vraie application — seuls les boutons restaient visibles, flottant directement sur le canevas.
  Un `QWidget` brut (contrairement à `QFrame`) n'honore pas de façon fiable son propre fond/
  bordure/arrondi défini en QSS une fois composé comme enfant flottant par-dessus un widget à
  rendu complexe (ici le canevas de l'éditeur) sans l'attribut Qt dédié — jamais posé. Reproduit
  et confirmé par un test comparant un pixel à l'intérieur du panneau à un pixel juste à
  l'extérieur (identiques avant le correctif, distincts après).

## [0.40.0] - 2026-10-04

### Ajouté
- Nouveau type d'étape **Définir une variable** (`SET_VARIABLE`) : calcule une ou plusieurs
  variables (`var:nom`) via le même évaluateur d'expressions que Condition
  (`core/expr_lang.py`), sans dépendre d'un fichier source — contrairement à Extraction de
  variables, qui exige un CSV amont à une seule ligne. Liste dynamique d'assignations
  (variable cible → expression), validées syntaxiquement dès la fermeture du dialogue
  (`compile_expression()`) plutôt qu'à l'exécution. Disponible dans l'éditeur linéaire et
  graphique (pas un nœud de routage).

### Corrigé
- Une étape placée après Extraction de variables, reliée par une arête directe dans l'éditeur
  graphique, ne recevait pas le fichier produit en amont — même défaut que celui corrigé pour
  Condition en v0.38.1 (`ExtractVariablesStep` ne déclarait pas `PRODUCES = {"output_file"}`,
  donc le moteur ne republiait pas l'artefact sous sa clé). Extraction de variables est
  désormais un passe-plat du fichier amont, comme Condition/la passerelle parallèle.

## [0.39.0] - 2026-10-03

### Ajouté
- Nouveau token `{expr:...}` — évalue une petite expression de calcul (arithmétique `+ - * /` et
  fonctions `date_add`, `now`, `today`, `fmt`, `concat`, `upper`, `lower`, `round`) et insère son
  résultat, utilisable dans n'importe quel champ templaté (chemins, noms de fichiers, sujets
  d'email…) — pas seulement une substitution littérale comme `{artifact:}`/`{var:}`. Exemple :
  `{expr:date_add(today(), -7)}` (date du jour moins 7 jours, sans aucune étape amont).
- `core/expr_lang.py` : généralisation de la grammaire non-eval() autrefois propre à l'étape
  CONDITION en un évaluateur partagé — conçu en deux phases (`compile_expression()` sans contexte
  d'exécution, `evaluate()` avec) pour que la validation à blanc puisse détecter une expression
  malformée avant exécution sans jamais produire de faux positif sur une référence `var:`/
  `artifact:` légitime mais pas encore connue à cet instant.
- L'étape **Condition** bénéficie de facto du même vocabulaire enrichi (arithmétique + fonctions),
  pas seulement des comparaisons — une expression sans comparaison (ex. `rows_count`) y est
  désormais valide, évaluée par sa valeur de vérité. Nouveau bouton **+ Variable** (sibling de
  **+ Artefact**, jusqu'ici absent de ce dialogue) pour insérer un `var:nom` connu sans le retaper.
- La validation à blanc (dry-run) détecte désormais une expression `{expr:...}` syntaxiquement
  invalide comme erreur bloquante, avant toute exécution réelle.

## [0.38.1] - 2026-09-26

### Corrigé
- Une étape placée après une CONDITION ne recevait plus le fichier produit en amont — signalé
  en usage réel (DB_EXTRACT → CONDITION `rows_count > 0` → LOCAL_COPY) : « Aucun fichier source
  disponible ». `ConditionStep` ne déclarait pas `PRODUCES = {"output_file"}`, donc le moteur ne
  republiait pas l'artefact sous la clé de la condition, et l'étape suivante (réorientée vers cet
  artefact) retombait sur `None`. CONDITION est désormais un passe-plat du fichier amont, comme
  GATEWAY_PARALLEL — plus besoin du contournement `{artifact:nom}` pour ce cas. Effet de bord
  voulu : la condition apparaît comme source possible dans le sélecteur « Source » des étapes
  suivantes.

## [0.38.0] - 2026-09-16

### Ajouté
- Réutilisation des tickets Kerberos valides — signalé par un utilisateur : un ticket kinit dure
  ~24h, mais `kinit` était relancé sans aucune condition à chaque étape SPARK_SQL/SQOOP_EXPORT/
  SQOOP_IMPORT (et à chaque tentative de relance), sans jamais vérifier via `klist` qu'un ticket
  valide existait déjà. Confirmé par investigation du code : zéro `klist` nulle part avant ce
  chantier. Nuance importante (voir `core/hadoop_edge.py`) : `kinit` n'est jamais appelé avec un
  chemin de cache unique (`-c`), donc ce n'est pas nécessairement "N tickets accumulés" au sens
  strict — chaque appel réutilise/écrase le cache par défaut de l'utilisateur OS connecté en SSH
  sur le nœud edge (sauf configuration PAM particulière, invérifiable depuis ce dépôt) — mais les
  appels `kinit` redondants (charge KDC, aller-retour SSH/PTY) étaient bien réels.
  - Deux réglages dans Paramètres → Ordonnanceur : **Réutiliser un ticket Kerberos valide**
    (activé par défaut — le nouveau chemin ne peut jamais être pire que l'ancien : toute
    défaillance de détection retombe sur "aucun ticket valide", donc `kinit` est relancé comme
    avant) et **Marge de grâce du ticket Kerberos** (0 par défaut = réutilisation dès qu'il reste
    ne serait-ce qu'une seconde de validité ; une valeur positive force un renouvellement
    anticipé si moins de N secondes restent avant expiration).
  - Vérification "existe" (marge = 0) : `klist -s`, portable (MIT et Heimdal la supportent tous
    les deux), aucune hypothèse sur un format de sortie.
  - Vérification "temps restant" (marge > 0) : lit la date d'expiration réelle (`klist` + `awk` +
    `date -d`), calculée entièrement sur le nœud edge lui-même pour ne jamais avoir à réconcilier
    deux fuseaux horaires/horloges différents entre cette machine et le nœud edge — suppose un
    format de sortie `klist` de type MIT (quasi universel sur les nœuds edge Hadoop, mais pas
    garanti par ce dépôt).
  - S'applique aussi bien au chemin SSH direct qu'au chemin avec élévation (`sudo su`), qui
    utilise un canal shell interactif distinct (voir `core/hadoop_edge.py::
    run_command_with_elevation`).

## [0.37.0] - 2026-09-15

### Ajouté
- Menu de navigation latéral repliable — jusqu'ici fixe à 220px en permanence, mobilisant 15-20%
  de la largeur de la fenêtre même sur les ateliers gourmands en espace (SQL, futur éditeur de
  graphe). Bascule explicite (bouton dédié, jamais au survol — un repli/dépli involontaire au
  passage de la souris serait plus gênant qu'utile sur un outil où l'on reste concentré longtemps
  sur une vue) entre l'affichage complet (icône + libellé) et un rail compact (icône seule,
  56px) avec infobulle portant le libellé — jamais un simple jeu de mémoire icône-seule. État
  mémorisé (`AppSettings.nav_collapsed`) : un menu replié le reste au prochain lancement.
- `ui/main_window/widgets.py::NavRail` : la colonne de navigation, jusqu'ici construite en ligne
  dans `MainWindow._build_nav()`, extraite en composant Qt autonome (signaux
  `navigate_requested`/`collapsed_changed`). Pas qu'une préférence de style : `MainWindow`
  instancie ses 8 vues et son pont vers le scheduler dans son constructeur — deux tentatives de
  tester le repli en construisant un `MainWindow()` complet (même une seule fois, même sans
  `.show()`) ont fait planter/bloquer la suite de tests complète (accumulation de widgets/signaux
  au fil de 1200+ tests dans le même processus), alors que chaque tentative passait isolément.
  `NavRail` seule n'a aucun de ces effets de bord et se teste sans aucun risque.

## [0.36.0] - 2026-09-15

### Ajouté
- Refonte de la vue **Requêtes SQL** en atelier maître-détail (bibliothèque à gauche, édition
  plein cadre à droite) — remplace le tableau + dialogue modal historique, dont l'expérience
  d'édition (défilement, recherche, aucun import/export, aucune duplication) était en net retrait
  par rapport à un éditeur externe (Toad, VS Code), un vrai frein signalé par des utilisateurs.
  Nouveautés : numéros de ligne, recherche/remplacement (Ctrl+F/Ctrl+H), formatage automatique
  (`sqlparse`), duplication en un clic, import/export `.sql`, recherche de bibliothèque qui
  matche aussi le corps SQL (plus seulement le nom). Éditeur (`ui/sql_editor.py::SqlEditorWidget`)
  entièrement natif PySide6 (`QPlainTextEdit` + gouttière peinte à la main, pattern "Code Editor
  Example" documenté par Qt) — QScintilla écarté après vérification : ses bindings Python
  officiels sont réservés à PyQt5/PyQt6, aucun support PySide6. Ce même éditeur remplace aussi
  celui de la modale rapide "+ Nouvelle requête SQL" (ouverte depuis DB_EXTRACT/DB_EXECUTE/
  SPARK_SQL), un seul composant partagé plutôt que deux implémentations divergentes.
- `sqlparse` (dépendance ajoutée) : pure Python, aucune extension C, sans rapport avec le binding
  Qt — utilisé uniquement pour le formatage automatique.

### Corrigé
- Deux régressions visuelles réelles signalées après premier essai de l'atelier, toutes deux dans
  `ui/main_window/queries_view.py` : (1) les boutons/champs nichés dans un conteneur ayant son
  propre style QSS non qualifié (`background: X;`, sans sélecteur) perdaient silencieusement le
  style de l'appli (`GLOBAL_STYLE`) — "+ Nouvelle requête" rendait fond sombre sur fond sombre,
  quasi invisible ; corrigé en qualifiant chaque conteneur par `objectName` + sélecteur `#id`
  (`#queriesSidebar`, `#workshopHeader`, `#workshopStatus`, `#queryCard`) — un sélecteur qualifié
  ne coupe pas la cascade, contrairement à un style brut. (2) Bibliothèque vide : `list_widget`
  était le seul widget de la colonne à porter `stretch=1` — masqué (aucune requête), plus aucun
  widget ne réclamait l'espace vertical restant, que Qt distribuait alors aux `QLabel` voisins
  (titre, sous-titre, indication de recherche), gonflés à plus de 130px de haut chacun au lieu
  d'une ligne ; corrigé en donnant aussi `stretch=1` au message d'état vide, pour qu'un widget
  visible absorbe toujours l'espace restant, quel que soit l'état de la bibliothèque.
- Deux régressions supplémentaires signalées après un deuxième essai : (3) plusieurs `QLabel`
  (titre/sous-titre de la bibliothèque, indication de recherche, nom/description/aperçu SQL de
  chaque carte, message d'état vide, libellé "PROFIL", jetons disponibles) n'avaient pas de fond
  transparent explicite — sans lui, `GLOBAL_STYLE` (règle générique `QWidget { background-color:
  bg_main; }`) leur peint un rectangle opaque derrière leur propre texte, visible dès qu'ils
  reposent sur un fond différent (carte sélectionnée, panneau) — d'où les « rectangles noirs »
  observés dans la bibliothèque. Convention déjà appliquée ailleurs dans l'appli
  (`background: transparent`), manquante ici. (4) Barre de recherche/remplacement
  (`ui/sql_editor.py`) : les boutons ↑/↓/✕ utilisaient un glyphe Unicode brut comme texte de
  bouton, resté vide sur la machine de l'utilisateur (dépend de la présence de ce caractère précis
  dans la police UI/ses polices de repli) ; remplacés par des icônes `qtawesome` (même patron que
  partout ailleurs dans l'appli). Le compteur "X/Y" avait le même défaut de fond opaque que (3).

## [0.35.1] - 2026-09-09

### Corrigé
- `SQOOP_IMPORT` et `EXTRACT_VARIABLES` étaient invisibles dans le dialogue « Ajouter une étape »
  (éditeur linéaire et graphique) depuis leur introduction (v0.34.0 et v0.35.0) : ce dialogue
  n'énumère pas `STEP_META` mais un second dictionnaire de descriptions
  (`ui/step_editor/step_type_chooser_dialog.py::_DESCRIPTIONS`), jamais mis à jour pour ces deux
  types — signalé par un utilisateur (« je ne vois pas l'étape import sqoop, ni les nouveaux
  types d'étapes »). Les deux étapes fonctionnaient normalement une fois ajoutées par un autre
  moyen (import de pipeline, édition manuelle) — seul le point d'entrée « ajout » était affecté.
  Nouveau test de non-régression (`test_every_registered_step_type_has_a_chooser_description`)
  pour qu'un futur type d'étape enregistré sans entrée dans `_DESCRIPTIONS` fasse échouer la
  suite plutôt que de dépendre d'un utilisateur pour le remarquer.

## [0.35.0] - 2026-09-09

### Ajouté
- Nouvelle étape `EXTRACT_VARIABLES` : lit un fichier déjà produit (comme Copie locale/
  Chargement base de données — *Source*/chemin explicite, séparateur et encodage CSV), attendu à
  **une seule ligne de données** (typiquement le résultat d'une requête d'agrégation — `MAX(date)`,
  `SUM(montant)`...), et publie les colonnes choisies comme variables via une liste de
  correspondances *colonne source → variable cible* (premier dialogue de step à liste dynamique,
  ajout/retrait ligne par ligne). N'exécute elle-même aucune requête — responsabilité délibérément
  étroite (répond à un vrai frein signalé par des utilisateurs : manipuler une valeur scalaire
  issue d'une requête, ou en piloter une décision, était jusqu'ici difficile hors d'un Script
  Python). Une correspondance de type Date/Date-heure demande son propre format (mêmes jetons que
  `csv_date_format`, désormais partagés dans `core/date_tokens.py`) ; la valeur est normalisée en
  ISO-8601 à l'extraction pour que les comparaisons restent chronologiquement correctes sans
  aucune branche de type supplémentaire côté Condition. Échoue si la source contient zéro ou
  plusieurs lignes plutôt que de choisir arbitrairement.
- Nouveau jeton `{var:nom}` (`StepContext.variables`) et nouvel opérande `var:<nom>` dans les
  expressions Condition — même convention que `{artifact:nom}`/`artifact:<nom>`, mais porte la
  valeur telle quelle (nombre, texte, date ISO) plutôt qu'un chemin de fichier repassé par
  `str()`, pour que `var:total > 1000` ou `var:date_max >= "2026-01-01"` comparent réellement la
  valeur d'origine.

## [0.34.0] - 2026-09-09

### Ajouté
- Nouvelle étape `SQOOP_IMPORT` : importe une table Oracle vers Hive/HCatalog via `sqoop
  import`, sens inverse de `SQOOP_EXPORT` (jusqu'ici seul sens supporté, par choix explicite —
  besoin réel de le compléter apparu depuis). Mêmes profils (SSH edge, Kerberos et élévation
  optionnels, Oracle), même mécanique réseau (`core/sqoop.py::_run_sqoop`, désormais partagée
  entre les deux sens plutôt que dupliquée). Suppose la table HCatalog cible déjà créée (même
  choix que `DB_LOAD` pour ses tables SQL — pas de génération de DDL). Nombre de mappers par
  défaut à 1 (fonctionne pour n'importe quelle table sans configuration supplémentaire) ; une
  colonne de partitionnement (`--split-by`) devient obligatoire au-delà, pour que Sqoop puisse
  paralléliser la lecture côté Oracle — un souci que l'export n'a jamais eu, puisqu'il écrit
  dans Oracle sans avoir à en partitionner la lecture.

### Modifié
- Fuseau horaire par défaut d'une **nouvelle installation** : n'est plus câblé en dur sur `UTC`
  — détecté automatiquement depuis la machine (`tzlocal`) à la toute première création de la
  ligne `AppSettings`, pour que l'heure des pipelines corresponde à l'heure de la machine sans
  configuration manuelle. Repli sur `UTC` si la détection échoue. N'affecte jamais une
  installation déjà provisionnée (le défaut ne s'applique qu'à une ligne absente) — ni la
  portabilité d'un export/import de pipeline entre deux machines à fuseaux différents, qui reste
  gouvernée par le fuseau de la machine qui importe, comme avant.

## [0.33.0] - 2026-08-30

### Ajouté
- Étape `DB_EXTRACT` : nouveau champ facultatif "Format des dates" (mêmes tokens que partout
  ailleurs dans l'appli — `{dd}`, `{MM}`, `{yyyy}`...) — un filet de sécurité pour toute colonne
  encore typée date/heure à l'arrivée dans le CSV produit. Bug réel signalé par un utilisateur :
  une requête peut formater explicitement certaines colonnes date via `TO_CHAR` (ou équivalent)
  tout en oubliant les autres — celles-ci remontent alors comme de vraies dates, que pandas
  écrit en CSV au format ISO par défaut (`yyyy-MM-dd`), quel que soit le format demandé ailleurs
  dans la même requête pour d'autres colonnes. Laissé vide (défaut), aucun changement de
  comportement pour une étape existante.

### Modifié
- Paramètres → Fuseau horaire : le réglage n'offrait que deux choix câblés en dur (UTC,
  Europe/Paris) — remplacé par la liste complète des fuseaux IANA réels (~600, via `tzdata`,
  déjà une dépendance du projet), avec un champ éditable + recherche filtrée pour la parcourir
  (par ville/région, ou `Etc/GMT±N` pour un décalage fixe explicite). Un fuseau nommé reste
  correct toute l'année (changement d'heure été/hiver), contrairement à un simple "GMT+3" figé.

## [0.32.0] - 2026-08-27

### Ajouté
- Intervalle de relance configurable par étape (à côté du nombre de tentatives déjà existant) —
  jusqu'ici fixé à 5s en dur pour toutes les étapes de tous les pipelines, sans distinction entre
  un blocage réseau transitoire et une API externe qu'on ne veut retenter qu'après un vrai délai
  (ex : 30 min). Champ affiché uniquement quand au moins une tentative supplémentaire est
  configurée. Défaut 5s — aucun changement de comportement pour une étape existante. L'attente
  entre deux tentatives reste bloquante pour le thread d'exécution (choix assumé, comme la
  plupart des orchestrateurs de ce type), mais se fait désormais par petites tranches pour
  qu'une demande d'annulation reste réactive même avec un intervalle long, plutôt que de rester
  bloquée jusqu'à la fin de l'attente.
- Étape `HTTP_REQUEST` : nouvelle case "Sauvegarder la réponse" (facultative, décochée par
  défaut) — enregistre le corps de la réponse dans un fichier publié dans `ctx.artifacts`,
  utilisable par les étapes suivantes comme n'importe quelle autre sortie. Jusqu'ici l'étape
  était une impasse pour le flux de données : le corps de la réponse était entièrement jeté après
  un extrait de 500 caractères dans le log, même quand l'API interrogée renvoyait un fichier ou
  des données utiles. Sauvegardée brute (octets tels quels), sans essayer de deviner/parser le
  type de contenu.

### Modifié
- L'application est désormais nommée **KULU** (anciennement DataScheduler) dans toute
  l'interface, l'exécutable (`KULU.exe`, généré depuis `KULU.spec`) et la documentation.
  Rebrand purement visuel : le dossier de données `%APPDATA%\DataScheduler\`, le service
  d'identification Windows (DPAPI/keyring) utilisé pour la clé de chiffrement des mots de passe,
  et le nom de la tâche planifiée du worker (`DataSchedulerWorker`) restent inchangés en interne
  pour ne rien casser sur les installations existantes (base de données, mots de passe déjà
  chiffrés, worker en arrière-plan déjà enregistré).

### Corrigé
- Éditeur graphique : `timeout_s` d'une étape existante n'était jamais rechargé à la réouverture
  du dialogue de configuration (silencieusement retombé à "aucune limite" jusqu'à ressaisie) —
  trouvé en ajoutant le nouvel intervalle de relance au même endroit.

## [0.31.0] - 2026-08-21

### Ajouté
- Exécution en arrière-plan : la tâche planifiée `DataSchedulerWorker` gagne un second
  déclencheur "watchdog" (répétition toutes les 5 minutes, en plus du déclenchement à la
  connexion existant) qui relance le worker s'il n'est plus actif — crash, ou simplement app
  fermée puis rouverte sans déconnexion Windows entre les deux (cas déjà rencontré en test réel,
  où `onlogon` seul ne redéclenche rien). `MultipleInstancesPolicy=IgnoreNew` garantit qu'une
  instance déjà active n'est jamais dupliquée : le déclencheur périodique n'a d'effet que si le
  worker est réellement arrêté. Nécessite une définition de tâche XML complète (`schtasks
  /create /xml`) plutôt que le `/sc onlogon` précédent — un seul déclencheur par appel n'aurait
  pas suffi à combiner les deux sur la même tâche. `ExecutionTimeLimit` explicitement illimité
  (la limite par défaut d'une tâche XML est 3 jours, ce qui aurait sinon tué le worker en continu
  au bout de 3 jours). Comportement fixe, non configurable — la plupart des types de
  déclencheur schtasks (quotidien, hebdomadaire, au repos…) sont pensés pour des tâches
  ponctuelles, pas pour un daemon persistant, et n'auraient ajouté que de la complexité.
- Parallélisme intra-pipeline : deux branches indépendantes d'un pipeline en graphe peuvent
  désormais tourner réellement en même temps au lieu de s'exécuter l'une après l'autre — un
  choix explicite par pipeline (case "Exécuter les branches indépendantes en parallèle" +
  plafond de branches simultanées, 1 à 16, défaut 4, dans l'éditeur de planification), jamais
  une bascule automatique. Désactivé par défaut pour tout pipeline existant — aucun changement
  de comportement sans action explicite de l'utilisateur.
  - Nouveau moteur d'exécution dédié (`_execute_graph_parallel`), séparé des moteurs
    séquentiels existants (linéaire, graphe) qui restent inchangés et demeurent le chemin par
    défaut. Chaque étape lancée en parallèle reçoit sa propre copie isolée du contexte
    (`StepContext.fork()`) ; seul le thread coordinateur fusionne les résultats dans le
    contexte partagé, sans verrou nécessaire sur celui-ci.
  - L'annulation coopérative (v0.30.0) s'applique telle quelle : une demande d'arrêt bloque
    toute nouvelle soumission mais laisse les étapes déjà en vol se terminer normalement.
  - Suivi visuel : le traçage lumineux du graphe peut désormais surligner plusieurs étapes en
    cours simultanément, et les dialogues de suivi d'exécution (lancement direct et lancement
    en arrière-plan) affichent la liste des étapes actives quand plus d'une tourne à la fois —
    aucun changement d'affichage pour un run à une seule étape active à la fois.
  - `AppSettings.max_concurrent_runs` (chantier Ressources) continue de compter des pipelines,
    pas des étapes, et reste donc correct sans modification : le parallélisme reste interne à
    un seul pipeline, toujours compté comme 1 run actif.
  - Vérifié empiriquement (script direct, pas seulement les tests) : un pipeline à 2 branches
    indépendantes contenant chacune un vrai sous-processus de 3s tourne en ~6s en mode
    parallèle contre ~9s en mode séquentiel classique (33 % plus rapide), sans régression sur
    le mode séquentiel par défaut.

### Corrigé
- `RunProgressDialog` pouvait occasionnellement afficher l'avertissement Qt "QThread: Destroyed
  while thread is still running" en fin d'exécution — course déjà connue entre la fin réelle du
  thread d'exécution et le traitement de son signal de fin côté interface, rendue plus probable
  par les threads supplémentaires du nouveau moteur parallèle (davantage de contention sur le
  GIL au moment précis où le thread se termine). `_on_finished()` attend désormais explicitement
  la fin effective du thread (`QThread.wait()`, quasi instantané à ce stade) avant de relâcher sa
  dernière référence Python.
- Exécution en arrière-plan : l'échec d'enregistrement de la tâche planifiée `DataSchedulerWorker`
  (`schtasks /create`) n'était journalisé que comme "returned non-zero exit status 1" — jamais le
  vrai message de `schtasks.exe` (ex : refus d'accès), qui n'était pourtant pas perdu, juste jamais
  affiché. La sortie réelle (stderr, ou stdout à défaut) est désormais incluse dans le log
  d'erreur.
- Même enregistrement : la commande construite pour un lancement depuis les sources (pas l'exe
  gelé) utilisait `sys.argv[0]` tel quel — souvent un chemin **relatif** (`"main.py"`). Le
  Planificateur de tâches Windows n'hérite pas forcément du même répertoire de travail au
  déclenchement ultérieur de la tâche, donc ce chemin relatif pouvait ne mener nulle part.
  Corrigé : chemins systématiquement résolus en absolu (`os.path.abspath`) avant construction de
  la ligne de commande. Sans effet sur l'exe gelé, où `sys.executable` est déjà un chemin absolu.

## [0.30.0] - 2026-08-20

### Ajouté
- Annulation coopérative des étapes — jusqu'ici, une demande d'interruption n'était vérifiée
  qu'entre deux étapes ; une étape déjà en cours devait toujours se terminer d'elle-même
  (CPython ne peut pas tuer un thread de force), même après un délai dépassé. `BaseStep.run()`
  reçoit désormais un jeton d'annulation optionnel, consulté par les types d'étape qui ont un
  vrai point d'interruption sûr :
  - **Script Python** : le sous-processus est désormais réellement tué (`terminate()` puis
    `kill()` si nécessaire) dès la demande d'arrêt, au lieu de continuer en arrière-plan.
  - **DB_EXTRACT / DB_LOAD** : l'export/chargement par chunks s'arrête entre deux chunks
    (jamais en cours d'écriture — aucun fichier/table partiellement écrit pour le chunk en cours).
  - **SPARK_SQL / SQOOP_EXPORT** : l'attente d'une requête/commande en cours sur le cluster est
    interrompue côté client (le canal SSH est fermé) sans attendre la fin naturelle de la
    commande distante ; l'authentification Kerberos (kinit) et l'élévation de privilèges
    (`sudo su`) réagissent également plus tôt si l'arrêt est demandé pendant cette phase.
  - Les autres types d'étape (copie locale, compression, FTP, requête HTTP, email, condition,
    exécution SQL) gardent leur comportement actuel — appel unique, pas de point d'interruption
    sûr sans refonte plus large.
  - Une étape interrompue de cette façon n'est plus jamais retentée (le réglage "Tentatives" de
    l'étape ne s'applique qu'à un vrai échec), et le run est correctement marqué "Interrompu",
    pas "Échec".

## [0.29.1] - 2026-08-19

### Corrigé
- Éditeur graphique : le sélecteur "Source" et le bouton "+ Artefact" d'un champ d'étape
  n'affichaient jamais les étapes réellement connectées sur le canevas — toujours "étape
  précédente (par défaut)" sans nom, quel que soit le nombre d'arêtes entrantes dessinées à la
  main. `_on_add_step()`/`_on_node_double_clicked()` passaient `prior_steps=[]` en dur au
  dialogue de configuration d'étape, sans lien avec les arêtes de la scène — contrairement à
  l'éditeur linéaire, où cette liste a toujours été correctement remplie. Corrigé : à l'édition
  d'un nœud existant, la liste reflète désormais ses arêtes entrantes réelles ; à l'ajout d'un
  nouveau nœud (pas encore connecté), tous les nœuds déjà présents sur le canevas sont proposés,
  à connecter ensuite par glisser-déposer.

## [0.29.0] - 2026-08-18

### Ajouté
- Exécution en arrière-plan (worker + client léger) : nouveau mode "Avec exécution en
  arrière-plan" dans Paramètres, à côté du mode "Dans l'application seulement" (défaut,
  comportement inchangé). Une fois activé (redémarrage requis), un worker détaché
  (`DataScheduler.exe --worker`) est enregistré comme tâche planifiée Windows à l'ouverture de
  session (`schtasks`, droits utilisateur — pas d'élévation admin) et devient le seul exécuteur
  de pipelines, planifiés comme manuels : il continue de tourner après la fermeture de
  l'application et survit à une déconnexion/reconnexion. L'appli desktop devient un pur client
  dans ce mode — un lancement manuel ("Exécuter maintenant") ouvre un dialogue de suivi à
  distance qui relit la progression écrite en base par le worker, avec un bouton "Arrêter"
  (interruption coopérative relayée au worker).
- Nouvelle ligne "État du worker en arrière-plan" dans Paramètres (Ordonnanceur) — dérivée du
  dernier échantillon de ressources (déjà écrit en continu par le job d'échantillonnage), sans
  nouvelle mesure de vivacité.
- Repasser en "Dans l'application seulement" désinscrit la tâche planifiée et arrête
  immédiatement le worker déjà lancé (pas d'attente d'une prochaine déconnexion).

## [0.28.0] - 2026-08-17

### Ajouté
- Plafond d'exécutions simultanées **appliqué** — champ stocké depuis le chantier écran
  Paramètres mais jamais utilisé jusqu'ici : `run_pipeline()` refuse désormais tout nouveau
  lancement (manuel, planifié ou en chaîne) au-delà du plafond configuré, sans mettre en file
  d'attente (choix assumé — voir la description du champ dans Paramètres). Un run planifié
  refusé n'est pas rejoué automatiquement, il attend son prochain déclenchement normal.
- Nouvel écran "Ressources" (nav rail, entre Historique et Paramètres) : CPU/mémoire agrégés de
  l'application dans le temps (jamais une mesure par pipeline — ils tournent en threads dans le
  même process, impossible à attribuer proprement), mis en regard du nombre de pipelines en
  cours sur le même axe temporel. Survoler un point synchronise le curseur sur les 3 graphiques
  et liste précisément les pipelines actifs à cet instant — à l'utilisateur de faire le lien
  entre une pointe de ressources et une salve de pipelines, pas à l'appli de l'inventer.
  Sélecteur de plage (1h/6h/24h/7j). Nouvelle catégorie "Ressources" dans Paramètres (intervalle
  d'échantillonnage, rétention).

## [0.27.0] - 2026-08-15

### Ajouté
- Nouvel écran "Paramètres" (nav rail, entre Historique et Aide) réunissant tout ce qui était
  jusqu'ici câblé en dur dans le code sans aucun endroit pour le consulter ou le modifier sans
  reconstruire l'exe : fuseau horaire et tolérance de rattrapage du scheduler, niveau/rotation
  des logs, fréquences de rafraîchissement de l'UI (Dashboard, Pipelines, log en direct, traçage
  lumineux), plus un nouveau plafond d'exécutions simultanées (stocké et modifiable, pas encore
  appliqué — premier acte d'un futur chantier sur le suivi des ressources). Recherche + catégories
  à gauche, détail à droite, façon VSCode. La description de chaque champ précise s'il prend
  effet immédiatement ou seulement au prochain redémarrage.
- Les champs du digest de notification (résumé périodique par email) sont repris dans la
  catégorie "Notifications" de ce nouvel écran — le bouton 🔔 du Dashboard y amène directement.
  `NotificationSettingsDialog`, devenu redondant, est retiré.

## [0.26.1] - 2026-08-15

### Corrigé
- Étape Script Python : le dialogue de configuration (le plus long des dialogues d'étape) pouvait
  dépasser la hauteur disponible sur certains écrans, coupant les derniers champs sans zone de
  défilement — corrigé, boutons Annuler/Valider restant fixes en pied de fenêtre.

## [0.26.0] - 2026-08-15

### Ajouté
- Le dialogue d'exécution ("Exécuter maintenant") peut désormais être fermé à tout moment
  pendant l'exécution : "Fermer" laisse le pipeline continuer en arrière-plan (visible via le
  badge "RUNNING"), un nouveau bouton "Arrêter" demande l'interruption coopérative sans avoir à
  fermer puis relancer.
- Pipelines : nouvelle action "Interrompre l'exécution en cours" dans le menu "…" de chaque
  ligne, visible uniquement pendant qu'un run est effectivement en cours — accessible même après
  avoir fermé le dialogue de suivi (qui ne bloque plus la fermeture, voir ci-dessus).

### Corrigé
- Fermer le dialogue d'exécution pendant qu'un pipeline tournait provoquait un plantage de
  l'application dès la fin du run ("QThread: Destroyed while thread is still running") — le
  thread d'exécution n'était référencé que par un attribut Python du dialogue, insuffisant à lui
  seul pour le protéger du ramasse-miettes une fois qu'aucune variable ne référençait plus le
  dialogue fermé. Corrigé par une référence forte explicite, maintenue tant que le run continue.
- Pipelines : laisser le menu "…" d'une ligne ouvert pendant qu'un rafraîchissement automatique
  survenait (toutes les 30s) plantait l'application — reconstruit toute la colonne Actions (donc
  chaque menu) à chaque appel, y compris un menu actuellement affiché. Le rafraîchissement est
  désormais reporté tant qu'un menu contextuel est ouvert.

## [0.25.0] - 2026-08-15

### Ajouté
- Personnalité structurelle, vague 4 (suite des vagues 1-3, derniers éléments du backlog) :
  - Historique : calendrier de fréquence par pipeline (façon graphe de contributions, ~90
    derniers jours) — repérer un motif ("ce pipeline échoue tous les lundis") d'un coup d'œil.
    Survoler une case affiche le détail de ce jour précis ; cliquer une case avec au moins une
    exécution ouvre la liste des runs de ce jour (double-clic sur une ligne pour le log complet).
  - Éditeur graphique : traçage lumineux — le nœud de l'étape en cours d'une exécution réelle
    (et son arête entrante) se surlignent en direct, interrogé en continu tant que le dialogue
    est ouvert. Nouvelle colonne `current_step_key` (migration idempotente) pour identifier
    précisément l'étape, en plus du libellé humain déjà existant.

### Corrigé
- Un pipeline enregistré avec une fréquence Quotidien ou Cron ne s'exécutait jamais à l'heure
  prévue : l'enregistrement persistait bien la planification en base, mais ne prévenait jamais
  APScheduler du changement — le job n'était (re)créé qu'au prochain redémarrage de l'app ou à un
  aller-retour actif/inactif. Corrigé à la racine (planification immédiate à l'enregistrement,
  et aux deux autres points de création d'un pipeline en dehors de cette boîte de dialogue :
  raccourci "Nouveau (graphique)" et import).
- Pipelines : la colonne "Planification" affichait toujours l'heure quotidienne (ex: "CUSTOM
  06:00"), même pour une fréquence Personnalisée (Cron) où cette valeur n'est jamais utilisée —
  affiche désormais la véritable expression cron dans ce cas.
- Historique : la colonne "Statut" de la fenêtre de détail d'un jour du calendrier de fréquence
  se faisait compresser par Qt en dessous de sa largeur réelle (badge tronqué en plein mot) —
  même correctif de largeur fixe déjà appliqué ailleurs dans cette vue.

## [0.24.0] - 2026-08-16

### Ajouté
- **Vue globale des pipelines** (`ui/dialogs/pipeline_topology_dialog.py`) : nouvelle fenêtre
  dédiée montrant tous les pipelines en nœuds reliés par leurs chaînes de déclenchement, dans le
  même langage visuel que l'aperçu du Dashboard, mais sans plafond — zoom à la molette, recherche
  par nom, filtre par statut (En cours/Succès/Échec/Inactifs), clic sur un nœud pour ouvrir son
  détail. Ouverte via un nouveau lien "Voir tous les pipelines (N) →" sur le Dashboard, qui
  n'apparaît que lorsque l'aperçu (désormais plafonné à 6 chaînes racines pour rester lisible)
  laisse des pipelines de côté.

### Corrigé
- La disposition en nœuds de la Vue globale ne repassait jamais à la ligne (largeur de calcul
  fixée en dur bien au-delà de la fenêtre réelle) — tout s'étalait sur une seule rangée toujours
  plus large, fastidieuse à parcourir avec beaucoup de pipelines. Utilise désormais la largeur
  réelle de la fenêtre, et se réajuste au redimensionnement/plein écran.
- Échec de la duplication de pipeline dans l'exécutable gelé (« No module named
  'numpy._core._exceptions' ») — `numpy`/`pandas` (dépendance de `pandas`, utilisé pour
  l'export CSV) n'étaient déclarés qu'en `hiddenimports` simple, insuffisant pour leurs
  extensions C ; même traitement `collect_all()` que `oracledb` désormais appliqué aux deux.
  Préexistant, sans lien avec ce chantier — juste repéré en le testant.

## [0.23.0] - 2026-08-16

### Ajouté
- Personnalité structurelle, vague 3 (suite des vagues 1/2) :
  - Pipelines : vignette de flux (points colorés, un par étape) devant le résumé texte de chaque
    ligne, pour reconnaître un pipeline d'un coup d'œil.
  - Dashboard : la section "Activité (30 derniers jours)" (graphique en barres) est remplacée par
    "Vue d'ensemble des pipelines" — un aperçu des pipelines en nœuds reliés par leurs chaînes de
    déclenchement, colorés par leur dernier statut. Le graphique en barres reste utilisé tel quel
    dans la vue détail d'un pipeline.
  - Dashboard : le tableau "Dernières exécutions" passe d'un flux chronologique plat à une ligne
    par pipeline, avec une bande de pastilles montrant les dernières exécutions plutôt qu'un seul
    badge de statut.

### Corrigé
- Pipelines : le résumé d'étapes trop long se coupait en plein mot sans indication visuelle —
  troncature avec "…", texte complet toujours disponible en infobulle.
- Dashboard : les nœuds de la mini-topologie n'avaient pas de conteneur visuellement délimité,
  le point de statut n'était pas aligné avec le nom du pipeline, et un pipeline inactif n'avait
  qu'une bordure grise pleine (pas assez distincte d'un statut "en échec" au premier regard) —
  conteneur dédié, point en ligne avec le nom, bordure interrompue pour un pipeline inactif.

## [0.22.0] - 2026-08-15

### Ajouté
- Personnalité structurelle, vague 2 (suite de la vague 1) :
  - Dashboard : bloc santé asymétrique (anneau segmenté succès/échec + 4 cartes secondaires
    compactes — Succès, Échecs, Pipelines actifs, Durée moy.) remplace la grille de 3 cartes
    identiques. L'anneau ne compte que les pipelines actifs ayant déjà un dernier statut connu ;
    les pipelines jamais exécutés sont recensés à part dans la légende plutôt que d'être invisibles.
  - Séparateurs de section du Dashboard reprenant le motif "flux" (3 points reliés, rendu SVG)
    au lieu d'une ligne plate.
  - Connexions : icône de prise ajoutée à côté du badge d'état existant (OK/Échec/Jamais testé,
    inchangé) sur les 6 tableaux de profils.
  - Requêtes SQL : les mots-clés SQL (SELECT, FROM, WHERE…) sont désormais colorés dans
    l'infobulle d'aperçu de la requête.

### Corrigé
- Dashboard : le contenu (rail + bloc santé plus haut que ce qu'il remplace) pouvait dépasser la
  hauteur de la fenêtre sans zone de défilement, provoquant un chevauchement visuel — la vue
  défile désormais correctement.
- Connexions : la colonne "État" (badge OK/Échec/Jamais testé) et la nouvelle colonne "prise"
  pouvaient se faire compresser par Qt en dessous de leur besoin réel une fois le tableau plus
  chargé, rognant silencieusement le texte du badge — largeurs fixes désormais garanties.

## [0.21.0] - 2026-08-15

### Ajouté
- Personnalité structurelle, vague 1 (suite du chantier identité — la palette seule ne suffisait
  pas, la structure restait celle d'un dashboard générique) :
  - Chaque type d'étape a désormais sa propre icône (extraction, FTP, Spark SQL, script Python…),
    visible dans le sélecteur de type, l'éditeur linéaire et l'éditeur graphique — plus seulement
    une couleur.
  - Dashboard : rail « Prochaines & en cours » en tête de page (remplace la carte isolée
    « Prochaine exéc. ») — le pipeline en cours d'exécution y pulse, les prochains passages
    planifiés y sont listés.
  - Éditeur graphique : les arêtes portent désormais une flèche indiquant le sens du flux.
  - Badge « RUNNING » animé (légère pulsation) sur les 3 écrans qui l'affichent (Dashboard,
    Pipelines, Historique), via une fabrique commune.
  - Pipelines : un pipeline déclenché après un autre (chaînage) apparaît désormais indenté sous
    son parent plutôt que noyé alphabétiquement dans la liste.
  - Connexions : un profil non retesté depuis plus de 30 jours s'estompe légèrement dans le
    tableau, pour repérer d'un regard ce qui mérite d'être revérifié.

### Corrigé
- Les ~12 derniers endroits qui codaient encore `"Consolas"` en dur (éditeur de requête SQL,
  journal d'exécution, indices de tokens/cron, éditeurs de scripts Python/Spark/Sqoop) utilisent
  désormais `FONT_MONO`/`FONT_MONO_STACK` — scope explicitement laissé de côté lors de la phase 1
  de l'identité visuelle (v0.19.0), complété ici : JetBrains Mono s'applique maintenant partout
  dans l'application, sans exception.

## [0.20.0] - 2026-08-14

### Ajouté
- Identité visuelle, phase 2 : logo « flux de pipelines » (3 nœuds reliés) et les 6 icônes de la
  barre de navigation redessinés en traits personnalisés (`ui/icons.py`, tracés SVG embarqués,
  rendus via `QSvgRenderer` — remplacent les icônes Font Awesome utilisées jusqu'ici pour ces 7
  éléments ; le reste de l'application continue d'utiliser Font Awesome, inchangé). Cartes
  statistiques du Dashboard dotées d'un liseré de couleur (bleu-signal/vert/rouge/orange selon la
  carte). Petit indice contextuel (« N exécution(s) sur la période ») ajouté à côté du titre de la
  section Activité.

### Modifié
- Espacement du bloc logo de la barre de navigation aligné sur la maquette (18px au lieu de 16px).

### Corrigé
- Le logo utilisait un chemin de rendu différent des icônes de navigation (extraction manuelle
  `.pixmap()` depuis un pixmap source surdimensionné, plutôt que le pipeline normal
  `setIcon()`/`setIconSize()`), causant un espacement visuellement incorrect entre l'icône et le
  texte « DataScheduler ». Corrigé en rendant le logo directement à sa taille cible.

## [0.19.0] - 2026-08-14

### Modifié
- Identité visuelle : intégration de la maquette validée avec l'utilisateur (chantier design,
  2026-08). Polices IBM Plex Sans (interface) / JetBrains Mono (données tabulaires, logs)
  embarquées (`ui/fonts.py`, même convention que l'icône de `ui/branding.py` — pas de résolution
  de chemin dans l'exe gelé), avec repli silencieux vers Segoe UI/Consolas en cas d'échec
  d'enregistrement. Palette corrigée pour un vrai noir chaud (les fonds/textes étaient des gris
  neutres malgré le commentaire d'origine). Nouveau second accent « signal » (bleu-cyan sourd)
  qui reprend le statut « en cours » (badge RUNNING) — l'orange de la charte Orange SA ne porte
  plus que la marque et l'action primaire. Le bouton « Tout exécuter » du Dashboard passe en
  style secondaire (contour), son poids visuel correspondant désormais au niveau de risque réel
  de l'action.

### Corrigé
- Tableaux (`QTableWidget`) : suppression du rectangle de focus par défaut visible sur la cellule
  courante (ex : nom de pipeline dans « Dernières exécutions » du Dashboard) — relevé lors de
  l'audit de design, sans lien avec l'édition (déjà désactivée sur ces tableaux).

## [0.18.0] - 2026-08-13

### Ajouté
- Éditeur graphique : nouveau bouton « Planification & déclenchement… » qui ouvre directement
  l'éditeur classique du même pipeline pour son nom, sa planification et son déclenchement
  conditionnel — ces réglages restent gérés uniquement par l'éditeur classique (séparation des
  responsabilités inchangée), mais l'aller-retour "fermer, retrouver la ligne dans la liste,
  cliquer Modifier" n'est plus nécessaire.

## [0.17.0] - 2026-08-13

### Ajouté
- **Déclenchement conditionnel entre pipelines** : un pipeline peut désormais se lancer
  automatiquement à la fin d'un autre pipeline, selon une condition (Succès / Échec / Toujours),
  configurable dans une nouvelle section de l'éditeur de pipeline (« ④ Déclenchement
  conditionnel »). S'ajoute à la planification cron existante sans jamais la remplacer — un
  pipeline peut avoir les deux à la fois. L'infobulle de la colonne planification et le détail
  d'un pipeline indiquent la configuration active ; la suppression d'un pipeline avertit si
  d'autres en dépendent. Cette configuration reste volontairement locale à l'installation, elle
  n'est jamais incluse dans l'export/import d'un pipeline.

## [0.16.1] - 2026-08-12

### Corrigé
- Écran de revue de l'import de pipeline : les profils SSH, Kerberos et Élévation (ajoutés
  après cet écran) n'étaient pas reconnus — catégorie affichée en clé brute au lieu d'un libellé
  lisible, nom d'un profil réutilisé affiché "?", et surtout le menu « Remapper vers un profil
  existant » restait vide pour ces 3 catégories (impossible de réutiliser un profil déjà présent
  en local, un nouveau profil était systématiquement recréé à chaque import). Le texte d'aide du
  dialogue d'export, qui ne mentionnait pas ces 3 types de profil parmi les identifiants
  chiffrés, est aussi mis à jour.

## [0.16.0] - 2026-08-12

### Ajouté
- Étapes `SPARK_SQL`/`SQOOP_EXPORT` : l'étape courante affichée pendant l'exécution (infobulle,
  dialogue de log) distingue désormais précisément la connexion, l'authentification Kerberos,
  l'élévation (`sudo su`, si configurée) et **l'exécution de la requête/commande elle-même** —
  auparavant un seul libellé ("Authentification Kerberos…") restait affiché sans changer pendant
  toute la durée de l'appel, y compris quand la vraie requête tournait déjà depuis longtemps sur
  le cluster, rendant impossible de distinguer une authentification bloquée d'un traitement long
  mais normal.

## [0.15.0] - 2026-08-11

### Ajouté
- Visibilité d'un pipeline **pendant** son exécution, plus seulement une fois terminée :
  l'étape en cours et le log s'écrivent désormais en continu dans l'historique, pas en un seul
  bloc à la toute fin. Concrètement : l'étape courante apparaît en infobulle sur le badge
  « RUNNING » de la liste des pipelines, et le dialogue « Voir le log complet » se rafraîchit
  automatiquement (log + étape) tant que le run qu'il affiche est toujours en cours.
- Nettoyage automatique, au démarrage de l'application, de tout run resté affiché « en cours »
  suite à un arrêt brutal de la session précédente (crash, fermeture forcée) — marqué en échec
  avec un message explicite plutôt que de rester indéfiniment bloqué sur « RUNNING ».

## [0.14.0] - 2026-08-10

### Ajouté
- Profil SSH (nœud edge/master) : chaînage **bastion / jump host**. Un profil peut désormais
  déclarer qu'il n'est joignable qu'en passant d'abord par un autre profil SSH (« Via bastion »
  dans le dialogue de profil et l'onglet **Connexions** → « Big Data / Spark SQL »), pour les
  clusters où un nœud (ex : `edge03`) n'est accessible qu'en rebondissant depuis un autre
  (`edge01`) — cas réel remonté par une équipe utilisant Sqoop derrière un bastion. Chaîne de
  longueur arbitraire (récursif), pas seulement 2 sauts. Comme ce chaînage est résolu au point de
  connexion SSH unique de l'application (`core/hadoop_edge.py::_connect`), toutes les étapes
  concernées (`SPARK_SQL`, `SQOOP_EXPORT`), le tableau de bord de santé des connexions, le mode
  simulation (dry-run) et les boutons de test des profils Kerberos/Élévation en bénéficient
  automatiquement, sans aucune reconfiguration de pipeline existant.
- Export/import de pipeline : un profil SSH utilisé uniquement comme bastion (jamais référencé
  directement par une étape) est désormais inclus dans le bundle et recréé/câblé correctement à
  l'import, quel que soit l'ordre d'apparition des profils dans le fichier.

## [0.13.0] - 2026-08-10

### Ajouté
- Étape `SQOOP_EXPORT` : nouveau profil d'**élévation de privilèges** (`sudo su`), pour les
  équipes qui basculent vers un compte technique partagé (ex : « nifi ») après connexion SSH,
  plutôt que d'utiliser Kerberos. Le mot de passe partagé est chiffré au repos comme tout autre
  profil, jamais en clair dans la configuration de l'étape ni dans les journaux d'exécution.
  Élévation et Kerberos sont désormais tous deux **facultatifs** sur cette étape (l'un, l'autre,
  les deux, ou aucun), configurables dans **Connexions** → onglet « Big Data / Spark SQL ».
- `core/hadoop_edge.py` : nouveau moteur d'exécution à canal shell interactif persistant
  (`run_command_with_elevation`), nécessaire pour enchaîner élévation + kinit optionnel + la
  commande réelle dans une même identité — un `sudo su` réussi ne survit jamais à un
  `exec_command()` séparé, contrairement à ce que le modèle d'exécution précédent permettait.
  Utilisé uniquement quand un profil d'élévation est configuré ; le chemin existant (sans
  élévation) reste strictement inchangé.

### Corrigé
- Étape `SQOOP_EXPORT` : le profil Kerberos, rendu obligatoire par erreur dès la conception
  initiale, est maintenant facultatif — certaines équipes n'en ont jamais eu besoin pour Sqoop.

## [0.12.0] - 2026-08-10

### Ajouté
- Nouveau type d'étape `SQOOP_EXPORT` : exporte une table Hive/HCatalog vers Oracle via `sqoop
  export`, sur un nœud edge (même mécanique de connexion que Spark SQL : SSH + authentification
  Kerberos). Les identifiants Oracle cible viennent d'un profil existant (jamais de champ texte
  libre en clair dans la configuration de l'étape) ; le mot de passe n'apparaît jamais dans les
  journaux d'exécution (commande masquée avant toute journalisation). Base HCatalog, table
  HCatalog source et table Oracle cible acceptent les jetons (`{yyyy}`, `{MM}`...).
- `core/hadoop_edge.py` (nouveau) : mécanique SSH/Kerberos extraite de `core/spark.py` pour être
  partagée avec `SQOOP_EXPORT` — refactor sans changement de comportement, `core/spark.py`
  ré-exporte les noms historiquement importés depuis là.

## [0.11.0] - 2026-08-07

### Ajouté
- Reprise depuis l'échec : quand un pipeline échoue ou est interrompu après qu'au moins une
  étape a réussi, une action « Reprendre depuis l'échec » (menu « ⋯ » de Pipelines, bouton
  proposé après un échec dans la fenêtre d'exécution, ou depuis le log d'un run) relance le
  pipeline en sautant les étapes déjà réussies plutôt que de tout rejouer depuis le début. Les
  artefacts produits par ces étapes sont préservés (non nettoyés) tant qu'ils n'ont pas été
  consommés par une reprise ou remplacés par un nouveau run. La reprise est refusée proprement
  (message clair, pas de crash) si le pipeline a été modifié depuis l'échec ou si un fichier
  temporaire a expiré entre-temps. Fonctionne aussi bien en mode linéaire qu'en mode graphe, y
  compris pour restaurer la bonne branche active d'un routeur `CONDITION` déjà résolu.

## [0.10.0] - 2026-08-07

### Ajouté
- Délai maximal configurable par étape (« Délai maximal », 0 = aucune limite, dans la politique
  d'exécution commune à tous les types d'étape). Une étape qui dépasse ce délai (ex : connexion
  SSH/Spark, FTP ou appel HTTP resté bloqué) est marquée en échec proprement au lieu de geler le
  pipeline indéfiniment ; le pipeline continue normalement ensuite (relance, `run_always`,
  reste des étapes). Limite assumée : CPython ne peut pas interrompre un appel bloquant de
  force — le pipeline avance, mais l'appel sous-jacent peut se terminer en arrière-plan plus
  tard sans effet sur l'exécution déjà passée à la suite (voir le commentaire de
  `_run_step_with_policy` dans `core/pipeline.py`).

## [0.9.0] - 2026-08-07

### Ajouté
- Étape `EMAIL_NOTIFY` : garde-fou de taille sur la pièce jointe (« Taille max. pièce jointe »,
  0/vide = aucune limite). Au-delà, deux comportements configurables (« Si dépassement ») :
  échouer le pipeline (par défaut) ou ignorer la pièce jointe et envoyer l'email quand même.
  Évite qu'une limite de taille imposée par un serveur mail d'entreprise ne surgisse en aval
  sous la forme d'une exception SMTP brute. Se combine avec la nouvelle étape `COMPRESS` pour
  réduire la taille du fichier en amont.

## [0.8.0] - 2026-08-07

### Ajouté
- Nouveau type d'étape `COMPRESS` : compresse le fichier de contexte (ou une source explicite/
  ciblée) en archive ZIP — utile pour réduire la taille d'un fichier avant diffusion (email, FTP),
  notamment quand un serveur mail d'entreprise limite la taille des pièces jointes. Conçue dès le
  départ avec les 3 modes de source (étape précédente par défaut, Source ciblée explicitement,
  chemin explicite manuel) plutôt qu'en retrofit ultérieur.

## [0.7.0] - 2026-08-06

### Ajouté
- Bouton "Télécharger un modèle de script" sur l'étape `PYTHON_SCRIPT` — enregistre un fichier
  `.py` commenté et fonctionnel, couvrant les 3 cas d'usage (script autonome, lecture de
  `{ds_context_in}`, publication via `{ds_context_out}`) pour quelqu'un qui découvre l'application
  et doit y brancher son propre script sans lire le code source de DataScheduler.

## [0.6.6] - 2026-08-06

### Corrigé
- Étape `PYTHON_SCRIPT` : un script en échec ne remontait que "Script terminé avec le code N" —
  la vraie raison (dernière ligne de stderr, en général le message d'exception d'un traceback)
  était loggée ligne par ligne mais absente du message d'erreur principal. Ajoutée comme
  premier indice, sans remplacer le log complet déjà disponible.

## [0.6.5] - 2026-08-06

### Corrigé
- Étape `PYTHON_SCRIPT` : le champ "Exécutable Python" était pré-rempli avec `sys.executable`
  (trompeur — voir 0.6.4) et jamais validé. Devenu un champ obligatoire (comme le chemin du
  script), plus jamais pré-rempli automatiquement ; tooltip corrigé.

## [0.6.4] - 2026-08-06

### Corrigé
- Étape `PYTHON_SCRIPT` : dans l'`.exe` packagé, `sys.executable` (valeur par défaut du champ
  "Exécutable Python", présentée comme sûre par le tooltip) est le chemin de DataScheduler.exe
  lui-même, pas un interpréteur Python (piège déjà documenté dans `docs/COOKBOOK.md`, jamais
  protégé jusqu'ici). Une étape gardant ce défaut ne lançait pas le script : elle relançait une
  deuxième instance complète de l'application et restait bloquée jusqu'au timeout. Détecté et
  refusé proprement au démarrage de l'étape, avec un message explicite.

## [0.6.3] - 2026-08-06

### Corrigé
- L'icône de l'exe (`DataScheduler.spec`) ne suffisait pas : Qt ne la reprend pas
  automatiquement pour la fenêtre une fois affichée — la barre de titre, le bouton de la barre
  des tâches pendant l'exécution et Alt-Tab montraient toujours l'icône générique Qt par
  défaut. `QApplication.setWindowIcon()` ajouté (`ui/branding.py`, icône encodée en base64 pour
  éviter toute résolution de chemin `sys._MEIPASS` dans l'exe gelé). Vérifié en extrayant
  l'icône réelle de la fenêtre en cours d'exécution (`WM_GETICON`), pas seulement celle de
  l'exe.

## [0.6.2] - 2026-08-06

### Corrigé
- Aucune icône d'application (`icon=None` dans `DataScheduler.spec`) — l'exe tournait avec
  l'icône générique par défaut dans la barre des tâches, l'Explorateur et le sélecteur Alt-Tab
  (audit de design). Logo fourni par l'utilisateur, converti en `.ico` multi-résolution
  (16 à 256px) — `assets/icon.ico`, `assets/icon.png`.

## [0.6.1] - 2026-08-06

### Corrigé
- Couleur "warning" identique à l'accent de marque (#FF7900) — un avertissement était
  visuellement indissociable d'un bouton actif ou survolé. Remplacée par un ambre doré
  (#E8B339), distinct sans sortir de la même famille chaude (audit de design).

### Ajouté
- `FONT_SIZES` (`ui/styles.py`) — les 6 paliers typographiques déjà utilisés de fait dans
  l'application, déclarés comme référence pour toute nouvelle vue (usages existants non migrés
  pour l'instant, zéro risque de régression).

## [0.6.0] - 2026-08-06

### Ajouté
- SPARK_SQL : configuration du fichier récupéré (séparateur, encodage, guillemets), mêmes
  options que l'étape Extraction base de données — auparavant impossible à régler. La sortie
  brute de spark-sql (tabulée, sans guillemets) est reformatée en CSV véritable par le step ;
  l'en-tête de colonnes est désormais toujours inclus (injection automatique de
  `--conf spark.sql.cli.print.header=true`, sauf si l'étape en fournit déjà un explicitement).

## [0.5.0] - 2026-08-06

### Ajouté
- Bouton "Nouveau (graphique)" sur Pipelines — crée un pipeline directement dans l'éditeur
  graphique (juste un nom), sans passer par l'éditeur classique qui imposait au moins une étape
  avant d'enregistrer.

## [0.4.0] - 2026-08-06

### Ajouté
- Vérification de compatibilité des types au moment de l'import d'un pipeline — bloque
  proprement un bundle référençant un type d'étape ou de profil inconnu de cette version de
  l'application, au lieu d'échouer confusément plus tard (à l'édition ou à l'exécution).

## [0.3.0] - 2026-08-06

### Ajouté
- Étape `SPARK_SQL` : requêtes Spark SQL sur un cluster Hadoop via un nœud edge (SSH +
  authentification Kerberos automatisée), avec 2 nouveaux types de profil (SSH, Kerberos).
- Section Aide intégrée (8 rubriques) et graphique d'activité sur le Dashboard.
- Fiabilité opérationnelle : duplication de pipeline, validation à blanc, vue détaillée par
  pipeline, bilan de santé des connexions.
- Journal des modifications (audit trail) consultable depuis l'Historique.
- Ergonomie multi-pages : confirmation avant "Tout exécuter", filtre de statut sur
  l'Historique (cartes du Dashboard cliquables), consolidation des actions Pipelines,
  restructuration de Connexions en onglets avec statut de santé inline, colonne "Utilisée par"
  sur Requêtes SQL, recherche étendue au contenu sur l'Aide, messages d'état vide pédagogiques.
- Ce fichier et la politique de version qui l'accompagne.

### Corrigé
- Chaînage d'un producteur de fichier "dynamique" (ex : `SPARK_SQL` avec résultat récupéré)
  vers une étape en aval, en éditeur graphique comme linéaire — la publication de l'artefact
  se fiait à une déclaration statique qui ne peut pas exprimer une production conditionnelle à
  la configuration.
- Sélecteur "Source" de l'éditeur d'étape : un producteur dynamique n'y apparaissait jamais,
  quelle que soit sa configuration.
- Boutons d'actions se chevauchant visuellement (Pipelines, Requêtes SQL) — largeur de colonne
  fixée par code mais mode de redimensionnement resté automatique.
- Libellé trompeur "CSV-like" sur le résultat Spark SQL récupéré (format réel : tabulé, sans
  séparateur virgule).
- 5 incohérences trouvées en relisant les 10 implémentations de step (résolution de jetons
  manquante sur DB_EXTRACT, faux positif de validation, fuite de connexion et de fichier
  temporaire, fréquence de digest de notifications figée en dur).
- Notification manquante sur l'échec d'un pipeline *planifié* (`run_pipeline()` ne lève jamais
  d'exception ; seul le déclenchement manuel vérifiait le résultat).
- Export/import d'un pipeline en graphe perdant silencieusement ses arêtes au réimport.

### Sécurité
- Mots de passe de profils chiffrés au repos (Fernet, clé maître dérivée via DPAPI Windows).
- Identité stable (UUID) sur les entités réutilisables — prérequis à l'export/import portable.

## [0.2.0]

Version de référence au démarrage de ce fichier — voir l'historique Git de
`feature/hardening-foundations` pour le détail antérieur : fondations de sécurité et d'identité,
refonte du modèle d'exécution (artefacts nommés, contrat JSON pour les scripts Python,
export/import versionné et chiffré, moteur d'exécution en graphe/DAG), assainissement de
l'architecture UI.

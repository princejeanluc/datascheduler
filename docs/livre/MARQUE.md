# Identité de marque · Prince Jean Luc De Nteppe

À donner à toute IA (Claude, ChatGPT, Midjourney, Canva IA…) AVANT de lui demander un visuel, une slide, un post ou un texte.
Coller ce fichier en entier au début de la conversation, ou le placer à la racine d'un dépôt sous le nom `CLAUDE.md`.

## Qui je suis
- Nom affiché, toujours en entier et avec cette graphie : **Prince Jean Luc De Nteppe**. Monogramme : JLN.
- Phrase de positionnement, à reprendre telle quelle : **« Comprendre le but. Chercher plus simple. Partager le chemin. »**
- Ma méthode, trois questions avant tout outil : quel est l'objectif ? est-ce utile ? n'y a-t-il pas plus simple ?
- Ton : sympa, authentique, simple. Jamais de pose ni de clichés de quelqu'un qui veut se faire voir. On parle d'abord du problème, les compétences viennent ensuite.
- Ingénieur informatique et data scientist. Domaines (outils, pas étiquettes) : Data science, Dev, DevOps, UX, Actuariat, Graphisme, toujours dans cet ordre.
- Je m'instruis en partageant : tutos, formations, retours d'expérience, échecs compris.
- Point focal : le site **princejeanluc.work**. Chaque vidéo, post ou formation renvoie vers une page du site.
- Canaux : YouTube « JLN », LinkedIn « Prince Jean Luc De Nteppe », TikTok « JLN ».

## L'idée visuelle : une planche d'architecte
Tout visuel ressemble à une planche de dessin technique, calme et précise. Cinq motifs, et rien d'autre :
1. **La grille de traçage** : filets de 1 px, bleu nuit à 16 % d'opacité, carreaux de 120 px (pour 1280 px de large ; à l'échelle sinon).
2. **Les calques** : rectangles plats translucides posés sur l'image ou le portrait. Gris #8F99A6 à 55 %, orchidée #CC79CD à 35 %, crème #FCECDE opaque. Mode « produit » (multiply) sur fond clair.
3. **Les hachures** : traits orchidée à 135°, 3 px plein, 7 px vide. Pour un accent ou une valeur.
4. **Le cartouche** : bandeau graphite #32302D à filets #6A665F, avec cellules « petite étiquette grise + valeur » (Série, Épisode, Module, Domaine, Support…). Le logo crème dans la première cellule.
5. **Le tracé** : quand je parle d'un concept ou d'un objet, il est dessiné uniquement avec des lignes, comme sur une planche (voir la section « Le tracé » plus bas).
Bonus autorisé : la **ligne de cote** (trait fin avec butées aux deux bouts) et les illustrations au trait (portrait avec lignes de construction, vue isométrique, réseau, cercles de domaines hachurés).

## Le tracé : dessiner le concept avec des lignes
Chaque vidéo, post ou slide qui explique un concept ou un objet porte un dessin fait uniquement de lignes géométriques : on voit l'objet ET la façon dont il a été construit. C'est la signature du portrait au trait du site, appliquée aux idées.
Recette, en quatre couches, dans cet ordre :
1. **Construction** : cercles, axes, diagonales, divisions en 1/3 ou 1/4, en pointillé fin (bleu nuit à 34 %, trait 1 px, tirets 4/5). Ils débordent un peu de l'objet.
2. **Contour** : l'objet lui-même, en traits bleu nuit pleins (2 px pour la forme, 1 px pour les détails), extrémités arrondies, aucun remplissage sauf blanc ou bleu nuit plein.
3. **Un seul accent** : la partie qui porte l'idée (la bougie du krach, la zone de test, la tuile jamais ouverte), en hachures orchidée ou en trait orchidée.
4. **Cotes et annotations** : une ou deux lignes de cote avec un mot court (σ, 2/3, coupure, 16 : 9), en Space Grotesk.
Option : un aplat crème derrière, jamais d'ombre ni de dégradé. Sur fond bleu nuit, poser le tracé sur un panneau crème.
Exemples : `traces/trace-chandeliers.svg` (volatilité), `traces/trace-tableau-de-bord.svg` (tableau de bord jamais ouvert), `traces/trace-decoupage.svg` (coupure apprentissage / test).
Pour qu'une IA en dessine un : « Dessine en SVG [l'objet ou le concept], uniquement avec des lignes, en suivant la recette du tracé : construction en pointillé, contour bleu nuit #0B1F3A, un seul accent orchidée #CC79CD en hachures, une ou deux cotes. Reprends les classes et le style de `traces/trace-chandeliers.svg`. »
Pour un générateur d'images (si un SVG ne suffit pas) : « dessin technique au trait fin, encre bleu nuit sur papier blanc, lignes de construction en pointillé visibles (cercles, axes, diagonales), lignes de cote, une seule zone hachurée orchidée, aucun dégradé, aucune ombre, aucun texte ».

## Couleurs (aucune autre)
| Nom | Code | Usage |
|---|---|---|
| Bleu nuit | #0B1F3A | titres, structure, fonds sombres |
| Crème | #FCECDE | bandes, calques, texte sur bleu nuit |
| Orchidée | #CC79CD | accent rare : un mot du titre, une marque, des hachures |
| Orchidée foncée | #8A3B8E | petits textes en couleur (lisibilité AA) |
| Papier | #F5F7FA | fonds secondaires |
| Encre | #1A1A1A | texte courant |
| Graphite | #32302D | cartouche, pied de page |
Proportions : blanc dominant (ou bleu nuit dominant pour les sujets « vécu »), bleu nuit en appui, crème en bandes, orchidée en touche (moins de 10 % de la surface).
Contrastes : orchidée #CC79CD sur blanc = 2,9:1, donc seulement pour un mot d'un très grand titre (comme sur le site) ou une forme ; pour tout petit texte en couleur sur blanc, #8A3B8E (6,8:1). Sur bleu nuit, l'orchidée passe (5,7:1) et la crème aussi (14,3:1).

## Typographies
- **Space Grotesk** (500, parfois 600) : titres, étiquettes, chiffres, interface. Interlettrage −0,02 em sur les grands titres, interligne 1,04 à 1,1.
- **Crimson Text** (400, italique pour les légendes) : texte de lecture, sous-titres, citations longues.
- Majuscule en début de phrase seulement. Jamais de titres en capitales espacées.
- Un seul mot d'un titre peut passer en orchidée.

## Logo
- Monogramme JLN au tracé vectoriel « -04 ». Fichiers : `logo/jln-degrade.svg`, `logo/jln-bleu-nuit.svg`, `logo/jln-creme.svg`.
- Le dégradé du logo (bleu nuit → gris → crème → rose → orchidée) est **le seul dégradé autorisé**, et seulement dans le logo.
- Sur fond blanc ou papier : version dégradé ou bleu nuit. Sur bleu nuit ou graphite : version crème.
- Ne pas le déformer, le contourner, l'ombrer, le mettre en 3D ni changer ses couleurs.

## Formes
- Angles droits (2 px au plus), filets de 1 px. Composition alignée à gauche sur la grille, titre en haut à gauche.
- **Interdits** : dégradés en fond, cartes arrondies avec ombre portée, emoji comme icônes, néons, effets « IA » (brillances, bokeh, robots, cerveaux lumineux, circuits bleus), photos de banque d'images, tout centrer, plus de deux polices, numérotations 01/02/03 décoratives.

## Ton de voix
- **Je**, en français. Calme, précis, concret. Phrases courtes, verbes d'action.
- On montre la démarche : **Problème → Démarche → Solution → Résultat**, la même structure que les études de cas du site.
- On partage les échecs sans dramatiser : ce qui s'est passé, ce que j'en ai appris, ce que je fais autrement maintenant.
- Chaque chiffre est vrai et sourcé. Pas de « révolutionnaire », « game changer », « incroyable », pas de promesse de résultat, pas de jargon non expliqué.
- Pas d'emoji dans les titres. Au plus deux ou trois hashtags en fin de post LinkedIn.
- Toujours finir par un renvoi vers le site : « La suite : princejeanluc.work » (ou le lien de la page précise).

## Formats et gabarits (dossier `gabarits/`)
| Format | Taille | Gabarit |
|---|---|---|
| Miniature YouTube | 1280 × 720 | `youtube-miniature.html` (tuto sur blanc, vécu sur bleu nuit, concept avec un tracé). Coin bas droit libre. Titre de 6 mots au plus. |
| Bannière YouTube | 2560 × 1440 | `bannieres.html`. Texte dans la zone centrale 1546 × 423. |
| Bannière LinkedIn | 1584 × 396 | `bannieres.html`. Rien d'important à gauche de x = 440 (photo de profil). |
| Avatar | 800 × 800 | `bannieres.html` (logo dégradé sur papier). |
| Post LinkedIn image | 1080 × 1350 | `linkedin-posts.html` (leçon sur blanc, vécu sur bleu nuit). |
| Carrousel LinkedIn | 1080 × 1350 par page, PDF | `linkedin-carrousel.html` (couverture, étapes, fin vers le site). |
| Slides de formation | 1920 × 1080, PDF | `formation-slides.html` (couverture, chapitre, contenu + figure, code, fin). |
Pour produire les images : `node exporter.js` (PNG et PDF dans `exports/`).
Versions modifiables à la main dans `office/` : `formation-slides.pptx`, `linkedin-carrousel.pptx`, `youtube-miniatures.pptx`, `modele-document.docx` (styles Word : Titre, Libellé, Chapô, Titre 1, Titre 2, Citation de marque, Légende, Code). Polices à installer : `polices/ttf/` (« Space Grotesk Medium » pour les titres, « Crimson Text » pour le texte).
Pour une IA qui produit un PowerPoint ou un Word : partir de ces fichiers et de leurs dispositions et styles, ne rien recréer de zéro.

## Consignes pour l'IA
- Partir d'un gabarit existant et ne changer que le texte et l'image ; réutiliser `marque.css` et ses classes (`grille`, `calque`, `hachures`, `cote`, `cartouche`, `titre`, `texte`, `libelle`, `tag`).
- N'inventer ni couleur, ni police, ni motif. Si un besoin n'est pas couvert, proposer une variante avec les quatre motifs et me la montrer avant de généraliser.
- Pour un générateur d'images, décrire : « illustration au trait fin, encre bleu nuit sur papier blanc, style dessin technique d'architecte, lignes de construction et de cote visibles, quelques aplats translucides crème et orchidée, pas de dégradé, pas d'ombre, pas de 3D brillante ».
- Ne jamais inventer de chiffres, de résultats, de témoignages ni d'expériences à ma place : laisser un repère « à compléter ».
- Relire : nom complet correct, contrastes AA, un seul mot en orchidée, renvoi vers princejeanluc.work présent.

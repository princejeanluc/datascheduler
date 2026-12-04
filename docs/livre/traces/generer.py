"""Tracés du livre de KULU (bureau).

Recette du kit d'identité (MARQUE.md, section « Le tracé ») : construction en pointillé,
contour bleu nuit, un seul accent orchidée, une ou deux cotes.
Lancer depuis docs/livre/ : python traces/generer.py
"""
import base64
from pathlib import Path

ICI = Path(__file__).resolve().parent
F = base64.b64encode((ICI.parent / "polices/space-grotesk-latin-500-normal.woff2").read_bytes()).decode()


def svg(w, h, body, titre):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{titre}">
<!-- Tracé · livre KULU bureau. Construction (pointillé) → contour (bleu nuit) → un accent (orchidée) → cotes. -->
<defs><style>@font-face{{font-family:"SG";src:url(data:font/woff2;base64,{F}) format("woff2")}}
.k{{fill:none;stroke:#0B1F3A;stroke-opacity:.34;stroke-width:1;stroke-dasharray:4 5}}
.kp{{fill:none;stroke:#0B1F3A;stroke-opacity:.22;stroke-width:1}}
.c{{fill:none;stroke:#0B1F3A;stroke-width:2.2;stroke-linejoin:round;stroke-linecap:round}}
.f{{fill:none;stroke:#0B1F3A;stroke-width:1.1;stroke-linecap:round}}
.p{{fill:#0B1F3A}}
.n{{fill:#fff;stroke:#0B1F3A;stroke-width:1.2}}
.a{{fill:url(#h);stroke:#CC79CD;stroke-width:1.6}}
.ao{{fill:none;stroke:#CC79CD;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}}
.cr{{fill:#FCECDE}}
.t{{font:500 14px SG,sans-serif;fill:#0B1F3A}}
.tg{{font:500 18px SG,sans-serif;fill:#0B1F3A}}
.tm{{font:500 15px SG,sans-serif;fill:#0B1F3A;opacity:.8}}
.to{{font:500 18px SG,sans-serif;fill:#8A3B8E}}</style>
<pattern id="h" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="3" height="8" fill="#CC79CD"/></pattern></defs>
{body}
</svg>'''


def cote_v(x, y1, y2, label, lx=10, cls="t"):
    return (f'<path class="f" d="M{x} {y1}V{y2}M{x-6} {y1}h12M{x-6} {y2}h12"/>'
            f'<text class="{cls}" x="{x+lx}" y="{(y1+y2)/2+5}"'
            f'{" text-anchor=\"end\"" if lx < 0 else ""}>{label}</text>')


def cote_h(y, x1, x2, label, cls="t"):
    return (f'<path class="f" d="M{x1} {y}H{x2}M{x1} {y-6}v12M{x2} {y-6}v12"/>'
            f'<text class="{cls}" x="{(x1+x2)/2}" y="{y-12}" text-anchor="middle">{label}</text>')


def fleche(x, y, dx, dy, cls="c"):
    """Pointe de flèche en (x, y), orientée selon (dx, dy)."""
    n = (dx * dx + dy * dy) ** .5
    ux, uy = dx / n, dy / n
    px, py = -uy, ux
    a = (x - ux * 11 + px * 6, y - uy * 11 + py * 6)
    b = (x - ux * 11 - px * 6, y - uy * 11 - py * 6)
    return f'<path class="{cls}" d="M{a[0]:.1f} {a[1]:.1f}L{x} {y}L{b[0]:.1f} {b[1]:.1f}"/>'


def ecrire(nom, w, h, body, titre):
    (ICI / nom).write_text(svg(w, h, "".join(body), titre), encoding="utf-8")


# ── 2. Pipeline, étape, run : une définition, plusieurs exécutions ──
b = []
cols = [110, 270, 420, 570]
for x in cols:
    b.append(f'<path class="k" d="M{x} 40V420"/>')
b.append('<path class="k" d="M40 228H780"/>')
b.append('<text class="t" x="60" y="30">pipeline · la définition</text>')
b.append('<text class="t" x="60" y="252">runs · ses exécutions</text>')
# le graphe
b.append('<rect class="c" x="60" y="95" width="100" height="50" rx="2"/><text class="t" x="110" y="125" text-anchor="middle">extraire</text>')
b.append('<rect class="c" x="220" y="95" width="100" height="50" rx="2"/><text class="t" x="270" y="125" text-anchor="middle">transformer</text>')
b.append('<path class="c" d="M420 84L456 120L420 156L384 120Z"/><text class="t" x="420" y="125" text-anchor="middle">si</text>')
b.append('<rect class="c" x="520" y="45" width="100" height="50" rx="2"/><text class="t" x="570" y="75" text-anchor="middle">charger</text>')
b.append('<rect class="c" x="520" y="145" width="100" height="50" rx="2"/><text class="t" x="570" y="175" text-anchor="middle">prévenir</text>')
b.append('<path class="c" d="M160 120H214"/>' + fleche(218, 120, 1, 0))
b.append('<path class="c" d="M320 120H378"/>' + fleche(382, 120, 1, 0))
b.append('<path class="c" d="M456 120Q490 120 490 92T516 70"/>' + fleche(518, 70, 1, 0))
b.append('<path class="c" d="M456 120Q490 120 490 148T516 170"/>' + fleche(518, 170, 1, 0))
# trois runs
jours = ["lun. 02:00", "mar. 02:00", "mer. 02:00"]
for r, y in enumerate([280, 330, 380]):
    for x in cols[:3]:
        b.append(f'<rect class="p" x="{x-40}" y="{y}" width="80" height="30"/>')
    if r < 2:
        b.append(f'<rect class="p" x="530" y="{y}" width="80" height="14"/>')
        b.append(f'<rect class="n" x="530" y="{y+16}" width="80" height="14"/>')
    else:
        b.append(f'<rect class="a" x="530" y="{y}" width="80" height="14"/>')
        b.append(f'<rect class="k" x="530" y="{y+16}" width="80" height="14"/>')
    b.append(f'<text class="t" x="632" y="{y+20}">{jours[r]}</text>')
b.append('<text class="to" x="570" y="440" text-anchor="middle">échec, et seulement là</text>')
b.append(cote_v(752, 280, 410, "×n", 8))
ecrire("trace-pipeline-run.svg", 800, 460, b,
       "Un pipeline dessiné en haut, et trois exécutions en dessous ; dans la dernière, l'étape charger a échoué")



def boite(x, y, w, h, texte, cls="c", sous=None):
    s = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="2"/>'
    if cls == "a":
        s += f'<rect class="n" x="{x+w/2-58}" y="{y+h/2-14}" width="116" height="28"/>'
    s += f'<text class="t" x="{x+w/2}" y="{y+h/2+(0 if sous else 5)}" text-anchor="middle">{texte}</text>'
    if sous:
        s += f'<text class="t" x="{x+w/2}" y="{y+h/2+18}" text-anchor="middle" style="opacity:.7">{sous}</text>'
    return s


def losange(cx, cy, r, sym, cls="c"):
    return (f'<path class="{cls}" d="M{cx-r*1.6} {cy}L{cx} {cy-r}L{cx+r*1.6} {cy}L{cx} {cy+r}Z"/>'
            + (f'<rect class="n" x="{cx-16}" y="{cy-14}" width="32" height="28"/>' if cls == "a" else "")
            + f'<text class="tg" x="{cx}" y="{cy+6}" text-anchor="middle">{sym}</text>')


# ── 3. Conditions et passerelles ──
b = []
b.append('<path class="k" d="M30 200H770M30 360H770M150 50V440M400 50V440M650 50V440"/>')
b.append('<text class="t" x="150" y="40" text-anchor="middle">condition</text>')
b.append('<text class="t" x="400" y="40" text-anchor="middle">passerelle parallèle</text>')
b.append('<text class="t" x="650" y="40" text-anchor="middle">jonction</text>')
# condition : une seule sortie suivie
b.append(losange(150, 200, 34, "?"))
b.append('<path class="c" d="M205 190Q215 110 236 110"/>' + fleche(240, 110, 1, 0))
b.append('<path class="f" d="M205 210Q215 290 240 290" style="stroke-dasharray:5 4"/>')
b.append('<text class="t" x="196" y="142" text-anchor="end">vrai</text><text class="t" x="196" y="268" text-anchor="end">faux</text>')
b.append(boite(242, 88, 56, 44, "X") + boite(242, 268, 56, 44, "Y", "k"))
# parallèle : deux branches à la fois
b.append(losange(400, 200, 34, "+"))
b.append('<path class="c" d="M455 190Q480 110 540 110"/>' + fleche(544, 110, 1, 0))
b.append('<path class="c" d="M455 210Q480 290 540 290"/>' + fleche(544, 290, 1, 0))
b.append(boite(548, 88, 60, 44, "A") + boite(548, 268, 60, 44, "B"))
# jonction ET : attend tout
b.append('<path class="c" d="M608 110Q640 110 640 150T600 196"/>')
b.append('<path class="c" d="M608 290Q640 290 640 250T600 204"/>')
b.append(losange(650, 200, 34, "ET", "a"))
b.append('<path class="c" d="M705 200H748"/>' + fleche(752, 200, 1, 0))
b.append('<text class="to" x="650" y="262" text-anchor="middle">attend A et B</text>')
# port d'erreur
b.append(boite(60, 330, 120, 50, "étape"))
b.append('<circle class="n" cx="120" cy="380" r="6"/><text class="t" x="132" y="398">!</text>')
b.append('<path class="f" d="M120 386V420H300" style="stroke-dasharray:6 4"/>' + fleche(304, 420, 1, 0, "f"))
b.append(boite(306, 398, 130, 44, "si elle échoue"))
b.append(cote_h(478, 400, 650, "sans jonction ET, une seule branche suffit"))
ecrire("trace-passerelles.svg", 800, 500, b,
       "Une condition n'ouvre qu'une sortie, la passerelle parallèle ouvre les deux, la jonction ET attend les deux branches ; en bas, le port d'erreur d'une étape mène à une étape de secours")

# ── 4. Le moteur : ordre topologique, échec isolé ──
b = []
xs = [90, 270, 450, 630]
for i, x in enumerate(xs):
    b.append(f'<path class="k" d="M{x+50} 40V400"/><text class="t" x="{x+50}" y="34" text-anchor="middle">rang {i+1}</text>')
b.append(boite(90, 190, 100, 50, "extraire", "p"))
b.append('<text class="t" x="140" y="220" text-anchor="middle" style="fill:#fff">extraire</text>')
b.append(boite(270, 100, 100, 50, "", "p") + '<text class="t" x="320" y="130" text-anchor="middle" style="fill:#fff">compresser</text>')
b.append(boite(270, 280, 100, 50, "charger", "a"))
b.append(boite(450, 100, 100, 50, "", "p") + '<text class="t" x="500" y="130" text-anchor="middle" style="fill:#fff">déposer</text>')
b.append(boite(450, 280, 100, 50, "indexer", "k"))
b.append(boite(630, 280, 100, 50, "publier", "k"))
b.append('<path class="c" d="M190 205Q230 125 264 125"/>' + fleche(266, 125, 1, 0))
b.append('<path class="c" d="M190 225Q230 305 264 305"/>' + fleche(266, 305, 1, 0))
b.append('<path class="c" d="M370 125H444"/>' + fleche(446, 125, 1, 0))
b.append('<path class="f" d="M370 305H446" style="stroke-dasharray:5 4"/>')
b.append('<path class="f" d="M550 305H626" style="stroke-dasharray:5 4"/>')
b.append('<text class="to" x="320" y="360" text-anchor="middle">échec</text>')
b.append('<text class="t" x="590" y="360" text-anchor="middle">ignorées : dépendance en échec</text>')
b.append('<text class="t" x="500" y="80" text-anchor="middle">continue</text>')
b.append(cote_h(430, 90, 730, "chaque étape part quand ses dépendances ont fini"))
ecrire("trace-moteur.svg", 800, 460, b,
       "Six étapes rangées par rang ; charger échoue, ses suites sont ignorées, la branche indépendante compresser puis déposer continue")

# ── 5. Le mode arrière-plan ──
b = []
b.append('<circle class="k" cx="400" cy="250" r="150"/><path class="k" d="M40 250H760M400 40V460"/>')
b.append(boite(60, 210, 170, 80, "KULU", sous="l'interface"))
b.append(boite(570, 210, 170, 80, "worker", sous="KULU.exe --worker"))
# base SQLite au centre (accent)
b.append('<ellipse class="a" cx="400" cy="200" rx="64" ry="16"/>'
         '<path class="a" d="M336 200V292A64 16 0 0 0 464 292V200A64 16 0 0 1 336 200Z"/>'
         '<rect class="n" x="346" y="236" width="108" height="34"/>'
         '<text class="t" x="400" y="258" text-anchor="middle">base SQLite</text>')
b.append('<path class="c" d="M230 236H330"/>' + fleche(332, 236, 1, 0))
b.append('<text class="t" x="280" y="226" text-anchor="middle">commandes</text>')
b.append('<path class="c" d="M330 274H232"/>' + fleche(232, 274, -1, 0))
b.append('<text class="t" x="280" y="296" text-anchor="middle">état des runs</text>')
b.append('<path class="c" d="M470 236H568"/>' + fleche(568, 236, 1, 0))
b.append('<text class="t" x="520" y="226" text-anchor="middle">lit · ~3 s</text>')
b.append('<path class="c" d="M568 274H472"/>' + fleche(470, 274, -1, 0))
b.append('<text class="t" x="520" y="296" text-anchor="middle">écrit</text>')
# tâche planifiée Windows
b.append(boite(570, 60, 170, 56, "tâche planifiée", sous="ouverture de session"))
b.append('<path class="f" d="M655 116V206" style="stroke-dasharray:5 4"/>' + fleche(655, 208, 0, 1, "f"))
b.append('<text class="t" x="664" y="168">lance et relance</text>')
b.append('<text class="t" x="145" y="330" text-anchor="middle">peut être fermée</text>')
b.append(cote_h(440, 145, 655, "aucun réseau entre les deux : tout passe par la base"))
ecrire("trace-arriere-plan.svg", 800, 470, b,
       "L'interface et le worker ne se parlent qu'à travers la base SQLite : l'une y dépose des commandes, l'autre les lit toutes les trois secondes ; une tâche planifiée Windows lance le worker")

# ── 6. Les secrets ──
b = []
b.append('<path class="k" d="M40 150H760M40 360H760M170 40V440M400 40V440M630 40V440"/>')
b.append('<text class="t" x="40" y="34">au quotidien</text>')
b.append(boite(80, 110, 180, 80, "coffre Windows", sous="lié à ta session"))
# clé (accent)
b.append('<circle class="a" cx="400" cy="150" r="26"/><circle class="n" cx="400" cy="150" r="9"/>'
         '<path class="ao" d="M426 150H478M462 150V166M474 150V162"/>')
b.append('<text class="to" x="400" y="210" text-anchor="middle">clé maître</text>')
b.append('<path class="c" d="M260 150H366"/>' + fleche(368, 150, 1, 0))
b.append('<path class="c" d="M480 150H560"/>' + fleche(562, 150, 1, 0))
b.append('<ellipse class="n" cx="630" cy="120" rx="56" ry="13"/>'
         '<path class="c" d="M574 120V180A56 13 0 0 0 686 180V120"/>')
b.append('<text class="t" x="630" y="158" text-anchor="middle">gAAAAB…</text>')
b.append('<text class="t" x="630" y="218" text-anchor="middle">mot de passe chiffré</text>')
b.append('<text class="t" x="40" y="300">pour partager un pipeline</text>')
b.append(boite(80, 320, 180, 80, "mot de passe", sous="choisi à l'export"))
b.append('<path class="c" d="M260 360H340"/>' + fleche(342, 360, 1, 0))
b.append(boite(344, 330, 112, 60, "PBKDF2", sous="600 000 tours"))
b.append('<path class="c" d="M456 360H560"/>' + fleche(562, 360, 1, 0))
b.append(boite(564, 330, 132, 60, ".dspipeline"))
b.append(cote_h(450, 80, 696, "jamais en clair : ni en base, ni dans un fichier exporté"))
ecrire("trace-secrets.svg", 800, 480, b,
       "En haut, la clé maître tirée du coffre Windows chiffre les mots de passe rangés en base ; en bas, un mot de passe choisi à l'export protège le fichier partagé")

# ── 7. Les couches du code ──
b = []
b.append('<path class="k" d="M120 30V450M680 30V450"/>')
couches = [("ui/", "écrans, dialogues, éditeur graphique", 50), ("core/", "moteur, planificateur, connecteurs", 150),
           ("core/steps/", "une classe par type d'étape", 250), ("database/", "modèles, migrations, accès aux données", 350)]
for nom, d, y in couches:
    b.append(f'<rect class="c" x="160" y="{y}" width="400" height="66" rx="2"/>')
    b.append(f'<text class="tg" x="180" y="{y+30}">{nom}</text><text class="t" x="180" y="{y+52}" style="opacity:.75">{d}</text>')
for y in (116, 216, 316):
    b.append(f'<path class="c" d="M360 {y}V{y+28}"/>' + fleche(360, y + 32, 0, 1))
b.append('<path class="ao" d="M610 410V70"/>' + fleche(610, 66, 0, -1, "ao"))
b.append('<path class="ao" d="M592 230L628 266M628 230L592 266"/>')
b.append('<text class="to" x="622" y="300">jamais</text>')
b.append(cote_h(450, 160, 560, "les imports descendent, jamais ne remontent"))
ecrire("trace-couches.svg", 800, 470, b,
       "Quatre couches empilées, ui, core, core/steps, database ; les dépendances descendent, jamais ne remontent")
print("ok")

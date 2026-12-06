"""Construit le livre de KULU (bureau) : index.html et planches/*.html.

Chaque planche s'écrit dans contenu/NN-nom.html : un bloc d'en-tête (commentaire HTML,
lignes « clé: valeur »), puis le corps de la planche (ses sections). Ce script ajoute
l'en-tête, la navigation, le cartouche et le sommaire. Lancer depuis docs/livre/ :
    python construire.py
"""
import html
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
VERSION = "0.64.0"
EDITION = "Décembre 2026"
PARTIES = ["I · Découvrir", "II · Construire un pipeline", "III · Faire tourner", "IV · Sous le capot"]


def lire(fichier):
    texte = fichier.read_text(encoding="utf-8")
    m = re.match(r"\s*<!--(.*?)-->(.*)", texte, re.S)
    meta = {}
    for ligne in m.group(1).strip().splitlines():
        cle, _, val = ligne.partition(":")
        meta[cle.strip()] = val.strip()
    meta["corps"] = m.group(2).strip()
    meta["fichier"] = fichier.stem + ".html"
    return meta


PL = sorted((lire(f) for f in (ICI / "contenu").glob("*.html")), key=lambda p: p["numero"])


def cartouche(prefixe, planche):
    return f'''<footer class="ft"><div class="wrap"><div class="ftc">
 <div><img src="{prefixe}logo/jln-creme.svg" alt=""></div>
 <div><small>Projet</small>KULU bureau · le livre</div>
 <div><small>Planche</small>{planche}</div>
 <div><small>Version décrite</small>{VERSION}</div>
 <div><small>Édition</small>{EDITION}</div>
</div></div></footer>'''


def page_planche(i, p):
    prec = PL[i - 1] if i > 0 else None
    suiv = PL[i + 1] if i + 1 < len(PL) else None
    liens = "".join(f'<a href="#{s.split("|")[0]}">{s.split("|")[1]}</a>' for s in p["sections"].split(";") if s)
    nav = '<a href="../index.html">Sommaire</a>' + liens + '<span class="sep"></span>'
    nav += f'<a href="{prec["fichier"]}">Précédente</a>' if prec else ""
    nav += f'<a href="{suiv["fichier"]}">Suivante</a>' if suiv else ""
    fig_cls = "capture" if p["figure"].startswith("captures/") else "trace"
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{p["numero"]} · {html.escape(p["titre"])} · Livre KULU bureau</title>
<link rel="stylesheet" href="../livre.css">
</head><body>
<header class="hero grille">
 <div class="wrap">
  <div>
   <a class="marque" href="../index.html"><img src="../logo/jln-degrade.svg" alt=""><span>Livre de KULU bureau<small>Partie {p["partie"]} · planche {p["numero"]}</small></span></a>
   <h1>{p["titre_html"]}</h1>
   <p class="chapo">{p["chapo"]}</p>
  </div>
  <figure class="{fig_cls}"><img src="../{p["figure"]}" alt="{html.escape(p["alt"])}"><figcaption>{p["legende"]}</figcaption></figure>
 </div>
 <nav class="nav" aria-label="Navigation"><div class="wrap">{nav}</div></nav>
</header>
{p["corps"].replace("{{VERSION}}", VERSION)}
{cartouche("../", p["numero"] + " · " + p["titre"])}
</body></html>
'''


def index():
    parties = ""
    for partie in PARTIES:
        items = [p for p in PL if p["partie"] == partie]
        if not items:
            continue
        parties += f'<h3 style="margin:{0 if not parties else 28}px 0 10px">{partie}</h3><div class="som">'
        for p in items:
            parties += (f'<a href="planches/{p["fichier"]}"><span class="no">{p["numero"]}</span>'
                        f'<span><h3>{html.escape(p["titre"])}</h3><p>{html.escape(p["resume"])}</p></span></a>')
        parties += "</div>"
    gabarit = (ICI / "index.gabarit.html").read_text(encoding="utf-8")
    return (gabarit.replace("{{SOMMAIRE}}", parties).replace("{{NB}}", str(len(PL)))
            .replace("{{VERSION}}", VERSION).replace("{{CARTOUCHE}}", cartouche("", "Sommaire")))


for i, p in enumerate(PL):
    (ICI / "planches" / p["fichier"]).write_text(page_planche(i, p), encoding="utf-8")
(ICI / "index.html").write_text(index(), encoding="utf-8")
print(f"{len(PL)} planches construites")

#!/usr/bin/env python3
"""Generates the landing page in English, German, French and Spanish.

Run from the repo root:  python3 tools/build.py
Writes index.html, de/index.html, fr/index.html and es/index.html.
Feature texts come from tools/listing.json (copied from the Play store listing);
everything else is in STRINGS below. Edit here, then rebuild and commit the output.
"""
import html
import re
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAY_URL = "https://play.google.com/store/apps/details?id=com.noonly.leonida"
SITE = "https://noonly-studios.github.io"
LANGS = ["en", "de", "fr", "es"]
PATHS = {"en": "/", "de": "/de/", "fr": "/fr/", "es": "/es/"}

# Rail order: (anchor, screenshot file)
SCREENS = [
    ("map", "map"), ("missions", "missions"), ("mission-details", "mdetail"),
    ("heatmaps", "heatmap"), ("checklist", "checklist"), ("achievements", "ach"),
    ("cheats", "cheats"), ("radio", "radio"), ("offline", "lists_light"),
]

STRINGS = {
    "en": {
        "title": "Guideco Leonida: missions, map and 100% checklist",
        "description": "Unofficial fan companion for Android: 190+ missions, a map with 4,000+ locations, 480+ heatmaps, cheats and your 100% checklist. Offline, no account.",
        "h1": ["Know what's left.", "Find it. Finish it."],
        "lead": "Missions, map, heatmaps, cheats and your 100% checklist, on the phone next to your TV.",
        "play": "Get it on Google Play",
        "ios": "App Store · coming soon",
        "note": "Unofficial fan app · Free with ads",
        "nav": ["Features", "Support", "Privacy"],
        "lang": "Language",
        "prev": "Previous screen", "next": "Next screen",
        "togo": "{n} to go", "done": "That's all nine",
        "shot": "Screenshot",
        "rail_label": "App screens",
        "captions": [
            ('4,000+ locations', 'Interactive map with 120+ categories'),
            ('190+ missions', 'Every mission, chapter by chapter'),
            ('Mission details', 'Who, where, what it takes and what you get'),
            ('480+ heatmaps', 'See where animals and vehicles turn up'),
            ('100% checklist', 'Everything that counts towards 100%'),
            ('55 achievements', 'Spoilers hidden until you tap'),
            ('60+ cheat codes', 'With the exact button inputs'),
            ('800+ tracks', '23 stations, open any song in your music app'),
            ('No account', 'Your progress stays on your phone.'),
        ],
        "nums": ['190+', '4,000+', '480+', '100%', '80', 'All', '55', '60+', '800+'],
        "inside": "What's inside",
        "also": "Also",
        "privacy_h": "No account. Your progress stays on your phone.",
        "privacy_link": "Read the privacy policy",
        "close_h": "Tick things off as you play and watch your completion grow.",
    },
    "de": {
        "title": "Guideco Leonida: Missionen, Karte und 100 %-Checkliste",
        "description": "Inoffizieller Fan-Begleiter für Android: über 190 Missionen, eine Karte mit über 4.000 Orten, über 480 Heatmaps, Cheats und deine 100 %-Checkliste. Offline, ohne Konto.",
        "h1": ["Wissen, was fehlt.", "Finden. Abhaken."],
        "lead": "Missionen, Karte, Heatmaps, Cheats und deine 100 %-Checkliste, auf dem Handy neben dem Fernseher.",
        "play": "Jetzt bei Google Play",
        "ios": "App Store · bald verfügbar",
        "note": "Inoffizielle Fan-App · Kostenlos mit Werbung",
        "nav": ["Funktionen", "Support", "Datenschutz"],
        "lang": "Sprache",
        "prev": "Vorheriger Screen", "next": "Nächster Screen",
        "togo": "noch {n}", "done": "Alle neun gesehen",
        "shot": "Screenshot",
        "rail_label": "App-Screens",
        "captions": [
            ('4.000+ Orte', 'Interaktive Karte mit über 120 Kategorien'),
            ('190+ Missionen', 'Jede Mission, Kapitel für Kapitel'),
            ('Missionsdetails', 'Wer, wo, was du brauchst und was du bekommst'),
            ('480+ Heatmaps', 'Sieh, wo Tiere und Fahrzeuge auftauchen'),
            ('100 %-Checkliste', 'Alles, was für 100 % zählt'),
            ('55 Erfolge', 'Spoiler erst beim Antippen'),
            ('60+ Cheatcodes', 'Mit den genauen Tasteneingaben'),
            ('800+ Songs', '23 Sender, jeder Song in deiner Musik-App'),
            ('Kein Konto', 'Dein Fortschritt bleibt auf deinem Handy.'),
        ],
        "nums": ['190+', '4.000+', '480+', '100 %', '80', 'Alle', '55', '60+', '800+'],
        "inside": "Was drin ist",
        "also": "Außerdem",
        "privacy_h": "Kein Konto. Dein Fortschritt bleibt auf deinem Handy.",
        "privacy_link": "Datenschutzerklärung lesen (Englisch)",
        "close_h": "Hak beim Spielen alles ab und sieh zu, wie dein Fortschritt wächst.",
    },
    "fr": {
        "title": "Guideco Leonida : missions, carte et checklist 100 %",
        "description": "Compagnon de fan non officiel pour Android : plus de 190 missions, une carte de plus de 4 000 lieux, plus de 480 cartes de densité, des codes et ta checklist 100 %. Hors ligne, sans compte.",
        "h1": ["Ce qui reste.", "Où. Comment finir."],
        "lead": "Missions, carte, cartes de densité, codes et ta checklist 100 %, sur le téléphone à côté de la télé.",
        "play": "Disponible sur Google Play",
        "ios": "App Store · bientôt",
        "note": "Appli de fan non officielle · Gratuite avec pubs",
        "nav": ["Fonctionnalités", "Assistance", "Confidentialité"],
        "lang": "Langue",
        "prev": "Écran précédent", "next": "Écran suivant",
        "togo": "encore {n}", "done": "Les neuf, c’est vu",
        "shot": "Capture d’écran",
        "rail_label": "Écrans de l’appli",
        "captions": [
            ('4 000+ lieux', 'Carte interactive, plus de 120 catégories'),
            ('190+ missions', 'Chaque mission, chapitre par chapitre'),
            ('Détails des missions', 'Qui, où, ce qu’il faut et ce que tu gagnes'),
            ('480+ cartes de densité', 'Vois où apparaissent animaux et véhicules'),
            ('Checklist 100 %', 'Tout ce qui compte pour le 100 %'),
            ('55 succès', 'Spoilers masqués jusqu’à ce que tu touches'),
            ('60+ codes de triche', 'Avec les touches exactes'),
            ('800+ titres', '23 stations, chaque titre dans ton appli musique'),
            ('Pas de compte', 'Tout reste sur ton téléphone.'),
        ],
        "nums": ['190+', '4 000+', '480+', '100 %', '80', 'Tout', '55', '60+', '800+'],
        "inside": "Au programme",
        "also": "Et aussi",
        "privacy_h": "Pas de compte. Ta progression reste sur ton téléphone.",
        "privacy_link": "Lire la politique de confidentialité (en anglais)",
        "close_h": "Coche tout au fil de ta partie et regarde ta progression grimper.",
    },
    "es": {
        "title": "Guideco Leonida: misiones, mapa y lista del 100 %",
        "description": "Compañero no oficial hecho por fans para Android: más de 190 misiones, un mapa con más de 4000 ubicaciones, más de 480 mapas de calor, trucos y tu lista del 100 %. Sin conexión y sin cuenta.",
        "h1": ["Qué te falta.", "Dónde. Cómo acabarlo."],
        "lead": "Misiones, mapa, mapas de calor, trucos y tu lista del 100 %, en el móvil junto a la tele.",
        "play": "Disponible en Google Play",
        "ios": "App Store · próximamente",
        "note": "App de fans no oficial · Gratis con anuncios",
        "nav": ["Funciones", "Ayuda", "Privacidad"],
        "lang": "Idioma",
        "prev": "Pantalla anterior", "next": "Pantalla siguiente",
        "togo": "faltan {n}", "done": "Ya has visto las nueve",
        "shot": "Captura de pantalla",
        "rail_label": "Pantallas de la app",
        "captions": [
            ('4000+ ubicaciones', 'Mapa interactivo con más de 120 categorías'),
            ('190+ misiones', 'Todas las misiones, capítulo a capítulo'),
            ('Detalles de misiones', 'Quién, dónde, qué necesitas y qué ganas'),
            ('480+ mapas de calor', 'Mira dónde aparecen animales y vehículos'),
            ('Lista del 100 %', 'Todo lo que cuenta para el 100 %'),
            ('55 logros', 'Spoilers ocultos hasta que toques'),
            ('60+ trucos', 'Con la combinación exacta de botones'),
            ('800+ canciones', '23 emisoras, cada canción en tu app de música'),
            ('Sin cuenta', 'Tu progreso se queda en tu móvil.'),
        ],
        "nums": ['190+', '4000+', '480+', '100 %', '80', 'Todo', '55', '60+', '800+'],
        "inside": "Qué incluye",
        "also": "Además",
        "privacy_h": "Sin cuenta. Tu progreso se queda en tu móvil.",
        "privacy_link": "Leer la política de privacidad (en inglés)",
        "close_h": "Marca todo mientras juegas y mira cómo crece tu progreso.",
    },
}

LANG_NAMES = {"en": "English", "de": "Deutsch", "fr": "Français", "es": "Español"}

ICON_DOWNLOAD = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M5 20h14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_CLOCK = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7.5V12l3 2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
ICON_PREV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_NEXT = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def e(s):
    # Keep "100 %", "4 000" and "€ 600" style groups on one line.
    s = re.sub(r"(\d) (?=[\d%])", "\\1\u00a0", s)
    return html.escape(s, quote=True)


def cap1(s):
    return s[:1].upper() + s[1:]


def ctas(t, extra_class=""):
    return f"""<div class="ctas {extra_class}">
        <a class="btn-play" href="{PLAY_URL}" rel="noopener">{ICON_DOWNLOAD}<span>{e(t['play'])}</span></a>
        <span class="btn-soon">{ICON_CLOCK}<span>{e(t['ios'])}</span></span>
      </div>"""


def lang_switch(lang, t):
    items = []
    for l in LANGS:
        cur = ' aria-current="true"' if l == lang else ""
        items.append(f'<a href="{PATHS[l]}" hreflang="{l}" lang="{l}" title="{LANG_NAMES[l]}"{cur}>{l.upper()}</a>')
    return f'<nav class="langs" aria-label="{e(t["lang"])}">{"".join(items)}</nav>'


def features(lang, t, listing):
    f = listing["features"]
    # Pair notes without a name with the feature above them (missable tags, map search).
    rows = []
    pending = None
    groups = [(0, 1), (2, 3), (4,), (5,), (6,), (7,), (8,), (9,), (10,)]
    for g, num in zip(groups, t["nums"]):
        main = f[g[0]]
        note = f[g[1]]["text"] if len(g) > 1 else None
        body = e(cap1(main["text"]))
        if note:
            body += f'<span class="note">{e(note)}</span>'
        rows.append(f'<li><h3>{e(main["name"])}</h3><p>{body}</p></li>')
    also = " · ".join(e(x["text"]) for x in f[11:14])
    return f"""<section class="inside" id="features" aria-labelledby="inside-h">
    <div class="wrap">
      <h2 id="inside-h">{e(t['inside'])}</h2>
      <ul class="feature-list">{''.join(rows)}</ul>
      <p class="also"><strong>{e(t['also'])}</strong> {also}</p>
    </div>
  </section>"""


def page(lang):
    t = STRINGS[lang]
    listing = json.load(open(ROOT / "tools/listing.json", encoding="utf-8"))[lang]
    prefix = "" if lang == "en" else "../"
    cards = []
    for i, ((anchor, file), (title, line)) in enumerate(zip(SCREENS, t["captions"])):
        loading = "eager" if i < 4 else "lazy"
        cards.append(f"""<li class="card" id="{anchor}">
          <h2 class="cap"><span class="cap-title">{e(title)}</span><span class="cap-line">{e(line)}</span></h2>
          <div class="phone"><img src="{prefix}assets/screens/{lang}/{file}.webp" width="600" height="1339" loading="{loading}" decoding="async" alt="{e(t['shot'])}: {e(title)}"></div>
        </li>""")
    alts = "\n  ".join(
        f'<link rel="alternate" hreflang="{l}" href="{SITE}{PATHS[l]}">' for l in LANGS
    ) + f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}/">'
    offline, private = listing["features"][14], listing["features"][15]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex, nofollow">
  <title>{e(t['title'])}</title>
  <meta name="description" content="{e(t['description'])}">
  <meta name="theme-color" content="#C2338F">
  {alts}
  <link rel="icon" href="/favicon.png" type="image/png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="preload" href="/assets/fonts/anton.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/roboto-flex.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/site.css">
  <script src="/assets/rail.js" defer></script>
</head>
<body>
  <a class="skip" href="#features">{e(t['nav'][0])}</a>
  <div class="track" data-track>
  <section class="hero" data-hero>
    <header class="bar">
      <a class="brand" href="{PATHS[lang]}"><img src="/assets/icon.webp" width="44" height="44" alt=""><span>Guideco Leonida</span></a>
      <nav class="links" aria-label="Site">
        <a href="#features">{e(t['nav'][0])}</a>
        <a href="/support/">{e(t['nav'][1])}</a>
        <a href="/privacy/">{e(t['nav'][2])}</a>
      </nav>
      {lang_switch(lang, t)}
    </header>
    <div class="intro">
      <h1>{e(t['h1'][0])}<br>{e(t['h1'][1])}</h1>
      <div class="pitch">
        <p class="lead">{e(t['lead'])}</p>
        {ctas(t)}
        <p class="fine">{e(t['note'])}</p>
      </div>
    </div>
    <div class="rail-wrap">
      <ol class="rail" data-rail aria-label="{e(t['rail_label'])}">
        {''.join(cards)}
      </ol>
      <div class="rail-ctrl">
        <p class="count" data-count data-togo="{e(t['togo'])}" data-done="{e(t['done'])}" aria-live="polite"><span data-index>1</span><span class="of"> / 9</span> <span class="togo" data-togo-text>{e(t['togo'].format(n=8))}</span></p>
        <button type="button" class="nav-btn" data-prev aria-label="{e(t['prev'])}">{ICON_PREV}</button>
        <button type="button" class="nav-btn" data-next aria-label="{e(t['next'])}">{ICON_NEXT}</button>
      </div>
    </div>
  </section>
  </div>

  <main>
  {features(lang, t, listing)}

  <section class="private" aria-labelledby="private-h">
    <div class="wrap">
      <h2 id="private-h">{e(t['privacy_h'])}</h2>
      <div class="private-facts">
        <h3>{e(offline['name'])}</h3>
        <p>{e(cap1(offline['text']))}</p>
        <h3>{e(private['name'])}</h3>
        <p>{e(cap1(private['text']))}</p>
        <p><a href="/privacy/">{e(t['privacy_link'])}</a></p>
      </div>
    </div>
  </section>

  <section class="close" aria-labelledby="close-h">
    <div class="wrap">
      <img class="close-icon" src="/assets/icon.webp" width="96" height="96" alt="">
      <h2 id="close-h">{e(t['close_h'])}</h2>
      {ctas(t, 'ctas-dark')}
      <div class="pair" aria-hidden="true">
        <div class="phone"><img src="{prefix}assets/screens/{lang}/missions.webp" width="600" height="1339" loading="lazy" decoding="async" alt=""></div>
        <div class="phone"><img src="{prefix}assets/screens/{lang}/heatmap.webp" width="600" height="1339" loading="lazy" decoding="async" alt=""></div>
      </div>
    </div>
  </section>
  </main>

  <footer class="foot">
    <div class="wrap">
      <div class="foot-row">
        <a class="brand" href="{PATHS[lang]}"><img src="/assets/icon.webp" width="36" height="36" alt=""><span>Guideco Leonida</span></a>
        <nav class="links" aria-label="Footer">
          <a href="/support/">{e(t['nav'][1])}</a>
          <a href="/privacy/">{e(t['nav'][2])}</a>
        </nav>
        {lang_switch(lang, t)}
      </div>
      <h2 class="disc-h">{e(listing['disclaimerHeading'].capitalize())}</h2>
      {''.join(f'<p>{e(p)}</p>' for p in listing['disclaimer'])}
      <p class="copy">© 2026 noonly studios</p>
    </div>
  </footer>
</body>
</html>
"""


def main():
    for lang in LANGS:
        out = ROOT / ("index.html" if lang == "en" else f"{lang}/index.html")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()

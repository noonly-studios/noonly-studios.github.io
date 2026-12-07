# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML/CSS with no build step, served by GitHub Pages from the repo root (`noonly-studios/noonly-studios.github.io`, https://noonly-studios.github.io/). Already decided in this repo; keep it.

## Users

Players of the game set in Leonida who want a second-screen companion: the phone or tablet next to the TV while they play. They arrive from a store listing, a search, or a shared link, and decide whether to install the app.

## Product Purpose

Guideco Leonida is an unofficial, fan-made companion app for Android (iOS coming soon). It tells players what's left to do, where to find it and how to finish it, without alt-tabbing through wikis and videos. They tick things off as they play and watch completion grow.

The website exists to (1) present the app and send visitors to the store, and (2) host the legally required pages: `/privacy/`, `/support/` and `/app-ads.txt`.

## Positioning

Everything for 100% completion in one offline app: missions, an interactive map, heatmaps, checklists, achievements, cheats and the radio track list, with progress kept only on the device. No account, no sign-in.

## Capabilities and Constraints

Feature facts (source: `gta6-companion/docs/play-store-listing.md`; keep the numbers in sync with it):

- Missions: 190+ story missions and side encounters by chapter, with quest giver, start location, requirements, rewards, and who can start them. Missable and time-sensitive tags.
- Interactive map: 4,000+ locations across 120+ categories; search, category filters, hide collected.
- Heatmaps: 480+ heatmaps for where specific animals and vehicles turn up.
- 100% checklist with prerequisites; 80 challenges; collectible sets that jump to the map.
- Achievements: all 55 achievements and trophies, missable warnings, spoilers hidden until tapped.
- Cheats: 60+ codes with exact button inputs.
- Radio: 23 stations, 800+ tracks; open tracks in Spotify, YouTube Music or Apple Music.
- Search and Open/Done filters on every list; light, dark or system theme.
- English, German, French and Spanish.
- Works offline; progress stored only on the device.
- Free with ads; one-time "Pro" purchase removes ads and unlocks map location descriptions.

Constraints:

- The game is released; write for a released game, with no pre-launch wording.
- Stores: Google Play is live (listing URL still to be filled in); App Store is "coming soon".
- Languages: the site ships in all four app languages (EN, DE, FR, ES), with informal address ("du" / "tu" / "tú") as in the app.
- The landing pages (EN, DE, FR, ES) are indexable and listed in `sitemap.xml`. The privacy policy and support page are kept out of search results with a `noindex` tag; `robots.txt` allows crawling so that tag can be read.
- No Impressum page on the site (the user's decision).

## Brand Commitments

- Name: Guideco Leonida. Developer: noonly studios.
- Must state on every page that it is an unofficial fan app, not affiliated with, endorsed or sponsored by Rockstar Games or Take-Two Interactive. Never use Rockstar or GTA logos, key art, or official game imagery as branding.
- The app's own identity, which the site extends: "Sunset" palette (magenta `#C2338F` → coral → orange `#FFAA55` gradient; primary `#A63839`, dark surface `#16111B`), Anton for display and headings, Roboto Flex for text, rounded Material 3 Expressive shapes. Source: `gta6-companion/composeApp/.../ui/theme/`.
- Voice: direct, friendly, informal ("you"), no hype.

## Evidence on Hand

- Store screenshots with captions, 9 per language: `gta6-companion/store-assets/play/screenshots/Google Play Store/` (Map, Missions, Mission details, Heatmaps, Checklist, Achievements, Cheats, Radio, Offline and private).
- Raw app screenshots (1280×2856): `gta6-companion/store-assets/play/raw/` (plus `de/`, `es/`, `fr/`).
- Feature graphics per language: `gta6-companion/store-assets/play/feature-graphic/`.
- App icon: `gta6-companion/store-assets/play/icon-512.png`.
- Promo video project: `gta6-companion/store-assets/play/video/`.
- An emulator can produce new screenshots on request.
- No ratings, reviews, download counts, press, or testimonials exist yet. Do not invent them.

## Product Principles

1. Show the real app. Screenshots carry the page; claims come from the store listing.
2. Honest about being unofficial, and keep the app's look apart from the game's official brand.
3. Respect the player: no account, no tracking pitch, nothing that oversells.
4. The legal pages stay plain and easy to read.

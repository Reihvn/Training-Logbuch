# AthletIQ ⚡

Eine installierbare **Progressive Web App (PWA)** für persönliches Trainings­logbuch –
Krafttraining & Laufen. Komplett offline nutzbar, ohne Backend, ohne Login.
Alle Daten bleiben lokal im Browser (`localStorage`).

## Features

- **Dashboard** – heutiges Datum, Wochenübersicht mit Session-Badges, Streak,
  wöchentliches Volumen (Tonnage + Laufkilometer), nächste geplante Einheit.
- **Log Workout** – Krafttraining (Kraft A / B / Custom, Sätze mit Gewicht/Wdh/RPE,
  „Letztes Mal“-Anzeige, Completed-Checkbox, Drag-&-Drop-Reihenfolge, Pausentimer
  mit Ton, Live-Volumen) oder Laufen (Distanz, Zeit, Auto-Pace, HF, Zonen, Lauftyp
  inkl. Intervall-Detail, Gefühl, Notiz).
- **History** – alle Sessions, Filter (Alle/Kraft/Laufen/Bouldern), Übungssuche,
  Detail-Ansicht, Bearbeiten/Löschen, Swipe-to-delete (mobil), JSON-Export & -Import.
- **Progress** – Charts (Chart.js): Kraft (Max-Gewicht & Volumen pro Übung),
  Laufen (Pace invertiert, Distanz, Wochen-km, HF), Zeitraumfilter, Personal Records.
- **Exercises** – vorausgefüllte Übungsliste mit Muskelgruppen-Tags, hinzufügen/
  umbenennen/löschen.

## Design

Dark Mode (OLED-freundlich), mobile-first mit Bottom-Navigation, Desktop-Sidebar,
Akzentfarbe Electric Blue `#3B82F6`, Inter-Font, Touch-Targets ≥ 44×44 px.

## Auf dem iPhone installieren (iOS Safari)

1. App-URL in **Safari** öffnen.
2. **Teilen-Symbol** antippen → **„Zum Home-Bildschirm“**.
3. AthletIQ startet danach im Vollbild (Standalone) und funktioniert offline.

## Lokal starten

Einfach `index.html` über einen statischen Server ausliefern (Service Worker
benötigt `http(s)`, nicht `file://`):

```bash
npx http-server -p 8080
# dann http://localhost:8080 öffnen
```

## Dateien

| Datei | Zweck |
|-------|-------|
| `index.html` | komplette App (HTML/CSS/JS in einer Datei) |
| `manifest.json` | PWA-Manifest |
| `sw.js` | Service Worker (Offline-Caching) |
| `icon-192.png`, `icon-512.png` | App-Icons (blauer Blitz) |
| `gen_icons.py` | erzeugt die Icons neu (reines Python, keine Abhängigkeiten) |

## Tech

Vanilla HTML/CSS/JS · Chart.js (CDN) · localStorage · Service Worker + Cache API.
Keine weiteren Abhängigkeiten.

---
applyTo: "nettside/**"
---
# Nettside

- Ren HTML/JS uten byggesteg og uten eksterne biblioteker eller CDN-er (ADR 0003).
- Siden leser bare `data/katalog.json`. Trenger du mer data, legg det til i `katalog/nettsidedata.py`.
- Bruk Designsystemet-klassene (`ds-card`, `ds-tag`, `ds-table`, `ds-link`, `ds-heading` …) og bare `--kr-*`-variabler
  fra `tema/<tema>/tema.css` i `stil.css`. Aldri faste farger eller fonter.
- Ikke rediger `tema/smudi/smudi.css`. Temaendringer gjøres i `tema/smudi/tema.css`.
- All tekst fra data skal gjennom `esc()`.
- Nye visninger: funksjon `vis<Navn>()` i `app.js` og en linje i `RUTER`. Se på resultatet med `make vis`.
- Universell utforming: semantisk HTML, tastaturnavigasjon og god kontrast (WCAG 2.1 AA).

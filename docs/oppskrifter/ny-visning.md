# Legge til en visning på nettsiden

1. Finnes dataene allerede i `data/katalog.json`? Hvis ikke, legg dem til i `katalog/nettsidedata.py`.
2. Skriv en funksjon `vis<Navn>()` i `nettside/app.js` som fyller `main.innerHTML`.
   - All tekst fra data gjennom `esc()`.
   - Bruk hjelperne `lenke()`, `fakta()`, `seksjon()`, `brukesI()` og Designsystemet-klassene (`ds-card`, `ds-table` …).
3. Legg til en linje i `RUTER`, f.eks. `[/^dekning$/, visDekning]`, og eventuelt en lenke i menyen i `index.html`.
4. Stil: bare `--kr-*`-variabler i `nettside/stil.css`, ingen faste farger.
5. Kjør `make vis` og se på siden i nettleseren, også i smalt vindu og med tastatur.

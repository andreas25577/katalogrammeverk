# 0003: Nettsiden er ren HTML/JS med utskiftbart tema (Smudi)

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Nettsiden skal publiseres på GitHub Pages, være lett å endre for agenter og mennesker, og bruke Smudi
(UDIs offentlig tilgjengelige designsystem, bygget på Digdirs Designsystemet).

## Beslutning
- Ren HTML, CSS og JavaScript uten byggesteg, rammeverk eller CDN-er. Siden leser bare `data/katalog.json`.
- Smudi bygges inn fra start: `smudi.css` og fontene er kopiert fra npm-pakken `@smudi/designsystem` (MIT).
- Alt som knytter siden til designsystemet ligger i `nettside/tema/<tema>/tema.css`. `stil.css` bruker bare
  `--kr-*`-variablene og Designsystemet sine `ds-*`-klasser.

## Alternativer
- *React og Smudi-komponentene:* rikere komponenter, men krever byggesteg og gjør repoet tyngre for agenter.
- *Hente Smudi fra en CDN:* mindre i repoet, men avhengig av nettverkstilgang og eksterne tjenester.

## Konsekvenser
- Et annet tema kan legges til som ny mappe og velges i `konfig.yaml`, så lenge det leverer de samme variablene og Designsystemet-klassene.
- UDIs logo er ikke tatt med i rammeverket; den kan legges til i virksomhetens repo.
- Ved ny Smudi-versjon kopieres filene på nytt (se `nettside/tema/smudi/LISENS-SMUDI.md`).

# Instruksjoner for GitHub Copilot

Les og følg [AGENTS.md](../AGENTS.md) i rotmappen. Den er hovedkonteksten for repoet.

Det viktigste i korte trekk:

- Repoet er et **rammeverk**. Legg aldri inn ekte innhold fra en virksomhet; eksemplene er oppdiktet.
- Kjør `make alle` og `make test` før du sier at noe er ferdig. Begge skal være uten feil.
- Spesifikasjonene i `docs/standarder/` er fasit for SKOS-AP-NO-Begrep, XKOS-AP-NO og ModellDCAT-AP-NO.
  Legg ved den du trenger med `#file`, ikke alle tre (de er store).
- URI-er lages bare via `katalog/konfig.py`. Ikke rediger `shacl/` eller `nettside/tema/smudi/smudi.css`.
- Nettsiden er ren HTML/JS uten byggesteg og uten eksterne biblioteker.
- Norsk i kode og dokumentasjon; æ/ø/å skrives ae/o/aa i navn.

Mappespesifikke regler står i `.github/instructions/`.

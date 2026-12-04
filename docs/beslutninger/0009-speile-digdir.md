# 0009: Rammeverket speiler Digdir og data.norge

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Underveis har det vært fristende å lage egne strukturer (f.eks. konseptuelle modeller utledet fra begreper, ADR 0008)
og egne egenskaper (begrepseier). Det gjør rammeverket vanskeligere å forstå og å utveksle med data.norge.

## Beslutning
- Katalogene følger Digdirs spesifikasjoner: SKOS-AP-NO-Begrep, XKOS-AP-NO og ModellDCAT-AP-NO. Begreper, kodeverk
  og informasjonsmodeller er det spesifikasjonene sier de er, og henger sammen slik spesifikasjonene beskriver.
- De publiserte Turtle-filene inneholder bare klasser og egenskaper fra spesifikasjonene og vokabularene de viser til.
- Interne opplysninger som ikke finnes i spesifikasjonene, kan ligge i innholdet og vises på nettsiden, men
  publiseres ikke. Det gjelder i dag **begrepseier**.
- Måten vi skriver innholdet på (LinkML, annotasjoner, YAML) er et verktøyvalg, så lenge det som publiseres er rent.

## Konsekvenser
- `kr:`-navnerommet for egne utvidelser er fjernet fra de publiserte filene.
- Nye felt som ikke står i en spesifikasjon, må enten vises bare på nettsiden eller ha en egen ADR.
- En test sikrer at begrepseier ikke kommer med i Turtle.

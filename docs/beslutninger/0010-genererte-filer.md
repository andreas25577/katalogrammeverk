# 0010: Genererte filer fra logiske modeller

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
LinkML kan generere mange formater fra en modell. De logiske modellene i katalogen er nyttige også utenfor katalogen:
som kontrakt for datautveksling, som utgangspunkt for databaser og som maler for fagfolk.

## Beslutning
- For hver logisk modell genererer `katalog/generer.py` (i byggesteget): LinkML beriket med kodeverdier, JSON Schema,
  SQL (PostgreSQL), Excel-mal og SHACL for data. Filene legges i `_bygg/side/generert/<modell>/` og lenkes fra modellsiden.
- Kodelistene fylles inn fra kodeverkene før generering, slik at genererte filer alltid stemmer med kodeverkskatalogen.
- Rotobjekttypen blir toppnivå i JSON Schema.
- De genererte filene er tillegg. De publiseres ikke til data.norge og endrer ikke katalogen (ADR 0009).

## Alternativer
- *Sjekke inn genererte filer i repoet:* lett å se, men går fort ut av takt med modellene.
- *Flere generatorer (Pydantic, TypeScript, GraphQL …):* kan legges til i `FILER` i `generer.py` når noen trenger dem.

## Konsekvenser
- Byggesteget tar noen sekunder lenger per logisk modell.
- Genereringen kan feile hvis en modell bruker LinkML-funksjoner en generator ikke støtter; feilen vises i bygget.

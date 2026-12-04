# 0001: Rammeverk og innhold i hvert sitt repo

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Rammeverket utvikles med KI-verktøy utenfor virksomhetens nettverk og hentes inn i virksomhetens interne repo.
Internt innhold (begreper, modeller, systemdetaljer) skal ikke ut av virksomheten.

## Beslutning
Dette repoet inneholder bare rammeverket (metaskjemaer, pipeline, nettside, dokumentasjon) og oppdiktet
eksempelinnhold i `eksempel/`. Ekte innhold legges i virksomhetens eget repo, som henter rammeverket inn via
pull request. Alt som skiller virksomheter, står i `konfig.yaml`, inkludert hvilken mappe innholdet ligger i.

## Alternativer
- *Ett repo med både rammeverk og innhold:* enklest, men umulig å utvikle rammeverket utenfor virksomheten.
- *Rammeverket som Python-pakke:* ryddig avhengighet, men tyngre å komme i gang med og vanskeligere for agenter å se helheten.

## Konsekvenser
- Eksemplene må være oppdiktet og dekke det rammeverket kan, siden de også er testdata.
- Endringer i rammeverket hentes inn i virksomhetens repo med en fast fremgangsmåte (`docs/oppskrifter/ta-i-bruk.md`).

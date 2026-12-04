# 0004: Midlertidig URI-base

- **Status:** vedtatt (midlertidig); endelig valg er åpent
- **Dato:** 2026-12-04

## Bakgrunn
Begreper, kodeverk og modeller får URI-er som publiseres til data.norge. URI-ene skal være varige, men
endelig adresse er ikke bestemt.

## Beslutning
- `base_uri` settes på ett sted, i `konfig.yaml`. Alle URI-er lages fra den i `katalog/konfig.py`.
- Midlertidig brukes GitHub Pages-adressen, f.eks. `https://<bruker>.github.io/katalogrammeverk/id/`.
- Bygget lager videresendingssider under `id/`, slik at URI-ene kan åpnes i nettleser.
- Det publiseres ikke til data.norge før endelig URI-base er bestemt.

## Alternativer for endelig valg
- *Et domene virksomheten eier* (f.eks. `https://data.<virksomhet>.no/`), som videresender til Pages: best kontroll.
- *w3id.org*: gratis og varig videresending, uavhengig av hvor nettsiden ligger.
- *GitHub Pages-adressen permanent:* enklest, men knytter URI-ene til GitHub og et brukernavn.

## Konsekvenser
- En test (`test_uri_kommer_fra_konfig`) sikrer at bytte av `base_uri` slår gjennom overalt.
- Når endelig base velges: oppdater `konfig.yaml`, skriv en ny ADR som erstatter denne, og sett opp videresending.

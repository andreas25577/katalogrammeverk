# Plan

Målet er et gjenbrukbart rammeverk for begrepskatalog, kodeverkskatalog og informasjonsmodellkatalog etter
Digdirs spesifikasjoner, modellert i LinkML, med visning av katalogene og sammenhengene mellom dem på GitHub Pages.
Repoet skal kunne videreutvikles med agentisk KI, og hentes inn i en virksomhets eget repo.

## Prinsipper

1. **Rammeverk og innhold er adskilt.** Dette repoet har motoren og oppdiktede eksempler. Ekte innhold ligger i virksomhetens repo (ADR 0001).
2. **Kilden er YAML og LinkML i Git.** Alt annet (Turtle, nettside, JSON) genereres og sjekkes inn ingen steder.
3. **Digdirs spesifikasjoner og SHACL-regler er fasit.** Pipelinen kontrollerer mot dem ved hver endring.
4. **Alt som varierer ligger i `konfig.yaml`**: URI-base, utgiver, kontaktpunkt, innholdsmappe og tema.
5. **Speil Digdir og data.norge.** Publiserte filer inneholder bare det spesifikasjonene beskriver (ADR 0009).
6. **Enkelt å forstå for både mennesker og agenter**: tydelige konvensjoner, én kommando per steg, beslutninger skrevet ned.

## Faser

| Fase | Innhold | Status |
|---|---|---|
| 0 Fundament | Struktur, konfig, agentdokumentasjon, konvensjoner, ADR-er, CI og publisering | **Ferdig (v0.1)** |
| 1 Begreper | Metaskjema SKOS-AP-NO-Begrep, validering, Turtle, begrepsvisning | **Første versjon (v0.1)** |
| 2 Kodeverk | Metaskjema XKOS-AP-NO, kodelister og klassifikasjoner, kode → begrep | **Første versjon (v0.1)** |
| 3 Informasjonsmodeller | LinkML-modeller med profil, konseptuelt og logisk nivå, ModellDCAT-AP-NO | **Første versjon (v0.1)** |
| 4 Sammenhenger og visninger | Nettverkskart, «brukes i», nærmeste sammenhenger | **Første versjon (v0.1)** |
| 5 Publisering til data.norge | Varige URI-er, høsting, versjoner | Ikke startet |
| 6 Hjemmel | Rettslig grunnlag koblet til begreper og modellelementer | Ikke startet (ADR 0007) |

«Første versjon» betyr at det virker hele veien på eksempelinnholdet og er kontrollert mot SHACL,
men at det gjenstår forbedringer (se under).

## Neste steg, i foreslått rekkefølge

### Fase 1–3: utfylling
- [x] Begrep: assosiative relasjoner med rolle (`skosno:AssociativeConceptRelation`).
- [ ] Begrep: `dct:isReplacedBy`, målgruppe for definisjon.
- [ ] Begrep: fagområde som kodet verdi, ikke bare tekst.
- [ ] Kodeverk: klassifikasjonsnivåer (`xkos:ClassificationLevel`) og versjoner/endringer.
- [ ] Modell: moduler (`modelldcatno:Module`), begrensningsregler (`Or`/`Xor`), roller.
- [ ] Modell: vise LinkML-genererte ER-diagrammer (krever en ADR om diagramverktøy uten CDN).
- [ ] Verifisere verdiene i `Begrepsstatus` mot EUs vokabular concept-status.

### Fase 4: visninger
- [ ] Konsekvensanalyse: «hva berøres hvis dette begrepet endres?» (flere ledd, ikke bare naboer).
- [ ] Avhengighetsmatrise mellom modeller.
- [x] Entitetskart for konseptuelle modeller (entiteter og relasjoner med verb og antall, uten attributter).
- [ ] Sammenligning av konseptuell og logisk modell side ved side.
- [ ] Dekningsgrad: hvor stor andel av elementer og koder som er koblet til begreper.

### Kodegenerering (ADR 0010)
- [x] Kodelister fylles fra kodeverket før generering.
- [x] JSON Schema, SQL, Excel-mal og SHACL per logisk modell, lenket fra modellsiden.
- [ ] Sammenligne generert SQL med en eksisterende database (samsvarssjekk).
- [ ] Klassediagram for logiske modeller uten eksterne biblioteker.
- [ ] Vurdere Pydantic/TypeScript når noen trenger dem.

### Fase 5: publisering
- [ ] Bestemme endelig URI-base (åpen beslutning, ADR 0004).
- [ ] Avklare med Digdir hvordan høsting av begreper, kodeverk og modeller registreres.
- [ ] Versjonering med Git-tagger og releaser; versjon i Turtle.
- [ ] Bestemme om bare innhold med en viss status skal publiseres.

### Fase 6: hjemmel
- [ ] Metaskjema for hjemler (lov/forskrift, paragraf, type hjemmel).
- [ ] Koblinger hjemmel → begrep og hjemmel → modellelement, med kontroller.
- [ ] Vurdere om uvaliderte hjemler skal ligge i et internt repo.

## Åpne beslutninger

| Beslutning | Midlertidig løsning | ADR |
|---|---|---|
| Endelig URI-base | GitHub Pages-adressen, satt i `konfig.yaml` | 0004 |
| Hvordan begrepsstatus endres og godkjennes | Status er et felt; ingen arbeidsflyt | 0005 |
| Når og hvordan hjemmel kommer inn | Ikke med | 0007 |

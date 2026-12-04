# Konvensjoner

Konvensjonene gjelder både for mennesker og agenter. Det meste håndheves av `make alle`.

## Navn og id-er

| Hva | Form | Eksempel | Håndheves av |
|---|---|---|---|
| Id for begrep, samling, kodeverk | små bokstaver, tall, bindestrek | `gyldighetsperiode`, `fiskeart` | metaskjema (`pattern`) |
| Modellnavn (`name`) | som id | `fiskekort-logisk` | kryssjekk (unik) |
| Klasser og enumer i modeller | PascalCase | `Gyldighetsperiode`, `Korttype` | linkml-lint |
| Egenskaper i modeller | snake_case | `onsket_korttype` | linkml-lint |
| Koder | slik de lagres i systemene | `"D"`, `"11"` | kryssjekk (unik i kodeverket) |

**Æ, ø og å** brukes ikke i id-er og navn: æ → `ae`, ø → `o`, å → `aa`. Den norske skrivemåten legges i
`title` (modeller) eller `anbefalt_term` (begreper), og det er den som vises på nettsiden.

Ha samme id i filnavnet som i filen: `begreper/fiskekort.yaml` har `id: fiskekort`.

## Tekst og språk

- Flerspråklig tekst skrives som `{nb: …, nn: …, en: …}`. `nb` er alltid påkrevd.
- Anbefalt term for begreper krever både `nb` og `nn` (krav i SKOS-AP-NO-Begrep).
- Definisjoner skrives som én setning uten stor forbokstav og uten punktum, etter vanlig terminologipraksis.

## Koblinger

| Fra | Til | Hvordan |
|---|---|---|
| Begrep | begrep | `overordnet`, `del_av`, `relatert`, `erstatter` (id-er) |
| Begrep | begrep, med rolle | `assosiativ: [{til: <id>, rolle: {nb: leverer}}]` |
| Kodeverk | begrep | `dekker_begrep: <id>` |
| Kode | begrep | `begrep: <id>` |
| Modell | begrep | `annotations: {begrep: "id1, id2"}` |
| Klasse | begrep | `annotations: {begrep: <id>}` (påkrevd) |
| Egenskap | begrep | `annotations: {begrep: <id>}` (anbefalt; advarsel i logiske modeller) |
| Enum | kodeverk | `annotations: {kodeverk: <id>}`, ingen `permissible_values` |
| Logisk modell | konseptuell modell | `annotations: {realiserer: <modellnavn>}` |
| Logisk klasse | konseptuell klasse | `annotations: {realiserer: <Klassenavn>}` |

Bruk annotasjonene over, ikke `exact_mappings` eller `meaning`, for koblinger til begreper. Det gjør
koblingene entydige og lette å kontrollere (ADR 0002).

## Modellnivå

- **Konseptuell**: hvilke ting som finnes og hvordan de henger sammen. Assosiasjoner, få eller ingen attributter.
  Gi hver relasjon `title` med et verb i presens («leverer», «gjelder»), slik at entitetskartet på nettsiden
  kan leses som setninger: «Søker leverer søknad». Mangler den, gir kryssjekk en advarsel.
- **Logisk**: attributter med typer, kardinalitet, kodelister og datatyper. Peker på den konseptuelle modellen
  med `realiserer`.
- Elementtype settes med `annotations: {elementtype: rotobjekttype|objekttype|datatype}`. Standard er objekttype.
- `inlined: true` på en egenskap betyr komposisjon (delen lever ikke uten helheten); ellers assosiasjon.

## Feil og advarsler

- **Feil** stopper bygget: ugyldig mot metaskjema, ukjente referanser, brudd på modellprofilen, SHACL-brudd.
- **Advarsler** stopper ikke: manglende beskrivelser, koder og egenskaper uten begrep, ubrukte begreper.
  Ikke legg til nye advarsler uten grunn, men det er greit å la dem stå mens innholdet bygges opp.

## Git

- Én ting per pull request. Beskrivende commit-meldinger på norsk.
- `main` er alltid grønn. Sett opp grenbeskyttelse som krever at «Kontroll» passerer.

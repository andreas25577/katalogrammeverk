# Arkitektur

## Oversikt

```
                 ┌──────────────────────── kilde (i Git) ────────────────────────┐
                 │ konfig.yaml          URI-base, utgiver, innholdsmappe, tema     │
                 │ metaskjema/          LinkML-metaskjemaer + modellprofil         │
                 │ <innhold>/begreper/            SKOS-AP-NO-Begrep som YAML       │
                 │ <innhold>/kodeverk/            XKOS-AP-NO som YAML              │
                 │ <innhold>/informasjonsmodeller/ LinkML-skjemaer                 │
                 └──────────────────────────────┬─────────────────────────────────┘
                                                │
          katalog/ (python -m katalog alle)     ▼
   1 valider.py     innhold mot metaskjema, lint av modeller (LinkML)
   2 kryssjekk.py   id-er, referanser, modellprofil
   3 rdf.py         Turtle etter SKOS-AP-NO-Begrep, XKOS-AP-NO, ModellDCAT-AP-NO
     generer.py     JSON Schema, SQL, Excel-mal og SHACL fra hver logisk modell
     nettsidedata.py  katalog.json med alt innhold og alle relasjoner
   4 shacl.py       Turtle mot Digdirs SHACL-regler (shacl/)
                                                │
                                                ▼
   _bygg/side/   index.html, app.js, graf.js, stil.css, tema/ (fra nettside/)
                 data/katalog.json, rdf/*.ttl, generert/<modell>/*, id/** (videresendinger)
                                                │
                     GitHub Actions (publiser.yml) → GitHub Pages → data.norge kan høste
```

## Prinsipp: speile Digdir

Katalogene er det Digdirs spesifikasjoner sier de er, og de publiserte filene inneholder bare det spesifikasjonene
beskriver. Interne felt, som begrepseier, vises bare på nettsiden (ADR 0009).

## To slags innhold

- **Begreper og kodeverk er data.** De ligger som YAML og valideres mot LinkML-metaskjemaene
  `metaskjema/begrep.yaml` og `metaskjema/kodeverk.yaml`.
- **Informasjonsmodellene er selv LinkML-skjemaer.** Klasser blir objekttyper, attributter blir egenskaper,
  og enumer blir kodelister som henter verdiene sine fra et kodeverk. Ekstra opplysninger som ModellDCAT-AP-NO
  trenger (nivå, begrep, realisering) legges som `annotations`, og reglene står i
  `metaskjema/informasjonsmodell-profil.yaml` (ADR 0002).

## Koblingene

Alt kobles til begreper med en id. Det gir en kjede som pipelinen kan kontrollere og nettsiden kan vise:

```
begrep ◄── kode (dct:subject)              kodeverk ──► begrep (xkos:covers)
begrep ◄── modellelement (dct:subject)     modellelement ──► kodeverk (verdier fra)
begrep ◄── egenskap (dct:subject)          logisk element ──► konseptuelt element (realiserer)
begrep ──► begrep (overordnet, del av, assosiativ med rolle, relatert, erstatter)
```

I `katalog.json` er alle koblingene en flat liste `relasjoner: [{fra, til, type}]` med nøkler som
`begrep:person`, `kodeverk:korttype`, `kode:korttype/D`, `modell:fiskekort-logisk`,
`element:fiskekort-logisk/Soknad` og `egenskap:fiskekort-logisk/Soknad/soker`. Nettsiden bruker listen
både fremover (lenker) og bakover («brukes i»).

## URI-er

Alle URI-er lages i `katalog/konfig.py` fra `base_uri`:

| Ressurs | Mønster |
|---|---|
| Begrep | `{base_uri}begrep/{id}` |
| Begrepssamling | `{base_uri}begrepssamling/{id}` |
| Kodeverk / kode | `{base_uri}kodeverk/{id}` / `{base_uri}kodeverk/{id}/{kode}` |
| Modell / element / egenskap | `{base_uri}modell/{navn}` / `…/{element}` / `…/{element}/{egenskap}` |

Bygget lager små videresendingssider under `_bygg/side/id/…`, slik at URI-ene kan åpnes i nettleser så lenge
`base_uri` peker på Pages-adressen. Når endelig URI-base er bestemt, settes den i `konfig.yaml` og en
videresending settes opp hos den som eier domenet (ADR 0004).

## Nettsiden

Ren HTML/JS uten byggesteg (ADR 0003). `app.js` har én funksjon per visning og en rutetabell for `#/`-adresser.
`graf.js` er en liten kraftbasert graf i SVG. Utseendet kommer fra temaet i `nettside/tema/<tema>/`:
`tema.css` importerer designsystemet (Smudi) og definerer `--kr-*` variablene som `stil.css` bruker.
Bytte av tema betyr å lage en ny mappe med de samme variablene (ADR 0003).

## SHACL og «lukket verden»

SHACL-reglene forventer at ting vi peker på (EU-statusverdier, begreper fra en modell) er typet i samme graf.
`shacl.py` legger til disse typene i en kopi under kontrollen og rapporterer bare funn på våre egne ressurser,
slik at de publiserte filene ikke gjentar beskrivelser av ting som er definert andre steder (ADR 0006).

## Genererte filer

For hver logisk modell lager `katalog/generer.py` filer med LinkML sine generatorer: LinkML med kodeverdier,
JSON Schema, SQL, Excel-mal og SHACL for data. Kodelistene fylles inn fra kodeverkene først, ellers ville
generatorene sett dem som vanlig tekst. Filene lenkes fra modellsiden og er ikke en del av katalogen (ADR 0010).
Nye formater legges til i `FILER` og `generer()` i samme fil.

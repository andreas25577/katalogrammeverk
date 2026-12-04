# AGENTS.md – kjøreregler for KI-agenter (og mennesker)

Denne filen er hovedkonteksten for alle som jobber i repoet, både GitHub Copilot, Claude Code og mennesker.
Les den før du endrer noe. Mer detaljer står i `docs/`.

## Hva repoet er

Et gjenbrukbart **rammeverk** for tre kataloger etter Digdirs spesifikasjoner, modellert i LinkML:

| Katalog | Spesifikasjon | Innhold ligger i |
|---|---|---|
| Begreper | SKOS-AP-NO-Begrep v2 | `<innhold>/begreper/*.yaml` |
| Kodeverk | XKOS-AP-NO | `<innhold>/kodeverk/*.yaml` |
| Informasjonsmodeller | ModellDCAT-AP-NO | `<innhold>/informasjonsmodeller/*.yaml` (LinkML-skjemaer) |

En pipeline validerer innholdet, kontrollerer at alt henger sammen, genererer Turtle for data.norge
og bygger en nettside (ren HTML/JS med Smudi-tema) som publiseres på GitHub Pages.

`<innhold>` settes i `konfig.yaml`. I dette repoet er det `eksempel/`, som er **oppdiktet** innhold.

## Det viktigste skillet: rammeverk og innhold

Dette repoet inneholder **bare rammeverket** og oppdiktede eksempler. Ekte innhold fra en virksomhet legges
inn i virksomhetens eget repo, etter at rammeverket er hentet inn dit (se `docs/oppskrifter/ta-i-bruk.md`).

- Legg **aldri** inn ekte begreper, modeller, systemnavn, personopplysninger eller interne detaljer her.
- Eksempelinnholdet skal være tydelig oppdiktet (fiskekortordningen).
- Kode i `katalog/`, `metaskjema/` og `nettside/` skal være generell og ikke anta noe om en bestemt virksomhet.
  Alt som varierer mellom virksomheter hører hjemme i `konfig.yaml`.

## Kommandoer

Bruk alltid disse. Ikke lag egne varianter.

```bash
make installer   # avhengigheter (Python 3.11+)
make hent        # Digdirs SHACL-regler og spesifikasjoner + Smudi (hvis de mangler eller skal oppdateres)
make alle        # valider → kryssjekk → bygg → SHACL. Det CI kjører. Må gi «0 feil».
make test        # enhetstester
make vis         # bygg og vis nettsiden på http://localhost:8000
```

Enkeltsteg: `python -m katalog valider|kryssjekk|bygg|shacl`.

## Definisjon av ferdig

En endring er ferdig når:

1. `make alle` gir **0 feil**. Advarsler er lov, men ikke legg til nye uten grunn.
2. `make test` er grønn, og ny logikk har en test (særlig nye kontroller i `kryssjekk.py`).
3. Dokumentasjonen er oppdatert: denne filen hvis kjøreregler endres, `docs/konvensjoner.md` hvis
   konvensjoner endres, og en ny ADR i `docs/beslutninger/` hvis du tar et arkitekturvalg.
4. Endringer i nettsiden er sett på med `make vis`.

## Arkitektur i korte trekk

```
konfig.yaml ──────────────┐
metaskjema/*.yaml ──┐     │
<innhold>/**.yaml ──┼─► katalog/ (Python) ─► _bygg/side/ ─► GitHub Pages
shacl/*.ttl ────────┘     1 valider.py           rdf/*.ttl        (Turtle → data.norge)
                          2 kryssjekk.py         data/katalog.json
                          3 rdf.py + generer.py + nettsidedata.py
                          4 shacl.py
nettside/ (HTML/JS + tema) ─────────────────────► kopieres inn i _bygg/side/
```

Se `docs/arkitektur.md` for detaljer og `docs/plan.md` for fasene videre.

## Kjøreregler

**Gjør:**
- Arbeid i små steg: én ting per pull request.
- Følg konvensjonene i `docs/konvensjoner.md` (navn, id-er, koblinger til begreper).
- Bruk spesifikasjonene i `docs/standarder/` når du er i tvil om en egenskap. De er fasit, ikke hukommelsen din.
- Lag URI-er bare via funksjonene i `katalog/konfig.py`.
- Legg nye kontroller som egne funksjoner i `katalog/kryssjekk.py`, med test.
- Si fra i pull requesten hvis du er usikker på en tolkning av en spesifikasjon.

**Ikke gjør:**
- Ikke legg egne klasser eller egenskaper i de publiserte Turtle-filene. De skal bare inneholde det som står i
  Digdirs spesifikasjoner. Interne felt (som begrepseier) vises bare på nettsiden (ADR 0009).
- Ikke lag egne strukturer som spesifikasjonene ikke har, f.eks. konseptuelle modeller utledet fra begreper (ADR 0008).
- Ikke endre `base_uri` eller URI-mønstrene i `konfig.py` uten en ADR. Publiserte URI-er skal være varige.
- Ikke rediger filene i `shacl/`, `docs/standarder/*-ap-no*.md` eller `nettside/tema/smudi/` (unntatt `tema.css`).
  De hentes av `verktoy/hent-eksterne.sh`, der versjonene er låst.
- Ikke slå av, hopp over eller svekk kontroller for å få bygget grønt. Rett innholdet eller koden.
- Ikke legg til avhengigheter (Python-pakker, JS-biblioteker, CDN-er) uten en ADR. Nettsiden skal være ren HTML/JS uten byggesteg.
- Ikke innfør en arbeidsflyt for godkjenning av begrepsstatus. Den er ikke bestemt (ADR 0005).
- Ikke legg inn hjemmel/rettslig grunnlag ennå. Det kommer i en senere fase (ADR 0007).
- Ikke legg ekte innhold i dette repoet (se over).

## Hvor finner jeg …

| Trenger | Se |
|---|---|
| Planen og hva som er neste steg | `docs/plan.md` |
| Hvorfor ting er som de er | `docs/beslutninger/` |
| Navn, id-er og koblinger | `docs/konvensjoner.md` |
| Steg-for-steg for vanlige oppgaver | `docs/oppskrifter/` |
| Digdirs spesifikasjoner | `docs/standarder/` |
| Regler for informasjonsmodellene | `metaskjema/informasjonsmodell-profil.yaml` |

## Språk

Norsk (bokmål) i kode, kommentarer, dokumentasjon og commit-meldinger. Navn i kode skrives uten æ, ø og å
(æ → ae, ø → o, å → aa), se `docs/konvensjoner.md`.

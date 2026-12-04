# Ta rammeverket i bruk i en virksomhet

Rammeverket utvikles i et åpent repo og hentes inn i virksomhetens eget repo (ADR 0001).

## Første gang

1. Last ned rammeverket som zip fra GitHub (Code → Download ZIP), eller klon det.
2. Kopier alt unntatt `eksempel/` inn i virksomhetens repo i en egen gren, og lag en pull request.
3. Lag en innholdsmappe, f.eks. `innhold/`, med undermappene `begreper/`, `kodeverk/` og `informasjonsmodeller/`.
4. Oppdater `konfig.yaml`: `navn`, `utgiver` (organisasjonsnummer i Felles organisasjonskatalog), `kontaktpunkt`,
   `innhold: innhold` og `base_uri`.
5. Kjør `make alle`. Med tomme mapper skal den gi 0 feil.
6. Slå på GitHub Pages med «GitHub Actions» som kilde, og grenbeskyttelse som krever «Kontroll».

## Oppdatere rammeverket senere

1. Hent ny versjon av rammeverket.
2. Kopier inn alt unntatt `eksempel/`, `konfig.yaml` og innholdsmappen, i en egen gren.
3. Les endringene i `docs/beslutninger/` og `docs/plan.md`, og kjør `make alle` mot eget innhold.
4. Nye påkrevde felt i metaskjemaene kan gi feil i eksisterende innhold; rett dem i samme pull request.

## Husk

- Rammeverket gir ikke svar på hva som kan publiseres. Avklar det før `base_uri` peker mot en offentlig adresse.
- Interne tilpasninger (logo, egne visninger) bør gjøres slik at de kan sendes tilbake til rammeverket hvis de er generelle.

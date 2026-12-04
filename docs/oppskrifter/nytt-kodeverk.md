# Legge til et kodeverk

1. Lag `<innhold>/kodeverk/<id>.yaml`.
2. Velg type: `klassifikasjon` (hierarkisk, uttømmende og gjensidig utelukkende) eller `kodeliste` (gjerne flat).
3. Fyll ut:

   ```yaml
   id: korttype
   type: kodeliste
   tittel: {nb: Korttype}
   beskrivelse: {nb: Lovlige typer fiskekort.}
   dekker_begrep: korttype          # begrepet kodeverket deler opp
   koder:
     - kode: "D"                   # skriv koden som tekst
       tekst: {nb: dagskort}
       begrep: dagskort            # begrepet koden representerer, hvis det finnes
     - kode: "S"
       tekst: {nb: sesongkort}
       overordnet: "…"             # bare i klassifikasjoner
   ```

4. Mangler begrepene, legg dem til først (se `legg-til-begrep.md`), eller la `begrep` stå tomt og godta advarselen.
5. Kjør `make alle` og se på kodeverket med `make vis`.

Spesifikasjon: `docs/standarder/xkos-ap-no.md`.

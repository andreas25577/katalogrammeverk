# Legge til eller endre et begrep

1. Finn riktig begrepssamling i `<innhold>/begreper/`, eller lag en ny fil der `id` er lik filnavnet.
2. Sjekk at begrepet ikke finnes fra før: søk på termen i alle filene i `begreper/`.
3. Legg til begrepet:

   ```yaml
   - id: gyldighetsperiode            # små bokstaver, bindestrek, æ/ø/å → ae/o/aa
     anbefalt_term: {nb: gyldighetsperiode, nn: gyldigheitsperiode, en: period of validity}
     definisjon:
       tekst: {nb: tidsrom et fiskekort gjelder for}
       forhold_til_kilde: egendefinert   # eller basert_paa_kilde / sitat_fra_kilde (da med kilde)
     del_av: [fiskekort]                  # valgfritt: overordnet, del_av, relatert, erstatter
     assosiativ:                          # valgfritt: relasjon med rolle
       - til: fiskekort
         rolle: {nb: gjelder, nn: gjeld}
     status: gjeldende
     begrepseier: Seksjon for fiskekort   # intern; vises på nettsiden, publiseres ikke
   ```

4. Kjør `make alle`. Retter du feil, start med den første; senere feil følger ofte av den.
5. Se på begrepet med `make vis` → Begreper.

Felt og betydning: `metaskjema/begrep.yaml`. Spesifikasjon: `docs/standarder/skos-ap-no-begrep.md`.

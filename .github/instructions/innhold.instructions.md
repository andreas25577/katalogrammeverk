---
applyTo: "eksempel/**/*.yaml"
---
# Innhold (begreper, kodeverk, informasjonsmodeller)

- Innholdet i `eksempel/` er **oppdiktet** og skal forbli det. Bruk fiskekortordningen eller annet tydelig fiktivt.
- Begreper: følg `metaskjema/begrep.yaml`. Anbefalt term krever `nb` og `nn`. Definisjon er påkrevd.
- Kodeverk: følg `metaskjema/kodeverk.yaml`. `overordnet` bare i klassifikasjoner. La hver kode peke på et begrep når det finnes.
- Informasjonsmodeller er LinkML-skjemaer. Følg `metaskjema/informasjonsmodell-profil.yaml`:
  `annotations: nivaa` på modellen, `begrep` på hver klasse, `realiserer` i logiske modeller,
  og enumer har bare `annotations: kodeverk` (ingen egne verdier).
- Klasser i PascalCase, egenskaper i snake_case, id-er i små bokstaver med bindestrek.
- Kjør `make alle` etter endringer. Se `docs/oppskrifter/` for steg-for-steg.

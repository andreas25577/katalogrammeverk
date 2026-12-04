# Legge til en informasjonsmodell

Modellene er LinkML-skjemaer. Reglene står i `metaskjema/informasjonsmodell-profil.yaml`.
Bruk `eksempel/informasjonsmodeller/fiskekort-konseptuell.yaml` og `fiskekort-logisk.yaml` som mal.

## Konseptuell modell

1. Lag `<innhold>/informasjonsmodeller/<navn>.yaml` med `name: <navn>` og `annotations: {nivaa: konseptuell}`.
2. Én klasse per ting, med `annotations: {begrep: <id>}`. Klassenavn i PascalCase.
3. Sammenhenger som attributter med en klasse som `range`, og `title` med et verb («leverer»).
   Få eller ingen enkle attributter. Nettsiden viser modellen som et entitetskart med disse relasjonene.

## Logisk modell

1. `annotations: {nivaa: logisk, realiserer: <navn på konseptuell modell>}`.
2. Hver klasse som realiserer noe i den konseptuelle modellen får `realiserer: <Klassenavn>`.
3. Attributter i snake_case med `range` (`string`, `integer`, `date` …, se `enkeltyper` i profilen),
   `required`, `multivalued` og `annotations: {begrep: <id>}`.
4. Kodelister: lag en enum med bare `annotations: {kodeverk: <id>}`, og bruk enumen som `range`.
   Verdiene hentes fra kodeverket ved bygging.
5. Sammensatte verdier uten identitet: klasse med `elementtype: datatype`, og bruk `inlined: true` (komposisjon).
6. Én klasse med `elementtype: rotobjekttype` hvis modellen har et naturlig rotobjekt.

## Til slutt

Kjør `make alle`. Lint-feil om navn betyr at klasse- eller egenskapsnavnet ikke følger konvensjonene.
Se på modellen med `make vis` → Informasjonsmodeller.

Spesifikasjon: `docs/standarder/modelldcat-ap-no.md`.

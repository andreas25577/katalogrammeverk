# 0008: Konseptuelle modeller utledes fra begrepene

- **Status:** forkastet
- **Dato:** 2026-12-04

## Bakgrunn
Den konseptuelle modellen er et eget LinkML-skjema, og entitetene og relasjonene der ligner mye på begrepene
og relasjonene mellom dem. Det ble skissert å utlede den konseptuelle modellen fra begrepene: en tynn fil med
hvilke begreper som er entiteter, relasjoner fra assosiative begrepsrelasjoner med rolle, og antall i den tynne filen.

## Beslutning
Forkastet. Rammeverket skal speile Digdir og data.norge (ADR 0009). I ModellDCAT-AP-NO er en konseptuell modell en
vanlig informasjonsmodell med `dct:type` = `information-model-type#conceptual-model`. Ingen av spesifikasjonene
beskriver at den utledes fra begreper.

## Konsekvenser
- Konseptuelle modeller skrives som LinkML-skjemaer, som logiske modeller (`annotations: {nivaa: konseptuell}`).
- Assosiative begrepsrelasjoner med rolle, som står i SKOS-AP-NO, er tatt inn som vanlige begrepsrelasjoner,
  men brukes ikke til å lage modeller.
- Ikke foreslå denne løsningen på nytt uten ny begrunnelse.

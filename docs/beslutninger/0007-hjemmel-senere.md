# 0007: Hjemmel kommer i en senere fase

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Rettslig grunnlag (hjemmel) skal på sikt kobles til begreper og modellelementer, slik at man kan se hvilken
informasjon som har hjemmel. Det trengs ikke i første versjon.

## Beslutning
Hjemmel er ikke med nå. Arkitekturen holder plass til det: et fjerde metaskjema (`metaskjema/hjemmel.yaml`),
en mappe `<innhold>/hjemler/`, koblinger hjemmel → begrep og hjemmel → modellelement som nye relasjonstyper,
og nye kontroller i kryssjekk.

## Konsekvenser
- Agenter skal ikke legge inn hjemmelsfelt i begreper eller modeller før fasen starter.
- Når fasen starter, må det også avgjøres om uvaliderte hjemler skal ligge i et internt repo.

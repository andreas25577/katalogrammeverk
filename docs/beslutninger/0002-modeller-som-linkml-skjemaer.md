# 0002: Informasjonsmodellene er LinkML-skjemaer med annotasjoner

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Begreper og kodeverk er naturlig data. Informasjonsmodellene kunne vært data (instanser av et ModellDCAT-metaskjema)
eller LinkML-skjemaer i seg selv.

## Beslutning
Informasjonsmodellene skrives som vanlige LinkML-skjemaer. Opplysninger som ModellDCAT-AP-NO trenger, og som LinkML
ikke har egne felt for, legges som `annotations` (`nivaa`, `begrep`, `realiserer`, `elementtype`, `kodeverk`).
Reglene står i `metaskjema/informasjonsmodell-profil.yaml` og håndheves av `katalog/kryssjekk.py`.
Koblinger til begreper gjøres med annotasjonen `begrep`, ikke med `exact_mappings` eller `meaning`.

## Alternativer
- *Modeller som data etter et ModellDCAT-metaskjema:* direkte tilknytning til standarden, men da mister man LinkML sine
  verktøy (lint, generatorer for JSON Schema, dokumentasjon og diagrammer) og modellene blir tunge å skrive.
- *`exact_mappings`/`meaning` for begrepskoblinger:* standard i LinkML, men brukes også til andre mappinger, og blir
  dermed tvetydig og vanskeligere å kontrollere.

## Konsekvenser
- Modellene kan brukes direkte til å generere JSON Schema, Pydantic-klasser og lignende senere.
- Generatoren til ModellDCAT-AP-NO (`katalog/rdf.py`) må vedlikeholdes selv; det finnes ingen ferdig i LinkML.
- Enumer har ingen egne verdier; verdiene kommer fra kodeverket, slik at de bare vedlikeholdes ett sted.

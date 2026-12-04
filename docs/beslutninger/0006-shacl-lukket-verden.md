# 0006: SHACL-kontroll med typer for eksterne ressurser

- **Status:** vedtatt
- **Dato:** 2026-12-04

## Bakgrunn
Digdirs SHACL-regler krever at verdier som `euvoc:status` og `dct:subject` er typet som `skos:Concept` i samme graf.
Legger vi typene inn i de publiserte filene, blir de selv kontrollert som begreper eller kategorier og gir feil,
og filene gjentar beskrivelser av ting som er definert andre steder.

## Beslutning
`katalog/shacl.py` legger typene til i en kopi av grafen under kontrollen, og rapporterer bare funn på våre egne
ressurser (URI-er under `base_uri` og blanke noder). For ModellDCAT-AP-NO brukes klassehierarkiet fra Digdirs
ontologi (`shacl/modelldcatno-ontologi.ttl`) med RDFS-inferens, slik at for eksempel en objekttype regnes som modellelement.

## Konsekvenser
- De publiserte filene inneholder bare det vi selv eier, pluss utgiver.
- Funn på eksterne ressurser vises ikke. Det er tilsiktet, men betyr at feil i eksterne vokabularer ikke fanges her.

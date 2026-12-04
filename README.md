# Katalogrammeverk

Rammeverk for **begrepskatalog**, **kodeverkskatalog** og **informasjonsmodellkatalog** etter Digdirs spesifikasjoner,
modellert i [LinkML](https://linkml.io/), med visning av katalogene og sammenhengene mellom dem på GitHub Pages.

| Katalog | Spesifikasjon | Ut |
|---|---|---|
| Begreper | SKOS-AP-NO-Begrep v2 | `rdf/begreper.ttl` |
| Kodeverk | XKOS-AP-NO | `rdf/kodeverk.ttl` |
| Informasjonsmodeller | ModellDCAT-AP-NO | `rdf/informasjonsmodeller.ttl` |

Innholdet skrives som YAML og LinkML, kontrolleres mot metaskjemaer og Digdirs SHACL-regler ved hver endring,
og publiseres som Turtle (for data.norge) og som en nettside med Smudi-design.

> Innholdet i `eksempel/` er **oppdiktet** (en tenkt fiskekortordning) og finnes for å vise og teste rammeverket.

## Kom i gang

```bash
make installer   # Python 3.11+
make alle        # valider → kryssjekk → bygg → SHACL
make vis         # åpne http://localhost:8000
```

Uten `make`: `pip install -r requirements.txt`, deretter `python -m katalog alle` og
`python -m http.server 8000 -d _bygg/side`.

## Slik er repoet bygd opp

```
konfig.yaml              Det eneste som må endres for å ta rammeverket i bruk
metaskjema/              LinkML-metaskjemaer for begreper og kodeverk, profil for modeller
eksempel/                Oppdiktet innhold: begreper/, kodeverk/, informasjonsmodeller/
katalog/                 Pipelinen i Python (python -m katalog …)
nettside/                Ren HTML/JS + tema (Smudi)
shacl/                   Digdirs SHACL-regler (kopier)
tester/                  Enhetstester
docs/                    Plan, arkitektur, konvensjoner, beslutninger, oppskrifter, standarder
AGENTS.md                Kjøreregler for KI-agenter og mennesker
```

## Videre lesning

- [AGENTS.md](AGENTS.md) – kjøreregler, kommandoer og definisjon av ferdig
- [docs/plan.md](docs/plan.md) – faser, neste steg og åpne beslutninger
- [docs/arkitektur.md](docs/arkitektur.md) – hvordan delene henger sammen
- [docs/konvensjoner.md](docs/konvensjoner.md) – navn, id-er og koblinger
- [docs/oppskrifter/](docs/oppskrifter/) – steg-for-steg, inkludert [å ta rammeverket i bruk](docs/oppskrifter/ta-i-bruk.md)

## Publisering

`.github/workflows/kontroll.yml` kjører alle kontroller ved hver pull request.
`.github/workflows/publiser.yml` bygger og publiserer til GitHub Pages når `main` endres
(Settings → Pages → Source: «GitHub Actions»).

## Lisens

MIT for rammeverket. Digdirs spesifikasjoner og SHACL-regler er CC BY 4.0; Smudi er MIT. Se [LICENSE](LICENSE).

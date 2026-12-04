# Standarder

Digdirs spesifikasjoner som Markdown, så de kan leses av agenter og legges ved i Copilot med `#file`.
De er store (30–40 000 tokens hver), så legg bare ved den du trenger.

| Fil | Brukes til |
|---|---|
| [skos-ap-no-begrep.md](skos-ap-no-begrep.md) | Begreper (`metaskjema/begrep.yaml`, `katalog/rdf.py`) |
| [xkos-ap-no.md](xkos-ap-no.md) | Kodeverk (`metaskjema/kodeverk.yaml`) |
| [modelldcat-ap-no.md](modelldcat-ap-no.md) | Informasjonsmodeller (`metaskjema/informasjonsmodell-profil.yaml`) |

Filene hentes og konverteres av `verktoy/hent-eksterne.sh` (`make hent`, krever asciidoctor og pandoc),
sammen med SHACL-reglene. Commit-ene er låst i skriptet.

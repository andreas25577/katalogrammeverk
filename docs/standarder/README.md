# Standarder

Digdirs spesifikasjoner som Markdown, så de kan leses av agenter og legges ved i Copilot med `#file`.
De er store (30–40 000 tokens hver), så legg bare ved den du trenger.

| Fil | Brukes til |
|---|---|
| [skos-ap-no-begrep.md](skos-ap-no-begrep.md) | Begreper (`metaskjema/begrep.yaml`, `katalog/rdf.py`) |
| [xkos-ap-no.md](xkos-ap-no.md) | Kodeverk (`metaskjema/kodeverk.yaml`) |
| [modelldcat-ap-no.md](modelldcat-ap-no.md) | Informasjonsmodeller (`metaskjema/informasjonsmodell-profil.yaml`) |

Oppdatering: klon Digdirs repo for spesifikasjonen, konverter AsciiDoc → DocBook med `asciidoctor -b docbook5`
og videre til GitHub-Markdown med `pandoc`. Oppdater også SHACL-filene i `shacl/` fra samme repo.

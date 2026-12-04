---
applyTo: "katalog/**/*.py,tester/**/*.py"
---
# Pipeline (Python)

- Stegene: `valider.py` → `kryssjekk.py` → `rdf.py` + `nettsidedata.py` → `shacl.py`. `__main__.py` binder dem sammen.
- Alle kontroller returnerer en liste med `Funn` (se `funn.py`). `feil` stopper bygget, `advarsel` gjør det ikke.
- Nye kontroller: egen funksjon i `kryssjekk.py`, kalt fra `kryssjekk()`, med minst én test i `tester/` som viser at den slår til.
- URI-er lages bare via metodene på `Konfig` i `konfig.py`.
- RDF-endringer kontrolleres med `make alle` (SHACL-steget). Ikke filtrer bort SHACL-funn for å få grønt bygg.
- Ingen nye avhengigheter uten ADR. Hold koden enkel og lesbar; norske navn.

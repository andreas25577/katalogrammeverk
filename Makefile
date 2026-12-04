# Felles kommandoer. Agenter og CI skal bruke disse, ikke egne varianter.
PY ?= python3

.PHONY: hent installer valider kryssjekk bygg shacl alle test vis rydd

hent:       ## Hent Digdirs SHACL/spesifikasjoner og Smudi (låste versjoner)
	bash verktoy/hent-eksterne.sh

installer:  ## Installer avhengigheter
	$(PY) -m pip install -r requirements.txt

valider:    ## Steg 1: innhold mot metaskjema + lint av modeller
	$(PY) -m katalog valider

kryssjekk:  ## Steg 2: referanser og modellprofil
	$(PY) -m katalog kryssjekk

bygg:       ## Steg 3: Turtle, katalog.json og nettside i _bygg/side
	$(PY) -m katalog bygg

shacl:      ## Steg 4: genererte filer mot Digdirs SHACL-regler
	$(PY) -m katalog shacl

alle:       ## Alle stegene, slik CI kjører dem
	$(PY) -m katalog alle

test:       ## Enhetstester
	$(PY) -m pytest -q

vis: bygg   ## Bygg og vis nettsiden på http://localhost:8000
	$(PY) -m http.server 8000 -d _bygg/side

rydd:       ## Slett byggmappen
	rm -rf _bygg

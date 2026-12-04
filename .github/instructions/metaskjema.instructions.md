---
applyTo: "metaskjema/**"
---
# Metaskjemaer

- Metaskjemaene bestemmer hva innholdet kan inneholde. En endring her påvirker alle som bruker rammeverket.
- Hver klasse og egenskap som skal ut i RDF skal ha `class_uri`/`slot_uri` som stemmer med spesifikasjonen i
  `docs/standarder/`. Sjekk spesifikasjonen; ikke gjett URI-er.
- Nye felt i metaskjemaet må også håndteres i `katalog/rdf.py` og `katalog/nettsidedata.py`, og vises i `nettside/app.js`.
- Påkrevde felt (`required: true`) kan gjøre eksisterende innhold ugyldig. Beskriv konsekvensen i pull requesten.
- Endringer i felles regler for informasjonsmodeller gjøres i `informasjonsmodell-profil.yaml` og håndheves i `katalog/kryssjekk.py`.

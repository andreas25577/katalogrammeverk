# Legge til en kontroll i pipelinen

1. Skriv en funksjon i `katalog/kryssjekk.py` som tar `Innhold` og returnerer en liste med `Funn`:

   ```python
   def _definisjon_uten_punktum(innhold: Innhold) -> list[Funn]:
       """Definisjoner skal ikke slutte med punktum (docs/konvensjoner.md)."""
       return [advarsel("definisjon", s["_fil"], f"begrep '{b['id']}': definisjonen slutter med punktum")
               for s in innhold.begrepssamlinger for b in s["begreper"]
               if b["definisjon"]["tekst"]["nb"].rstrip().endswith(".")]
   ```

2. Kall den fra `kryssjekk()` nederst i filen.
3. Velg nivå med omhu: `feil` stopper bygget for alle som bruker rammeverket.
4. Skriv en test i `tester/test_katalog.py` som endrer eksempelinnholdet slik at kontrollen slår til.
5. Kjør `make test` og `make alle`. Eksempelinnholdet skal fortsatt gi 0 feil.
6. Dokumenter regelen i `docs/konvensjoner.md`.

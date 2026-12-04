"""Rydder Markdown fra pandoc og legger på en kildeangivelse. Brukes av hent-eksterne.sh.

Bruk: python3 spesifikasjon_hode.py <repo> "<commit dato>" <inn.md> <ut.md>
"""
import re
import sys
from datetime import date

TITLER = {
    "skos-ap-no-begrep": "SKOS-AP-NO-Begrep – Standard for beskrivelse av begreper",
    "modelldcat-ap-no": "ModellDCAT-AP-NO – Spesifikasjon for beskrivelse av informasjonsmodeller",
    "xkos-ap-no": "XKOS-AP-NO – Spesifikasjon for beskrivelse av klassifikasjoner",
}

repo, commit, inn, ut = sys.argv[1:5]
s = open(inn, encoding="utf-8").read()
s = re.sub(r"\A#\s*\n\s*\*\\\[Figur utelatt\\\]\*\s*\n", "", s)
s = s.replace(" ⧉", "").replace("⧉", "")
s = re.sub(r'<div class="(note|tip|warning|important|caution)">\s*', "> **Merk:** ", s).replace("</div>", "")
s = re.sub(r"\n{3,}", "\n\n", s).lstrip()
hode = f"""# {TITLER[repo]}

> **Kilde:** <https://data.norge.no/specification/{repo}> (Digdir, lisens CC BY 4.0)  
> Konvertert til Markdown fra den offisielle AsciiDoc-kilden i <https://github.com/Informasjonsforvaltning/{repo}> (commit {commit}) {date.today()}.  
> Figurer er utelatt og tabeller forenklet. Ved tvil gjelder den publiserte spesifikasjonen.  
> SHACL-reglene som pipelinen bruker, ligger i `shacl/`.

"""
open(ut, "w", encoding="utf-8").write(hode + s)

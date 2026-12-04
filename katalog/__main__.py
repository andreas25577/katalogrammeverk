"""Kommandolinje: python -m katalog <kommando>

  valider    Steg 1: innholdet mot metaskjemaene, og lint av informasjonsmodellene
  kryssjekk  Steg 2: referanser og modellprofil
  bygg       Steg 3: Turtle-filer, genererte filer fra logiske modeller, katalog.json og nettsiden i _bygg/side/
  shacl      Steg 4: de genererte Turtle-filene mot Digdirs SHACL-regler
  alle       Alle stegene i rekkefølge (det CI kjører)

Avslutter med kode 1 hvis det finnes feil. Advarsler stopper ikke.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

from .funn import Funn, skriv_ut
from .konfig import ROT, last_konfig

BYGG = ROT / "_bygg" / "side"


def _bygg(konfig, innhold) -> None:
    from .nettsidedata import lag_nettsidedata
    from .rdf import begreper_til_rdf, kodeverk_til_rdf, modeller_til_rdf

    if BYGG.exists():
        shutil.rmtree(BYGG)
    shutil.copytree(ROT / "nettside", BYGG, ignore=shutil.ignore_patterns("tema"))
    shutil.copytree(ROT / "nettside" / "tema" / konfig.tema, BYGG / "tema")

    rdf_mappe = BYGG / "rdf"
    rdf_mappe.mkdir()
    begreper_til_rdf(innhold, konfig).serialize(rdf_mappe / "begreper.ttl", format="turtle")
    kodeverk_til_rdf(innhold, konfig).serialize(rdf_mappe / "kodeverk.ttl", format="turtle")
    modeller_til_rdf(innhold, konfig).serialize(rdf_mappe / "informasjonsmodeller.ttl", format="turtle")

    from .generer import generer
    nedlastinger = generer(innhold, konfig, BYGG / "generert")

    data = lag_nettsidedata(innhold, konfig)
    for m in data["modeller"]:
        m["nedlastinger"] = nedlastinger.get(m["name"], [])
    (BYGG / "data").mkdir()
    (BYGG / "data" / "katalog.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")

    _lag_videresendinger(konfig, data)
    (BYGG / ".nojekyll").write_text("")
    print(f"Bygget til {BYGG.relative_to(ROT)}: "
          f"{len(data['begreper'])} begreper, {len(data['kodeverk'])} kodeverk, {len(data['modeller'])} modeller")


def _lag_videresendinger(konfig, data: dict) -> None:
    """Små sider på URI-adressene som sender videre til riktig visning.

    Gjør at URI-ene kan åpnes i nettleser så lenge base_uri peker på GitHub Pages-adressen.
    """
    from urllib.parse import urlparse

    base_sti = urlparse(konfig.base_uri).path.strip("/").split("/")
    # Den siste delen av base_uri (f.eks. "id") blir en mappe i nettstedet.
    id_mappe = base_sti[-1] if base_sti and base_sti[-1] else "id"

    def side(rel: str, rute: str) -> None:
        mappe = BYGG / id_mappe / rel
        mappe.mkdir(parents=True, exist_ok=True)
        opp = "../" * (len(Path(id_mappe, rel).parts))
        mal = f"{opp}#/{rute}"
        (mappe / "index.html").write_text(
            f'<!doctype html><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={mal}">'
            f'<link rel="canonical" href="{mal}"><a href="{mal}">Gå til {rute}</a>', encoding="utf-8")

    for b in data["begreper"]:
        side(f"begrep/{b['id']}", f"begrep/{b['id']}")
    for k in data["kodeverk"]:
        side(f"kodeverk/{k['id']}", f"kodeverk/{k['id']}")
    for m in data["modeller"]:
        side(f"modell/{m['name']}", f"modell/{m['name']}")
        for e in m["elementer"]:
            side(f"modell/{m['name']}/{e['navn']}", f"modell/{m['name']}/{e['navn']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m katalog", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("kommando", choices=["valider", "kryssjekk", "bygg", "shacl", "alle"])
    parser.add_argument("--konfig", type=Path, default=None, help="annen konfig.yaml (brukes i tester)")
    parser.add_argument("--streng", action="store_true", help="la advarsler også gi feilkode")
    args = parser.parse_args(argv)

    konfig = last_konfig(args.konfig)
    funn: list[Funn] = []
    steg = ["valider", "kryssjekk", "bygg", "shacl"] if args.kommando == "alle" else [args.kommando]

    innhold = None
    for s in steg:
        print(f"== {s}")
        if s == "valider":
            from .valider import valider
            funn += valider(konfig)
        else:
            if innhold is None:
                from .innhold import last_innhold
                innhold = last_innhold(konfig)
            if s == "kryssjekk":
                from .kryssjekk import kryssjekk
                funn += kryssjekk(innhold)
            elif s == "bygg":
                if any(f.niva == "feil" for f in funn):
                    print("Hopper over bygg fordi tidligere steg fant feil.")
                    break
                _bygg(konfig, innhold)
            elif s == "shacl":
                from .shacl import kontroller
                funn += kontroller(BYGG / "rdf", konfig)

    antall_feil, antall_adv = skriv_ut(funn)
    print(f"\n{antall_feil} feil, {antall_adv} advarsler")
    if antall_feil or (args.streng and antall_adv):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Leser konfig.yaml og lager URI-er.

All URI-bygging skal gå gjennom funksjonene her, slik at base_uri kan byttes på ett sted.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml

ROT = Path(__file__).resolve().parent.parent


@dataclass
class Konfig:
    rot: Path
    navn: str
    beskrivelse: str
    base_uri: str
    utgiver_navn: str
    utgiver_uri: str
    kontakt_epost: str
    kontakt_navn: str
    innhold: Path
    tema: str
    sprak: str

    # --- URI-er -----------------------------------------------------------
    def uri_begrep(self, begrep_id: str) -> str:
        return f"{self.base_uri}begrep/{begrep_id}"

    def uri_begrepssamling(self, samling_id: str) -> str:
        return f"{self.base_uri}begrepssamling/{samling_id}"

    def uri_kodeverk(self, kodeverk_id: str) -> str:
        return f"{self.base_uri}kodeverk/{kodeverk_id}"

    def uri_kode(self, kodeverk_id: str, kode: str) -> str:
        return f"{self.base_uri}kodeverk/{kodeverk_id}/{kode}"

    def uri_modell(self, modell: str) -> str:
        return f"{self.base_uri}modell/{modell}"

    def uri_element(self, modell: str, element: str) -> str:
        return f"{self.base_uri}modell/{modell}/{element}"

    def uri_egenskap(self, modell: str, element: str, egenskap: str) -> str:
        return f"{self.base_uri}modell/{modell}/{element}/{egenskap}"

    def uri_vokabular(self, term: str) -> str:
        """Egne utvidelser, f.eks. begrepseier."""
        return f"{self.base_uri}vokabular#{term}"


def last_konfig(sti: Path | None = None) -> Konfig:
    sti = sti or ROT / "konfig.yaml"
    data = yaml.safe_load(sti.read_text(encoding="utf-8"))
    k = data["katalog"]
    base = k["base_uri"]
    if not base.endswith("/"):
        raise ValueError("base_uri i konfig.yaml må slutte med /")
    rot = sti.parent
    return Konfig(
        rot=rot,
        navn=k["navn"],
        beskrivelse=k.get("beskrivelse", "").strip(),
        base_uri=base,
        utgiver_navn=k["utgiver"]["navn"],
        utgiver_uri=k["utgiver"]["uri"],
        kontakt_epost=k["kontaktpunkt"]["epost"],
        kontakt_navn=k["kontaktpunkt"].get("navn", k["utgiver"]["navn"]),
        innhold=rot / data.get("innhold", "eksempel"),
        tema=data.get("tema", "smudi"),
        sprak=data.get("sprak", "nb"),
    )

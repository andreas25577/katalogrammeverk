"""Laster innholdsmappen til en enkel, felles struktur som resten av verktøyene bruker.

Begreper og kodeverk leses som YAML-data. Informasjonsmodellene er LinkML-skjemaer
og leses med SchemaView, og gjøres om til elementer og egenskaper etter ModellDCAT-AP-NO.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml
from linkml_runtime.utils.schemaview import SchemaView

from .konfig import ROT, Konfig

PROFIL = yaml.safe_load((ROT / "metaskjema" / "informasjonsmodell-profil.yaml").read_text(encoding="utf-8"))
ENKELTYPER: dict[str, str] = PROFIL["enkeltyper"]


@dataclass
class Innhold:
    begrepssamlinger: list[dict] = field(default_factory=list)
    kodeverk: list[dict] = field(default_factory=list)
    modeller: list[dict] = field(default_factory=list)

    # Oppslag ---------------------------------------------------------------
    def alle_begreper(self) -> list[dict]:
        return [b for s in self.begrepssamlinger for b in s.get("begreper", [])]

    def begrep(self, begrep_id: str) -> dict | None:
        return next((b for b in self.alle_begreper() if b["id"] == begrep_id), None)

    def kodeverk_med_id(self, kodeverk_id: str) -> dict | None:
        return next((k for k in self.kodeverk if k["id"] == kodeverk_id), None)

    def modell(self, navn: str) -> dict | None:
        return next((m for m in self.modeller if m["name"] == navn), None)


def _les_yaml(sti: Path) -> dict:
    data = yaml.safe_load(sti.read_text(encoding="utf-8")) or {}
    data["_fil"] = str(sti.relative_to(ROT)) if sti.is_relative_to(ROT) else str(sti)
    return data


def _ann(element, navn: str) -> str | None:
    """Henter en annotasjon fra et LinkML-element som tekst."""
    anns = getattr(element, "annotations", None)
    if not anns:
        return None
    # SchemaView gir enten dict eller JsonObj, avhengig av hvor elementet kommer fra.
    a = anns.get(navn) if isinstance(anns, dict) else getattr(anns, navn, None)
    if a is None:
        return None
    verdi = getattr(a, "value", a)
    return None if verdi is None else str(verdi)


def _liste(verdi: str | None) -> list[str]:
    if not verdi:
        return []
    return [v.strip() for v in str(verdi).split(",") if v.strip()]


def _les_modell(sti: Path) -> dict:
    sv = SchemaView(str(sti))
    s = sv.schema
    nivaa = _ann(s, "nivaa")
    modell = {
        "_fil": str(sti.relative_to(ROT)) if sti.is_relative_to(ROT) else str(sti),
        "name": s.name,
        "title": s.title or s.name,
        "description": s.description or "",
        "version": s.version,
        "nivaa": nivaa,
        "realiserer": _ann(s, "realiserer"),
        "begreper": _liste(_ann(s, "begrep")),
        "elementer": [],
    }
    enums = sv.all_enums(imports=False)
    klasser = sv.all_classes(imports=False)

    for navn, klasse in klasser.items():
        element = {
            "navn": navn,
            "tittel": klasse.title or navn,
            "beskrivelse": klasse.description or "",
            "type": _ann(klasse, "elementtype") or "objekttype",
            "begrep": _ann(klasse, "begrep"),
            "realiserer": _ann(klasse, "realiserer"),
            "generaliserer": klasse.is_a,
            "egenskaper": [],
        }
        for slot in sv.class_induced_slots(navn):
            # Bare egenskaper som er definert i denne klassen (ikke arvede).
            if slot.name not in (klasse.attributes or {}) and slot.name not in (klasse.slots or []):
                continue
            rng = slot.range or s.default_range or "string"
            egenskap = {
                "navn": slot.name,
                "tittel": slot.title or slot.name,
                "har_tittel": bool(slot.title),
                "beskrivelse": slot.description or "",
                "range": rng,
                "min": 1 if slot.required else 0,
                "max": None if slot.multivalued else 1,
                "begrep": _ann(slot, "begrep"),
                "identifikator": bool(slot.identifier),
                "monster": slot.pattern,
            }
            if rng in klasser:
                egenskap["art"] = "komposisjon" if slot.inlined else "assosiasjon"
                egenskap["mal"] = rng
            elif rng in enums:
                egenskap["art"] = "attributt"
                egenskap["kodeliste"] = rng
                egenskap["kodeverk"] = _ann(enums[rng], "kodeverk")
            else:
                egenskap["art"] = "attributt"
                egenskap["enkeltype"] = rng
            element["egenskaper"].append(egenskap)
        modell["elementer"].append(element)

    for navn, enum in enums.items():
        modell["elementer"].append({
            "navn": navn,
            "tittel": enum.title or navn,
            "beskrivelse": enum.description or "",
            "type": "kodeliste",
            "begrep": _ann(enum, "begrep"),
            "kodeverk": _ann(enum, "kodeverk"),
            "har_egne_verdier": bool(enum.permissible_values),
            "realiserer": None,
            "generaliserer": None,
            "egenskaper": [],
        })
    return modell


def last_innhold(konfig: Konfig) -> Innhold:
    rot = konfig.innhold
    innhold = Innhold()
    for sti in sorted((rot / "begreper").glob("*.yaml")):
        innhold.begrepssamlinger.append(_les_yaml(sti))
    for sti in sorted((rot / "kodeverk").glob("*.yaml")):
        innhold.kodeverk.append(_les_yaml(sti))
    for sti in sorted((rot / "informasjonsmodeller").glob("*.yaml")):
        innhold.modeller.append(_les_modell(sti))
    return innhold


def innholdsfiler(konfig: Konfig) -> dict[str, list[Path]]:
    rot = konfig.innhold
    return {
        "begreper": sorted((rot / "begreper").glob("*.yaml")),
        "kodeverk": sorted((rot / "kodeverk").glob("*.yaml")),
        "informasjonsmodeller": sorted((rot / "informasjonsmodeller").glob("*.yaml")),
    }

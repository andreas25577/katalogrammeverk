"""Steg 1: validerer innholdet mot metaskjemaene.

- Begrepssamlinger valideres mot metaskjema/begrep.yaml (klassen Begrepssamling).
- Kodeverk valideres mot metaskjema/kodeverk.yaml (klassen Kodeverk).
- Informasjonsmodeller er LinkML-skjemaer og lintes med reglene i .linkmllint.yaml.
"""

from __future__ import annotations

from pathlib import Path

import yaml
from linkml.linter.linter import Linter
from linkml.validator import validate

from .funn import Funn, advarsel, feil
from .konfig import ROT, Konfig
from .innhold import innholdsfiler

METASKJEMA = ROT / "metaskjema"


def _rel(sti: Path) -> str:
    return str(sti.relative_to(ROT)) if sti.is_relative_to(ROT) else str(sti)


def _valider_data(sti: Path, skjema: Path, klasse: str) -> list[Funn]:
    try:
        data = yaml.safe_load(sti.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        return [feil("skjema", _rel(sti), f"ugyldig YAML: {e}")]
    rapport = validate(data, str(skjema), klasse)
    return [feil("skjema", _rel(sti), r.message) for r in rapport.results]


def _lint_modell(sti: Path) -> list[Funn]:
    config = yaml.safe_load((ROT / ".linkmllint.yaml").read_text(encoding="utf-8"))
    funn = []
    for p in Linter(config).lint(str(sti), validate_schema=True):
        lag = feil if str(p.level) in ("error", "RuleLevel.error") else advarsel
        funn.append(lag("lint", _rel(sti), f"{p.rule_name}: {p.message}"))
    return funn


def valider(konfig: Konfig) -> list[Funn]:
    filer = innholdsfiler(konfig)
    funn: list[Funn] = []
    for sti in filer["begreper"]:
        funn += _valider_data(sti, METASKJEMA / "begrep.yaml", "Begrepssamling")
    for sti in filer["kodeverk"]:
        funn += _valider_data(sti, METASKJEMA / "kodeverk.yaml", "Kodeverk")
    for sti in filer["informasjonsmodeller"]:
        funn += _lint_modell(sti)
    return funn

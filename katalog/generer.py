"""Steg 3c: genererer filer fra de logiske informasjonsmodellene med LinkML sine generatorer.

For hver logisk modell lages:
  <modell>.linkml.yaml   modellen beriket med verdiene fra kodeverkene
  <modell>.schema.json   JSON Schema, f.eks. for å validere meldinger og API-er
  <modell>.sql           tabeller (PostgreSQL), som utgangspunkt eller for sammenligning med databaser
  <modell>.xlsx          Excel-mal med én fane per klasse og nedtrekkslister for kodelister
  <modell>.shacl.ttl     SHACL-regler for å validere data (ikke katalogen) som RDF

Dette kommer i tillegg til katalogen og publiseres ikke til data.norge (ADR 0010).

Kodelistene i modellene har ingen egne verdier; de hentes fra kodeverket ved bygging.
Uten dette steget ville generatorene sett kodelistene som vanlig tekst.
"""

from __future__ import annotations

import copy
from pathlib import Path

from linkml.generators.excelgen import ExcelGenerator
from linkml.generators.jsonschemagen import JsonSchemaGenerator
from linkml.generators.shaclgen import ShaclGenerator
from linkml.generators.sqltablegen import SQLTableGenerator
from linkml_runtime.dumpers import yaml_dumper
from linkml_runtime.linkml_model.meta import PermissibleValue
from linkml_runtime.utils.schemaview import SchemaView

from .innhold import Innhold, _ann
from .konfig import ROT, Konfig

FILER = {
    "linkml": ("linkml.yaml", "LinkML, med kodeverdier"),
    "json-schema": ("schema.json", "JSON Schema"),
    "sql": ("sql", "SQL-tabeller (PostgreSQL)"),
    "excel": ("xlsx", "Excel-mal"),
    "shacl": ("shacl.ttl", "SHACL for data"),
}


def beriket_skjema(modell: dict, innhold: Innhold, konfig: Konfig):
    """LinkML-skjemaet til modellen, med permissible_values fylt inn fra kodeverkene."""
    sv = SchemaView(str(ROT / modell["_fil"]))
    skjema = copy.deepcopy(sv.schema)
    for navn, enum in (skjema.enums or {}).items():
        kodeverk_id = _ann(enum, "kodeverk")
        kv = innhold.kodeverk_med_id(kodeverk_id) if kodeverk_id else None
        if not kv:
            continue
        enum.permissible_values = {}
        for kode in kv.get("koder", []):
            k = str(kode["kode"])
            enum.permissible_values[k] = PermissibleValue(
                text=k,
                description=(kode.get("tekst") or {}).get("nb"),
                meaning=konfig.uri_kode(kv["id"], k),
            )
        enum.enum_uri = konfig.uri_kodeverk(kv["id"])
    return skjema


def generer(innhold: Innhold, konfig: Konfig, ut: Path) -> dict[str, list[dict]]:
    """Lager filene for alle logiske modeller. Returnerer {modellnavn: [{type, fil, tittel}]}."""
    resultat: dict[str, list[dict]] = {}
    for modell in innhold.modeller:
        if modell["nivaa"] != "logisk" or not modell.get("_fil"):
            continue
        navn = modell["name"]
        mappe = ut / navn
        mappe.mkdir(parents=True, exist_ok=True)
        skjema = beriket_skjema(modell, innhold, konfig)
        sti = mappe / f"{navn}.linkml.yaml"
        yaml_dumper.dump(skjema, str(sti))

        # Rotobjekttypen blir toppnivået i JSON Schema; uten den valideres bare delene under $defs.
        rot = next((e["navn"] for e in modell["elementer"] if e["type"] == "rotobjekttype"), None)
        (mappe / f"{navn}.schema.json").write_text(
            JsonSchemaGenerator(str(sti), mergeimports=True, top_class=rot).serialize(), encoding="utf-8")
        (mappe / f"{navn}.sql").write_text(
            SQLTableGenerator(str(sti), dialect="postgresql").generate_ddl(), encoding="utf-8")
        ExcelGenerator(str(sti), output=str(mappe / f"{navn}.xlsx")).serialize()
        (mappe / f"{navn}.shacl.ttl").write_text(ShaclGenerator(str(sti)).serialize(), encoding="utf-8")

        resultat[navn] = [
            {"type": t, "fil": f"generert/{navn}/{navn}.{endelse}", "tittel": tittel}
            for t, (endelse, tittel) in FILER.items()
        ]
    return resultat

"""Tester for katalogrammeverket. Kjør med `make test` eller `python -m pytest`.

Hver kontroll i kryssjekk.py bør ha minst én test som viser at den slår til.
"""

from __future__ import annotations

import copy
import shutil
from pathlib import Path

import pytest
import yaml

from katalog.__main__ import main
from katalog.innhold import last_innhold
from katalog.konfig import ROT, last_konfig
from katalog.kryssjekk import kryssjekk
from katalog.rdf import begreper_til_rdf


@pytest.fixture(scope="module")
def konfig():
    return last_konfig()


@pytest.fixture(scope="module")
def innhold(konfig):
    return last_innhold(konfig)


def _feil(funn, tekst):
    return [f for f in funn if f.niva == "feil" and tekst in f.melding]


def test_eksempelet_er_gyldig_hele_veien():
    """Hele pipelinen, inkludert SHACL, skal gå uten feil på eksempelinnholdet."""
    assert main(["alle"]) == 0


def test_kryssjekk_finner_ukjent_begrep(innhold):
    i = copy.deepcopy(innhold)
    i.begrepssamlinger[0]["begreper"][1]["overordnet"] = ["finnes-ikke"]
    assert _feil(kryssjekk(i), "overordnet 'finnes-ikke' finnes ikke")


def test_kryssjekk_finner_duplikat_id(innhold):
    i = copy.deepcopy(innhold)
    i.begrepssamlinger[0]["begreper"].append(copy.deepcopy(i.begrepssamlinger[0]["begreper"][0]))
    assert _feil(kryssjekk(i), "finnes 2 ganger")


def test_kryssjekk_krever_realiserer_i_logisk_modell(innhold):
    i = copy.deepcopy(innhold)
    logisk = next(m for m in i.modeller if m["nivaa"] == "logisk")
    logisk["realiserer"] = None
    assert _feil(kryssjekk(i), "mangler annotasjonen realiserer")


def test_kryssjekk_finner_ukjent_kodeverk(innhold):
    i = copy.deepcopy(innhold)
    logisk = next(m for m in i.modeller if m["nivaa"] == "logisk")
    kodeliste = next(e for e in logisk["elementer"] if e["type"] == "kodeliste")
    kodeliste["kodeverk"] = "finnes-ikke"
    assert _feil(kryssjekk(i), "kodeverk 'finnes-ikke' finnes ikke")


def test_overordnet_bare_i_klassifikasjon(innhold):
    i = copy.deepcopy(innhold)
    kodeliste = next(k for k in i.kodeverk if k["type"] == "kodeliste")
    kodeliste["koder"][1]["overordnet"] = kodeliste["koder"][0]["kode"]
    assert _feil(kryssjekk(i), "er ikke en klassifikasjon")


def test_uri_kommer_fra_konfig(innhold, konfig):
    """Bytte av base_uri skal slå gjennom overalt (se ADR 0004)."""
    k = copy.deepcopy(konfig)
    k.base_uri = "https://eksempel.test/ny/"
    ttl = begreper_til_rdf(innhold, k).serialize(format="turtle")
    assert "https://eksempel.test/ny/begrep/person" in ttl
    assert konfig.base_uri not in ttl


def test_metaskjema_avviser_manglende_nynorsk(tmp_path):
    """SKOS-AP-NO krever anbefalt term på både nb og nn; det skal fanges allerede i steg 1."""
    from katalog.valider import _valider_data

    data = yaml.safe_load((ROT / "eksempel/begreper/fiskekort.yaml").read_text(encoding="utf-8"))
    del data["begreper"][0]["anbefalt_term"]["nn"]
    sti = tmp_path / "feil.yaml"
    sti.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")
    funn = _valider_data(sti, ROT / "metaskjema/begrep.yaml", "Begrepssamling")
    assert any("nn" in f.melding for f in funn)


def test_relasjon_uten_verb_gir_advarsel(innhold):
    i = copy.deepcopy(innhold)
    konseptuell = next(m for m in i.modeller if m["nivaa"] == "konseptuell")
    relasjon = next(eg for e in konseptuell["elementer"] for eg in e["egenskaper"] if eg.get("mal"))
    relasjon["har_tittel"] = False
    funn = kryssjekk(i)
    assert any(f.niva == "advarsel" and f.kontroll == "relasjonsnavn" for f in funn)
    assert not any(f.kontroll == "relasjonsnavn" for f in kryssjekk(innhold))


def test_modellniva_som_dct_type(innhold, konfig):
    """ModellDCAT-AP-NO: abstraksjonsnivået oppgis med dct:type fra vokabularet Informasjonsmodelltype."""
    from katalog.rdf import modeller_til_rdf

    ttl = modeller_til_rdf(innhold, konfig).serialize(format="turtle")
    assert "information-model-type#conceptual-model" in ttl
    assert "information-model-type#logical-model" in ttl


def test_begrepseier_publiseres_ikke(innhold, konfig):
    """ADR 0009: bare egenskaper fra SKOS-AP-NO i Turtle; begrepseier vises bare på nettsiden."""
    ttl = begreper_til_rdf(innhold, konfig).serialize(format="turtle")
    assert "begrepseier" not in ttl
    assert "Seksjon for fiskekort" not in ttl


def test_assosiativ_relasjon_med_rolle(innhold, konfig):
    ttl = begreper_til_rdf(innhold, konfig).serialize(format="turtle")
    assert "AssociativeConceptRelation" in ttl
    assert '"leverer"@nb' in ttl


def test_generert_json_schema_bruker_kodeverket(innhold, konfig, tmp_path):
    """Kodelistene fylles fra kodeverket, og rotobjekttypen blir toppnivået (ADR 0010)."""
    import json

    from jsonschema import ValidationError, validate

    from katalog.generer import generer

    filer = generer(innhold, konfig, tmp_path)
    assert {f["type"] for f in filer["fiskekort-logisk"]} == {"linkml", "json-schema", "sql", "excel", "shacl"}
    skjema = json.loads((tmp_path / "fiskekort-logisk" / "fiskekort-logisk.schema.json").read_text(encoding="utf-8"))
    assert skjema["$defs"]["Korttype"]["enum"] == ["D", "U", "S"]
    soknad = {"soknadsdato": "2026-05-01", "soker": {"navn": "Kari", "fodselsdato": "1990-01-01"}, "onsket_korttype": "S"}
    validate(soknad, skjema)
    with pytest.raises(ValidationError):
        validate({**soknad, "onsket_korttype": "X"}, skjema)
    sql = (tmp_path / "fiskekort-logisk" / "fiskekort-logisk.sql").read_text(encoding="utf-8")
    assert "CREATE TYPE \"Korttype\" AS ENUM ('D', 'U', 'S')" in sql

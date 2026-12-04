"""Steg 3b: lager katalog.json som nettsiden leser.

Nettsiden gjør ingen egen tolkning av YAML eller LinkML; alt den trenger ligger her.
Relasjonene er en flat liste med kanter (fra, til, type). Nettsiden bruker dem både
fremover (lenker) og bakover («brukes i»).
"""

from __future__ import annotations

from datetime import datetime, timezone

from .innhold import Innhold
from .konfig import Konfig


def _kant(fra: str, til: str, typ: str) -> dict:
    return {"fra": fra, "til": til, "type": typ}


def lag_nettsidedata(innhold: Innhold, konfig: Konfig) -> dict:
    kanter: list[dict] = []

    samlinger, begreper = [], []
    for s in innhold.begrepssamlinger:
        samlinger.append({"id": s["id"], "tittel": s.get("tittel"), "beskrivelse": s.get("beskrivelse")})
        for b in s.get("begreper", []):
            definisjon = b.get("definisjon") or {}
            begreper.append({
                "id": b["id"],
                "uri": konfig.uri_begrep(b["id"]),
                "samling": s["id"],
                "anbefalt_term": b.get("anbefalt_term"),
                "tillatt_term": b.get("tillatt_term"),
                "fraraadet_term": b.get("fraraadet_term"),
                "definisjon": definisjon.get("tekst"),
                "forhold_til_kilde": definisjon.get("forhold_til_kilde"),
                "kilde": definisjon.get("kilde"),
                "merknad": b.get("merknad"),
                "eksempel": b.get("eksempel"),
                "fagomraade": b.get("fagomraade"),
                "status": b.get("status"),
                "begrepseier": b.get("begrepseier"),
                "gyldig_fra": str(b["gyldig_fra"]) if b.get("gyldig_fra") else None,
                "gyldig_til": str(b["gyldig_til"]) if b.get("gyldig_til") else None,
            })
            for rel in b.get("assosiativ") or []:
                kanter.append({**_kant(f"begrep:{b['id']}", f"begrep:{rel['til']}", "assosiativ"),
                               "rolle": (rel.get("rolle") or {}).get("nb", "")})
            for felt, typ in (("overordnet", "overordnet"), ("del_av", "del av"), ("relatert", "relatert"), ("erstatter", "erstatter")):
                for ref in b.get(felt) or []:
                    kanter.append(_kant(f"begrep:{b['id']}", f"begrep:{ref}", typ))

    kodeverk = []
    for k in innhold.kodeverk:
        koder = []
        for c in k.get("koder", []):
            kode = str(c["kode"])
            koder.append({
                "kode": kode,
                "tekst": c.get("tekst"),
                "begrep": c.get("begrep"),
                "overordnet": str(c["overordnet"]) if c.get("overordnet") is not None else None,
                "merknad": c.get("merknad"),
            })
            if c.get("begrep"):
                kanter.append(_kant(f"kode:{k['id']}/{kode}", f"begrep:{c['begrep']}", "representerer"))
        kodeverk.append({
            "id": k["id"],
            "uri": konfig.uri_kodeverk(k["id"]),
            "type": k["type"],
            "tittel": k.get("tittel"),
            "beskrivelse": k.get("beskrivelse"),
            "dekker_begrep": k.get("dekker_begrep"),
            "versjon": k.get("versjon"),
            "koder": koder,
        })
        if k.get("dekker_begrep"):
            kanter.append(_kant(f"kodeverk:{k['id']}", f"begrep:{k['dekker_begrep']}", "dekker"))

    modeller = []
    for m in innhold.modeller:
        mn = m["name"]
        for ref in m["begreper"]:
            kanter.append(_kant(f"modell:{mn}", f"begrep:{ref}", "omhandler"))
        if m.get("realiserer"):
            kanter.append(_kant(f"modell:{mn}", f"modell:{m['realiserer']}", "realiserer"))
        elementer = []
        for e in m["elementer"]:
            en = f"element:{mn}/{e['navn']}"
            if e.get("begrep"):
                kanter.append(_kant(en, f"begrep:{e['begrep']}", "representerer"))
            if e.get("kodeverk"):
                kanter.append(_kant(en, f"kodeverk:{e['kodeverk']}", "henter verdier fra"))
            if e.get("realiserer") and m.get("realiserer"):
                kanter.append(_kant(en, f"element:{m['realiserer']}/{e['realiserer']}", "realiserer"))
            if e.get("generaliserer"):
                kanter.append(_kant(en, f"element:{mn}/{e['generaliserer']}", "spesialiserer"))
            for eg in e["egenskaper"]:
                egn = f"egenskap:{mn}/{e['navn']}/{eg['navn']}"
                if eg.get("begrep"):
                    kanter.append(_kant(egn, f"begrep:{eg['begrep']}", "representerer"))
                if eg.get("mal"):
                    kanter.append(_kant(en, f"element:{mn}/{eg['mal']}", eg["art"]))
                if eg.get("kodeliste"):
                    kanter.append(_kant(egn, f"element:{mn}/{eg['kodeliste']}", "har verdier fra"))
            elementer.append({**e, "uri": konfig.uri_element(mn, e["navn"])})
        modeller.append({
            "name": mn,
            "uri": konfig.uri_modell(mn),
            "title": m["title"],
            "description": m["description"],
            "version": m.get("version"),
            "nivaa": m["nivaa"],
            "realiserer": m.get("realiserer"),
            "begreper": m["begreper"],
            "elementer": elementer,
        })

    return {
        "katalog": {
            "navn": konfig.navn,
            "beskrivelse": konfig.beskrivelse,
            "base_uri": konfig.base_uri,
            "utgiver": konfig.utgiver_navn,
            "sprak": konfig.sprak,
            "bygget": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        },
        "samlinger": samlinger,
        "begreper": begreper,
        "kodeverk": kodeverk,
        "modeller": modeller,
        "relasjoner": kanter,
    }

"""Steg 2: kontrollerer at innholdet henger sammen.

Dette er reglene som LinkML-validering alene ikke fanger:
- id-er er unike på tvers av filer
- alle referanser (begrep, kodeverk, overordnet, realiserer) peker på noe som finnes
- informasjonsmodellene følger profilen i metaskjema/informasjonsmodell-profil.yaml

Nye kontroller legges til som egne funksjoner og kalles fra kryssjekk().
"""

from __future__ import annotations

from collections import Counter

from .funn import Funn, advarsel, feil
from .innhold import PROFIL, Innhold


def _unike_id(innhold: Innhold) -> list[Funn]:
    funn = []
    teller = Counter(b["id"] for b in innhold.alle_begreper())
    for begrep_id, n in teller.items():
        if n > 1:
            funn.append(feil("unik-id", "begreper/", f"begrep-id '{begrep_id}' finnes {n} ganger"))
    for navn, n in Counter(k["id"] for k in innhold.kodeverk).items():
        if n > 1:
            funn.append(feil("unik-id", "kodeverk/", f"kodeverk-id '{navn}' finnes {n} ganger"))
    for navn, n in Counter(m["name"] for m in innhold.modeller).items():
        if n > 1:
            funn.append(feil("unik-id", "informasjonsmodeller/", f"modellnavn '{navn}' finnes {n} ganger"))
    for k in innhold.kodeverk:
        for kode, n in Counter(str(c["kode"]) for c in k.get("koder", [])).items():
            if n > 1:
                funn.append(feil("unik-id", k["_fil"], f"koden '{kode}' finnes {n} ganger"))
    return funn


def _begrepsreferanser(innhold: Innhold) -> list[Funn]:
    funn = []
    ider = {b["id"] for b in innhold.alle_begreper()}
    for samling in innhold.begrepssamlinger:
        for b in samling.get("begreper", []):
            for felt in ("overordnet", "del_av", "relatert", "erstatter"):
                for ref in b.get(felt) or []:
                    if ref not in ider:
                        funn.append(feil("referanse", samling["_fil"], f"begrep '{b['id']}': {felt} '{ref}' finnes ikke"))
                    if ref == b["id"]:
                        funn.append(feil("referanse", samling["_fil"], f"begrep '{b['id']}' peker på seg selv i {felt}"))
            for rel in b.get("assosiativ") or []:
                if rel["til"] not in ider:
                    funn.append(feil("referanse", samling["_fil"], f"begrep '{b['id']}': assosiativ relasjon til '{rel['til']}', som ikke finnes"))
    return funn


def _kodeverksreferanser(innhold: Innhold) -> list[Funn]:
    funn = []
    ider = {b["id"] for b in innhold.alle_begreper()}
    for k in innhold.kodeverk:
        fil = k["_fil"]
        if k.get("dekker_begrep") and k["dekker_begrep"] not in ider:
            funn.append(feil("referanse", fil, f"dekker_begrep '{k['dekker_begrep']}' finnes ikke"))
        koder = {str(c["kode"]) for c in k.get("koder", [])}
        for c in k.get("koder", []):
            if c.get("begrep") and c["begrep"] not in ider:
                funn.append(feil("referanse", fil, f"kode '{c['kode']}': begrep '{c['begrep']}' finnes ikke"))
            if not c.get("begrep"):
                funn.append(advarsel("kobling", fil, f"kode '{c['kode']}' peker ikke på et begrep"))
            if c.get("overordnet") is not None:
                if k["type"] != "klassifikasjon":
                    funn.append(feil("kodeverk", fil, f"kode '{c['kode']}' har overordnet, men kodeverket er ikke en klassifikasjon"))
                elif str(c["overordnet"]) not in koder:
                    funn.append(feil("referanse", fil, f"kode '{c['kode']}': overordnet '{c['overordnet']}' finnes ikke"))
    return funn


def _modellprofil(innhold: Innhold) -> list[Funn]:
    funn = []
    begreper = {b["id"] for b in innhold.alle_begreper()}
    kodeverk = {k["id"] for k in innhold.kodeverk}
    nivaaer = PROFIL["modell"]["annotasjoner"]["nivaa"]["verdier"]
    elementtyper = PROFIL["klasse"]["annotasjoner"]["elementtype"]["verdier"]

    for m in innhold.modeller:
        fil = m["_fil"]
        if m["nivaa"] not in nivaaer:
            funn.append(feil("modellprofil", fil, f"annotasjonen nivaa må være en av {nivaaer}, fant '{m['nivaa']}'"))
        for ref in m["begreper"]:
            if ref not in begreper:
                funn.append(feil("referanse", fil, f"modellens begrep '{ref}' finnes ikke"))

        konseptuell = None
        if m["nivaa"] == "logisk":
            if not m["realiserer"]:
                funn.append(feil("modellprofil", fil, "logisk modell mangler annotasjonen realiserer"))
            else:
                konseptuell = innhold.modell(m["realiserer"])
                if konseptuell is None:
                    funn.append(feil("referanse", fil, f"realiserer '{m['realiserer']}', men modellen finnes ikke"))
                elif konseptuell["nivaa"] != "konseptuell":
                    funn.append(feil("modellprofil", fil, f"realiserer '{m['realiserer']}', som ikke er en konseptuell modell"))

        for e in m["elementer"]:
            hvor = f"{e['type']} '{e['navn']}'"
            if e["type"] == "kodeliste":
                if not e.get("kodeverk"):
                    funn.append(feil("modellprofil", fil, f"{hvor} mangler annotasjonen kodeverk"))
                elif e["kodeverk"] not in kodeverk:
                    funn.append(feil("referanse", fil, f"{hvor}: kodeverk '{e['kodeverk']}' finnes ikke"))
                if e.get("har_egne_verdier"):
                    funn.append(feil("modellprofil", fil, f"{hvor} skal ikke ha egne permissible_values; verdiene hentes fra kodeverket"))
                continue

            if e["type"] not in elementtyper:
                funn.append(feil("modellprofil", fil, f"{hvor}: elementtype må være en av {elementtyper}"))
            if not e["begrep"]:
                funn.append(feil("modellprofil", fil, f"{hvor} mangler annotasjonen begrep"))
            elif e["begrep"] not in begreper:
                funn.append(feil("referanse", fil, f"{hvor}: begrep '{e['begrep']}' finnes ikke"))

            if e["realiserer"]:
                if m["nivaa"] != "logisk":
                    funn.append(feil("modellprofil", fil, f"{hvor}: bare logiske modeller kan ha realiserer"))
                elif konseptuell and not any(k["navn"] == e["realiserer"] for k in konseptuell["elementer"]):
                    funn.append(feil("referanse", fil, f"{hvor}: realiserer '{e['realiserer']}', som ikke finnes i {konseptuell['name']}"))

            for eg in e["egenskaper"]:
                hvor_eg = f"{hvor}, egenskap '{eg['navn']}'"
                if eg.get("begrep") and eg["begrep"] not in begreper:
                    funn.append(feil("referanse", fil, f"{hvor_eg}: begrep '{eg['begrep']}' finnes ikke"))
                if m["nivaa"] == "logisk" and eg["art"] == "attributt" and not eg.get("begrep"):
                    funn.append(advarsel("kobling", fil, f"{hvor_eg} peker ikke på et begrep"))
                if m["nivaa"] == "konseptuell" and eg.get("mal") and not eg.get("har_tittel"):
                    funn.append(advarsel("relasjonsnavn", fil, f"{hvor_eg}: relasjonen bør ha title med et verb, f.eks. «leverer»"))
                if eg.get("enkeltype") and eg["enkeltype"] not in PROFIL["enkeltyper"]:
                    funn.append(feil("modellprofil", fil, f"{hvor_eg}: typen '{eg['enkeltype']}' er ikke i listen over enkeltyper i profilen"))
    return funn


def _ubrukte_begreper(innhold: Innhold) -> list[Funn]:
    """Begreper som ingenting peker på. Bare til informasjon."""
    brukt = set()
    for b in innhold.alle_begreper():
        for felt in ("overordnet", "del_av", "relatert"):
            brukt.update(b.get(felt) or [])
        brukt.update(r["til"] for r in b.get("assosiativ") or [])
    for k in innhold.kodeverk:
        brukt.add(k.get("dekker_begrep"))
        brukt.update(c.get("begrep") for c in k.get("koder", []))
    for m in innhold.modeller:
        brukt.update(m["begreper"])
        for e in m["elementer"]:
            brukt.add(e.get("begrep"))
            brukt.update(eg.get("begrep") for eg in e["egenskaper"])
    return [
        advarsel("ubrukt", s["_fil"], f"begrep '{b['id']}' brukes ikke av noe annet i katalogen")
        for s in innhold.begrepssamlinger
        for b in s.get("begreper", [])
        if b["id"] not in brukt
    ]


def kryssjekk(innhold: Innhold) -> list[Funn]:
    return (
        _unike_id(innhold)
        + _begrepsreferanser(innhold)
        + _kodeverksreferanser(innhold)
        + _modellprofil(innhold)
        + _ubrukte_begreper(innhold)
    )

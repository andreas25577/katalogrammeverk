"""Steg 3a: genererer RDF (Turtle) etter Digdirs spesifikasjoner.

- begreper  -> SKOS-AP-NO-Begrep v2
- kodeverk  -> XKOS-AP-NO
- modeller  -> ModellDCAT-AP-NO

Hver funksjon returnerer en rdflib.Graph. URI-er lages bare via Konfig (konfig.py).
Ved endringer: kjør `python -m katalog shacl` for å kontrollere mot Digdirs SHACL-regler.
"""

from __future__ import annotations

from rdflib import BNode, Graph, Literal, Namespace, URIRef
from rdflib.namespace import DCAT, DCTERMS as DCT, FOAF, OWL, RDF, RDFS, SKOS, XSD

from .innhold import ENKELTYPER, Innhold
from .konfig import Konfig

EUVOC = Namespace("http://publications.europa.eu/ontology/euvoc#")
SKOSNO = Namespace("https://data.norge.no/vocabulary/skosno#")
XKOS = Namespace("http://rdf-vocabulary.ddialliance.org/xkos#")
MODELLDCATNO = Namespace("https://data.norge.no/vocabulary/modelldcatno#")
VCARD = Namespace("http://www.w3.org/2006/vcard/ns#")
UNESKOS = Namespace("http://purl.org/umu/uneskos#")
ORG = Namespace("http://www.w3.org/ns/org#")
# xsd:minOccurs/maxOccurs brukes av ModellDCAT-AP-NO, men finnes ikke i rdflibs XSD-navnerom.
XSD_MIN = URIRef(str(XSD) + "minOccurs")
XSD_MAX = URIRef(str(XSD) + "maxOccurs")

STATUS = {
    "kandidat": "CANDIDATE",
    "gjeldende": "CURRENT",
    "foreldet": "DEPRECATED",
    "tilbaketrukket": "RETIRED",
}
FORHOLD_TIL_KILDE = {
    "egendefinert": "self-composed",
    "basert_paa_kilde": "derived-from-source",
    "sitat_fra_kilde": "direct-from-source",
}
MODELLTYPE = {"konseptuell": "conceptual-model", "logisk": "logical-model"}
ELEMENTKLASSE = {
    "objekttype": MODELLDCATNO.ObjectType,
    "rotobjekttype": MODELLDCATNO.RootObjectType,
    "datatype": MODELLDCATNO.DataType,
    "kodeliste": MODELLDCATNO.CodeList,
}


def _ny_graf(konfig: Konfig) -> Graph:
    g = Graph()
    for prefiks, ns in {
        "dct": DCT, "dcat": DCAT, "skos": SKOS, "skosno": SKOSNO, "euvoc": EUVOC, "xkos": XKOS,
        "modelldcatno": MODELLDCATNO, "vcard": VCARD, "xsd": XSD, "owl": OWL, "rdfs": RDFS, "uneskos": UNESKOS,
    }.items():
        g.bind(prefiks, ns)
    g.bind("foaf", FOAF)
    utgiver = URIRef(konfig.utgiver_uri)
    g.add((utgiver, RDF.type, FOAF.Agent))
    g.add((utgiver, RDF.type, ORG.Organization))
    g.add((utgiver, FOAF.name, Literal(konfig.utgiver_navn, lang="nb")))
    return g


def _tekst(g: Graph, s, p, tekst: dict | None) -> None:
    for sprak, verdi in (tekst or {}).items():
        if isinstance(verdi, list):
            for v in verdi:
                g.add((s, p, Literal(v, lang=sprak)))
        elif verdi:
            g.add((s, p, Literal(verdi, lang=sprak)))


def _felles(g: Graph, konfig: Konfig, s: URIRef) -> None:
    """Identifikator, utgiver og kontaktpunkt, som alle tre spesifikasjonene krever."""
    g.add((s, DCT.identifier, Literal(str(s), datatype=XSD.anyURI)))
    g.add((s, DCT.publisher, URIRef(konfig.utgiver_uri)))
    kp = BNode()
    g.add((s, DCAT.contactPoint, kp))
    g.add((kp, RDF.type, VCARD.Organization))
    g.add((kp, VCARD.fn, Literal(konfig.kontakt_navn, lang="nb")))
    g.add((kp, VCARD.hasEmail, URIRef(f"mailto:{konfig.kontakt_epost}")))


# --- SKOS-AP-NO-Begrep ---------------------------------------------------------

def begreper_til_rdf(innhold: Innhold, konfig: Konfig) -> Graph:
    g = _ny_graf(konfig)
    for samling in innhold.begrepssamlinger:
        s = URIRef(konfig.uri_begrepssamling(samling["id"]))
        g.add((s, RDF.type, SKOS.Collection))
        _felles(g, konfig, s)
        _tekst(g, s, DCT.title, samling.get("tittel"))
        _tekst(g, s, DCT.description, samling.get("beskrivelse"))
        for b in samling.get("begreper", []):
            c = URIRef(konfig.uri_begrep(b["id"]))
            g.add((s, SKOS.member, c))
            g.add((c, UNESKOS.memberOf, s))
            g.add((c, RDF.type, SKOS.Concept))
            _felles(g, konfig, c)
            _tekst(g, c, SKOS.prefLabel, b.get("anbefalt_term"))
            _tekst(g, c, SKOS.altLabel, b.get("tillatt_term"))
            _tekst(g, c, SKOS.hiddenLabel, b.get("fraraadet_term"))
            _tekst(g, c, SKOS.scopeNote, b.get("merknad"))
            _tekst(g, c, SKOS.example, b.get("eksempel"))
            for fag in b.get("fagomraade") or []:
                g.add((c, DCT.subject, Literal(fag, lang="nb")))

            definisjon = b.get("definisjon") or {}
            _tekst(g, c, SKOS.definition, definisjon.get("tekst"))
            if definisjon.get("forhold_til_kilde") or definisjon.get("kilde"):
                d = BNode()
                g.add((c, EUVOC.xlDefinition, d))
                g.add((d, RDF.type, EUVOC.XlNote))
                _tekst(g, d, RDF.value, definisjon.get("tekst"))
                if definisjon.get("forhold_til_kilde"):
                    g.add((d, SKOSNO.relationshipWithSource, URIRef(
                        "https://data.norge.no/vocabulary/relationship-with-source-type#"
                        + FORHOLD_TIL_KILDE[definisjon["forhold_til_kilde"]])))
                for kilde in definisjon.get("kilde") or []:
                    obj = URIRef(kilde) if str(kilde).startswith("http") else Literal(kilde, lang="nb")
                    g.add((d, DCT.source, obj))

            if b.get("status"):
                status = URIRef("http://publications.europa.eu/resource/authority/concept-status/" + STATUS[b["status"]])
                g.add((c, EUVOC.status, status))
            # begrepseier er ikke med i SKOS-AP-NO og publiseres ikke (ADR 0009).
            if b.get("gyldig_fra"):
                g.add((c, EUVOC.startDate, Literal(str(b["gyldig_fra"]), datatype=XSD.date)))
            if b.get("gyldig_til"):
                g.add((c, EUVOC.endDate, Literal(str(b["gyldig_til"]), datatype=XSD.date)))

            for ref in b.get("overordnet") or []:
                rel = BNode()
                g.add((c, SKOSNO.hasGenericConceptRelation, rel))
                g.add((rel, RDF.type, SKOSNO.GenericConceptRelation))
                g.add((rel, SKOSNO.hasGenericConcept, URIRef(konfig.uri_begrep(ref))))
            for ref in b.get("del_av") or []:
                rel = BNode()
                g.add((c, SKOSNO.hasPartitiveConceptRelation, rel))
                g.add((rel, RDF.type, SKOSNO.PartitiveConceptRelation))
                g.add((rel, SKOSNO.hasComprehensiveConcept, URIRef(konfig.uri_begrep(ref))))
            for rel in b.get("assosiativ") or []:
                r = BNode()
                g.add((c, SKOSNO.isFromConceptIn, r))
                g.add((r, RDF.type, SKOSNO.AssociativeConceptRelation))
                g.add((r, SKOSNO.hasToConcept, URIRef(konfig.uri_begrep(rel["til"]))))
                _tekst(g, r, SKOSNO.relationRole, rel.get("rolle"))
            for ref in b.get("relatert") or []:
                g.add((c, SKOS.related, URIRef(konfig.uri_begrep(ref))))
            for ref in b.get("erstatter") or []:
                g.add((c, DCT.replaces, URIRef(konfig.uri_begrep(ref))))
    return g


# --- XKOS-AP-NO -----------------------------------------------------------------

def _dybde(koder: list[dict]) -> int:
    foreldre = {str(c["kode"]): (str(c["overordnet"]) if c.get("overordnet") is not None else None) for c in koder}
    dybde = 1
    for kode in foreldre:
        n, k = 1, foreldre[kode]
        while k is not None and n < 50:
            n, k = n + 1, foreldre.get(k)
        dybde = max(dybde, n)
    return dybde


def kodeverk_til_rdf(innhold: Innhold, konfig: Konfig) -> Graph:
    g = _ny_graf(konfig)
    for k in innhold.kodeverk:
        s = URIRef(konfig.uri_kodeverk(k["id"]))
        g.add((s, RDF.type, SKOS.ConceptScheme))
        _felles(g, konfig, s)
        _tekst(g, s, DCT.title, k.get("tittel"))
        _tekst(g, s, DCT.description, k.get("beskrivelse"))
        koder = k.get("koder", [])
        g.add((s, XKOS.numberOfLevels, Literal(_dybde(koder), datatype=XSD.positiveInteger)))
        if k.get("dekker_begrep"):
            g.add((s, XKOS.covers, URIRef(konfig.uri_begrep(k["dekker_begrep"]))))
        if k.get("versjon"):
            g.add((s, OWL.versionInfo, Literal(str(k["versjon"]))))
        for c in koder:
            kode = str(c["kode"])
            u = URIRef(konfig.uri_kode(k["id"], kode))
            g.add((u, RDF.type, SKOS.Concept))
            g.add((u, SKOS.inScheme, s))
            g.add((u, SKOS.notation, Literal(kode)))
            _tekst(g, u, SKOS.prefLabel, c.get("tekst"))
            _tekst(g, u, SKOS.scopeNote, c.get("merknad"))
            if c.get("begrep"):
                g.add((u, DCT.subject, URIRef(konfig.uri_begrep(c["begrep"]))))
            if c.get("overordnet") is not None:
                forelder = URIRef(konfig.uri_kode(k["id"], str(c["overordnet"])))
                g.add((u, SKOS.broader, forelder))
                g.add((forelder, SKOS.narrower, u))
            else:
                g.add((s, SKOS.hasTopConcept, u))
                g.add((u, SKOS.topConceptOf, s))
    return g


# --- ModellDCAT-AP-NO -----------------------------------------------------------

def modeller_til_rdf(innhold: Innhold, konfig: Konfig) -> Graph:
    g = _ny_graf(konfig)
    for m in innhold.modeller:
        mu = URIRef(konfig.uri_modell(m["name"]))
        g.add((mu, RDF.type, MODELLDCATNO.InformationModel))
        _felles(g, konfig, mu)
        g.add((mu, DCT.title, Literal(m["title"], lang="nb")))
        if m["description"]:
            g.add((mu, DCT.description, Literal(m["description"], lang="nb")))
        g.add((mu, MODELLDCATNO.informationModelIdentifier, Literal(m["name"])))
        if m.get("version"):
            g.add((mu, OWL.versionInfo, Literal(str(m["version"]))))
        if m.get("nivaa") in MODELLTYPE:
            # Abstraksjonsnivå med Digdirs vokabular Informasjonsmodelltype (ModellDCAT-AP-NO, dct:type).
            g.add((mu, DCT.type, URIRef("https://data.norge.no/vocabulary/information-model-type#" + MODELLTYPE[m["nivaa"]])))
        for ref in m["begreper"]:
            g.add((mu, DCT.subject, URIRef(konfig.uri_begrep(ref))))

        enkeltyper_brukt: set[str] = set()
        for e in m["elementer"]:
            eu = URIRef(konfig.uri_element(m["name"], e["navn"]))
            g.add((mu, MODELLDCATNO.containsModelElement, eu))
            g.add((eu, RDF.type, ELEMENTKLASSE[e["type"]]))
            g.add((eu, DCT.identifier, Literal(str(eu), datatype=XSD.anyURI)))
            g.add((eu, DCT.title, Literal(e["tittel"], lang="nb")))
            if e["beskrivelse"]:
                g.add((eu, DCT.description, Literal(e["beskrivelse"], lang="nb")))
            if e.get("begrep"):
                g.add((eu, DCT.subject, URIRef(konfig.uri_begrep(e["begrep"]))))

            if e["type"] == "kodeliste":
                _kodeliste(g, konfig, innhold, eu, e)
                continue

            if e.get("realiserer") and m.get("realiserer"):
                p = BNode()
                g.add((eu, MODELLDCATNO.hasProperty, p))
                g.add((p, RDF.type, MODELLDCATNO.Realization))
                g.add((p, MODELLDCATNO.hasSupplier, URIRef(konfig.uri_element(m["realiserer"], e["realiserer"]))))
            if e.get("generaliserer"):
                p = BNode()
                g.add((eu, MODELLDCATNO.hasProperty, p))
                g.add((p, RDF.type, MODELLDCATNO.Specialization))
                g.add((p, MODELLDCATNO.hasGeneralConcept, URIRef(konfig.uri_element(m["name"], e["generaliserer"]))))

            for eg in e["egenskaper"]:
                pu = URIRef(konfig.uri_egenskap(m["name"], e["navn"], eg["navn"]))
                g.add((eu, MODELLDCATNO.hasProperty, pu))
                g.add((pu, DCT.identifier, Literal(str(pu), datatype=XSD.anyURI)))
                g.add((pu, DCT.title, Literal(eg["tittel"], lang="nb")))
                if eg["beskrivelse"]:
                    g.add((pu, DCT.description, Literal(eg["beskrivelse"], lang="nb")))
                if eg.get("begrep"):
                    g.add((pu, DCT.subject, URIRef(konfig.uri_begrep(eg["begrep"]))))
                g.add((pu, XSD_MIN, Literal(eg["min"], datatype=XSD.nonNegativeInteger)))
                g.add((pu, XSD_MAX, Literal("*") if eg["max"] is None
                       else Literal(eg["max"], datatype=XSD.nonNegativeInteger)))
                if eg["art"] == "assosiasjon":
                    g.add((pu, RDF.type, MODELLDCATNO.Association))
                    g.add((pu, MODELLDCATNO.refersTo, URIRef(konfig.uri_element(m["name"], eg["mal"]))))
                elif eg["art"] == "komposisjon":
                    g.add((pu, RDF.type, MODELLDCATNO.Composition))
                    g.add((pu, MODELLDCATNO.contains, URIRef(konfig.uri_element(m["name"], eg["mal"]))))
                elif eg.get("kodeliste"):
                    g.add((pu, RDF.type, MODELLDCATNO.Attribute))
                    g.add((pu, MODELLDCATNO.hasValueFrom, URIRef(konfig.uri_element(m["name"], eg["kodeliste"]))))
                else:
                    g.add((pu, RDF.type, MODELLDCATNO.Attribute))
                    typ = eg["enkeltype"]
                    enkeltyper_brukt.add(typ)
                    g.add((pu, MODELLDCATNO.hasSimpleType, URIRef(konfig.uri_element(m["name"], f"enkeltype-{typ}"))))

        for typ in sorted(enkeltyper_brukt):
            tu = URIRef(konfig.uri_element(m["name"], f"enkeltype-{typ}"))
            g.add((mu, MODELLDCATNO.containsModelElement, tu))
            g.add((tu, RDF.type, MODELLDCATNO.SimpleType))
            g.add((tu, DCT.title, Literal(typ)))
            g.add((tu, DCT.identifier, Literal(str(tu), datatype=XSD.anyURI)))
            if typ in ENKELTYPER:
                g.add((tu, MODELLDCATNO.typeDefinitionReference, Literal(ENKELTYPER[typ], datatype=XSD.anyURI)))
    return g


def _kodeliste(g: Graph, konfig: Konfig, innhold: Innhold, eu: URIRef, e: dict) -> None:
    kv = innhold.kodeverk_med_id(e["kodeverk"]) if e.get("kodeverk") else None
    if kv is None:
        return
    g.add((eu, RDFS.seeAlso, URIRef(konfig.uri_kodeverk(kv["id"]))))
    if kv.get("dekker_begrep") and not e.get("begrep"):
        g.add((eu, DCT.subject, URIRef(konfig.uri_begrep(kv["dekker_begrep"]))))
    for c in kv.get("koder", []):
        ku = URIRef(f"{eu}/{c['kode']}")
        g.add((ku, RDF.type, MODELLDCATNO.CodeElement))
        g.add((ku, SKOS.inScheme, eu))
        g.add((ku, SKOS.notation, Literal(str(c["kode"]))))
        g.add((ku, DCT.identifier, Literal(str(ku), datatype=XSD.anyURI)))
        _tekst(g, ku, SKOS.prefLabel, c.get("tekst"))
        if c.get("begrep"):
            g.add((ku, DCT.subject, URIRef(konfig.uri_begrep(c["begrep"]))))
        if c.get("overordnet") is None:
            g.add((ku, SKOS.topConceptOf, eu))
        else:
            g.add((ku, SKOS.broader, URIRef(f"{eu}/{c['overordnet']}")))

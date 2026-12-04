"""Steg 4: kontrollerer de genererte Turtle-filene mot Digdirs SHACL-regler i shacl/.

Brudd med sh:Violation regnes som feil, sh:Warning og sh:Info som advarsler.

Om «lukket verden»: SHACL-reglene krever at ting vi peker på (status fra EUs vokabular,
forhold til kilde, begreper fra en modell) er typet i samme graf. De genererte filene skal
ikke gjenta beskrivelser av ting som er definert andre steder. Derfor legger vi bare til
typene i en kopi av grafen under kontrollen, og rapporterer bare funn på våre egne
ressurser (URI-er under base_uri og blanke noder). Se docs/beslutninger/0006-shacl-lukket-verden.md.
"""

from __future__ import annotations

from pathlib import Path

from pyshacl import validate
from rdflib import BNode, Graph, Namespace, URIRef
from rdflib.namespace import DCTERMS as DCT, RDF, RDFS, SKOS

from .funn import Funn, advarsel, feil
from .konfig import ROT, Konfig

SH = Namespace("http://www.w3.org/ns/shacl#")
EUVOC = Namespace("http://publications.europa.eu/ontology/euvoc#")
SKOSNO = Namespace("https://data.norge.no/vocabulary/skosno#")

# datafil -> (SHACL-regler, ontologi for underklasser eller None, predikater hvis verdier er skos:Concept)
REGLER = {
    "begreper.ttl": ("skos-ap-no-begrep.ttl", None, [EUVOC.status, SKOSNO.relationshipWithSource]),
    "kodeverk.ttl": ("xkos-ap-no.ttl", None, []),
    "informasjonsmodeller.ttl": ("modelldcat-ap-no.ttl", "modelldcatno-ontologi.ttl", [DCT.subject, DCT.type]),
}


def _bare_klassehierarki(sti: Path) -> Graph:
    """Bare rdfs:subClassOf/subPropertyOf fra ontologien.

    Ontologifilen inneholder også egne kodelister; tas de med, blir de kontrollert som data.
    """
    full = Graph().parse(sti, format="turtle")
    g = Graph()
    for p in (RDFS.subClassOf, RDFS.subPropertyOf):
        for t in full.triples((None, p, None)):
            g.add(t)
    return g


def _er_var(node, base_uri: str) -> bool:
    return isinstance(node, BNode) or str(node).startswith(base_uri)


def kontroller(rdf_mappe: Path, konfig: Konfig) -> list[Funn]:
    funn: list[Funn] = []
    for datafil, (regelfil, ontologifil, begrepspredikater) in REGLER.items():
        data_sti = rdf_mappe / datafil
        if not data_sti.exists():
            funn.append(feil("shacl", datafil, "filen finnes ikke; kjør bygg først"))
            continue
        data = Graph().parse(data_sti, format="turtle")
        for p in begrepspredikater:
            for o in set(data.objects(None, p)):
                if isinstance(o, URIRef) and (RDF.type, None) not in [(pp, None) for pp, _ in data.predicate_objects(o)]:
                    data.add((o, RDF.type, SKOS.Concept))
        regler = Graph().parse(ROT / "shacl" / regelfil, format="turtle")
        ontologi = _bare_klassehierarki(ROT / "shacl" / ontologifil) if ontologifil else None
        _, rapport, _ = validate(data, shacl_graph=regler, ont_graph=ontologi,
                                 inference="rdfs" if ontologi else "none", allow_warnings=True)
        for resultat in rapport.subjects(RDF.type, SH.ValidationResult):
            fokus = rapport.value(resultat, SH.focusNode)
            if not _er_var(fokus, konfig.base_uri):
                continue
            alvor = rapport.value(resultat, SH.resultSeverity)
            sti = rapport.value(resultat, SH.resultPath)
            melding = rapport.value(resultat, SH.resultMessage) or ""
            navn = str(fokus).replace(konfig.base_uri, "") if not isinstance(fokus, BNode) else "(blank node)"
            tekst = f"{navn} {sti or ''}: {melding}".strip()
            lag = feil if alvor == SH.Violation else advarsel
            funn.append(lag("shacl", datafil, tekst))
    return funn

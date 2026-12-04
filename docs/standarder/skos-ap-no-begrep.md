# SKOS-AP-NO-Begrep – Standard for beskrivelse av begreper

> **Kilde:** <https://data.norge.no/specification/skos-ap-no-begrep> (Digdir, lisens CC BY 4.0)  
> Konvertert til Markdown fra den offisielle AsciiDoc-kilden i <https://github.com/Informasjonsforvaltning/skos-ap-no-begrep> (commit d5f3c1b 2026-06-15) 2026-12-04.  
> Figurer er utelatt og tabeller forenklet. Ved tvil gjelder den publiserte spesifikasjonen.  
> SHACL-reglene som pipelinen bruker, ligger i `shacl/`.

**Lisens**: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)  
**Status**: Gjeldende  
**Versjon**: 2.0.15 (se [endringslogg](#Endringslogg))  
**Publisert**: 2022-12-09 (v.2.0.0)  
**Oppdatert**: 2025-11-24 (v.2.0.x)  
**Gjeldende versjon**: <https://data.norge.no/specification/skos-ap-no-begrep/>  
**Gjeldende versjon av ontologi**: [https://data.norge.no/vocabulary/skosno](https://data.norge.no/vocabulary/skosno)  
**Forrige versjon**: [https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser](https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser) og [https://data.norge.no/specification/skos-ap-no-begrep/v1.1](https://data.norge.no/specification/skos-ap-no-begrep/v1.1)  
**Redaktørens utkast**: [https://informasjonsforvaltning.github.io/skos-ap-no-begrep/](https://informasjonsforvaltning.github.io/skos-ap-no-begrep/)

> **Merk:** **Innmelding av feil og mangler:**  
Dersom du finner feil eller mangler i dokumentet, ber vi om at dette meldes inn på [Github Issues](https://github.com/Informasjonsforvaltning/skos-ap-no-begrep/issues). Dersom du ikke allerede har bruker på Github kan du opprette bruker gratis.

# Forord

Som en anbefalt standard inngår denne standarden i bruksområdet [Omgrepsanalyse og definisjonsarbeid](https://www.digdir.no/1483) i *Referansekatalogen*. [*Referansekatalogen*](https://www.digdir.no/standarder/referansekatalogen-it-standardar/1480) er en oversikt over obligatoriske og anbefalte IT-standarder i forvaltningen. Obligatoriske standarder skal følges av alle virksomheter. Anbefalte standarder skal følges hvis virksomhetene ikke har en god grunn til å la være å følge dem.

Standarden er utarbeidet i henhold til arbeidsmetodikken til Arkitektur- og standardiseringsrådet, av en arbeidsgruppe ledet av Digitaliseringsdirektoratet.

Denne standarden erstatter følgende standarder:

1.  Forvaltningsstandard for begrepsbeskrivelser (v.2.0.2), [https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser](https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser)

2.  SKOS-AP-NO-Begrep – Forvaltningsstandard for tilgjengeliggjøring av begrepsbeskrivelser basert på SKOS (v.1.1.1), [https://data.norge.no/specification/skos-ap-no-begrep/v1.1](https://data.norge.no/specification/skos-ap-no-begrep/v1.1)

# Om denne standarden

## Formål

Det er et uttrykt ønske, både fra regjeringshold og fra offentlig sektor, at ulike deler av forvaltningen skal kunne gjenbruke hverandres informasjon i større grad. I [regjeringens digitaliseringsstrategi for offentlig sektor 2019–2025](https://www.regjeringen.no/no/dokumenter/en-digital-offentlig-sektor/id2653874/?ch=4) leser vi:

- *Brukerne skal unngå å oppgi informasjon som det offentlige allerede har innhentet. Økt deling av data er også en forutsetning for utvikling av sammenhengende tjenester på tvers av sektorer og forvaltningsnivåer. Offentlig sektor skal dele data når den kan og skjerme data når den må. Åpne offentlige data skal gjøres tilgjengelig for viderebruk til utvikling av nye tjenester og verdiskaping i næringslivet.*

Når offentlige organer legger ut data til deling og viderebruk, er det viktig at de forklarer nøye hva de tilbyr. De bør derfor knytte dataene til begreper, som må være definert slik at mottakere kan forstå hva slags opplysninger dette er, hva de betyr, og hva de kan (og ikke kan) brukes til. Begrepsarbeid er dermed en forutsetning for deling av data med andre virksomheter.

Standarden skal sikre at begreper som forvaltes av offentlig forvaltning, beskrives og tilgjengeliggjøres på en standardisert og maskinlesbar måte, slik at virksomheter enklere kan ta i bruk og bygge videre på begrepsarbeid som andre har gjort.

## Omfang og avgrensinger

Standarden spesifiserer

- i [Krav til beskrivelse av begreper og begrepssamlinger](#Del1), hva som skal/bør/kan tas med når et begrep eller en begrepssamling beskrives

- i [Krav til RDF-representasjon av begreper og begrepssamlinger](#Del2), hvordan beskrivelser av begreper og begrepssamlinger gjøres tilgjengelige i maskinlesbare formater i henhold til [*SKOS Simple Knowledge Organization System*](https://www.w3.org/TR/skos-reference/)

Se ellers bruksområdet [Omgrepsanalyse og definisjonsarbeid](https://www.digdir.no/1483) i *Referansekatalogen* for andre aktuelle standarder og veiledere, bl.a. [TBX-AP-NO](https://data.norge.no/specification/tbx-ap-no) som spesifiserer hvordan beskrivelser av begreper og begrepssamlinger gjøres tilgjengelige i maskinlesbare formater i henhold til TBX-rammeverket spesifisert i [NS-ISO 30042:2019](https://online.standard.no/ns-iso-30042-2019).

## Målgrupper

Standarden er primært for

- deg som beskriver og tilgjengeliggjør din virksomhets begreper og begrepssamlinger

- deg som utvikler/tilpasser verktøystøtte for å beskrive begreper og/eller for å tilgjengeliggjøre begrepsbeskrivelser

Du kan også ha nytte av å lese standarden hvis hensikten er å forstå andres begrepsbeskrivelser.

## Forvaltningsregime

Standarden forvaltes av [Digitaliseringsdirektoratet (Digdir)](https://digdir.no/).

Digdir håndterer mindre endringer. Ved behov for større endringer vil Digdir sette sammen en arbeidsgruppe med representanter fra aktuelle virksomheter. Arbeidsgruppen utarbeider forslag til den reviderte versjonen som sendes ut på åpen høring før fastsetting.

## Kravnivåene i denne standarden

Standarden bruker ordene «obligatorisk», «anbefalt» og «valgfri». Disse er forklart i [DCAT-AP-NO](https://data.norge.no/specification/dcat-ap-no/#Om-kravene), og forklaringene gjentas ikke her.

## Hvordan du leser denne standarden

[Krav til beskrivelse av begreper og begrepssamlinger](#Del1) er ment for alle, uavhengig av teknisk bakgrunn. Kravene er formulert uavhengig av hvordan de implementeres.

[Krav til RDF-representasjon av begreper og begrepssamlinger](#Del2) er ment for lesere som skal utvikle/tilpasse verktøystøtte for begrepsbeskrivelser. Kapittelet spesifiserer hvordan kravene beskrevet i [Krav til beskrivelse av begreper og begrepssamlinger](#Del1) skal implementeres iht. [*Resource Description Framework (RDF)*](https://www.w3.org/RDF/) og [*SKOS Simple Knowledge Organization System*](https://www.w3.org/TR/skos-reference/).

Standarden bruker ordet «skriftspråk». Norsk har to skriftspråk: bokmål og nynorsk. Disse skriftspråkene er likeverdige, og i offentlig sektor er de likestilte.

Eksemplene i denne standarden er deskriptive. De kan inneholde fiktive data. Ikke alle eksemplene er komplette, dvs. at de kan mangle obligatoriske opplysninger.

# Krav til beskrivelse av begreper og begrepssamlinger

## Normative referanser

- [NS-ISO 1087:2019 *Terminology work and terminology science - Vocabulary*](https://online.standard.no/ns-iso-1087-2019)

- [NS-ISO 704:2022 *Terminology work - Principles and methods*](https://online.standard.no/ns-iso-704-2022)

## Krav til beskrivelse av et begrep

| **Obligatorisk** | **Regler og anbefalinger for registrering** | **I tillegg, hvis de finnes** |
| --- | --- | --- |
| [anbefalt term](https://termlex.no/term/174124356901123/nb) | se [kap. 3.3 i Termlosen, om anbefalt term, tillatt term og frarådd term](https://data.norge.no/specification/termlosen#kap3.3);   <br> anbefalt term skal finnes på både bokmål og nynorsk;   <br> det skal være maksimum én anbefalt term per skriftspråk;   <br> det skal oppgis hvilket skriftspråk termen er skrevet på |  |
| [definisjon](https://termlex.no/term/174124356008331/nb) | det skal være minimum én definisjon, og maksimum én per skriftspråk og målgruppe;   <br> det skal oppgis hvilket skriftspråk definisjon er skrevet på;   <br> minst én kombinasjon av anbefalt term og definisjon skal være på samme skriftspråk | forhold til kilde;   <br> kilde(r), ev. med den ønskede rekkefølgen eksplisitt oppgitt;   <br> målgruppe |
| identifikator | identifikator skal være unik innen en gitt kontekst |  |
| kontaktpunkt | det skal være maksimum ett kontaktpunkt per språk, relevant hvis det er ulike kontaktpunkter for norske og utenlandske kontakter;   <br> kontaktpunkt bør ikke vise til en enkeltperson |  |
| publisert av | skal vise til en virksomhet og ikke en enkeltperson |  |
| **Anbefalt** | **Regler og anbefalinger for registrering** | **I tillegg, hvis de finnes** |
| --- | --- | --- |
| ansvarlig virksomhet |  |  |
| dato opprettet |  |  |
| dato sist oppdatert |  |  |
| [fagområde](https://termlex.no/term/171137528906133/nb) | det bør fortrinnsvis velges fra en kontrollert liste;   <br> når fagområde oppgis som tekst, skal det oppgis hvilket skriftspråk teksten er skrevet på;   <br> fagområde kan representere en akademisk disiplin, et bruksområde, et produkt, en tjenestekjede eller lignende |  |
| gyldighetsperiode | oppgis som dato fra og med, og/eller dato til og med |  |
| merknad | utfyllende forklaring;   <br> det skal oppgis hvilket skriftspråk merknaden er skrevet på |  |
| [tillatt term](https://termlex.no/term/174124356801025/nb) | se [kap. 3.3 i Termlosen, om anbefalt term, tillatt term og frarådd term](https://data.norge.no/specification/termlosen#kap3.3);   <br> det skal oppgis hvilket skriftspråk termen er skrevet på |  |
| **Valgfri** | **Regler og anbefalinger for registrering** | **I tillegg, hvis de finnes** |
| --- | --- | --- |
| datastrukturterm |  |  |
| eksempel | det skal oppgis hvilket skriftspråk eksemplet/eksemplene er skrevet på |  |
| [frarådd term](https://termlex.no/term/174124357308930/nb) | se [kap. 3.3 i Termlosen, om anbefalt term, tillatt term og frarådd term](https://data.norge.no/specification/termlosen#kap3.3);   <br> det skal oppgis hvilket skriftspråk termen er skrevet på |  |
| status | bør fortrinnsvis velges fra en kontrollert liste;   <br> når tekst brukes, skal det oppgis hvilket skriftspråk teksten er skrevet på |  |
| verdiområde | kan oppgis som tekst eller som referanse til der verdiområdet er spesifisert;   <br> når tekst brukes, skal det oppgis hvilket skriftspråk teksten er skrevet på |  |
| versjonsnummer |  |  |
| versjonsnote | det skal oppgis hvilket skriftspråk versjonsnoten er skrevet på |  |

Et begrep kan ha relasjoner til andre begreper. Når et begreps relasjon til et annet begrep skal beskrives, skal det gjøres i henhold til en av radene i [Valgfrie begrepsrelasjoner som en begrepsbeskrivelse kan inneholde](#Tabell-valgfrie-begrepsrelasjoner) nedenfor.

| **Type relasjon til det andre begrepet** | **Regler og anbefalinger for registrering** | **I tillegg, hvis de finnes** |
| --- | --- | --- |
| [generisk begrepsrelasjon](https://termlex.no/term/174124356208619/nb) | enten det begrepet som dette begrepet **spesialiserer**, eller det begrepet som dette begrepet **generaliserer** | [inndelingskriterium](https://termlex.no/term/171137526103099/nb) |
| [partitiv begrepsrelasjon](https://termlex.no/term/174124356408986/nb) | enten det begrepet som dette begrepet **er del av**, eller det begrepet som dette begrepet **inneholder** | [inndelingskriterium](https://termlex.no/term/171137526103099/nb) |
| [assosiativ begrepsrelasjon](https://termlex.no/term/174124357601677/nb) | det begrepet som dette begrepet **er relatert til**, og med **relasjonstype**, eventuelt uttrykt som begrepets **relasjonsrolle** overfor det andre begrepet |  |

Dersom en begrepsrelasjon skal være kjent begge veier, bør den beskrives begge veier.

Eksempler på ofte brukte relasjonsroller for begreper i assosiative relasjoner:

- har nært samsvar med

- har eksakt samsvar med

- se også

- erstatter – er erstattet av

## Eksempler på begrepsbeskrivelser

**Eksempel på en begrepsbeskrivelse med kun obligatoriske opplysninger**, basert på begrepet [«mødrekvote»](https://data.norge.no/concepts/798f7000-6e16-3bb2-9b84-66d37a5523a1), hentet fra data.norge.no, 2025-11-18:

- **anbefalt term**: «mødrekvote» (bokmål), «mødrekvote» (nynorsk)

- **definisjon**: «den delen av foreldrepengeperioden som er forbeholdt mor» (bokmål)

- **identifikator**: https://data.nav.no/begrep/BEGREP-975

- **kontaktpunkt**: <begrepskatalogen@nav.no>

- **publisert av**: NAV

**Eksempel på noen anbefalte opplysninger**, basert på begrepet [«innholdsdefinisjon»](https://termlex.no/term/174124355709972/nb), hentet fra Termlex til Standard Norge, 2025-11-18:

- **fagområde**: «terminologi» (bokmål)

- **merknad**: «Innholdsdefinisjoner foretrekkes framfor andre typer definisjoner (3.3.1) fordi de tydelig avdekker kjennetegnene (3.2.1) til et begrep (3.2.7) i et begrepssystem (3.2.28): de bør brukes når det er mulig.» (bokmål)

- **tillatt term**: «intensjonell definisjon» (bokmål)

**Eksempel på noen valgfrie opplysninger**, ved å bruke et fiktivt eksempel, begrepet «fiktivt begrep»:

- **datastrukturterm**: aFictiveConcept

- **eksempel**: «eksempelbegrep, testbegrep» (bokmål)

- **frarådd term**: «fiktivt konsept» (bokmål)

- **status**: gyldig

- **verdiområde**: lovlige verdier: eksempelbegrep, testbegrep, tullebegrep

- **versjonsnummer**: 1.1

- **versjonsnote**: «Nå med 'tullebegrep' også som en lovlig verdi» (bokmål)

- **inngår i begrepssamling**: Fiktiv begrepssamling

**Eksempel på en generisk relasjon**, basert på [figur 4 i kap. 1.4.1 i Termlosen](https://data.norge.no/specification/termlosen/#kap1.4.1), for begrepet «tre»:

- **generaliserer**: «eviggrønt tre» (nynorsk)

- **inndelingskriterium**: «bladfelling» (nynorsk)

**Eksempel på en partitiv relasjon**, basert på [figur 6 i kap. 1.4.2 i Termlosen](https://data.norge.no/specification/termlosen/#kap1.4.2), for begrepet «rot»:

- **helhetsbegrep**: «tre» (nynorsk)

- **inndelingskriterium**: «anatomi» (nynorsk)

**Eksempel på en assosiativ relasjon**, basert på begrepet [«lovlig opphold»](https://data.norge.no/concepts/8bea51a9-23e9-3177-9900-850d18d33f97), hentet fra Felles datakatalog, 2025-11-18:

- **relasjonsrolle**: muliggjør

- **til-begrep**: [«medlem i folketrygden»](https://data.norge.no/concepts/9b4023a0-99b6-3352-9e4e-cc0944e66f40)

## Krav til beskrivelse av en begrepssamling, med eksempel

Begreper kan samles i en begrepssamling.

En begrepssamling skal inneholde minst ett begrep, og skal i tillegg alltid beskrives med følgende obligatoriske opplysninger:

- **identifikator** som skal være unik innen en gitt kontekst

- **kontaktpunkt** som ikke bør være til enkeltpersoner, og som bør være maks. ett for hvert språk (relevant hvis det er ulike kontaktpunkter for norske og utenlandske kontakter)

- **navn** (maks. ett per skriftspråk), og det skal oppgis hvilket skriftspråk navnet er skrevet på

- **publisert av** som skal oppgis som virksomhet og ikke enkeltperson

En begrepssamling bør beskrives med følgende anbefalte opplysninger hvis de finnes:

- **beskrivelse** (maks. én per skriftspråk), og det skal oppgis hvilket skriftspråk beskrivelsen er skrevet på

**Eksempel på en begrepssamling**, [begrepsoversikten i Felles datakatalog](https://data.norge.no/concepts):

- **identifikator**: <https://data.norge.no/concepts>

- **kontaktpunkt**: <fellesdatakatalog@digdir.no>

- **navn**: «Begrepsoversikt» (bokmål)

- **publisert av**: 991825827 (organisasjonsnummer for Digitaliseringsdirektoratet)

- **beskrivelse**: «Oversikt over begreper som er forvaltet av offentlig forvaltning» (bokmål)

# Krav til RDF-representasjon av begreper og begrepssamlinger

## Normative referanser

- [*SKOS Simple Knowledge Organization System Reference*](https://www.w3.org/TR/skos-reference/), W3C Recommendation 18 August 2009

- [*Resource Desciption Framework (RDF)*](https://www.w3.org/RDF/)

- [Krav til beskrivelse av begreper og begrepssamlinger](#Del1) i denne standarden

## Om dette kapittelet

Dette kapittelet spesifiserer hvordan begrepsbeskrivelsene i [Krav til beskrivelse av begreper og begrepssamlinger](#Del1) skal uttrykkes på en form som er i henhold til [*Resource Desciption Framework (RDF)*](https://www.w3.org/RDF/). RDF gir struktur og syntaks. Innholdet skal uttrykkes i henhold til [*SKOS Simple Knowledge Organization System Reference*](https://www.w3.org/TR/skos-reference/). SKOS er et vokabular (en metamodell) for de mest sentrale klassene og egenskapene vi behøver når vi beskriver begreper. Det vi trenger i tillegg til SKOS, for å oppgi datoer, kontaktpunkter m.m., må vi hente fra andre vokabularer. [Vedlegg A - Navnerom som er brukt i denne standard](#Navnerom-brukt-i-standarden) gir en oversikt over de vokabularene som er brukt. Denne standarden er dermed en norsk applikasjonsprofil av SKOS (SKOS-AP-NO-Begrep).

Se ellers bruksområdet [Omgrepsanalyse og definisjonsarbeid](https://www.digdir.no/standarder/omgrepsanalyse-og-definisjonsarbeid/1483) i *Referansekatalogen* for andre aktuelle standarder og veiledere, bl.a. [TBX-AP-NO](https://data.norge.no/specification/tbx-ap-no) som spesifiserer hvordan beskrivelser av begreper og begrepssamlinger gjøres tilgjengelige i maskinlesbare formater i henhold til TBX-rammeverket spesifisert i [NS-ISO 30042:2019](https://online.standard.no/ns-iso-30042-2019).

## Hvordan du leser denne delen av standarden

Alle krav i [Krav til beskrivelse av begreper og begrepssamlinger](#Del1) i denne standarden uttrykkes her i form av RDF. Hvert krav er spesifisert i en tabell som inneholder syntaks og forklaring. Radene i tabellene er beskrevet nedenfor. Noen tabeller har færre rader. Engelske navn og tekster som er tatt med i tabellene, er ikke alle nødvendigvis ordrette sitater fra engelske kilder. Vi kan ha valgt en annen engelsk tekst til å formidle det samme budskapet, med mindre vi eksplisitt sier at det er et avvik.

| **Ledetekst i tabellen** | **Hensikt med raden i tabellen** |
| --- | --- |
| ***English name*** | Brukes til å angi klasse- eller egenskapsnavn på engelsk, primært ment for engelsktalende utviklere av verktøystøtte. |
| **URI** | Brukes til å angi en unik identifikator til klassen eller egenskapen. <br> Det er dette som skal benyttes i RDF-basert utveksling/tilgjengeliggjøring av beskrivelser som er utformet i henhold til denne standarden. <br> Eksempel: `skos:Concept` er identifikatoren til klassen Begrep (Concept), slik klassen er spesifisert i `skos` ([Vedlegg A - Navnerom som er brukt i denne standard](#Navnerom-brukt-i-standarden) viser hva `skos` står for). |
| **Verdiområde / *Range*** | Denne brukes bare i spesifikasjon av en egenskap, til å spesifisere lovlige verdier. Disse angis ved henvisning til en klasse eller datatype. <br> Eksempel: Verdiområde `skos:Concept` betyr at verdien til egenskapen skal være en instans av klassen `skos:Concept`. |
| **Anvendelse / *Usage note*** | Brukes til å forklare hva klassen eller egenskapen er ment å brukes til, i kontekst av denne standarden. Forklaringen er også skrevet på engelsk (*Usage note*, kursivert), primært ment for engelsktalende utviklere av verktøystøtte. |
| **Multiplisitet / *Multiplicity*** | Denne brukes bare i spesifikasjon av en egenskap, til å spesifisere minimum og maksimum antall verdier egenskapen skal/bør/kan ha. |
| **Kravnivå / *Requirement level*** | Brukes til å spesifisere om klassen eller egenskapen er obligatorisk, anbefalt eller valgfri. Se også [Kravnivåene i denne standarden](#Kravnivåene-i-denne-standarden). |
| **Merknad / *Note*** | Brukes til merknader knyttet til bruk av klassen eller egenskapen, f.eks. restriksjoner hvis noen. Merknadene er også skrevet på engelsk (*Note*, kursivert), primært ment for engelsktalende utviklere av verktøystøtte. |

### To måter i RDF å angi en definisjon på

I RDF er alt uttrykt som «subjekt – predikat – objekt». «Subjektet» i denne sammenhengen er det begrepet som beskrives.

Den enkleste og direkte måten å angi en definisjon på, er vist i [Den enkle og direkte måten å angi en definisjon på](#Figur-den-enkle-måten-definisjon).

*\[Figur utelatt\]*

I RDF Turtle ser det slik ut:

``` turtle
<975> skos:definition "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ; .
```

Denne måten å angi en definisjon på gir imidlertid ikke rom for å fortelle noe mer enn selve definisjonsteksten. Når vi vil si noe mer, må vi etablere definisjonen som et objekt, som vi utstyrer med den eller de egenskapene (attributtene) vi trenger å oppgi. Dette objektet blir da subjektet i neste setning. [Definisjon via et definisjonsobjekt](#Figur-definisjon-via-definisjonsobjekt) nedenfor viser et eksempel på en definisjon som er angitt via et definisjonsobjekt som har med opplysninger om kilde i tillegg til definisjonsteksten.

*\[Figur utelatt\]*

I RDF Turtle ser det slik ut:

``` turtle
<975> euvoc:xlDefinition [ a euvoc:XlNote ; # definisjonsobjekt
   rdf:value "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ; # tekst på bokmål
   skosno:relationshipWithSource <https://data.norge.no/vocabulary/relationship-with-source-type#derived-from-source> ; # forhold til kilde ‘basert på kilde’
   dct:source <https://lovdata.no/eli/lov/1997/02/28/19/chapter/14> ; # kilde
   ] ;
   .
```

### To måter i RDF å uttrykke en begrepsrelasjon på

I RDF kan vi uttrykke at et begrep har en relasjon til et annet begrep. Den enkleste måten å gjøre dette på, er en setning på formen «subjekt – predikat – objekt» der «predikat» er relasjonen. [Tre partitive relasjoner og den motsatte veien](#Figur-tre-partitive-relasjoner) nedenfor viser tre partitive relasjoner som ‘foreldrepengeperiode’ har med tre andre begreper. Det kan være en fordel at de motsatte relasjonene også uttrykkes eksplisitt, selv om en RDF-applikasjon skal kunne tolke den motsatte veien også.

*\[Figur utelatt\]*

Denne måten å uttrykke relasjoner på gir imidlertid ikke rom for å fortelle noe mer om selve relasjonen enn det som måtte ligge i selve predikatet. Når vi vil beskrive noe om selve relasjonen, må vi etablere den som et objekt, som vi utstyrer med den eller de egenskapene (attributtene) vi trenger å oppgi. Dette objektet blir da subjektet i neste setning. [Assosiativ begrepsrelasjon uttrykt ved hjelp av relasjonsobjekt for at vi skal klare å uttrykke relasjonsrollen](#Figur-assosiativ-begrepsrelasjon) nedenfor viser en assosiativ relasjon av typen «forutsetter – muliggjør». Selve relasjonen er her uttrykt som et objekt, for at vi skal kunne plassere relasjonsrollen. Spesielt for assosiative relasjoner via relasjonsobjekter, er det en fordel å uttrykke relasjonen begge veier i RDF.

*\[Figur utelatt\]*

RDF gir muligheten til å bunte sammen begrepsrelasjoner som tar utgangspunktet i det samme begrepet og som har samme predikat. Hvis et begrep A inneholder flere andre begreper B, C og D, kan vi uttrykke dette på kortform slik:

``` turtle
<begrepA> xkos:hasPart <begrepB> , <begrepC> , <begrepD> ; .
```

## Generelle krav til bruk av standardiserte formater

Det anbefales å bruke standardiserte formater til å representere følgende datatyper, i intern lagring og maskinell tilgjengeliggjøring eksternt:

- **Dato**: NS-ISO 8601 brukes for intern lagring og maskinell tilgjengeliggjøring eksternt, som `ÅÅÅÅ-MM-DD`.

- **URI**: Se kravene i [bruksområdet «Peikarar til offentlege ressursar på nett» i *Referansekatalogen for IT-standardar*](https://www.digdir.no/1492).

- **Kontaktpunkt** (vcard): Se spesifikasjon fra W3C, [*vCard Ontology - for describing People and Organizations*](https://www.w3.org/TR/vcard-rdf/).

- **Tekst**: Se kravene i [bruksområdet «Publisering av tekstdokumenter» i *Referansekatalogen for IT-standardar*](https://www.digdir.no/1494).

## Krav til RDF-representasjon av Begrep

| ***English name*** | *Concept* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere et [begrep](https://termlex.no/term/174124357008750/nb). <br> *The class is used to represent a [concept](https://termlex.no/term/174124357008750/en).* |
| **URI** | skos:Concept |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle, for NAVs begrep 975:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ;
   .
```

### Obligatoriske egenskaper for *Begrep*

#### Begrep – anbefalt term (skos:prefLabel)

| ***English name*** | *preferred term* |
| --- | --- |
| **URI** | skos:prefLabel |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi en [anbefalt term](https://termlex.no/term/174124356901123/nb). Egenskapen bør gjentas når termen finnes på flere skriftspråk. <br> *This property is used to specify a [preferred term](https://termlex.no/term/174124356901123/en). This property should be repeated for parallel language versions of the term.* |
| **Multiplisitet / *Multiplicity*** | 2..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad 1 / *Note 1*** | Anbefalt term skal finnes på både bokmål og nynorsk. Det skal være maksimum én per skriftspråk. <br> *The preferred term shall be in both Norwegian bokmål and Norwegian nynorsk. There shall be maximum one per language.* |
| **Merknad 2 / *Note 2*** | Det skal være minst én kombinasjon av anbefalt term og definisjon (direkte angivelse eller via definisjonsobjekt) som er på samme skriftspråk. <br> *There shall be minimum one combination of preferred term and definition (direct statement or via definition object) that are in the same language.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   skos:prefLabel "mødrekvote"@nb, "mødrekvote"@nn ; # anbefalt term
   .
```

#### Begrep – definisjon (direkte angivelse) (skos:definition)

| ***English name*** | *definition (direct statement)* |
| --- | --- |
| **URI** | skos:definition |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [definisjon](https://termlex.no/term/174124356008331/nb) av et begrep, når det ikke er behov for å oppgi mer enn selve definisjonsteksten. Egenskapen bør gjentas når definisjonen finnes på flere skriftspråk. <br> *This property is used to specify the [definition](https://termlex.no/term/174124356008331/en) of a concept, when there is no need to specify more than the definition itself. This property should be repeated for parallel language versions of the definition.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad 1 / *Note 1*** | Det skal være minimum én definisjon (direkte angivelse eller via definisjonsobjekt) og maksimum én per skriftspråk og målgruppe. <br> *There shall be minimum one definition (direct statement or via definition object) and maximum one per language and audience.* |
| **Merknad 2 / *Note 2*** | Det skal være minst én kombinasjon av anbefalt term og definisjon (direkte angivelse eller via definisjonsobjekt) som er på samme skriftspråk. <br> *There shall be minimum one combination of preferred term and definition (direct statement or via definition object) that are in the same language.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   skos:definition "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ; # definisjon, bokmål
   .
```

#### Begrep – definisjon (via definisjonsobjekt) (euvoc:xlDefinition)

| ***English name*** | *definition (via definition object)* |
| --- | --- |
| **URI** | euvoc:xlDefinition |
| **Verdiområde / *Range*** | euvoc:XlNote |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [definisjon](https://termlex.no/term/174124356008331/nb) av et begrep, når det er behov for å oppgi mer enn definisjonsteksten. Egenskapen bør gjentas når definisjonen finnes på flere skriftspråk. <br> *This property is used to specify the [definition](https://termlex.no/term/174124356008331/en) to a concept, when there is a need to specify more than the definition. This property should be repeated for parallel language versions of the definition.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad 1 / *Note 1*** | Det skal være minimum én definisjon (direkte angivelse eller via definisjonsobjekt) og maksimum én per skriftspråk og målgruppe. <br> *There shall be minimum one definition (direct statement or via definition object) and maximum one per language and audience.* |
| **Merknad 2 / *Note 2*** | Det skal være minst én kombinasjon av anbefalt term og definisjon (direkte angivelse eller via definisjonsobjekt) som er på samme skriftspråk. <br> *There shall be minimum one combination of preferred term and definition (direct statement or via definition object) that are in the same language.* |

Eksempel i RDF Turtle: Se under [Krav til RDF-representasjon av Definisjon](#Definisjon).

#### Begrep – identifikator (dct:identifier)

| ***English name*** | *identifier* |
| --- | --- |
| **URI** | dct:identifier |
| **Verdiområde / *Range*** | xsd:anyURI |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi identifikator til begrepet. <br> *This property is used to specify an identifier to the concept.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Se [Om identifikator (dct:identifier) i Veileder for beskrivelse av datasett osv.](https://data.norge.no/guide/veileder-beskrivelse-av-datasett/#om-identifikator) <br> *See [Om identifikator (dct:identifier) i Veileder for beskrivelse av datasett osv. (in Norwegian only)](https://data.norge.no/guide/veileder-beskrivelse-av-datasett/#om-identifikator).* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   dct:identifier "https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5"^^xsd:anyURI ; # identifikator
   .
```

#### Begrep – kontaktpunkt (dcat:contactPoint)

| ***English name*** | *contact point* |
| --- | --- |
| **URI** | dcat:contactPoint |
| **Verdiområde / *Range*** | vcard:Organization or vcard:Group |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi kontaktpunkt som kan nås ved f.eks. spørsmål om begrepet. <br> *This property is used to specify a contact point which may be reached in case of e.g. questions about the concept.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Når det er ulike kontaktpunkter for ulike språk (f.eks. norske vs. internasjonale kontakter), skal det oppgis maks. ett kontaktpunkt per språk. <br> *When there are different contact points for different languages (e.g. Norwegian vs. international contacts), there shall be maximum one contact point per language.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   dcat:contactPoint [ a vcard:Organization ; # kontaktpunkt
   vcard:hasOrganizationName "NAV"@nb ; # navn
   vcard:hasEmail <mailto:begrepskatalogen@nav.no> ; ] ; # e-post
   .
```

#### Begrep – publisert av (dct:publisher)

| ***English name*** | *publisher* |
| --- | --- |
| **URI** | dct:publisher |
| **Verdiområde / *Range*** | org:Organization |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til virksomheten som har publisert begrepet. <br> *This property is used to refer to the organisation responsible for publishing the concept.* |
| **Multiplisitet / *Multiplicity*** | 1..1 |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Virksomhetens identifikasjonsnummer bør brukes, for eksempel [Enhetsregisterets organisasjonsnummer](https://data.norge.no/concepts/f6639f5e-280e-4dbb-991e-3faca3bf622c). <br> *The organization’s identifier should be used, e.g. the organization number registered in the Central Coordinating Register for Legal Entities (CCR).* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   dct:publisher <https://organization-catalog.fellesdatakatalog.digdir.no/organizations/889640782> ; # publisert av, med NAVs organisasjonsnummer
   .
```

### Anbefalte egenskaper for *Begrep*

#### Begrep – ansvarlig virksomhet (dct:creator)

| ***English name*** | *responsible organization* |
| --- | --- |
| **URI** | dct:creator |
| **Verdiområde / *Range*** | org:Organization |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til virksomheten som er ansvarlig for beskrivelsen av begrepet, og som ikke er den samme som [Begrep – publisert av (dct:publisher)](#Begrep-publisert-av). <br> *This property is used to refer to the organization responsible for the description of the concept, which is not the same as [Begrep – publisert av (dct:publisher)](#Begrep-publisert-av).* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

#### Begrep – dato gyldig fra og med (euvoc:startDate)

| ***English name*** | *date valid from, inclusive* |
| --- | --- |
| **URI** | euvoc:startDate |
| **Verdiområde / *Range*** | xsd:date |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi hvilken dato begrepet er gyldig fra og med. <br> *This property is used to specify the date (inclusive) from which the concept is valid.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ;
   euvoc:startDate "2000-01-31"^^xsd:date ;
   .
```

#### Begrep – dato gyldig til og med (euvoc:endDate)

| ***English name*** | *date valid through, inclusive* |
| --- | --- |
| **URI** | euvoc:endDate |
| **Verdiområde / *Range*** | xsd:date |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi hvilken dato begrepet er gyldig til og med. <br> *This property is used to specify the date (inclusively) through which the concept is valid.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   euvoc:endDate "2020-12-31"^^xsd:date ; # dato gyldig til og med
   .
```

#### Begrep – dato opprettet (dct:created)

| ***English name*** | *date created* |
| --- | --- |
| **URI** | dct:created |
| **Verdiområde / *Range*** | xsd:date |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi datoen da begrepet ble opprettet. <br> *This property is used to specify the date when the concept was created.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   dct:created "2000-01-31"^^xsd:date ; # dato gyldig fra og med
   .
```

#### Begrep – dato sist oppdatert (dct:modified)

| ***English name*** | *date last modified* |
| --- | --- |
| **URI** | dct:modified |
| **Verdiområde / *Range*** | xsd:date |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi datoen da begrepet sist ble oppdatert. <br> *This property is used to specify the date when the concept was last modified.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   dct:modified "2020-05-31"^^xsd:date ; # dato sist oppdatert
   .
```

#### Begrep – fagområde (dct:subject)

| ***English name*** | *subject field* |
| --- | --- |
| **URI** | dct:subject |
| **Verdiområde / *Range*** | rdf:langString or skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [fagområde](https://termlex.no/term/171137528906133/nb) som begrepet kan grupperes/klassifiseres under. Dette oppgis enten som tekst med språkkode eller som kodet verdi. Hvis tekst brukes, og når teksten finnes på flere skriftspråk, bør egenskapen gjentas for hvert skriftspråk. <br> *This property is used to specify a [domain](https://termlex.no/term/171137528906133/en) (subject field) under which the concept may be grouped/classified, either as a text with language code or as a coded value. When text is used, the property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |
| **Merknad / *Note*** | Fagområde kan representere en akademisk disiplin, et bruksområde, et produkt, en tjenestekjede eller lignende. <br> *A subject field may represent an academic discipline, an application area, a product, a service chain or suchlike.* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   dct:subject "terminologi"@nb, "terminologi"@nn, "terminology"@en ; # fagområde
   .
```

#### Begrep – merknad (skos:scopeNote)

| ***English name*** | *note* |
| --- | --- |
| **URI** | skos:scopeNote |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi utfyllende forklaring til begrepet. Egenskapen bør gjentas når teksten finnes på flere skriftspråk. <br> *This property is used to specify notes about the concept. The property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   skos:scopeNote "Deler av mødrekvoten er bundet i tid avhengig av når fødsel skjer."@en ; # merknad
   .
```

#### Begrep – tillatt term (skos:altLabel)

| ***English name*** | *admitted term* |
| --- | --- |
| **URI** | skos:altLabel |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [tillatt term](https://termlex.no/term/174124356801025/nb) til begrepet. Egenskapen bør gjentas når termen finnes på flere skriftspråk. <br> *This property is used to specify an [admitted term](https://termlex.no/term/174124356801025/en) to a concept. This property should be repeated for parallel language versions of the term.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle, for NAVs begrep 1091 («autorisering»):

``` turtle
<https://data.norge.no/concepts/cc1482f9-0244-3008-88b7-a833e2c8f6e1> a skos:Concept ; # begrep
   skos:altLabel "autorisasjon"@nb ; # tillatt term
   .
```

### Valgfrie egenskaper for *Begrep*

#### Begrep – datastrukturterm (skosno:dataStructureLabel)

| ***English name*** | *data structure label* |
| --- | --- |
| **URI** | skosno:dataStructureLabel |
| **Verdiområde / *Range*** | rdfs:Literal |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi datastrukturterm for begrepet. <br> *This property is used to specify a data structure label.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle, for Skatteetatens begrep «fysisk person»:

``` turtle
<http://begrepskatalogen/begrep/b57408ba-d96a-11e6-8d9b-005056821322> a skos:Concept ; # begrep
   skosno:dataStructureLabel "fysiskPerson" ; # datastrukturterm
   .
```

#### Begrep – eksempel (skos:example)

| ***English name*** | *example* |
| --- | --- |
| **URI** | skos:example |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi eksempler på begrepet. Egenskapen bør gjentas når teksten finnes på flere skriftspråk. <br> *This property is used to specify examples of the concept. This property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle, hentet 2022-12-09 fra Termlex til Standard Norge, for begrep [«individualbegrep»](https://termlex.no/term/174124357609175/nb):

``` turtle
<hentetFraSNORRE> a skos:Concept ;
   skos:example "‘Saturn’, ‘Eiffeltårnet’, ‘Månen’, ‘serienummer FRHR603928’, ‘Nobelpris i fysikk 2016’."@nb ;
     .
```

#### Begrep – er del av (xkos:isPartOf)

| ***English name*** | *is part of* |
| --- | --- |
| **URI** | xkos:isPartOf |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å knytte begrepet til et annet begrep som dette begrepet er del av. Begrepet er et [delbegrep](https://termlex.no/term/174124359000395/nb), og det andre begrepet er [helhetsbegrepet](https://termlex.no/term/174124355708604/nb), i en partitiv relasjon mellom disse. <br> *This property is used to refer to the concept that this concept is a part of. This concept is a [partitive concept](https://termlex.no/term/174124359000395/en) and the other concept is the [comprehensive concept](https://termlex.no/term/174124355708604/en), in a partitive concept relation between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad 1 / *Note 1*** | Egenskapen/relasjonen kan også leses som «har helhetsbegrep». <br> *This property/relation may also be read as “has comprehensive concept”.* |
| **Merknad 2 / *Note 2*** | Denne egenskapen/relasjonen er den motsatte av [Begrep – inneholder (xkos:hasPart)](#Begrep-inneholder). <br> *This property/relation is the inverse of [Begrep – inneholder (xkos:hasPart)](#Begrep-inneholder).* |
| **Merknad 3 / *Note 3*** | Bruk [Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)](#Begrep-har-partitiv-begrepsrelasjon) når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *Use [Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)](#Begrep-har-partitiv-begrepsrelasjon) when there is a need to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep  «mødrekvote»
   xkos:isPartOf <https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> ; # er del av «foreldrepengeperiode»
     .
```

#### Begrep – er erstattet av (dct:isReplacedBy)

| ***English name*** | *is replaced by* |
| --- | --- |
| **URI** | dct:isReplacedBy |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet er erstattet av. <br> *This property is used to refer to a concept that this concept is replaced by.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad / *Note*** | Denne egenskapen/relasjonen er den motsatte av [Begrep – erstatter (dct:replaces)](#Begrep-erstatter). <br> *This property/relation is the inverse of [Begrep – erstatter (dct:replaces)](#Begrep-erstatter).* |

Eksempel i RDF Turtle, for SSBs begrep «landbakgrunn»:

``` turtle
<https://www.ssb.no/a/metadata/conceptvariable/vardok/123/nb> a skos:Concept ; # begrep
   dct:isReplacedBy <https://www.ssb.no/a/metadata/conceptvariable/vardok/1919/nb> ; # er erstattet av
   .
```

#### Begrep – er fra-begrep i (skosno:isFromConceptIn)

| ***English name*** | *is from-concept in* |
| --- | --- |
| **URI** | skosno:isFromConceptIn |
| **Verdiområde / *Range*** | skosno:AssociativeConceptRelation |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi en [assosiativ begrepsrelasjon](https://termlex.no/term/174124357601677/nb) som begrepet har med et annet begrep, når det er behov for å beskrive relasjonsrollen til dette begrepet. <br> *This property is used to refer to an [associative relation](https://termlex.no/term/174124357601677/en) that this concept has with another concept, when there is a need to describe the relation role of this concept.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle: Se under [Krav til RDF-representasjon av Assosiativ begrepsrelasjon](#Assosiativ-begrepsrelasjon).

#### Begrep – er relatert til (skos:related)

| ***English name*** | *is related to* |
| --- | --- |
| **URI** | skos:related |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som begrepet er relatert til, når det ikke er behov for å beskrive relasjonsrollen til dette begrepet. <br> *This property is used to refer to a concept that this concept is related to, when there is no need to describe the relation role of this concept.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad 1 / *Note 1*** | Egenskapen/relasjonen kan også leses som «har assosiert begrep». <br> *This property/relation may also be read as “has associated concept”.* |
| **Merknad 2 / *Note 2*** | Bruk heller en av de andre semantisk mer presise assosiative begrepsrelasjonene. <br> *Use rather one of the other semantically more precise associative concept relations.* |
| **Merknad 3 / *Note 3*** | Bruk [Begrep – er fra-begrep i (skosno:isFromConceptIn)](#Begrep-er-fra-begrep-i) når det er behov for å oppgi relasjonsrollen til dette begrepet. <br> *Use [Begrep – er fra-begrep i (skosno:isFromConceptIn)](#Begrep-er-fra-begrep-i) when there is a need to specify the relation role of this concept.* |

Eksempel i RDF Turtle, for NAVs begrep 170 «medlem i folketrygden»:

``` turtle
<https://data.norge.no/concepts/68950551-3fec-3fb4-a802-8127bac322c2> a skos:Concept ; # begrep «medlem i folketrygden»
   skos:related <https://data.norge.no/concepts/d649801d-b47d-4d00-9470-35275c4ace00> ; # er relatert til «trygdeavgift»
   .
```

#### Begrep – erstatter (dct:replaces)

| ***English name*** | *replaces* |
| --- | --- |
| **URI** | dct:replaces |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet erstatter. <br> *This property is used to refer to a concept that this concept replaces.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad / *Note*** | Denne egenskapen/relasjonen er den motsatte av [Begrep – er erstattet av (dct:isReplacedBy)](#Begrep-er-erstattet-av). <br> *This property/relation is the inverse of [Begrep – er erstattet av (dct:isReplacedBy)](#Begrep-er-erstattet-av).* |

Eksempel i RDF Turtle, for SSBs begrep «landbakgrunn»:

``` turtle
<https://www.ssb.no/a/metadata/conceptvariable/vardok/1919/nb> a skos:Concept ; # begrep
   dct:replaces <https://www.ssb.no/a/metadata/conceptvariable/vardok/123/nb> ; # erstatter
     .
```

#### Begrep – frarådd term (skos:hiddenLabel)

| ***English name*** | *deprecated term* |
| --- | --- |
| **URI** | skos:hiddenLabel |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi en [frarådd term](https://termlex.no/term/174124357308930/nb). Egenskapen bør gjentas når termen finnes på flere skriftspråk. <br> *This property is used to specify a [deprecated term](https://termlex.no/term/174124357308930/en). This property should be repeated for parallel language versions of the term.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle, for NAVs begrep 936 «tiltakspenger»:

``` turtle
<https://data.norge.no/concepts/a9dc3c9c-df22-3cd4-a30b-b30b9de009ce> a skos:Concept ; # begrep «tiltakspenger»
   skos:hiddenLabel "individstønad"@nb ; # frarådd term
   .
```

#### Begrep – generaliserer (xkos:generalizes)

| ***English name*** | *generalizes* |
| --- | --- |
| **URI** | xkos:generalizes |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet generaliserer. Begrepet er [det generiske begrepet](https://termlex.no/term/174124355808089/nb) og det andre begrepet er [det spesifikke begrepet](https://termlex.no/term/174124355707950/nb), i en generisk relasjon mellom disse. <br> *This property is used to refer to another concept that this concept generalizes. This concept is the [generic concept](https://termlex.no/term/174124355808089/en) and the other concept is the [specific concept](https://termlex.no/term/174124355707950/en), in a generic concept relation between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad 1 / *Note 1*** | Egenskapen/relasjonen kan også leses som «har underbegrep». <br> *This property/relation may also be read as “has specific concept”.* |
| **Merknad 2 / *Note 2*** | Egenskapen/relasjonen er den motsatte av [Begrep – spesialiserer (xkos:specializes)](#Begrep-spesialiserer). <br> *This property/relation is the inverse of [Begrep – spesialiserer (xkos:specializes)](#Begrep-spesialiserer).* |
| **Merknad 3 / *Note 3*** | Bruk [Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)](#Begrep-har-generisk-begrepsrelasjon) når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *Use [Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)](#Begrep-har-generisk-begrepsrelasjon) when there is a need to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |

Eksempel i RDF Turtle, for NAVs begrep 625 «ytelsesperiode»:

``` turtle
<https://data.norge.no/concepts/680b83b6-46f5-30f2-96f7-e36c4e5cf3d1> a skos:Concept ; # begrep «ytelsesperiode»
   xkos:generalizes <https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> ; # generaliserer «foreldrepengeperiode»
   .
```

#### Begrep – har eksakt samsvar med (skos:exactMatch)

| ***English name*** | *has exact match with* |
| --- | --- |
| **URI** | skos:exactMatch |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep der det er eksakt samsvar mellom disse begrepene. <br> *This property is used to refer to another concept where there is an exact match between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep1> a skos:Concept ; # eksempel-begrep
   skos:exactMatch <eksempel-begrep2> ; # har eksakt samsvar med
   .
```

#### Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)

| ***English name*** | *has generic concept relation* |
| --- | --- |
| **URI** | skosno:hasGenericConceptRelation |
| **Verdiområde / *Range*** | skosno:GenericConceptRelation |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi en [generisk begrepsrelasjon](https://termlex.no/term/174124356208619/nb) som begrepet har med et annet begrep, når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *This property is used to refer to a [generic concept relation](https://termlex.no/term/174124356208619/en) that this concept has with another concept, in order to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle: Se under [Krav til RDF-representasjon av Generisk begrepsrelasjon](#Generisk-begrepsrelasjon).

#### Begrep – har nært samsvar med (skos:closeMatch)

| ***English name*** | *has close match with* |
| --- | --- |
| **URI** | skos:closeMatch |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep der det er nært samsvar mellom disse begrepene. <br> *This property is used to refer to another concept where there is a close match between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep1> a skos:Concept ; # begrep
   skos:closeMatch <eksempel-begrep2> ; # har nært samsvar med
   .
```

#### Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)

| ***English name*** | *has partitive concept relation* |
| --- | --- |
| **URI** | skosno:hasPartitiveConceptRelation |
| **Verdiområde / *Range*** | skosno:PartitiveConceptRelation |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi en [partitiv begrepsrelasjon](https://termlex.no/term/174124356408986/nb) som begrepet har med et annet begrep, når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *This property is used to refer to a [partitive concept relation](https://termlex.no/term/174124356408986/en) that this concept has with another concept, when there is a need to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle: Se under [Krav til RDF-representasjon av Partitiv begrepsrelasjon](#Partitiv-begrepsrelasjon).

#### Begrep – inneholder (xkos:hasPart)

| ***English name*** | *has part* |
| --- | --- |
| **URI** | xkos:hasPart |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet inneholder. Begrepet er [helhetsbegrepet](https://termlex.no/term/174124355708604/nb) og det andre begrepet [delbegrep](https://termlex.no/term/174124359000395/nb), i en partitiv relasjon mellom disse. <br> *This property is used to refer to the concept that this concept has as a part. This concept is the [comprehensive concept](https://termlex.no/term/174124355708604/en) and the other concept is the [partitive concept](https://termlex.no/term/174124359000395/en), in a partitive concept relation between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad 1 / *Note 1*** | Egenskapen/relasjonen kan også leses som «har delbegrep». <br> *This property/relation may also be read as “has partitive concept”.* |
| **Merknad 2 / *Note 2*** | Denne egenskapen/relasjonen er den motsatte av [Begrep – er del av (xkos:isPartOf)](#Begrep-er-del-av). <br> *This property/relation is the inverse of [Begrep – er del av (xkos:isPartOf)](#Begrep-er-del-av).* |
| **Merknad 3 / *Note 3*** | Bruk [Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)](#Begrep-har-partitiv-begrepsrelasjon) når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *Use [Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)](#Begrep-har-partitiv-begrepsrelasjon) when there is a need to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |

Eksempel i RDF Turtle, for NAVs begrep 974 «foreldrepengeperiode»:

``` turtle
<https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> a skos:Concept ; # begrep «foreldrepengeperiode»
   xkos:hasPart # inneholder
      <https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> , # «mødrekvote»
      <https://data.norge.no/concepts/13a8697d-177b-499b-8d22-9cee6741c025> , # «fellesperiode»
      <https://data.norge.no/concepts/32d18d0e-c9d4-4785-b1e8-3612ffca8fb7> ; # «fedrekvote»
     .
```

#### Begrep – inngår i begrepssamling (uneskos:memberOf)

| ***English name*** | *member of* |
| --- | --- |
| **URI** | uneskos:memberOf |
| **Verdiområde / *Range*** | skos:Collection |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til en begrepssamling der begrepet inngår. <br> *This property is used to refer to the collection that this concept is a member of.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad / *Note*** | Denne egenskapen/relasjonen er den motsatte av [Begrepssamling – inneholder begrep (skos:member)](#Begrepssamling-inneholder-begrep). <br> *This property/relation is the inverse of [Begrepssamling – inneholder begrep (skos:member)](#Begrepssamling-inneholder-begrep).* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   uneskos:memberOf <eksempel-begrepssamling> ; # inngår i begrepssamling
     .
```

#### Begrep – se også (rdfs:seeAlso)

| ***English name*** | *see also* |
| --- | --- |
| **URI** | rdfs:seeAlso |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet har en «se også»-relasjon til. <br> *This property is used to refer to another concept that this concept has a “see also”-relation with.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   rdfs:seeAlso <et-annet-eksempel-begrep> ; # se også
   .
```

#### Begrep – spesialiserer (xkos:specializes)

| ***English name*** | *specializes* |
| --- | --- |
| **URI** | xkos:specializes |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep som dette begrepet spesialiserer. Begrepet er [det spesifikke begrepet](https://termlex.no/term/174124355707950/nb) og det andre begrepet er [det generiske begrepet](https://termlex.no/term/174124355808089/nb), i en generisk relasjon mellom disse. <br> *This property is used to refer to another concept that this concept specializes. This concept is the [specific concept](https://termlex.no/term/174124355707950/en) and the other concept is the [generic concept](https://termlex.no/term/174124355808089/en), in a generic concept relation between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad 1 / *Note 1*** | Egenskapen/relasjonen kan også leses som «har overbegrep». <br> *This property/relation may also be read as “has generic concept”.* |
| **Merknad 2 / *Note 2*** | Egenskapen/relasjonen er den motsatte av [Begrep – generaliserer (xkos:generalizes)](#Begrep-generaliserer). <br> *This property/relation is the inverse of [Begrep – generaliserer (xkos:generalizes)](#Begrep-generaliserer).* |
| **Merknad 3 / *Note 3*** | Bruk [Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)](#Begrep-har-generisk-begrepsrelasjon) når det er behov for å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb). <br> *Use [Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)](#Begrep-har-generisk-begrepsrelasjon) when there is a need to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en).* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep «mødrekvote»
   xkos:specializes <https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> ; # spesialiserer «foreldrepengeperiode»
   .
```

#### Begrep – status (euvoc:status)

| ***English name*** | *status* |
| --- | --- |
| **URI** | euvoc:status |
| **Verdiområde / *Range*** | skos:Concept or rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi status til et begrep, enten som kodet verdi eller som tekst med språkkode. Hvis tekst brukes, og hvis teksten finnes i flere skriftspråk, bør egenskapen gjentas for hvert språk. Hvis kodet verdi brukes, skal egenskapen ha kun én verdi. <br> *This property is used to specify the status of the concept, as text with language code or as coded value. If text is used, this property should be repeated for parallel language versions of the text. If coded value is used, the property shall have only one value.* |
| **Multiplisitet / *Multiplicity*** | 0..1 når skos:Concept brukes og 0..n når rdf:langString brukes <br> *0..1 when skos:Concept is used and 0..n when rdf:langString is used* |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad / *Note*** | Når begrepsbeskrivelsen gjøres tilgjengelig utenfor virksomheten, hvis en av kategoriene i EUs kontrollerte vokabular [*Concept status*](https://op.europa.eu/en/web/eu-vocabularies/concept-scheme/-/resource?uri=http://publications.europa.eu/resource/authority/concept-status) passer til begrepets status, skal egenskapen referere til den aktuelle kategorien. <br> *When making the concept description available outside the organization, if one of the categories in EU’s [Concept status](https://op.europa.eu/en/web/eu-vocabularies/concept-scheme/-/resource?uri=http://publications.europa.eu/resource/authority/concept-status) is suitable for the status of the concept, this property shall refer to that category.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep
   euvoc:status <http://publications.europa.eu/resource/authority/concept-status/CURRENT> ; # status
   .
```

#### Begrep – verdiområde (skosno:valueRange)

| ***English name*** | *value range* |
| --- | --- |
| **URI** | skosno:valueRange |
| **Verdiområde / *Range*** | rdf:langString and/or xsd:anyURI |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi verdiområde, oppgitt som tekst og/eller referanse til der dette er spesifisert. Hvis tekst brukes, og hvis teksten finnes på flere skriftspråk, bør egenskapen gjentas for hvert språk. <br> *This property is used to specify the value range of a concept, as text and/or as reference to where this is specified. If text is used, this property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle, for SSBs begrep «sivilstand»:

``` turtle
<sivilstand> a skos:Concept ; # begrep
   skosno:valueRange "Standard for sivilstand"@nb , "Standard for sivilstand"@nn , "Classification of marital status"@en ; # verdiområde, som tekst
   skosno:valueRange <https://www.ssb.no/klass/klassifikasjoner/19> ; # verdiområde, som lenke
     .
```

#### Begrep – versjonsnummer (owl:versionInfo)

| ***English name*** | *version number* |
| --- | --- |
| **URI** | owl:versionInfo |
| **Verdiområde / *Range*** | rdfs:Literal |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi versjonsnummer til et begrep. <br> *This property is used to specify the version number of the concept.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   owl:versionInfo "1.0.1" ; # versjonsnummer
   .
```

#### Begrep – versjonsnote (adms:versionNotes)

| ***English name*** | *version notes* |
| --- | --- |
| **URI** | adms:versionNotes |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi versjonsnoter til en versjon av et begrep. Egenskapen bør gjentas når teksten finnes på flere skriftspråk. <br> *This property is used to specify version notes about the version. This property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   adms:versionNotes "Nå med «tullebegrep» også som en lovlig verdi."@nb ; # versjonsnote
   .
```

## Krav til RDF-representasjon av Definisjon

| ***English name*** | *Definition* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere en [definisjon](https://termlex.no/term/174124356008331/nb), når det er behov for å beskrive noe mer enn selve definisjonsteksten. <br> *This class is used to represent a [definition](https://termlex.no/term/174124356008331/en) when there is a need to describe more than the definition itself.* |
| **URI** | euvoc:XlNote |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

### Obligatoriske egenskaper for *Definisjon*

#### Definisjon – tekst (rdf:value)

| ***English name*** | *text* |
| --- | --- |
| **URI** | rdf:value |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi definisjonsteksten på et gitt skriftspråk. <br> *This property is used to specify the definition text in a given language.* |
| **Multiplisitet / *Multiplicity*** | 1..1 |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep «mødrekvote»
   euvoc:xlDefinition [ a euvoc:XlNote ; # definisjon
      rdf:value "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ; ] ; # tekst på bokmål
     .
```

### Anbefalte egenskaper for *Definisjon*

#### Definisjon – forhold til kilde (skosno:relationshipWithSource)

| ***English name*** | *relationship with source* |
| --- | --- |
| **URI** | skosno:relationshipWithSource |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi forhold til kilde, som kodet verdi valgt fra et kontrollert vokabular. <br> *This property is used to specify the relationship between the definition and the source, as coded value chosen from a controlled vocabulary.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |
| **Merknad / *Note*** | Når begrepsbeskrivelsen gjøres tilgjengelig utenfor virksomheten, og hvis en av kategoriene i det kontrollerte vokabularet [Typer forhold til kilde](https://data.norge.no/vocabulary/relationship-with-source-type) passer til begrepets forhold til kilde, skal egenskapen referere til den aktuelle kategorien. <br> *When making the concept description available outside the organization, and if one of the categories in the controlled vocabulary [Types of relationship with source](https://data.norge.no/vocabulary/relationship-with-source-type) is suitable for the concept’s relationship with source, this property shall refer to that category.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep «mødrekvote»
  euvoc:xlDefinition [ a euvoc:XlNote ; # definisjon
      rdf:value "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ; # tekst på bokmål
      skosno:relationshipWithSource <https://data.norge.no/vocabulary/relationship-with-source-type#derived-from-source> ; ] ; # forhold til kilde ‘basert på kilde’
  .
```

#### Definisjon – kilde (dct:source)

| ***English name*** | *source* |
| --- | --- |
| **URI** | dct:source |
| **Verdiområde / *Range*** | rdfs:Resource or rdf:List |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til kilde. <br> *This property is used to refer to a source.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |
| **Merknad / *Note*** | Bruk `rdf:List` når den ønskede rekkefølgen mellom kildene skal oppgis. <br> *Use `rdf:List` when the preferred order between the sources needs to be specified.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<975> a skos:Concept ; # begrep «mødrekvote»
   euvoc:xlDefinition [ a euvoc:XlNote ; # definisjon
      dct:source <https://lovdata.no/eli/lov/1997/02/28/19/chapter/14> ; ] ; # kilde
     .
```

Et fiktivt eksempel i RDF Turtle, der det er behov for å oppgi rekkefølge mellom to referanser:

``` turtle
<aFictiveConcept> a skos:Concept ; # et fiktivt begrep
   euvoc:xlDefinition [ a euvoc:XlNote ; # definisjon
      dct:source [ a rdf:List ; # en liste av kilder
         rdf:first <https://example.org/ref1> ; # ref. nr. 1
         rdf:rest [ a rdf:List ;
            rdf:first <https://example.org/ref2> ; # ref. nr. 2
            rdf:rest rdf:nil ;
            ] ;
         ] ;
      ] ;
   .
```

### Valgfrie egenskaper for *Definisjon*

#### Definisjon – målgruppe (dct:audience)

| ***English name*** | *audience* |
| --- | --- |
| **URI** | dct:audience |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi målgruppen for definisjonen. Verdien velges fra et kontrollert vokabular. <br> *This property is used to specify the audience of the definition, as a coded value chosen from a controlled vocabulary.* |
| **Multiplisitet / *Multiplicity*** | 0..1 |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |
| **Merknad / *Note*** | Når begrepsbeskrivelsen gjøres tilgjengelig utenfor virksomheten, og hvis en av kategoriene i det kontrollerte vokabularet [Målgruppetype](https://data.norge.no/vocabulary/audience-type) passer til begrepets målgruppe, skal egenskapen referere til den aktuelle kategorien. <br> *When making the concept description available outside the organization, and if one of the categories in the controlled vocabulary [Audience type](https://data.norge.no/vocabulary/audience-type) is suitable for the audience of the concept, this property shall refer to that category.* |

Eksempel i RDF Turtle:

``` turtle
<eksempel-begrep> a skos:Concept ; # eksempel-begrep
   euvoc:xlDefinition [ a euvoc:XlNote ; # definisjon
      dct:audience <https://data.norge.no/vocabulary/audience-type#public> ; ] ; # målgruppe
  .
```

## Krav til RDF-representasjon av Assosiativ begrepsrelasjon

| ***English name*** | *Associative concept relation* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere en [assosiativ begrepsrelasjon](https://termlex.no/term/174124357601677/nb). <br> *This class is used to represent an [associative concept relation](https://termlex.no/term/174124357601677/en).* |
| **URI** | skosno:AssociativeConceptRelation |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

### Obligatoriske egenskaper for Assosiativ begrepsrelasjon

#### Assosiativ begrepsrelasjon – har til-begrep (skosno:hasToConcept)

| ***English name*** | *has to-concept* |
| --- | --- |
| **URI** | skosno:hasToConcept |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et til-begrep i en assosiativ begrepsrelasjon. <br> *This property is used to refer to a to-concept in an associative concept relation.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle, for NAVs begrep 1169 «lovlig opphold»:

``` turtle
<https://data.norge.no/concepts/adb06f11-2712-3e18-98ce-6def045418fb> a skos:Concept ; # begrep «lovlig opphold»
   skosno:isFromConceptIn [ a skosno:AssociativeConceptRelation ; # er fra-begrep i en assosiativ relasjon
      skosno:hasToConcept <https://data.norge.no/concepts/68950551-3fec-3fb4-a802-8127bac322c2> ; ] ; # … som har til-begrep «medlem i folketrygden»
     .
```

#### Assosiativ begrepsrelasjon – relasjonsrolle (skosno:relationRole)

| ***English name*** | *relation role* |
| --- | --- |
| **URI** | skosno:relationRole |
| **Verdiområde / Range** | skos:Concept or rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi relasjonsrollen begrepet har overfor det andre begrepet i den assosiative relasjonen. Verdien skal oppgis enten som kodet verdi valgt fra et kontrollert vokabular, eller som tekst. Hvis tekst brukes, bør egenskapen gjentas hvis teksten er på flere skriftspråk. <br> *This property is used to specify the relation role the concept has towards the other concept in the associative relation. The value shall be either a coded value chosen from a controlled vocabulary, or text. When text is used, this property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 1..1 når skos:Concept brukes, 1..n når rdf:langString brukes <br> *1..1 when skos:Concept is used, 1..n when rdf:langString is used* |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle, for NAVs begrep 1169 «lovlig opphold»:

``` turtle
<https://data.norge.no/concepts/adb06f11-2712-3e18-98ce-6def045418fb> a skos:Concept ; # begrep «medlem i folketrygden»
   skosno:isFromConceptIn [ a skosno:AssociativeConceptRelation ; # er fra-begrep i en assosiativ relasjon
      skosno:hasToConcept <https://data.norge.no/concepts/68950551-3fec-3fb4-a802-8127bac322c2> ;  # … som har til-begrep «medlem i folketrygden»
      skosno:relationRole <muliggjør> ; ] ; # ... med relasjonsrolle «muliggjør»
     .
```

## Krav til RDF-representasjon av Generisk begrepsrelasjon

| ***English name*** | *Generic concept relation* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere en [generisk begrepsrelasjon](https://termlex.no/term/174124356208619/nb). <br> *This class is used to represent a [generic concept relation](https://termlex.no/term/174124356208619/en).* |
| **URI** | skosno:GenericConceptRelation |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

### Obligatoriske egenskaper for Generisk begrepsrelasjon

#### Generisk begrepsrelasjon – har overbegrep (skosno:hasGenericConcept)

| ***English name*** | *has generic concept* |
| --- | --- |
| **URI** | skosno:hasGenericConcept |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til [det generiske begrepet](https://termlex.no/term/174124355808089/nb) i en generisk begrepsrelasjon. <br> *This property is used to specify the [generic concept](https://termlex.no/term/174124355808089/en) in a generic concept relation.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad 1 / *Note 1*** | Enten denne eller egenskapen [Generisk begrepsrelasjon – har underbegrep (skosno:hasSpecificConcept)](#Generisk-begrepsrelasjon-har-underbegrep) skal brukes, men ikke begge samtidig. <br> *Either this property or the property [Generisk begrepsrelasjon – har underbegrep (skosno:hasSpecificConcept)](#Generisk-begrepsrelasjon-har-underbegrep) shall be used, not both at the same time.* |
| **Merknad 2** | Vi har i denne standarden valgt å bruke de norske termene «overbegrep» og «underbegrep» kun i generiske relasjoner, mens NS-ISO 1087 bruker disse i både generiske og partitive relasjoner. |

Eksempel i RDF Turtle, for NAVs begrep 974 «foreldrepengeperiode»:

``` turtle
<https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> a skos:Concept ; # begrep «foreldrepengeperiode»
   skosno:hasGenericConceptRelation [ a skosno:GenericConceptRelation ; # har generisk relasjon
      skosno:hasGenericConcept <https://data.norge.no/concepts/680b83b6-46f5-30f2-96f7-e36c4e5cf3d1> ; ] ; # som har overbegrep «ytelsesperiode»
     .
```

#### Generisk begrepsrelasjon – har underbegrep (skosno:hasSpecificConcept)

| ***English name*** | *has specific concept* |
| --- | --- |
| **URI** | skosno:hasSpecificConcept |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til [det spesifikke begrepet](https://termlex.no/term/174124355707950/nb) i en generisk begrepsrelasjon. <br> *This property is used to refer to [specific concept](https://termlex.no/term/174124355707950/en) in a generic concept relation.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad 1 / *Note 1*** | Enten denne eller egenskapen [Generisk begrepsrelasjon – har overbegrep (skosno:hasGenericConcept)](#Generisk-begrepsrelasjon-har-overbegrep) skal brukes, ikke begge samtidig. <br> *Either this property or the property [Generisk begrepsrelasjon – har overbegrep (skosno:hasGenericConcept)](#Generisk-begrepsrelasjon-har-overbegrep) shall be used, not both at the same time.* |
| **Merknad 2** | Vi har i denne standarden valgt å bruke de norske termene «overbegrep» og «underbegrep» kun i generiske relasjoner, mens NS-ISO 1087 bruker disse i både generiske og partitive relasjoner. |

Eksempel i RDF Turtle, for NAVs begrep 625 «ytelsesperiode»:

``` turtle
<https://data.norge.no/concepts/680b83b6-46f5-30f2-96f7-e36c4e5cf3d1> a skos:Concept ; # begrep «ytelsesperiode»
   skosno:hasGenericConceptRelation [ a skosno:GenericConceptRelation ; # har generisk relasjon
      skosno:hasSpecificConcept <https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> ; ] ; # som har underbegrep «foreldrepengeperiode»
     .
```

### Anbefalte egenskaper for Generisk begrepsrelasjon

#### Generisk begrepsrelasjon – inndelingskriterium (dct:description)

| ***English name*** | *criterion of subdivision* |
| --- | --- |
| **URI** | dct:description |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb) for begrepsrelasjonen. Egenskapen bør gjentas når teksten er på flere språk. <br> *This property is used to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en) for the concept relation. This property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<tre> a skos:Concept ; # begrep ‘tre’
   skosno:hasGenericConceptRelation [ a skosno:GenericConceptRelation ; # har generisk relasjon
      skosno:hasSpecificConcept <løvtre> ; # … som har ‘løvtre’ som underbegrep
      dct:description "anatomi"@nb ; ] ; # med inndelingskriterium «anatomi» (bokmål)
  .
```

## Krav til RDF-representasjon av Partitiv begrepsrelasjon

| ***English name*** | *Partitive concept relation* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere en [partitiv begrepsrelasjon](https://termlex.no/term/174124356408986/nb). <br> *This class is used to represent a [partitive concept relation](https://termlex.no/term/174124356408986/en).* |
| **URI** | skosno:PartitiveConceptRelation |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

### Obligatoriske egenskaper for *Partitiv begrepsrelasjon*

#### Partitiv begrepsrelasjon – har delbegrep (skosno:hasPartitiveConcept)

| ***English name*** | *has partitive concept* |
| --- | --- |
| **URI** | skosno:hasPartitiveConcept |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til et annet begrep ([delbegrep](https://termlex.no/term/174124359000395/nb)) som inngår i dette begrepet, i en partitiv begrepsrelasjon mellom disse. <br> *This property is used to refer to another concept (the [partitive concept](https://termlex.no/term/174124359000395/en)) that is part of this concept, in a partitive concept relation between the two concepts.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Enten denne eller egenskapen [Partitiv begrepsrelasjon – har helhetsbegrep (skosno:hasComprehensiveConcept)](#Partitiv-begrepsrelasjon-har-helhetsbegrep) skal brukes, ikke begge samtidig. <br> *Either this property or the property [Partitiv begrepsrelasjon – har helhetsbegrep (skosno:hasComprehensiveConcept)](#Partitiv-begrepsrelasjon-har-helhetsbegrep) shall be used, not both at the same time.* |

Eksempel i RDF Turtle, for NAVs begrep 974 «foreldrepengeperiode»:

``` turtle
<https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> a skos:Concept ; # begrep «foreldrepengeperiode»
   skosno:hasPartitiveConceptRelation [ a skosno:PartitiveConceptRelation ; # har en partitiv relasjon
      skosno:hasPartitiveConcept <https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> ; ] ; # .. som har delbegrep «mødrekvote»
  .
```

#### Partitiv begrepsrelasjon – har helhetsbegrep (skosno:hasComprehensiveConcept)

| *English name* | *has comprehensive concept* |
| --- | --- |
| URI | skosno:hasComprehensiveConcept |
| Verdiområde / *Range* | skos:Concept |
| Anvendelse / *Usage note* | Egenskapen brukes til å referere til et annet begrep ([helhetsbegrepet](https://termlex.no/term/174124355708604/nb)) som inneholder dette begrepet, i en partitiv begrepsrelasjon mellom disse. <br> *This property is used to refer to another concept (the [comprehensive concept](https://termlex.no/term/174124355708604/en)) that contains this concept, in a partitive concept relation between the two concepts.* |
| Multiplisitet / *Multiplicity* | 1..n |
| Kravnivå / *Requirement level* | Obligatorisk / *Mandatory* |
| Merknad / *Note* | Enten denne eller egenskapen [Partitiv begrepsrelasjon – har delbegrep (skosno:hasPartitiveConcept)](#Partitiv-begrepsrelasjon-har-delbegrep) skal brukes, ikke begge samtidig. <br> *Either this property of the property [Partitiv begrepsrelasjon – har delbegrep (skosno:hasPartitiveConcept)](#Partitiv-begrepsrelasjon-har-delbegrep) shall be used, not both at the same time.* |

Eksempel i RDF Turtle, for NAVs begrep 975 «mødrekvote»:

``` turtle
<https://data.norge.no/concepts/6bd8baed-c9d7-4dbc-b850-78ceeebdc1d5> a skos:Concept ; # begrep «mødrekvote»
   skosno:hasPartitiveConceptRelation [ a skosno:PartitiveConceptRelation ; # har en partitiv relasjon
      skosno:hasComprehensiveConcept <https://data.norge.no/concepts/4729eca4-f145-4518-8309-3e02a84dfc55> ; ] ; # … som har helhetsbegrep «foreldrepengeperiode»
  .
```

### Anbefalte egenskaper for *Partitiv begrepsrelasjon*

#### Partitiv begrepsrelasjon – inndelingskriterium (dct:description)

| ***English name*** | *criterion of subdivision* |
| --- | --- |
| **URI** | dct:description |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi [inndelingskriterium](https://termlex.no/term/171137526103099/nb) for begrepsrelasjonen. Egenskapen bør gjentas når teksten er på flere språk. <br> *This property is used to specify the [criterion of subdivision](https://termlex.no/term/171137526103099/en) for the concept relation. This property should be repeated for parallel language versions of the text.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle:

``` turtle
<tre> a skos:Concept ; # begrep ‘tre’
   skosno:hasPartitiveConceptRelation [ a skosno:PartitiveConceptRelation ; # har partitiv relasjon
      <skosno:hasPartitiveConcept> <stamme>, <rot>, <grein> # … som har delbegrep
      dct:description "anatomi"@nb ; ] ; # med inndelingskriterium «anatomi» (bokmål)
  .
```

## Krav til RDF-representasjon av Begrepssamling

| ***English name*** | *Collection* |
| --- | --- |
| **Anvendelse / *Usage note*** | Klassen brukes til å representere en samling av [begreper](https://termlex.no/term/174124357008750/nb). <br> *This class is used to represent a collection of [concepts](https://termlex.no/term/174124357008750/en).* |
| **URI** | skos:Collection |
| **Kravnivå / *Requirement level*** | Valgfri / *Optional* |

### Obligatoriske egenskaper for *Begrepssamling*

#### Begrepssamling – identifikator (dct:identifier)

| ***English name*** | *identifier* |
| --- | --- |
| **URI** | dct:identifier |
| **Verdiområde / *Range*** | xsd:anyURI |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi identifikator til begrepssamlingen. <br> *This property is used to specify the identifier of the concept collection.* |
| **Multiplisitet / *Multiplicity*** | 1..1 |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Se [Om identifikator (dct:identifier) i Veileder for beskrivelse av datasett osv.](https://data.norge.no/guide/veileder-beskrivelse-av-datasett/#om-identifikator) <br> *See [Om identifikator (dct:identifier) i Veileder for beskrivelse av datasett osv. (in Norwegian only)](https://data.norge.no/guide/veileder-beskrivelse-av-datasett/#om-identifikator).* |

Eksempel i RDF Turtle: Se under [Eksempel på en begrepssamling representert i RDF Turtle](#RDF-eksempel-Begrepssamling).

#### Begrepssamling – inneholder begrep (skos:member)

| ***English name*** | *member* |
| --- | --- |
| **URI** | skos:member |
| **Verdiområde / *Range*** | skos:Concept |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til begrep som inngår i begrepssamlingen. <br> *This property is used to refer to concepts that are members of the concept collection.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

#### Begrepssamling – kontaktpunkt (dcat:contactPoint)

| ***English name*** | *contact point* |
| --- | --- |
| **URI** | dcat:contactPoint |
| **Verdiområde / *Range*** | vcard:Organization or vcard:Group |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi kontaktpunkt som kan nås ved spørsmål om begrepssamlingen. Det skal være maks. ett kontaktpunkt per språk, hvis det er ulike kontaktpunkter for f.eks. norske vs. internasjonale kontakter. <br> *This property is used to specify contact point which may be reached regarding the concept collection. There shall be maximum one contact point per language, when there are different contact points for e.g. Norwegian vs. international contacts.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle: Se under [Eksempel på en begrepssamling representert i RDF Turtle](#RDF-eksempel-Begrepssamling).

#### Begrepssamling – navn (dct:title)

| ***English name*** | *title* |
| --- | --- |
| **URI** | dct:title |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi navnet på begrepssamlingen. Egenskapen bør gjentas når navnet finnes på flere skriftspråk. <br> *This property is used to specify the title of the concept collection. This property should be repeated for parallel language versions of the title.* |
| **Multiplisitet / *Multiplicity*** | 1..n |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |

Eksempel i RDF Turtle: Se under [Eksempel på en begrepssamling representert i RDF Turtle](#RDF-eksempel-Begrepssamling).

#### Begrepssamling – publisert av (dct:publisher)

| ***English name*** | *publisher* |
| --- | --- |
| **URI** | dct:publisher |
| **Verdiområde / *Range*** | org:Organization |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å referere til virksomheten som har publisert begrepssamlingen. <br> *This property is used to refer to the publisher of the concept collection.* |
| **Multiplisitet / *Multiplicity*** | 1..1 |
| **Kravnivå / *Requirement level*** | Obligatorisk / *Mandatory* |
| **Merknad / *Note*** | Virksomhetens identifikasjonsnummer bør brukes, for eksempel [Enhetsregisterets organisasjonsnummer](https://data.norge.no/concepts/f6639f5e-280e-4dbb-991e-3faca3bf622c). <br> *The organization’s identifier should be used, e.g. the organization number registered in the Central Coordinating Register for Legal Entities (CCR).* |

Eksempel i RDF Turtle: se under [Eksempel på en begrepssamling representert i RDF Turtle](#RDF-eksempel-Begrepssamling).

### Anbefalte egenskaper for *Begrepssamling*

#### Begrepssamling – beskrivelse (dct:description)

| ***English name*** | *description* |
| --- | --- |
| **URI** | dct:description |
| **Verdiområde / *Range*** | rdf:langString |
| **Anvendelse / *Usage note*** | Egenskapen brukes til å oppgi beskrivelsen av begrepssamling. Egenskapen bør gjentas når beskrivelsen finnes på flere skriftspråk. <br> *This property is used to provide a description of the concept collection. This property should be repeated for parallel language versions of the description.* |
| **Multiplisitet / *Multiplicity*** | 0..n |
| **Kravnivå / *Requirement level*** | Anbefalt / *Recommended* |

Eksempel i RDF Turtle: se under [Eksempel på en begrepssamling representert i RDF Turtle](#RDF-eksempel-Begrepssamling).

# Vedlegg A - Navnerom som er brukt i denne standard

Navnerom for denne standarden er `https://data.norge.no/vocabulary/skosno#`

| **Prefiks** | **Navnerom** | **Forklaring/navn** |
| --- | --- | --- |
| adms | `http://www.w3.org/ns/adms#` | [Asset Description Metadata Schema](https://www.w3.org/TR/vocab-adms/) |
| dcat | `http://www.w3.org/ns/dcat#` | [Data Catalog Vocabulary](https://www.w3.org/TR/vocab-dcat-2/) |
| dct | `http://purl.org/dc/terms/` | [DCMI Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/) |
| euvoc | `http://publications.europa.eu/ontology/euvoc#` | [EuroVoc](https://op.europa.eu/en/web/eu-vocabularies/dataset/-/resource?uri=http://publications.europa.eu/resource/dataset/eurovoc) |
| org | `http://www.w3.org/ns/org#` | [The Organization Ontology](https://www.w3.org/TR/vocab-org/) |
| owl | `http://www.w3.org/2002/07/owl#` | [Web Ontology Language (OWL)](https://www.w3.org/OWL/) |
| rdf | `http://www.w3.org/1999/02/22-rdf-syntax-ns#` | [RDF 1.1 XML Syntax](https://www.w3.org/TR/rdf-syntax-grammar/) |
| rdfs | `http://www.w3.org/2000/01/rdf-schema#` | [RDF Schema 1.1](https://www.w3.org/TR/rdf-schema/) |
| skos | `http://www.w3.org/2004/02/skos/core#` | [SKOS Simple Knowledge Organization System](https://www.w3.org/TR/skos-reference/) |
| skosno | `https://data.norge.no/vocabulary/skosno#` | Denne standard |
| uneskos | `http://purl.org/umu/uneskos#` | [UNESKOS Vocabulary](https://skos.um.es/TR/uneskos/) |
| vcard | `http://www.w3.org/2006/vcard/ns#` | [vCard Ontology - for describing People and Organizations](https://www.w3.org/TR/vcard-rdf/) |
| xkos | `http://rdf-vocabulary.ddialliance.org/xkos#` | [An SKOS extension for representing statistical classifications](https://rdf-vocabulary.ddialliance.org/xkos.html) |
| xsd | `http://www.w3.org/2001/XMLSchema#` | [XML Schema Part 2: Datatypes Second Edition](https://www.w3.org/TR/xmlschema-2/) |

Eksempel på prefiksene ovenfor uttrykt i RDF Turtle (*eksemplet er deskriptivt*):

``` turtle
@prefix adms: <http://www.w3.org/ns/adms#> .
@prefix dcat: <http://www.w3.org/ns/dcat#> .
@prefix dct: <http://purl.org/dc/terms/> .
@prefix euvoc: <http://publications.europa.eu/ontology/euvoc#> .
@prefix org: <http://www.w3.org/ns/org#> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix skosno: <https://data.norge.no/vocabulary/skosno#> .
@prefix uneskos: <http://purl.org/umu/uneskos#> .
@prefix vcard: <http://www.w3.org/2006/vcard/ns#> .
@prefix xkos: <http://rdf-vocabulary.ddialliance.org/xkos#> .
@prefix xkosno: <https://data.norge.no/vocabulary/xkosno#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
```

# Vedlegg B - Forenklet modell for SKOS-AP-NO-Begrep

*Vedlegget er deskriptivt*.

Ved eventuelle avvik mellom UML-diagrammene og prosatekst-beskrivelsene av kravene har prosatekst-beskrivelsene forrang.

## Forenklet modell, med kun obligatoriske klasser og deres obligatoriske egenskaper

UML-diagrammet nedenfor viser de obligatoriske klassene med deres obligatoriske egenskaper, og relasjoner mellom disse.

*\[Figur utelatt\]*

## Forenklet modell, uten begrepsrelasjoner

*\[Figur utelatt\]*

## Forenklet modell, med kun begrepsrelasjoner

*\[Figur utelatt\]*

Det finnes andre typer assosiative begrepsrelasjoner i tillegg til de som er vist i figuren, som også kan brukes.

# Vedlegg C – Om begrepsrelasjoner

*Vedlegget er deskriptivt*.

Et begrep kan ha relasjoner til andre begreper. En relasjon består av to begreper pluss en betydning som kan uttrykkes med tekst eller type. [Omgrepssystem i Termlosen](https://data.norge.no/specification/termlosen/#kap1.4) nevner tre hovedgrupper av relasjoner: generiske, partitive og assosiative.

En *generisk* relasjon består et overbegrep og et underbegrep. Underbegrepet har de samme kjennetegnene som overbegrepet, og minst ett atskillende kjennetegn i tillegg. Et eksempel fra [Termlosen](https://data.norge.no/specification/termlosen#kap1.4.1): begrepet «tre» kan ha et underbegrep «eviggrønt tre» og et annet underbegrep «sommergrønt tre». Her har vi altså to relasjoner. Valget av atskillende kjennetegn kalles *inndelingskriterium*. I dette eksemplet er inndelingskriteriet «bladfelling».

Generiske relasjoner danner ofte rene hierarkier, men i noen tilfeller kan det være aktuelt å gi et underbegrep flere overbegreper.

En *partitiv* relasjon angir at et begrep *er del av* (inngår i) et annet begrep, som dermed *inneholder* det første begrepet. Relasjonen skal kunne forstås begge veier, for eksempel:

- «mødrekvote» *er del av* «foreldrepengeperiode»

- «foreldrepengeperiode» *inneholder* «mødrekvote»

Begrepet «foreldrepengeperiode» *inneholder* også begrepene «fedrekvote» og «fellesperiode», i tillegg til «mødrekvote». Dermed har vi til sammen tre partitive relasjoner med utgangspunkt i begrepet «foreldrepengeperiode».

Et begrep kan være del av flere andre begreper. For eksempel kan begrepet «styringsenhet» være del av begrepet «lydanlegg» og begrepet «lysanlegg». Til sammen har vi da to partitive relasjoner med utgangspunkt i begrepet «styringsenhet».

En *assosiativ* relasjon kan være av en av mange forskjellige typer. Her blir rollene viktige, for de er ikke forutbestemte slik som i generiske og partitive relasjoner. For eksempel kan vi ønske å uttrykke at

- begrep A *muliggjør* begrep B

Her er *muliggjør* den rollen begrep A spiller overfor begrep B. Leser vi relasjonen motsatt vei, må vi i dette tilfellet velge en annen rolle: begrep B *forutsetter* begrep A.

Det er opp til begrepsforfatterne å velge hvilke typer assosiative relasjoner de trenger. Relasjonene skal kunne forstås begge veier, og ordlyden hjelper oss til å bestemme typen. Eksempler på assosiative relasjoner kan være

- «forutsetter – muliggjør»

- «har nært samsvar med – har nært samsvar med»

- «erstatter – er erstattet av»

Merk at noen relasjonstyper er symmetriske; de leses likt begge veier. Dette gjelder blant andre relasjonstypene «har nært samsvar med» og «er relatert til». Det finnes ingen endelig liste over assosiative relasjonstyper, men [NS-ISO 704:2022 *Terminology work - Principles and methods*](https://online.standard.no/ns-iso-704-2022) gir mange gode forslag.

# Vedlegg D – Eksempler i RDF Turtle

*Vedlegget er deskriptivt*.

## Eksempler på begrepsbeskrivelser representert i RDF Turtle

**Eksempel på en begrepsbeskrivelse med kun obligatoriske opplysninger**, basert på begrepet [«mødrekvote»](https://data.norge.no/concepts/798f7000-6e16-3bb2-9b84-66d37a5523a1), hentet fra data.norge.no, 2025-11-18:

- **anbefalt term**: «mødrekvote» (bokmål), «mødrekvote» (nynorsk)

- **definisjon**: «den delen av foreldrepengeperioden som er forbeholdt mor» (bokmål)

- **identifikator**: https://data.nav.no/begrep/BEGREP-975

- **kontaktpunkt**: <begrepskatalogen@nav.no>

- **publisert av**: 889640782 (organisasjonsnummer til NAV)

**Eksempelet i RDF Turtle**:

``` turtle
<https://data.norge.no/concepts/798f7000-6e16-3bb2-9b84-66d37a5523a1> a skos:Concept ; # begrep
   skos:prefLabel "mødrekvote"@nb , "mødrekvote"@nn ; # anbefalt term
   skos:definition "den delen av foreldrepengeperioden som er forbeholdt mor"@nb ;  # definisjon
   dct:identifier "https://data.nav.no/begrep/BEGREP-975"^^xsd:anyURI ; # identifikator
   dcat:contactPoint [ a vcard:Organization ; # kontaktpunkt
      vcard:hasEmail <mailto:begrepskatalogen@nav.no> ; ] ; # e-post
   dct:publisher <https://organization-catalog.fellesdatakatalog.digdir.no/organizations/889640782> ; # publisert av
   .
```

**Eksempel på noen anbefalte opplysninger**, basert på begrepet [«innholdsdefinisjon»](https://termlex.no/term/174124355709972/nb), hentet fra Termlex til Standard Norge, 2025-11-18:

- **fagområde**: «terminologi» (bokmål)

- **merknad**: «Innholdsdefinisjoner foretrekkes framfor andre typer definisjoner (3.3.1) fordi de tydelig avdekker kjennetegnene (3.2.1) til et begrep (3.2.7) i et begrepssystem (3.2.28): de bør brukes når det er mulig.» (bokmål)

- **tillatt term**: «intensjonell definisjon» (bokmål)

**Eksempelet i RDF Turtle**:

``` turtle
<https://termlex.no/term/174124355709972/nb> a skos:Concept ; # begrep
   dct:subject "terminologi"@nb ; # fagområde
   skos:scopeNote "Innholdsdefinisjoner foretrekkes framfor andre typer definisjoner …"@nb ; # merknad
   skos:altLabel "intensjonell definisjon"@nb ; # tillatt term
.
```

**Eksempel på noen valgfrie opplysninger**, ved å bruke et fiktivt eksempel, begrepet «fiktivt begrep»:

- **datastrukturterm**: aFictiveConcept

- **eksempel**: «eksempelbegrep, testbegrep» (bokmål)

- **frarådd term**: «fiktivt konsept» (bokmål)

- **status**: gyldig

- **verdiområde**: lovlige verdier: eksempelbegrep, testbegrep, tullebegrep

- **versjonsnummer**: 1.1

- **versjonsnote**: «Nå med 'tullebegrep' også som en lovlig verdi» (bokmål)

- **inngår i begrepssamling**: Fiktiv begrepssamling

**Eksempelet i RDF Turtle**:

``` turtle
<aFictiveConcept> a skos:Concept ; # begrep
   skosno:dataStructureLabel "aFictiveConcept" ; # datastrukturterm
   skos:example "eksempelbegrep, testbegrep"@nb ; # eksempel
   skos:hiddenLabel "fiktivt konsept"@nb ; # frarådd term
   euvoc:status <http://publications.europa.eu/resource/authority/concept-status/CURRENT> ; # status
   skosno:valueRange <https://example.org/aFictiveCodeList/> ; # verdiområde
   owl:versionInfo "1.1" ; # versjonsnummer
   adms:versionsNote "Nå med «tullebegrep» også som en lovlig verdi"@nb ; # versjonsnote
   uneskos:memberOf <https://example.org/aFictiveConceptCollection/> ; # inngår i begrepssamling
   .
```

**Eksempel på en generisk relasjon**, basert på [figur 4 i kap. 1.4.1 i Termlosen](https://data.norge.no/specification/termlosen/#kap1.4.1), for begrepet «tre»:

- **generaliserer**: «eviggrønt tre» (nynorsk)

- **inndelingskriterium**: «bladfelling» (nynorsk)

**Eksempelet i RDF Turtle**:

``` turtle
<tre> a skos:Concept ; # begrep
   skosno:hasGenericConceptRelation [ a skosno:GenericConceptRelation ; # har en generisk begrepsrelasjon
      skosno:hasSpecificConcept <eviggrnøt-tre> ; # … som har et underbegrep / spesifikt begrep
      dct:description "bladfelling"@nn ; # … og med inndelingskriterium oppgitt på nynorsk
      ] ;
   .
```

**Eksempel på en partitiv relasjon**, basert på [figur 6 i kap. 1.4.2 i Termlosen](https://data.norge.no/specification/termlosen/#kap1.4.2), for begrepet «rot»:

- **helhetsbegrep**: «tre» (nynorsk)

- **inndelingskriterium**: «anatomi» (nynorsk)

**Eksempelet i RDF Turtle**:

``` turtle
<rot> a skos:Concept ; # begrep
   skosno:hasPartitiveConceptRelation [ a skosno:PartitiveConceptRelation ; # har en partitiv begrepsrelasjon
      skosno:hasComprehensiveConcept <tre> ; # … som har et helhetsbegrep
      dct:description "anatomi"@nn ; # … og med inndelingskriterium oppgitt på nynorsk
      ] ;
   .
```

**Eksempel på en assosiativ relasjon**, basert på begrepet [«lovlig opphold»](https://data.norge.no/concepts/8bea51a9-23e9-3177-9900-850d18d33f97), hentet fra data.norge.no, 2025-11-18:

- **relasjonsrolle**: muliggjør

- **til-begrep**: [«medlem i folketrygden»](https://data.norge.no/concepts/9b4023a0-99b6-3352-9e4e-cc0944e66f40)

**Eksempelet i RDF Turtle**:

``` turtle
<https://data.norge.no/concepts/8bea51a9-23e9-3177-9900-850d18d33f97> a skos:Concept ; # begrep
   skosno:isFromConceptIn [ a skosno:AssociativeConceptRelation ; # er fra-begrep i en assosiativ begrepsrelasjon
      skosno:hasToConcept <https://data.norge.no/concepts/9b4023a0-99b6-3352-9e4e-cc0944e66f40> ; # … som har til-begrep «medlem i folketrygden»
      skosno:relationRole <muliggjør> ; # … og som har relasjonsrollen «muliggjør»
      ] ;
   .
```

## Eksempel på en begrepssamling representert i RDF Turtle

**Eksempel på en begrepssamling**, [begrepsoversikten i Felles datakatalog](https://data.norge.no/concepts):

- **identifikator**: <https://data.norge.no/concepts>

- **kontaktpunkt**: <fellesdatakatalog@digdir.no>

- **navn**: «Begrepsoversikt» (bokmål)

- **publisert av**: 991825827 (organisasjonsnummer til Digitaliseringsdirektoratet)

- **beskrivelse**: «Oversikt over begreper som er forvaltet av offentlig forvaltning» (bokmål)

**Eksempelet i RDF Turtle**:

``` turtle
<https://data.norge.no/concepts> a skos:Collection ; # begrepssamling
   dct:identifier "https://data.norge.no/concepts"^^xsd:anyURI ; # identifikator
   dcat:contactPoint [ a vcard:Organization ; # kontaktpunkt
      vcard:hasEmail <mailto:fellesdatakatalog@digdir.no> ; ] ; # e-post
   dct:title "Begrepsoversikt"@nb ; # navn på bokmål
   dct:publisher <https://organization-catalog.fellesdatakatalog.digdir.no/organizations/991825827> ; # publisert av
   dct:description "Oversikt over begreper som er forvaltet av offentlig forvaltning"@nb ; # beskrivelse på bokmål
   .
```

# Vedlegg E – Endringslogg

*Vedlegget er deskriptivt*.

## Endringer fra v.2.0.3 til v.2.0.x

Kun redaksjonelle oppdateringer, for å rette opp skrivefeil, lenkefeil, uoverensstemmelser mellom tekst og tegning, upresise formuleringer og lignende.

## Endringer fra v.2.0.1 til v.2.0.3

Kun redaksjonelle justeringer, hovedsakelig for å ta med ting fra veilederen slik at veilederen kan overflødiggjøres.

## Endringer fra v.2.0.0 til v.2.0.1

Kun redaksjonelle justeringer, bl.a. at `adms:status` er rettet til `euvoc:status` (fordi RDF-delen av standarden var ment å følge SKOS-AP-EU som EUs Publications Office også bruker, og der er `euvoc:status` brukt).

## Endringer ved publisering av v.2.0.0

Denne standarden skal erstatte følgende to standarder:

- [*Forvaltningsstandard for begrepsbeskrivelser*](https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser/) (v.2.0.2)

- [*SKOS-AP-NO-Begrep – Forvaltningsstandard for tilgjengeliggjøring av begrepsbeskrivelser basert på SKOS*](https://data.norge.no/specification/skos-ap-no-begrep/v1.1) (v.1.1.1)

Endringene fra [*Forvaltningsstandard for begrepsbeskrivelser*](https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser/) (v.2.0.2) til denne versjonen:

- **Kravnivå**: Denne versjonen opererer med kravnivåene «obligatorisk» (opplysninger som skal tas med), «anbefalt» (opplysninger som bør tas med hvis de finnes) og «valgfri» (opplysninger som kan tas med), mens forrige versjon har kun «obligatorisk» (uttrykt ved multiplisitet 1..1 eller 1..n) og ellers (ikke-obligatorisk).

- **UML-diagram**: UML-diagrammene i denne versjonen brukes bare til [Krav til RDF-representasjon av begreper og begrepssamlinger](#Del2) og ikke [Krav til beskrivelse av begreper og begrepssamlinger](#Del1). De er dessuten deskriptive og ikke normative i denne versjonen, mens de var normative i forrige versjon.

- **Begrep**:

  - Følgende egenskaper har fått endret kravnivå:

    - «ansvarlig virksomhet» er endret til «anbefalt» fra tidligere «obligatorisk». Dette fordi mange begrepsbeskrivelser har et uklart opphav, og selv om kilden er kjent er det ikke sikkert at denne virksomheten vil vedkjenne seg ansvaret for definisjonen. Se også den nye obligatoriske egenskapen «publisert av».

    - «kontaktpunkt» er endret til «obligatorisk» fra tidligere «ikke-obligatorisk», for at det alltid skal være mulig å ta kontakt med den som har publisert begrepsbeskrivelsen.

  - Følgende egenskaper har fått endret multiplisitet:

    - For «anbefalt term» er multiplisitet endret fra 1..n til 2..n, fordi anbefalt term skal finnes på både bokmål og nynorsk.

    - Som konsekvens av endret kravnivå nevnt ovenfor, er multiplisitet også endret for de berørte egenskapene.

  - Følgende egenskaper har fått endret verdiområde/*range*:

    - Verdiområde/*range* for «fagområde» er endret fra bare «tekst» til «tekst» eller «kodet verdi». Dette for å tilrettelegge for mest mulig bruk av strukturerte data fremfor fritekst.

    - Verdiområde/*range* for «verdiområde» (tidligere «omfang») er endret fra bare «kodet verdi» til «tekst» eller «kodet verdi». Dette for å tilrettelegge for å kunne oppgi verdiområde direkte.

  - Følgende egenskaper har fått endret norske navn:

    - «sist oppdatert» er endret til «dato sist oppdatert» som er et mer presist navn.

    - «betydningsbeskrivelse» er endret til «definisjon» som er et mer presist navn.

  - Følgende egenskaper utgår:

    - «alternativ formulering» utgår, fordi behovet kan dekkes av kombinasjonen «definisjon» og «målgruppe».

  - Følgende egenskaper er blitt slått sammen:

    - «fagområde» og «bruksområde» er slått sammen til én egenskap, «fagområde», fordi det har vist seg å være vanskelig å skille mellom disse to.

  - Følgende egenskaper er flyttet til denne klassen:

    - «eksempel» er flyttet hit fra «Definisjon» (tidligere «Betydningsbeskrivelse»), fordi «eksempel» er for hele begrepet og ikke for en gitt definisjonstekst.

    - «merknad» er flyttet hit fra «Definisjon» (tidligere «Betydningsbeskrivelse»), fordi «merknad» er for hele begrepet og ikke for en gitt definisjonstekst.

    - «verdiområde» (tidligere «omfang») er flyttet hit fra «Definisjon» (tidligere «Betydningsbeskrivelse»), fordi «verdiområde» er for hele begrepet og ikke for en gitt definisjonstekst.

  - Følgende nye egenskaper er lagt til:

    - obligatorisk egenskap «publisert av» er lagt til, for å kunne oppgi virksomheten som har publisert begrepsbeskrivelsen.

    - anbefalt egenskap «dato opprettet» er lagt til, for å kunne oppgi datoen da begrepet ble opprettet.

    - valgfri egenskap «status» er lagt til, for å kunne oppgi status på et begrep.

    - valgfri egenskap «versjonsnummer» er lagt til, for å kunne referere til en gitt versjon av et begrep.

    - valgfri egenskap «versjonsnote» er lagt til, for å kunne beskrive en gitt versjon av et begrep.

- **Definisjon**:

  - Følgende egenskaper er flyttet fra denne klassen:

    - «eksempel» er flyttet til «Begrep», fordi «eksempel» er for hele begrepet og ikke for en gitt definisjonstekst.

    - «merknad» er flyttet til «Begrep», fordi «merknad» er for hele begrepet og ikke for en gitt definisjonstekst.

    - «verdiområde» (tidligere «omfang») er flyttet til «Begrep», fordi «verdiområde» er for hele begrepet og ikke for en gitt definisjonstekst.

  - Følgende egenskaper har fått endret verdiområde/*range*:

    - Verdiområde/*range* for «kilde» er endret fra «kilde(r)» til «kilde(r) ev. med den ønskede rekkefølge eksplisitt oppgitt». Dette for å kunne oppgi rekkefølge mellom kildene.

  - Følgende egenskaper utgår:

    - «(dato) sist oppdatert» utgår, fordi det ikke lenger er behov for datostempling på dette nivået.

- **Assosiativ begrepsrelasjon**:

  - Følgende egenskaper er lagt til:

    - «relasjonsrolle» er lagt til, fordi det er viktig å oppgi relasjonsrollen begrepet har overfor det andre begrepet i en assosiativ relasjon mellom disse to.

  - Følgende egenskaper utgår:

    - «beskrivelse» utgår, og er erstattet av «relasjonsrolle» som det egentlig er behov for.

    - «(dato) sist oppdatert» utgår, fordi det ikke lenger er behov for datostempling på dette nivået.

- **Generisk begrepsrelasjon**:

  - Følgende egenskaper utgår:

    - «(dato) sist oppdatert» utgår, fordi det ikke lenger er behov for datostempling på dette nivået.

- **Partitiv begrepsrelasjon**:

  - Følgende egenskaper utgår:

    - «(dato) sist oppdatert» utgår, fordi det ikke lenger er behov for datostempling på dette nivået.

- **Begrepssamling**:

  - Følgende egenskaper har fått endret kravnivå:

    - «kontaktpunkt» er endret til «obligatorisk» fra tidligere «ikke-obligatorisk», for at det alltid skal være mulig å ta kontakt med den som har publisert begrepssamlingen.

  - Følgende egenskaper har fått endret norske navn:

    - «ansvarlig virksomhet» er endret til «publisert av» som er et mer presist navn.

- **Følgende klasser utgår**:

  - «Alternativ formulering» utgår, fordi behovet kan dekkes av kombinasjonen «definisjon» og «målgruppe».

  - «Betydningsbeskrivelse» utgår. Denne var en abstrakt klasse som ikke var ment å brukes i en konkret implementering. Behovet for denne klassen bortfaller når den ene subklassen «Alternativ formulering» utgår. I denne versjonen brukes kun klassen «Definisjon» som var den andre subklassen av «Betydningsbeskrivelse».

  - «Begrepsrelasjon» utgår. Denne var en abstrakt klasse som ikke var ment å brukes i en konkret implementering. Denne versjonen bruker de konkrete/spesialiserte klassene direkte. Det er derfor ikke lenger behov for denne abstrakte klassen.

  - «Term» utgår. Denne var en abstrakt klasse som ikke var ment å brukes i en konkret implementering. Det er dessuten ikke lenger behov for egenskapene i klassen («(dato) sist oppdatert» og «målgruppe»).

  - «AnbefaltTerm», «TillattTerm», «FrarådetTerm» og «Datastrukturterm» utgår. Det er ikke lenger behov for egenskapene i disse klassene («(dato) sist oppdatert» og «målgruppe»).

Endringene fra [*SKOS-AP-NO-Begrep – Forvaltningsstandard for tilgjengeliggjøring av begrepsbeskrivelser basert på SKOS*](https://data.norge.no/specification/skos-ap-no-begrep/v1.1) (v.1.1.1) til [Krav til RDF-representasjon av begreper og begrepssamlinger](#Del2) i denne versjonen:

- **Endringene i krav til innhold** nevnt ovenfor, fra [*Forvaltningsstandard for begrepsbeskrivelser*](https://data.norge.no/specification/forvaltningsstandard-begrepsbeskrivelser/) (v.2.0.2) til denne versjonen, gjelder også her.

- **Måten å spesifisere krav til RDF-representasjon på**, er i denne versjonen samkjørt med de andre RDF-baserte spesifikasjoner for informasjonsforvaltning, og dermed betydelig endret fra forrige versjon.

- **Kravnivå**: Denne versjonen spesifiserer eksplisitt kravnivå («obligatorisk», «anbefalt» og «valgfri») samt multiplisitet, mens forrige versjon henviste til kravene i tidligere *Forvaltningsstandard for begrepsbeskrivelser*.

- **URIer for klasser og egenskaper i RDF-representasjon**: URIer for egendefinerte klasser og egenskaper bruker nå engelske ord og uttrykk istedenfor norske i forrige versjon. Selv om URIene ikke er språkavhengige, men fordi standarden gjenbruker SKOS og andre internasjonale vokabularer som bruker engelske ord og uttrykk i URIene sine, er det hensiktsmessig at alle URIer bruker bare engelske ord og uttrykk. Se ellers [Oversikt over endringer av URIer til klasser og egenskaper](#Tabell-endringene-i-URIer).

- **Interoperabilitet med resten av EU**: Så langt det er mulig, gjenbruker denne versjonen EU-spesifikasjonen [SKOS-AP-EU](https://github.com/meaningfy-ws/SKOS-AP-EU) som EUs Publications Office også bruker.

- **Detaljerte endringer**: Som nevnt ovenfor er måten å spesifisere krav til RDF-representasjon på betydelig forskjellig fra forrige versjon, det er derfor uhensiktsmessig å beskrive alle endringer med detaljer.

| **Klasse-/egenskapsURI i SKOS-AP-NO v.1.1.1** | **Klasse-/egenskapsURI i Kapittel 3 av denne versjon** |
| --- | --- |
| **Klassen Begrep, skos:Concept** | **Klassen Begrep, skos:Concept** |
| Begrep – alternativ formulering, skosno:alternativFormulering | Utgår |
| Begrep – anbefaltTerm, skosxl:prefLabel | [Begrep – anbefalt term (skos:prefLabel)](#Begrep-anbefalt-term) |
| Begrep – ansvarlig virksomhet, dct:publisher | [Begrep – ansvarlig virksomhet (dct:creator)](#Begrep-ansvarlig-virksomhet) |
| Begrep – bruksområde, skosno:bruksområde | Utgår |
| Begrep – datastrukturterm, skosno:datastrukturTerm | [Begrep – datastrukturterm (skosno:dataStructureLabel)](#Begep-datastrukturterm) |
|  | Ny [Begrep – dato opprettet (dct:created)](#Begrep-dato-opprettet) |
|  | Ny [Begrep – definisjon (direkte angivelse) (skos:definition)](#Begrep-definisjon-direkte-angivelse) |
| Begrep – definisjon, skosno:definisjon | [Begrep – definisjon (via definisjonsobjekt) (euvoc:xlDefinition)](#Begrep-definisjon-via-definisjonsobjekt) |
|  | [Begrep – eksempel (skos:example)](#Begrep-eksempel), flyttet fra tidligere Definisjon |
| Begrep – frarådetTerm, skosxl:hiddenLabel | [Begrep – frarådd term (skos:hiddenLabel)](#Begrep-frarådd-term) |
| Begrep – gyldig fra og med, schema:startDate | [Begrep – dato gyldig fra og med (euvoc:startDate)](#Begrep-dato-gyldig-fra-og-med) |
| Begrep – gyldig til og med, schema:endDate | [Begrep – dato gyldig til og med (euvoc:endDate)](#Begrep-dato-gyldig-til-og-med) |
|  | [Begrep – merknad (skos:scopeNote)](#Begrep-merknad), flyttet fra tidligere Definisjon |
| Begrep – tillattTerm, skosxl:altLabel | [Begrep – tillatt term (skos:altLabel)](#Begrep-tillatt-term) |
|  | [Begrep – verdiområde (skosno:valueRange)](#Begrep-verdiområde), flyttet fra tidligere Definisjon |
|  | Ny [Begrep – er relatert til (skos:related)](#Begrep-er-relatert-til) |
|  | Ny [Begrep – generaliserer (xkos:generalizes)](#Begrep-generaliserer) |
|  | Ny [Begrep – spesialiserer (xkos:specializes)](#Begrep-spesialiserer) |
|  | Ny [Begrep – er del av (xkos:isPartOf)](#Begrep-er-del-av) |
|  | Ny [Begrep – inneholder (xkos:hasPart)](#Begrep-inneholder) |
|  | Ny [Begrep – har eksakt samsvar med (skos:exactMatch)](#Begrep-har-eksakt-samsvar-med) |
|  | Ny [Begrep – har nært samsvar med (skos:closeMatch)](#Begrep-har-nært-samsvar-med) |
|  | Ny [Begrep – inngår i begrepssamling (uneskos:memberOf)](#Begrep-inngår-i) |
|  | Ny [Begrep – publisert av (dct:publisher)](#Begrep-publisert-av) |
| Begrep – assosiativ relasjon, skosno:assosiativRelasjon | [Begrep – er fra-begrep i (skosno:isFromConceptIn)](#Begrep-er-fra-begrep-i) |
| Begrep – generisk relasjon, skosno:generiskRelasjon | [Begrep – har generisk begrepsrelasjon (skosno:hasGenericConceptRelation)](#Begrep-har-generisk-begrepsrelasjon) |
| Begrep – partitiv relasjon, skosno:partitivRelasjon | [Begrep – har partitiv begrepsrelasjon (skosno:hasPartitiveConceptRelation)](#Begrep-har-partitiv-begrepsrelasjon) |
| **Klassen Term, skosxl:Label** | Utgår |
| **Klassen Definisjon, skosno:Definisjon** | **Klassen Definisjon, euvoc:XlNote** |
| Definisjon – tekst, rdfs:label | [Definisjon – tekst (rdf:value)](#Definisjon-tekst) |
| Definisjon – kildebeskrivelse.forholdTilKilde, skosno:forholdTilKilde | [Definisjon – forhold til kilde (skosno:relationshipWithSource)](#Definisjon-forhold-til-kilde) |
| Definisjon – merknad, skos:scopeNote | Flyttet til klassen Begrep, [Begrep – merknad (skos:scopeNote)](#Begrep-merknad) |
| Definisjon – eksempel, skos:example | Flyttet til klassen Begrep, [Begrep – eksempel (skos:example)](#Begrep-eksempel) |
| Definisjon – omfang, skosno:omfang | Flyttet til klassen Begrep, [Begrep – verdiområde (skosno:valueRange)](#Begrep-verdiområde) |
| Definition – sistOppdatert, dct:modified | Utgår |
| **Klassen Alternativ formulering, skosno:AlternativFormulering** | Utgår |
| **Klassen Assosiativ relasjon, skosno:AssosiativRelasjon** | **Klassen Assosiativ begrepsrelasjon, skosno:AssociativeConceptRelation** |
| Assosiativ relasjon – assosiert begrep, skos:related | [Assosiativ begrepsrelasjon – har til-begrep (skosno:hasToConcept)](#Assosiativ-begrepsrelasjon-har-til-begrep) |
| Assosiativ relasjon – beskrivelse, dct:description | Utgår |
| Assosiativ relasjon – sistOppdatert, dct:modified | Utgår |
|  | Ny [Assosiativ begrepsrelasjon – relasjonsrolle (skosno:relationRole)](#Assosiativ-begrepsrelasjon-relasjonsrolle) |
| **Klassen Generisk relasjon, skosno:GeneriskRelasjon** | **Klassen Generisk begrepsrelasjon, skosno:GenericConceptRelation** |
| Generisk relasjon – overordnet begrep, xkos:specializes | [Generisk begrepsrelasjon – har overbegrep (skosno:hasGenericConcept)](#Generisk-begrepsrelasjon-har-overbegrep) |
| Generisk relasjon – underordnet begrep, xkos:generalizes | [Generisk begrepsrelasjon – har underbegrep (skosno:hasSpecificConcept)](#Generisk-begrepsrelasjon-har-underbegrep) |
| Generisk relasjon – sistOppdatert, dct:modified | Utgår |
| **Klassen Partitiv relasjon, skosno:PartitivRelasjon** | **Klassen Partitiv begrepsrelasjon, skosno:PartitiveConceptRelation** |
| Partitiv relasjon – overordnet begrep, dct:isPartOf | [Partitiv begrepsrelasjon – har helhetsbegrep (skosno:hasComprehensiveConcept)](#Partitiv-begrepsrelasjon-har-helhetsbegrep) |
| Partitiv relasjon – underordnet begrep, dct:hasPart | [Partitiv begrepsrelasjon – har delbegrep (skosno:hasPartitiveConcept)](#Partitiv-begrepsrelasjon-har-delbegrep) |
| Partitiv relasjon – sistOppdatert, dct:modified | Utgår |
| **Klassen Begrepssamling, skos:Collection** | **Klassen Begrepssamling, skos:Collection** |
| Begrepssamling – navn, rdfs:label | [Begrepssamling – navn (dct:title)](#Begrepssamling-navn) |

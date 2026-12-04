/*
 * Katalogsiden. Leser data/katalog.json (lages av `python -m katalog bygg`) og viser
 * begreper, kodeverk, informasjonsmodeller og sammenhengene mellom dem.
 *
 * Ren JavaScript uten byggesteg. Ruting med #-adresser, f.eks. #/begrep/person.
 * All tekst fra data settes inn via esc() for å unngå HTML-injeksjon.
 * Nye visninger: legg til en funksjon vis<Navn>() og en linje i RUTER.
 */
(function () {
  "use strict";

  var K = null; // hele katalogen
  var INN = {}, UT = {}; // relasjoner indeksert på til/fra
  var main = document.getElementById("innhold");

  // --- Hjelpefunksjoner ------------------------------------------------------

  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function t(obj) {
    if (obj == null) return "";
    if (typeof obj === "string") return obj;
    var v = obj[K.katalog.sprak] || obj.nb || obj.nn || obj.en;
    return Array.isArray(v) ? v.join(", ") : (v || "");
  }
  function liste(obj) {
    if (!obj) return [];
    var v = obj[K.katalog.sprak] || obj.nb || [];
    return Array.isArray(v) ? v : [v];
  }
  function finn(arr, felt, verdi) { return arr.find(function (x) { return x[felt] === verdi; }); }
  function begrep(id) { return finn(K.begreper, "id", id); }
  function kodeverk(id) { return finn(K.kodeverk, "id", id); }
  function modell(navn) { return finn(K.modeller, "name", navn); }

  var STATUS = {
    gjeldende: ["Gjeldende", "success"], kandidat: ["Kandidat", "warning"],
    foreldet: ["Foreldet", "danger"], tilbaketrukket: ["Tilbaketrukket", "neutral"]
  };
  function statusMerke(s) {
    if (!s) return "";
    var v = STATUS[s] || [s, "neutral"];
    return '<span class="ds-tag" data-color="' + v[1] + '">' + esc(v[0]) + "</span>";
  }
  function merke(tekst, farge) {
    return '<span class="ds-tag" data-color="' + (farge || "neutral") + '">' + esc(tekst) + "</span>";
  }

  /** Navn, lenke og type for en nodenøkkel som "begrep:person" eller "element:modell/Klasse". */
  function node(nokkel) {
    var i = nokkel.indexOf(":"), type = nokkel.slice(0, i), rest = nokkel.slice(i + 1), d = rest.split("/");
    if (type === "begrep") {
      var b = begrep(rest);
      return { type: type, navn: b ? t(b.anbefalt_term) : rest + " (finnes ikke)", lenke: "#/begrep/" + rest };
    }
    if (type === "kodeverk") {
      var k = kodeverk(rest);
      return { type: type, navn: k ? t(k.tittel) : rest, lenke: "#/kodeverk/" + rest };
    }
    if (type === "kode") {
      var kv = kodeverk(d[0]), kode = kv && finn(kv.koder, "kode", d[1]);
      return { type: type, navn: (kode ? t(kode.tekst) : d[1]) + " (" + (kv ? t(kv.tittel) : d[0]) + ", kode " + d[1] + ")", lenke: "#/kodeverk/" + d[0] };
    }
    if (type === "modell") {
      var m = modell(rest);
      return { type: type, navn: m ? m.title : rest, lenke: "#/modell/" + rest };
    }
    var mm = modell(d[0]), e = mm && finn(mm.elementer, "navn", d[1]);
    var elnavn = e ? e.tittel : d[1];
    if (type === "element") {
      return { type: type, navn: elnavn + " (" + (mm ? mm.title : d[0]) + ")", lenke: "#/modell/" + d[0] + "/" + d[1] };
    }
    var eg = e && finn(e.egenskaper, "navn", d[2]);
    return { type: "egenskap", navn: elnavn + " › " + (eg ? eg.tittel : d[2]) + " (" + (mm ? mm.title : d[0]) + ")", lenke: "#/modell/" + d[0] + "/" + d[1] };
  }
  function lenke(nokkel) {
    var n = node(nokkel);
    return '<a class="ds-link" href="' + n.lenke + '"><span class="typemerke ' + n.type + '"></span>' + esc(n.navn) + "</a>";
  }

  function brodsmuler(deler) {
    return '<nav class="brodsmuler" aria-label="Brødsmuler">' + deler.map(function (d) {
      return d[1] ? '<a href="' + d[1] + '">' + esc(d[0]) + "</a>" : esc(d[0]);
    }).join(" › ") + "</nav>";
  }
  function fakta(rader) {
    var html = rader.filter(function (r) { return r[1]; }).map(function (r) {
      return "<dt>" + esc(r[0]) + "</dt><dd>" + r[1] + "</dd>";
    }).join("");
    return html ? '<dl class="fakta">' + html + "</dl>" : "";
  }
  function seksjon(tittel, html) {
    return html ? '<section class="seksjon"><h2 class="ds-heading" data-size="sm">' + esc(tittel) + "</h2>" + html + "</section>" : "";
  }
  function lenkeliste(nokler, tekstFn) {
    if (!nokler.length) return "";
    return '<ul class="liste">' + nokler.map(function (n) {
      return "<li>" + lenke(n.nokkel || n) + (tekstFn ? ' <span class="svak">' + esc(tekstFn(n)) + "</span>" : "") + "</li>";
    }).join("") + "</ul>";
  }

  /** «Brukes i»: alt som peker på denne noden, gruppert etter type. */
  function brukesI(nokkel) {
    var inn = (INN[nokkel] || []);
    if (!inn.length) return '<p class="ds-paragraph svak">Ingenting i katalogen peker hit ennå.</p>';
    return '<ul class="liste">' + inn.map(function (k) {
      return "<li>" + lenke(k.fra) + ' <span class="svak">' + esc(k.type) + "</span></li>";
    }).join("") + "</ul>";
  }

  // --- Visninger -----------------------------------------------------------------

  function visOversikt() {
    var elementer = K.modeller.reduce(function (s, m) { return s + m.elementer.length; }, 0);
    var kort = [
      ["#/begreper", K.begreper.length, "begreper", "SKOS-AP-NO-Begrep"],
      ["#/kodeverk", K.kodeverk.length, "kodeverk", "XKOS-AP-NO"],
      ["#/modeller", K.modeller.length, "informasjonsmodeller", elementer + " modellelementer · ModellDCAT-AP-NO"],
      ["#/sammenhenger", K.relasjoner.length, "koblinger", "mellom begreper, kodeverk og modeller"]
    ];
    main.innerHTML =
      '<h1 class="ds-heading" data-size="lg">' + esc(K.katalog.navn) + "</h1>" +
      '<p class="ds-paragraph ingress">' + esc(K.katalog.beskrivelse) + "</p>" +
      '<div class="rutenett">' + kort.map(function (k) {
        return '<a class="kort-lenke" href="' + k[0] + '"><div class="ds-card"><div class="tall">' + k[1] +
          '</div><div class="ds-paragraph"><strong>' + esc(k[2]) + '</strong></div><div class="ds-paragraph svak" data-size="sm">' + esc(k[3]) + "</div></div></a>";
      }).join("") + "</div>" +
      seksjon("Last ned", '<ul class="liste">' +
        '<li><a class="ds-link" href="rdf/begreper.ttl">begreper.ttl</a> <span class="svak">SKOS-AP-NO-Begrep, Turtle</span></li>' +
        '<li><a class="ds-link" href="rdf/kodeverk.ttl">kodeverk.ttl</a> <span class="svak">XKOS-AP-NO, Turtle</span></li>' +
        '<li><a class="ds-link" href="rdf/informasjonsmodeller.ttl">informasjonsmodeller.ttl</a> <span class="svak">ModellDCAT-AP-NO, Turtle</span></li>' +
        '<li><a class="ds-link" href="data/katalog.json">katalog.json</a> <span class="svak">alt innhold samlet, brukes av denne siden</span></li></ul>');
  }

  function visBegreper(parametre) {
    var samlinger = K.samlinger, eiere = Array.from(new Set(K.begreper.map(function (b) { return b.begrepseier; }).filter(Boolean))).sort();
    main.innerHTML =
      '<h1 class="ds-heading" data-size="lg">Begreper</h1>' +
      '<p class="ds-paragraph ingress">Begrepene beskrives etter SKOS-AP-NO-Begrep. Velg et begrep for å se definisjon, relasjoner og hvor det brukes.</p>' +
      '<div class="filter">' +
      '<label>Filtrer<input class="ds-input" id="f-tekst" type="search" placeholder="term eller definisjon"></label>' +
      '<label>Status<select class="ds-input" id="f-status"><option value="">Alle</option>' +
      Object.keys(STATUS).map(function (s) { return '<option value="' + s + '">' + STATUS[s][0] + "</option>"; }).join("") + "</select></label>" +
      '<label>Begrepseier<select class="ds-input" id="f-eier"><option value="">Alle</option>' +
      eiere.map(function (e) { return '<option>' + esc(e) + "</option>"; }).join("") + "</select></label>" +
      '<label>Visning<select class="ds-input" id="f-visning"><option value="alfabetisk">Alfabetisk</option><option value="hierarki">Hierarki</option></select></label>' +
      "</div><div id='begrepsliste'></div>";

    var felt = ["f-tekst", "f-status", "f-eier", "f-visning"].map(function (id) { return document.getElementById(id); });
    function tegn() {
      var q = felt[0].value.toLowerCase(), st = felt[1].value, eier = felt[2].value, hierarki = felt[3].value === "hierarki";
      var treff = K.begreper.filter(function (b) {
        var tekst = (t(b.anbefalt_term) + " " + liste(b.tillatt_term).join(" ") + " " + t(b.definisjon)).toLowerCase();
        return (!q || tekst.indexOf(q) >= 0) && (!st || b.status === st) && (!eier || b.begrepseier === eier);
      });
      var sorter = function (a, b) { return t(a.anbefalt_term).localeCompare(t(b.anbefalt_term), "nb"); };
      var rader = [];
      if (hierarki && !q) {
        var ider = new Set(treff.map(function (b) { return b.id; }));
        var barn = {};
        K.relasjoner.forEach(function (r) {
          if (r.type === "overordnet") {
            var b = r.fra.slice(7), o = r.til.slice(7);
            (barn[o] = barn[o] || []).push(b);
          }
        });
        var harForelder = new Set([].concat.apply([], Object.values(barn)));
        var besok = function (b, niva) {
          if (!ider.has(b.id)) return;
          rader.push([b, niva]);
          (barn[b.id] || []).map(begrep).filter(Boolean).sort(sorter).forEach(function (c) { besok(c, niva + 1); });
        };
        treff.filter(function (b) { return !harForelder.has(b.id); }).sort(sorter).forEach(function (b) { besok(b, 0); });
      } else {
        rader = treff.sort(sorter).map(function (b) { return [b, 0]; });
      }
      document.getElementById("begrepsliste").innerHTML = rader.length ? '<p class="svak">' + rader.length + " begreper</p>" +
        '<ul class="liste">' + rader.map(function (r) {
          var b = r[0];
          return '<li class="innrykk-' + Math.min(r[1], 3) + '"><a class="ds-link" href="#/begrep/' + esc(b.id) + '">' + esc(t(b.anbefalt_term)) + "</a> " +
            statusMerke(b.status) + '<p class="forklaring">' + esc(t(b.definisjon)) + "</p></li>";
        }).join("") + "</ul>" : '<p class="ds-paragraph">Ingen begreper passer filteret.</p>';
    }
    felt.forEach(function (f) { f.addEventListener("input", tegn); });
    if (samlinger.length === 0) main.insertAdjacentHTML("beforeend", "<p>Ingen begrepssamlinger.</p>");
    tegn();
  }

  function visBegrep(id) {
    var b = begrep(id);
    if (!b) return ikkeFunnet("Begrepet «" + id + "» finnes ikke.");
    var n = "begrep:" + id;
    var ut = UT[n] || [], inn = INN[n] || [];
    var rel = function (liste, typ, retning) {
      return liste.filter(function (r) { return r.type === typ; }).map(function (r) { return retning === "ut" ? r.til : r.fra; });
    };
    var samling = finn(K.samlinger, "id", b.samling);
    var relasjoner = [
      ["Overordnet", rel(ut, "overordnet", "ut")], ["Underordnet", rel(inn, "overordnet", "inn")],
      ["Del av", rel(ut, "del av", "ut")], ["Har som del", rel(inn, "del av", "inn")],
      ["Relatert", rel(ut, "relatert", "ut").concat(rel(inn, "relatert", "inn"))],
      ["Erstatter", rel(ut, "erstatter", "ut")], ["Erstattet av", rel(inn, "erstatter", "inn")]
    ].filter(function (r) { return r[1].length; });
    var brukt = inn.filter(function (r) { return r.fra.indexOf("begrep:") !== 0; });
    // Assosiative relasjoner med rolle leses som setninger: «søker leverer søknad».
    var assosiative = ut.filter(function (r) { return r.type === "assosiativ"; }).map(function (r) {
      return "<li>" + esc(t(b.anbefalt_term)) + " <em>" + esc(r.rolle) + "</em> " + lenke(r.til) + "</li>";
    }).concat(inn.filter(function (r) { return r.type === "assosiativ"; }).map(function (r) {
      return "<li>" + lenke(r.fra) + " <em>" + esc(r.rolle) + "</em> " + esc(t(b.anbefalt_term)) + "</li>";
    }));

    main.innerHTML = brodsmuler([["Begreper", "#/begreper"], [t(b.anbefalt_term)]]) +
      '<div class="tittelrad"><h1 class="ds-heading" data-size="lg">' + esc(t(b.anbefalt_term)) + "</h1>" + statusMerke(b.status) + "</div>" +
      '<div class="to-kolonner"><div>' +
      '<p class="ds-paragraph" data-size="lg">' + esc(t(b.definisjon)) + "</p>" +
      fakta([
        ["Tillatt term", esc(liste(b.tillatt_term).join(", "))],
        ["Frarådet term", esc(liste(b.fraraadet_term).join(", "))],
        ["Nynorsk", esc(b.anbefalt_term && b.anbefalt_term.nn)],
        ["Engelsk", esc(b.anbefalt_term && b.anbefalt_term.en)],
        ["Merknad", esc(t(b.merknad))],
        ["Eksempel", esc(t(b.eksempel))],
        ["Kilde", esc((b.kilde || []).join(", "))],
        ["Fagområde", esc((b.fagomraade || []).join(", "))],
        ["Begrepseier", b.begrepseier ? esc(b.begrepseier) + ' <span class="svak">(intern, publiseres ikke)</span>' : ""],
        ["Samling", samling ? esc(t(samling.tittel)) : ""],
        ["Gyldig", b.gyldig_fra || b.gyldig_til ? esc((b.gyldig_fra || "") + " – " + (b.gyldig_til || "")) : ""],
        ["URI", '<code class="uri">' + esc(b.uri) + "</code>"]
      ]) +
      seksjon("Relasjoner til andre begreper",
        (assosiative.length ? '<h3 class="ds-heading" data-size="2xs">Assosiative</h3><ul class="liste">' + assosiative.join("") + "</ul>" : "") +
        relasjoner.map(function (r) {
          return '<h3 class="ds-heading" data-size="2xs">' + esc(r[0]) + "</h3>" + lenkeliste(r[1]);
        }).join("")) +
      seksjon("Brukes i", brukt.length ? '<ul class="liste">' + brukt.map(function (r) {
        return "<li>" + lenke(r.fra) + ' <span class="svak">' + esc(r.type) + "</span></li>";
      }).join("") + "</ul>" : '<p class="ds-paragraph svak">Ingen kodeverk eller modeller peker på dette begrepet ennå.</p>') +
      "</div><div>" +
      seksjon("Nærmeste sammenhenger", '<div class="graf-ramme liten" id="nabograf"></div>') +
      "</div></div>";
    tegnNabograf(n);
  }

  function visKodeverkListe() {
    main.innerHTML = '<h1 class="ds-heading" data-size="lg">Kodeverk</h1>' +
      '<p class="ds-paragraph ingress">Klassifikasjoner og kodelister etter XKOS-AP-NO. Hver kode kan peke på begrepet den representerer.</p>' +
      '<ul class="liste">' + K.kodeverk.slice().sort(function (a, b) { return t(a.tittel).localeCompare(t(b.tittel), "nb"); }).map(function (k) {
        return '<li><a class="ds-link" href="#/kodeverk/' + esc(k.id) + '">' + esc(t(k.tittel)) + "</a> " + merke(k.type) +
          ' <span class="svak">' + k.koder.length + " koder</span>" + '<p class="forklaring">' + esc(t(k.beskrivelse)) + "</p></li>";
      }).join("") + "</ul>";
  }

  function visKodeverk(id) {
    var k = kodeverk(id);
    if (!k) return ikkeFunnet("Kodeverket «" + id + "» finnes ikke.");
    var niva = {};
    k.koder.forEach(function (c) {
      var n = 0, o = c.overordnet;
      while (o != null && n < 10) { n++; var f = finn(k.koder, "kode", o); o = f ? f.overordnet : null; }
      niva[c.kode] = n;
    });
    // Ordne hierarkisk: foreldre før barn.
    var ordnet = [];
    var leggTil = function (forelder) {
      k.koder.filter(function (c) { return c.overordnet === forelder; }).forEach(function (c) { ordnet.push(c); leggTil(c.kode); });
    };
    leggTil(null);
    main.innerHTML = brodsmuler([["Kodeverk", "#/kodeverk"], [t(k.tittel)]]) +
      '<div class="tittelrad"><h1 class="ds-heading" data-size="lg">' + esc(t(k.tittel)) + "</h1>" + merke(k.type) + "</div>" +
      '<p class="ds-paragraph ingress">' + esc(t(k.beskrivelse)) + "</p>" +
      fakta([
        ["Dekker begrepet", k.dekker_begrep ? lenke("begrep:" + k.dekker_begrep) : ""],
        ["Versjon", esc(k.versjon)],
        ["URI", '<code class="uri">' + esc(k.uri) + "</code>"]
      ]) +
      seksjon("Koder", '<div class="tabell-ramme"><table class="ds-table" data-border><thead><tr><th>Kode</th><th>Tekst</th><th>Begrep</th></tr></thead><tbody>' +
        ordnet.map(function (c) {
          return '<tr><td class="mono innrykk-' + Math.min(niva[c.kode], 3) + '">' + esc(c.kode) + "</td><td>" + esc(t(c.tekst)) +
            (c.merknad ? '<div class="svak">' + esc(t(c.merknad)) + "</div>" : "") + "</td><td>" +
            (c.begrep ? lenke("begrep:" + c.begrep) : '<span class="svak">ikke koblet</span>') + "</td></tr>";
        }).join("") + "</tbody></table></div>") +
      seksjon("Brukes i", brukesI("kodeverk:" + id));
  }

  function visModeller() {
    var grupper = [["konseptuell", "Konseptuelle modeller"], ["logisk", "Logiske modeller"]];
    main.innerHTML = '<h1 class="ds-heading" data-size="lg">Informasjonsmodeller</h1>' +
      '<p class="ds-paragraph ingress">Modellene er LinkML-skjemaer og publiseres etter ModellDCAT-AP-NO. Logiske modeller realiserer en konseptuell modell.</p>' +
      grupper.map(function (g) {
        var ms = K.modeller.filter(function (m) { return m.nivaa === g[0]; });
        return seksjon(g[1], ms.length ? '<ul class="liste">' + ms.map(function (m) {
          var realiseresAv = (INN["modell:" + m.name] || []).filter(function (r) { return r.type === "realiserer"; });
          return '<li><a class="ds-link" href="#/modell/' + esc(m.name) + '">' + esc(m.title) + "</a> " +
            '<span class="svak">' + m.elementer.length + " elementer</span>" +
            (m.realiserer ? ' <span class="svak">· realiserer</span> ' + lenke("modell:" + m.realiserer) : "") +
            (realiseresAv.length ? ' <span class="svak">· realiseres av</span> ' + realiseresAv.map(function (r) { return lenke(r.fra); }).join(", ") : "") +
            '<p class="forklaring">' + esc(m.description) + "</p></li>";
        }).join("") + "</ul>" : '<p class="svak">Ingen.</p>');
      }).join("");
  }

  var BRUK = {
    "linkml": "– kilden til de andre filene",
    "json-schema": "– validere meldinger og API-er",
    "sql": "– utgangspunkt for tabeller, eller for å sammenligne med en database",
    "excel": "– fylle inn eksempeldata eller kartlegge felt, med nedtrekkslister for kodelister",
    "shacl": "– validere data som RDF"
  };

  var ELEMENTTYPE = { objekttype: "Objekttype", rotobjekttype: "Rotobjekttype", datatype: "Datatype", kodeliste: "Kodeliste" };

  function kardinalitet(eg) { return eg.min + ".." + (eg.max == null ? "*" : eg.max); }
  function egenskapType(m, eg) {
    if (eg.mal) return '<a class="ds-link" href="#/modell/' + esc(m.name) + "/" + esc(eg.mal) + '">' + esc(eg.mal) + '</a> <span class="svak">' + esc(eg.art) + "</span>";
    if (eg.kodeliste) return '<a class="ds-link" href="#/modell/' + esc(m.name) + "/" + esc(eg.kodeliste) + '">' + esc(eg.kodeliste) + '</a> <span class="svak">kodeliste</span>';
    return '<code>' + esc(eg.enkeltype) + "</code>" + (eg.monster ? ' <span class="svak">mønster ' + esc(eg.monster) + "</span>" : "");
  }
  function egenskapTabell(m, e) {
    if (!e.egenskaper.length) return "";
    return '<div class="tabell-ramme"><table class="ds-table"><thead><tr><th>Egenskap</th><th>Type</th><th>Antall</th><th>Begrep</th></tr></thead><tbody>' +
      e.egenskaper.map(function (eg) {
        return "<tr><td><strong>" + esc(eg.tittel) + '</strong><div class="svak mono">' + esc(eg.navn) + "</div>" +
          (eg.beskrivelse ? '<div class="svak">' + esc(eg.beskrivelse) + "</div>" : "") + "</td><td>" + egenskapType(m, eg) +
          "</td><td class=\"mono\">" + kardinalitet(eg) + "</td><td>" + (eg.begrep ? lenke("begrep:" + eg.begrep) : '<span class="svak">–</span>') + "</td></tr>";
      }).join("") + "</tbody></table></div>";
  }

  function visModell(navn) {
    var m = modell(navn);
    if (!m) return ikkeFunnet("Modellen «" + navn + "» finnes ikke.");
    var realiseresAv = (INN["modell:" + navn] || []).filter(function (r) { return r.type === "realiserer"; });
    main.innerHTML = brodsmuler([["Informasjonsmodeller", "#/modeller"], [m.title]]) +
      '<div class="tittelrad"><h1 class="ds-heading" data-size="lg">' + esc(m.title) + "</h1>" + merke(m.nivaa + " modell", "info") + "</div>" +
      '<p class="ds-paragraph ingress">' + esc(m.description) + "</p>" +
      fakta([
        ["Realiserer", m.realiserer ? lenke("modell:" + m.realiserer) : ""],
        ["Realiseres av", realiseresAv.map(function (r) { return lenke(r.fra); }).join(", ")],
        ["Sentrale begreper", m.begreper.map(function (b) { return lenke("begrep:" + b); }).join(", ")],
        ["Versjon", esc(m.version)],
        ["URI", '<code class="uri">' + esc(m.uri) + "</code>"]
      ]) +
      (m.nivaa === "konseptuell" ? seksjon("Oversikt", '<div id="konseptkart"></div>') : "") +
      (m.nivaa === "konseptuell" ? '<details class="seksjon"><summary>Vis elementene som liste</summary>' : "") +
      seksjon("Modellelementer", m.elementer.map(function (e) {
        return '<div class="ds-card" style="margin-bottom:1rem"><div class="tittelrad"><h3 class="ds-heading" data-size="xs">' +
          '<a class="ds-link" href="#/modell/' + esc(navn) + "/" + esc(e.navn) + '">' + esc(e.tittel) + "</a></h3>" + merke(ELEMENTTYPE[e.type] || e.type) +
          (e.begrep ? " " + lenke("begrep:" + e.begrep) : "") + "</div>" +
          (e.beskrivelse ? '<p class="ds-paragraph svak">' + esc(e.beskrivelse) + "</p>" : "") +
          (e.kodeverk ? '<p class="ds-paragraph">Verdier fra ' + lenke("kodeverk:" + e.kodeverk) + "</p>" : "") +
          egenskapTabell(m, e) + "</div>";
      }).join("")) + (m.nivaa === "konseptuell" ? "</details>" : "") +
      (m.nedlastinger && m.nedlastinger.length ?
        '<details class="seksjon"><summary>Filer generert fra modellen (JSON Schema, SQL, Excel, SHACL)</summary>' +
        '<p class="ds-paragraph svak">Laget med LinkML sine generatorer, med kodelistene fylt inn fra kodeverkene. Ikke en del av katalogen på data.norge.</p>' +
        '<ul class="liste">' + m.nedlastinger.map(function (n) {
          return '<li><a class="ds-link" href="' + esc(n.fil) + '" download>' + esc(n.tittel) + '</a> <span class="svak mono">' +
            esc(n.fil.split("/").pop()) + '</span> <span class="svak">' + esc(BRUK[n.type] || "") + "</span></li>";
        }).join("") + "</ul></details>" : "");
    if (m.nivaa === "konseptuell") {
      KonseptKart.tegn(document.getElementById("konseptkart"), m, {
        begrep: begrep,
        tekst: t,
        lenke: function (modellnavn, element) { return "#/modell/" + modellnavn + "/" + element; }
      });
    }
  }

  function visElement(navn, elementnavn) {
    var m = modell(navn), e = m && finn(m.elementer, "navn", elementnavn);
    if (!e) return ikkeFunnet("Elementet «" + elementnavn + "» finnes ikke i modellen «" + navn + "».");
    var n = "element:" + navn + "/" + elementnavn;
    var realiseresAv = (INN[n] || []).filter(function (r) { return r.type === "realiserer"; });
    var brukesAv = (INN[n] || []).filter(function (r) { return r.type !== "realiserer"; });
    main.innerHTML = brodsmuler([["Informasjonsmodeller", "#/modeller"], [m.title, "#/modell/" + navn], [e.tittel]]) +
      '<div class="tittelrad"><h1 class="ds-heading" data-size="lg">' + esc(e.tittel) + "</h1>" + merke(ELEMENTTYPE[e.type] || e.type) + "</div>" +
      (e.beskrivelse ? '<p class="ds-paragraph ingress">' + esc(e.beskrivelse) + "</p>" : "") +
      fakta([
        ["Modell", lenke("modell:" + navn)],
        ["Begrep", e.begrep ? lenke("begrep:" + e.begrep) : ""],
        ["Realiserer", e.realiserer && m.realiserer ? lenke("element:" + m.realiserer + "/" + e.realiserer) : ""],
        ["Realiseres av", realiseresAv.map(function (r) { return lenke(r.fra); }).join(", ")],
        ["Spesialiserer", e.generaliserer ? lenke("element:" + navn + "/" + e.generaliserer) : ""],
        ["Verdier fra", e.kodeverk ? lenke("kodeverk:" + e.kodeverk) : ""],
        ["URI", '<code class="uri">' + esc(e.uri) + "</code>"]
      ]) +
      seksjon("Egenskaper", egenskapTabell(m, e)) +
      seksjon("Brukes av", brukesAv.length ? lenkeliste(brukesAv.map(function (r) { return { nokkel: r.fra, type: r.type }; }), function (x) { return x.type; }) : "");
  }

  // --- Sammenhenger (nettverk) ----------------------------------------------------

  /** Slår kode inn i kodeverk og egenskap inn i element, så grafen blir lesbar. */
  function grafNokkel(n) {
    if (n.indexOf("kode:") === 0) return "kodeverk:" + n.slice(5).split("/")[0];
    if (n.indexOf("egenskap:") === 0) { var d = n.slice(9).split("/"); return "element:" + d[0] + "/" + d[1]; }
    return n;
  }
  function grafdata(typer) {
    var noder = {}, kanter = [], sett = {};
    var leggNode = function (n) {
      var info = node(n);
      if (!typer[info.type]) return false;
      if (!noder[n]) noder[n] = { id: n, type: info.type, navn: info.type === "element" ? info.navn.replace(/ \(.*\)$/, "") : info.navn, lenke: info.lenke };
      return true;
    };
    var leggKant = function (fra, til, type) {
      if (fra === til) return;
      var k = fra + ">" + til + ">" + type;
      if (sett[k]) return;
      if (leggNode(fra) && leggNode(til)) { sett[k] = 1; kanter.push({ fra: fra, til: til, type: type }); }
    };
    K.begreper.forEach(function (b) { leggNode("begrep:" + b.id); });
    K.kodeverk.forEach(function (k) { leggNode("kodeverk:" + k.id); });
    K.modeller.forEach(function (m) {
      leggNode("modell:" + m.name);
      m.elementer.forEach(function (e) { leggKant("element:" + m.name + "/" + e.navn, "modell:" + m.name, "del av modell"); });
    });
    K.relasjoner.forEach(function (r) { leggKant(grafNokkel(r.fra), grafNokkel(r.til), r.type); });
    return { noder: Object.values(noder), kanter: kanter };
  }

  function visSammenhenger() {
    var typer = { begrep: true, kodeverk: true, modell: true, element: true };
    var navn = { begrep: "Begreper", kodeverk: "Kodeverk", modell: "Modeller", element: "Modellelementer" };
    main.innerHTML = '<h1 class="ds-heading" data-size="lg">Sammenhenger</h1>' +
      '<p class="ds-paragraph ingress">Alt i katalogen og hvordan det henger sammen. Hold musen over en node for å se naboene, klikk for å åpne den. Slå av typer for å se mønstrene tydeligere.</p>' +
      '<div class="graf-forklaring">' + Object.keys(typer).map(function (k) {
        return '<label><input type="checkbox" class="ds-input" data-type="' + k + '" checked><span class="typemerke ' + k + '"></span>' + navn[k] + "</label>";
      }).join("") + '<span class="svak">Stiplet linje: realiserer</span></div>' +
      '<div class="graf-ramme" id="graf"></div>' +
      seksjon("Begreper uten koblinger", '<div id="ukoblet"></div>');
    var tegn = function () {
      var d = grafdata(typer);
      Graf.tegn(document.getElementById("graf"), d.noder, d.kanter, { vedKlikk: function (n) { location.hash = n.lenke; } });
    };
    main.querySelectorAll("input[data-type]").forEach(function (cb) {
      cb.addEventListener("change", function () { typer[cb.dataset.type] = cb.checked; tegn(); });
    });
    tegn();
    var ukoblet = K.begreper.filter(function (b) {
      var n = "begrep:" + b.id;
      return !(INN[n] || []).length && !(UT[n] || []).length;
    });
    document.getElementById("ukoblet").innerHTML = ukoblet.length ? lenkeliste(ukoblet.map(function (b) { return "begrep:" + b.id; }))
      : '<p class="ds-paragraph svak">Alle begreper er koblet til noe.</p>';
  }

  function tegnNabograf(sentrum) {
    var d = grafdata({ begrep: true, kodeverk: true, modell: true, element: true });
    var naer = new Set([sentrum]);
    d.kanter.forEach(function (k) { if (k.fra === sentrum) naer.add(k.til); if (k.til === sentrum) naer.add(k.fra); });
    var noder = d.noder.filter(function (n) { return naer.has(n.id); });
    var kanter = d.kanter.filter(function (k) { return naer.has(k.fra) && naer.has(k.til); });
    Graf.tegn(document.getElementById("nabograf"), noder, kanter, { valgt: sentrum, hoyde: 320, vedKlikk: function (n) { location.hash = n.lenke; } });
  }

  // --- Søk -----------------------------------------------------------------------------

  function visSok(q) {
    q = (q || "").trim();
    document.getElementById("sokefelt").value = q;
    var s = q.toLowerCase(), treff = [];
    var passer = function (tekst) { return tekst.toLowerCase().indexOf(s) >= 0; };
    if (s) {
      K.begreper.forEach(function (b) {
        if (passer(t(b.anbefalt_term) + " " + liste(b.tillatt_term).join(" ") + " " + t(b.definisjon))) treff.push(["begrep:" + b.id, t(b.definisjon)]);
      });
      K.kodeverk.forEach(function (k) {
        if (passer(t(k.tittel) + " " + t(k.beskrivelse))) treff.push(["kodeverk:" + k.id, t(k.beskrivelse)]);
        k.koder.forEach(function (c) { if (passer(t(c.tekst) + " " + c.kode)) treff.push(["kode:" + k.id + "/" + c.kode, ""]); });
      });
      K.modeller.forEach(function (m) {
        if (passer(m.title + " " + m.description)) treff.push(["modell:" + m.name, m.description]);
        m.elementer.forEach(function (e) {
          if (passer(e.tittel + " " + e.navn)) treff.push(["element:" + m.name + "/" + e.navn, e.beskrivelse]);
          e.egenskaper.forEach(function (eg) {
            if (passer(eg.tittel + " " + eg.navn)) treff.push(["egenskap:" + m.name + "/" + e.navn + "/" + eg.navn, ""]);
          });
        });
      });
    }
    main.innerHTML = '<h1 class="ds-heading" data-size="lg">Søk</h1>' +
      '<p class="ds-paragraph">' + (s ? treff.length + " treff på «" + esc(q) + "»" : "Skriv i søkefeltet øverst.") + "</p>" +
      (treff.length ? '<ul class="liste">' + treff.map(function (x) {
        return "<li>" + lenke(x[0]) + (x[1] ? '<p class="forklaring">' + esc(x[1]) + "</p>" : "") + "</li>";
      }).join("") + "</ul>" : "");
  }

  function ikkeFunnet(melding) {
    main.innerHTML = '<h1 class="ds-heading" data-size="lg">Fant ikke siden</h1><p class="ds-paragraph">' + esc(melding) +
      '</p><p><a class="ds-link" href="#/">Til forsiden</a></p>';
  }

  // --- Ruting -----------------------------------------------------------------------

  var RUTER = [
    [/^$/, visOversikt],
    [/^begreper$/, visBegreper],
    [/^begrep\/([^/]+)$/, visBegrep],
    [/^kodeverk$/, visKodeverkListe],
    [/^kodeverk\/([^/]+)$/, visKodeverk],
    [/^modeller$/, visModeller],
    [/^modell\/([^/]+)$/, visModell],
    [/^modell\/([^/]+)\/([^/]+)$/, visElement],
    [/^sammenhenger$/, visSammenhenger],
    [/^sok\/?(.*)$/, visSok]
  ];

  function ruter() {
    var sti = decodeURIComponent(location.hash.replace(/^#\/?/, ""));
    document.querySelectorAll(".hovedmeny a").forEach(function (a) {
      var del = a.getAttribute("data-meny");
      a.toggleAttribute("aria-current", sti.indexOf(del) === 0 || (del === "model" && sti.indexOf("modell") === 0) || (del === "kodev" && sti.indexOf("kodeverk") === 0));
      if (a.hasAttribute("aria-current")) a.setAttribute("aria-current", "page");
    });
    for (var i = 0; i < RUTER.length; i++) {
      var m = sti.match(RUTER[i][0]);
      if (m) {
        RUTER[i][1].apply(null, m.slice(1));
        var h1 = main.querySelector("h1");
        document.title = (h1 ? h1.textContent + " – " : "") + K.katalog.navn;
        window.scrollTo(0, 0);
        return;
      }
    }
    ikkeFunnet("Adressen «" + sti + "» finnes ikke.");
  }

  function start(data) {
    K = data;
    K.relasjoner.forEach(function (r) {
      (INN[r.til] = INN[r.til] || []).push(r);
      (UT[r.fra] = UT[r.fra] || []).push(r);
    });
    document.getElementById("katalognavn").textContent = K.katalog.navn;
    document.documentElement.lang = K.katalog.sprak || "nb";
    document.getElementById("bunntekst").textContent = K.katalog.utgiver + " · bygget " + K.katalog.bygget + " · URI-base " + K.katalog.base_uri;
    document.getElementById("sokeskjema").addEventListener("submit", function (e) {
      e.preventDefault();
      location.hash = "#/sok/" + encodeURIComponent(document.getElementById("sokefelt").value);
    });
    window.addEventListener("hashchange", ruter);
    ruter();
  }

  fetch("data/katalog.json")
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
    .then(start)
    .catch(function (e) {
      main.innerHTML = '<div class="ds-alert" data-color="danger"><p class="ds-paragraph">Klarte ikke å laste katalogen (' + esc(e.message) +
        "). Siden må åpnes via en webserver, f.eks. <code>make vis</code>.</p></div>";
    });
})();

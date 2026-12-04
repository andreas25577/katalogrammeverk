/*
 * Overordnet visning av en konseptuell modell: entiteter og relasjonene mellom dem,
 * uten attributter. Tegnes som SVG uten eksterne biblioteker.
 *
 * Hver entitet er en boks med navn og definisjonen til begrepet den representerer.
 * Relasjonene er piler med verbet (title på egenskapen) og antall ved pilspissen.
 *
 * KonseptKart.tegn(beholder, modell, hjelp)
 *   modell:  et element fra katalog.json -> modeller
 *   hjelp:   {begrep(id), tekst(flerspraklig), lenke(modellnavn, elementnavn)}
 */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";

  function el(navn, attr, tekst) {
    var e = document.createElementNS(NS, navn);
    for (var k in attr) e.setAttribute(k, attr[k]);
    if (tekst != null) e.textContent = tekst;
    return e;
  }

  /** Entiteter og relasjoner hentet ut av modellen. */
  function grunnlag(modell) {
    var entiteter = modell.elementer.filter(function (e) { return e.type !== "kodeliste"; });
    var navn = new Set(entiteter.map(function (e) { return e.navn; }));
    var relasjoner = [];
    entiteter.forEach(function (e) {
      e.egenskaper.forEach(function (eg) {
        if (eg.mal && navn.has(eg.mal)) {
          relasjoner.push({ fra: e.navn, til: eg.mal, tekst: eg.tittel, min: eg.min, max: eg.max, art: eg.art });
        }
      });
      if (e.generaliserer && navn.has(e.generaliserer)) {
        relasjoner.push({ fra: e.navn, til: e.generaliserer, tekst: "er en", art: "spesialisering" });
      }
    });
    return { entiteter: entiteter, relasjoner: relasjoner };
  }

  /**
   * Enkel, deterministisk layout: kraftsimulering etterfulgt av at overlappende bokser
   * skyves fra hverandre. Returnerer {navn: {x, y}}. b og h er boksens størrelse.
   */
  function layout(entiteter, relasjoner, b, h) {
    var p = {}, n = entiteter.length, avstand = b + 150;
    entiteter.forEach(function (e, i) {
      var v = (i / n) * Math.PI * 2;
      p[e.navn] = { x: Math.cos(v) * avstand, y: Math.sin(v) * avstand * 0.6, vx: 0, vy: 0 };
    });
    for (var steg = 0; steg < 800; steg++) {
      var a = 1 - steg / 800;
      for (var i = 0; i < n; i++) {
        for (var j = i + 1; j < n; j++) {
          var A = p[entiteter[i].navn], B = p[entiteter[j].navn];
          var dx = (A.x - B.x) / b, dy = (A.y - B.y) / h, d2 = dx * dx + dy * dy + 0.01, f = 3 / d2;
          A.vx += dx * f; A.vy += dy * f * 0.5; B.vx -= dx * f; B.vy -= dy * f * 0.5;
        }
      }
      relasjoner.forEach(function (r) {
        var A = p[r.fra], B = p[r.til], dx = B.x - A.x, dy = B.y - A.y, d = Math.sqrt(dx * dx + dy * dy) || 1;
        var f = (d - avstand) * 0.05;
        A.vx += dx / d * f; A.vy += dy / d * f; B.vx -= dx / d * f; B.vy -= dy / d * f;
      });
      entiteter.forEach(function (e) {
        var q = p[e.navn];
        q.vx -= q.x * 0.003; q.vy -= q.y * 0.008;
        q.x += q.vx * a; q.y += q.vy * a; q.vx *= 0.5; q.vy *= 0.5;
      });
    }
    // Skyv bokser som overlapper (med luft til etiketter) fra hverandre.
    var luftX = b + 110, luftY = h + 70;
    for (var runde = 0; runde < 200; runde++) {
      var flyttet = false;
      for (var i2 = 0; i2 < n; i2++) {
        for (var j2 = i2 + 1; j2 < n; j2++) {
          var P = p[entiteter[i2].navn], Q = p[entiteter[j2].navn];
          var ox = luftX - Math.abs(P.x - Q.x), oy = luftY - Math.abs(P.y - Q.y);
          if (ox > 0 && oy > 0) {
            flyttet = true;
            if (ox / luftX < oy / luftY) { var sx = (P.x < Q.x ? -1 : 1) * ox / 2; P.x += sx; Q.x -= sx; }
            else { var sy = (P.y < Q.y ? -1 : 1) * oy / 2; P.y += sy; Q.y -= sy; }
          }
        }
      }
      if (!flyttet) break;
    }
    return p;
  }

  /** Høyde som får plass til hele layouten med gitt bredde. */
  function hoydeFor(pos, bredde, marg, b, h) {
    var xs = Object.values(pos).map(function (q) { return q.x; }), ys = Object.values(pos).map(function (q) { return q.y; });
    var w = Math.max.apply(null, xs) - Math.min.apply(null, xs), hh = Math.max.apply(null, ys) - Math.min.apply(null, ys);
    var s = Math.min((bredde - 2 * marg - b) / Math.max(w, 1), 1);
    return Math.max(h + 2 * marg, hh * s + h + 2 * marg);
  }

  /** Punktet der linjen fra midten av en boks mot (tx, ty) krysser kanten. */
  function kant(cx, cy, b, h, tx, ty) {
    var dx = tx - cx, dy = ty - cy;
    if (!dx && !dy) return { x: cx, y: cy };
    var s = Math.min(Math.abs((b / 2) / (dx || 1e-9)), Math.abs((h / 2) / (dy || 1e-9)));
    return { x: cx + dx * s, y: cy + dy * s };
  }

  function antall(r) {
    if (r.max == null) return r.min ? "1..*" : "0..*";
    return r.min ? "1" : "0..1";
  }

  function definisjon(hjelp, e) {
    var b = e.begrep && hjelp.begrep(e.begrep);
    return b ? hjelp.tekst(b.definisjon) : (e.beskrivelse || "");
  }

  /** Bryter tekst i linjer på omtrent maks tegn. */
  function linjer(tekst, maks, antallLinjer) {
    var ord = String(tekst || "").split(/\s+/), ut = [], linje = "";
    ord.forEach(function (o) {
      if ((linje + " " + o).trim().length > maks) { ut.push(linje.trim()); linje = o; } else { linje += " " + o; }
    });
    if (linje.trim()) ut.push(linje.trim());
    if (ut.length > antallLinjer) { ut = ut.slice(0, antallLinjer); ut[antallLinjer - 1] = ut[antallLinjer - 1].replace(/\s*\S*$/, "") + " …"; }
    return ut;
  }

  function lagSvg(beholder, b, h, etikett) {
    beholder.innerHTML = "";
    var svg = el("svg", { viewBox: "0 0 " + b + " " + h, role: "img", "aria-label": etikett, "class": "konseptkart" });
    var defs = el("defs", {});
    defs.appendChild(pil("pil", false));
    defs.appendChild(pil("trekant", true));
    svg.appendChild(defs);
    beholder.appendChild(svg);
    return svg;
  }
  function pil(id, hul) {
    var m = el("marker", { id: id, viewBox: "0 0 12 12", refX: 11, refY: 6, markerWidth: hul ? 14 : 9, markerHeight: hul ? 14 : 9, orient: "auto-start-reverse" });
    m.appendChild(el("path", hul ? { d: "M1,1 L11,6 L1,11 Z", "class": "kk-pil hul" } : { d: "M1,1 L11,6 L1,11 Z", "class": "kk-pil" }));
    return m;
  }

  function tilpass(pos, bredde, hoyde, marg, b, h) {
    var xs = Object.values(pos).map(function (p) { return p.x; }), ys = Object.values(pos).map(function (p) { return p.y; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
    var sx = (bredde - 2 * marg - b) / Math.max(x1 - x0, 1), sy = (hoyde - 2 * marg - h) / Math.max(y1 - y0, 1);
    var s = Math.min(sx, sy, 1);
    var ox = (bredde - (x1 - x0) * s) / 2, oy = (hoyde - (y1 - y0) * s) / 2;
    Object.keys(pos).forEach(function (k) { pos[k].x = ox + (pos[k].x - x0) * s; pos[k].y = oy + (pos[k].y - y0) * s; });
  }

  function etikett(svg, x, y, tekst, klasse) {
    var g = el("g", { "class": klasse || "kk-etikett" });
    var t = el("text", { x: x, y: y + 4, "text-anchor": "middle" }, tekst);
    g.appendChild(t);
    svg.appendChild(g);
    var bb = t.getBBox();
    g.insertBefore(el("rect", { x: bb.x - 5, y: bb.y - 2, width: bb.width + 10, height: bb.height + 4, rx: 4 }), t);
  }

  function lenket(svg, href, innhold) {
    var a = el("a", { href: href });
    innhold.forEach(function (x) { a.appendChild(x); });
    svg.appendChild(a);
    return a;
  }

  // --- Entitetskart -----------------------------------------------------------------

  function entitet(beholder, modell, hjelp) {
    var g = grunnlag(modell), B = 220, H = 96, bredde = Math.max(beholder.clientWidth, 640);
    var pos = layout(g.entiteter, g.relasjoner, B, H), hoyde = hoydeFor(pos, bredde, 40, B, H);
    tilpass(pos, bredde, hoyde, 40, B, H);
    var svg = lagSvg(beholder, bredde, hoyde, "Entitetskart for " + modell.title);
    g.relasjoner.forEach(function (r) {
      var A = pos[r.fra], C = pos[r.til];
      var s = kant(A.x, A.y, B + 4, H + 4, C.x, C.y), e = kant(C.x, C.y, B + 8, H + 8, A.x, A.y);
      svg.appendChild(el("line", {
        x1: s.x, y1: s.y, x2: e.x, y2: e.y, "class": "kk-linje" + (r.art === "spesialisering" ? " spes" : ""),
        "marker-end": r.art === "spesialisering" ? "url(#trekant)" : "url(#pil)"
      }));
      etikett(svg, (s.x + e.x) / 2, (s.y + e.y) / 2, r.tekst);
      if (r.art !== "spesialisering") {
        // Antall står ved enden der relasjonen peker, litt til siden for linjen.
        var lx = s.x - e.x, ly = s.y - e.y, ll = Math.sqrt(lx * lx + ly * ly) || 1;
        var ax = e.x + lx / ll * 22 - ly / ll * 14, ay = e.y + ly / ll * 22 + lx / ll * 14;
        svg.appendChild(el("text", { x: ax, y: ay + 4, "class": "kk-antall", "text-anchor": "middle" }, antall(r)));
      }
    });
    g.entiteter.forEach(function (e) {
      var p = pos[e.navn], x = p.x - B / 2, y = p.y - H / 2;
      var deler = [el("rect", { x: x, y: y, width: B, height: H, rx: 10, "class": "kk-boks" + (e.type === "rotobjekttype" ? " rot" : "") }),
        el("text", { x: p.x, y: y + 28, "text-anchor": "middle", "class": "kk-navn" }, e.tittel)];
      linjer(definisjon(hjelp, e), 32, 2).forEach(function (l, i) {
        deler.push(el("text", { x: p.x, y: y + 52 + i * 17, "text-anchor": "middle", "class": "kk-def" }, l));
      });
      lenket(svg, hjelp.lenke(modell.name, e.navn), deler);
    });
  }

  window.KonseptKart = { tegn: entitet };
})();

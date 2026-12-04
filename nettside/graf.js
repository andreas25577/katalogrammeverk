/*
 * Enkel kraftbasert nettverksgraf i ren SVG, uten eksterne biblioteker.
 *
 * Graf.tegn(beholder, noder, kanter, valg)
 *   noder: [{id, navn, type}]   type: begrep | kodeverk | modell | element
 *   kanter: [{fra, til, type}]
 *   valg:  {valgt: id, vedKlikk: fn(node), hoyde: tall}
 */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var RADIUS = { begrep: 7, kodeverk: 8, modell: 10, element: 6 };

  function el(navn, attr) {
    var e = document.createElementNS(NS, navn);
    for (var k in attr) e.setAttribute(k, attr[k]);
    return e;
  }

  function tegn(beholder, noder, kanter, valg) {
    valg = valg || {};
    beholder.innerHTML = "";
    var bredde = beholder.clientWidth || 900;
    var hoyde = valg.hoyde || 640;
    var svg = el("svg", { viewBox: "0 0 " + bredde + " " + hoyde, role: "img", "aria-label": "Nettverk av sammenhenger" });
    var lag = el("g", {});
    svg.appendChild(lag);
    beholder.appendChild(svg);

    var etterId = {};
    noder.forEach(function (n, i) {
      var vinkel = (i / Math.max(noder.length, 1)) * Math.PI * 2;
      n.x = bredde / 2 + Math.cos(vinkel) * Math.min(bredde, hoyde) * 0.35 + (Math.random() - 0.5) * 20;
      n.y = hoyde / 2 + Math.sin(vinkel) * Math.min(bredde, hoyde) * 0.35 + (Math.random() - 0.5) * 20;
      n.vx = 0; n.vy = 0; n.naboer = [];
      etterId[n.id] = n;
    });
    var gyldige = kanter.filter(function (k) { return etterId[k.fra] && etterId[k.til]; });
    gyldige.forEach(function (k) { etterId[k.fra].naboer.push(k.til); etterId[k.til].naboer.push(k.fra); });

    var linjer = gyldige.map(function (k) {
      var l = el("line", { "class": "kant " + k.type.replace(/\s+/g, "-") });
      var t = el("title", {}); t.textContent = k.type; l.appendChild(t);
      lag.appendChild(l);
      return { k: k, l: l };
    });
    var grupper = noder.map(function (n) {
      var g = el("g", { "class": "node" + (n.id === valg.valgt ? " valgt" : ""), tabindex: "0" });
      var c = el("circle", { r: RADIUS[n.type] || 6, fill: "var(--kr-farge-" + n.type + ")" });
      var t = el("text", { x: 10, y: 4 });
      t.textContent = n.navn;
      var tt = el("title", {}); tt.textContent = n.type + ": " + n.navn;
      g.appendChild(c); g.appendChild(t); g.appendChild(tt);
      g.addEventListener("click", function () { if (valg.vedKlikk) valg.vedKlikk(n); });
      g.addEventListener("keydown", function (e) { if (e.key === "Enter" && valg.vedKlikk) valg.vedKlikk(n); });
      g.addEventListener("mouseenter", function () { fremhev(n); });
      g.addEventListener("mouseleave", function () { fremhev(null); });
      g.addEventListener("pointerdown", function (e) { e.stopPropagation(); brukerHarFlyttet = true; dra = n; });
      lag.appendChild(g);
      return { n: n, g: g };
    });

    function fremhev(n) {
      var naer = n ? new Set(n.naboer.concat([n.id])) : null;
      grupper.forEach(function (o) { o.g.classList.toggle("dempet", !!naer && !naer.has(o.n.id)); });
      linjer.forEach(function (o) { o.l.classList.toggle("dempet", !!n && o.k.fra !== n.id && o.k.til !== n.id); });
    }

    // Kraftsimulering: frastøtning mellom alle noder, fjærer langs kantene, trekk mot midten.
    var steg = 0, maks = 400, dra = null;
    function tikk() {
      var alfa = Math.max(0.02, 1 - steg / maks);
      for (var i = 0; i < noder.length; i++) {
        var a = noder[i];
        for (var j = i + 1; j < noder.length; j++) {
          var b = noder[j], dx = a.x - b.x, dy = a.y - b.y, d2 = dx * dx + dy * dy + 0.01;
          if (d2 > 90000) continue;
          var f = 900 / d2;
          a.vx += dx * f; a.vy += dy * f; b.vx -= dx * f; b.vy -= dy * f;
        }
      }
      gyldige.forEach(function (k) {
        var a = etterId[k.fra], b = etterId[k.til], dx = b.x - a.x, dy = b.y - a.y;
        var d = Math.sqrt(dx * dx + dy * dy) || 1, f = (d - 70) * 0.02;
        a.vx += dx / d * f; a.vy += dy / d * f; b.vx -= dx / d * f; b.vy -= dy / d * f;
      });
      noder.forEach(function (n) {
        n.vx += (bredde / 2 - n.x) * 0.002; n.vy += (hoyde / 2 - n.y) * 0.002;
        if (n === dra) { n.vx = 0; n.vy = 0; return; }
        n.x += n.vx * alfa; n.y += n.vy * alfa; n.vx *= 0.6; n.vy *= 0.6;
      });
      oppdater();
      if (!brukerHarFlyttet && (steg % 10 === 0 || steg === maks - 1)) tilpass();
      steg++;
      if (steg < maks || dra) requestAnimationFrame(tikk);
    }
    function oppdater() {
      linjer.forEach(function (o) {
        var a = etterId[o.k.fra], b = etterId[o.k.til];
        o.l.setAttribute("x1", a.x); o.l.setAttribute("y1", a.y);
        o.l.setAttribute("x2", b.x); o.l.setAttribute("y2", b.y);
      });
      grupper.forEach(function (o) { o.g.setAttribute("transform", "translate(" + o.n.x + "," + o.n.y + ")"); });
    }

    // Panorering, zoom og dra-og-slipp.
    var tx = 0, ty = 0, skala = 1, panorer = null, brukerHarFlyttet = false;
    /** Zoomer slik at hele grafen synes, til brukeren selv har flyttet eller zoomet. */
    function tilpass() {
      if (!noder.length) return;
      var x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
      noder.forEach(function (n) { x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x + 90); y1 = Math.max(y1, n.y); });
      var marg = 30, w = Math.max(x1 - x0, 1), h = Math.max(y1 - y0, 1);
      skala = Math.min(2, Math.min((bredde - 2 * marg) / w, (hoyde - 2 * marg) / h));
      tx = (bredde - w * skala) / 2 - x0 * skala; ty = (hoyde - h * skala) / 2 - y0 * skala;
      sett();
    }
    function sett() { lag.setAttribute("transform", "translate(" + tx + "," + ty + ") scale(" + skala + ")"); }
    function punkt(e) {
      var r = svg.getBoundingClientRect();
      return { x: (e.clientX - r.left) * (bredde / r.width), y: (e.clientY - r.top) * (hoyde / r.height) };
    }
    svg.addEventListener("pointerdown", function (e) { var p = punkt(e); brukerHarFlyttet = true; panorer = { x: p.x - tx, y: p.y - ty }; });
    svg.addEventListener("pointermove", function (e) {
      var p = punkt(e);
      if (dra) {
        dra.x = (p.x - tx) / skala; dra.y = (p.y - ty) / skala;
        if (steg >= maks) { steg = maks - 60; requestAnimationFrame(tikk); }
        oppdater();
      } else if (panorer) { tx = p.x - panorer.x; ty = p.y - panorer.y; sett(); }
    });
    window.addEventListener("pointerup", function () { dra = null; panorer = null; });
    svg.addEventListener("wheel", function (e) {
      e.preventDefault();
      brukerHarFlyttet = true;
      var p = punkt(e), ny = Math.min(4, Math.max(0.25, skala * (e.deltaY < 0 ? 1.12 : 0.89)));
      tx = p.x - (p.x - tx) * (ny / skala); ty = p.y - (p.y - ty) * (ny / skala); skala = ny; sett();
    }, { passive: false });

    var hjelp = document.createElement("div");
    hjelp.className = "graf-hjelp";
    hjelp.textContent = "Dra for å flytte · rull for å zoome · klikk for å åpne";
    beholder.appendChild(hjelp);
    requestAnimationFrame(tikk);
  }

  window.Graf = { tegn: tegn };
})();

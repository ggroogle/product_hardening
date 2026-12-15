/* Home page finder: practice tiles + vendor chips + search. Product-centric: results are always products. */
(function () {
  "use strict";
  var root = document.getElementById("finder");
  var INDEX = window.SEARCH_INDEX;
  if (!root || !INDEX) return;

  var PRACTICES = {};
  root.querySelectorAll(".tile").forEach(function (t) {
    PRACTICES[t.dataset.practice] = t.querySelector(".tile__name").textContent;
  });
  var VENDORS = { cisco: "Cisco", microsoft: "Microsoft", paloalto: "Palo Alto Networks" };
  var input = document.getElementById("q");
  var results = document.getElementById("finder-results");
  var status = document.getElementById("finder-status");
  // all: the visitor chose "All vendors" (or "Show all"); until they search or click something, nothing is listed
  var state = { practice: "", vendor: "", q: "", all: false };
  var MAX_QUERY = 200, MAX_TERMS = 12;

  // Products, and each product's controls (a control's url is "<product file>#<id>")
  var PRODUCTS = INDEX.filter(function (e) { return e.t === "guide"; });
  var byFile = {};
  PRODUCTS.forEach(function (g) { g._controls = []; byFile[g.u] = g; });
  INDEX.forEach(function (e) {
    e._t = (e.ti || "").toLowerCase();
    e._s = (e.s || "").toLowerCase();
    e._g = ((e.g || "") + " " + (VENDORS[e.v] || "") + " " + (PRACTICES[e.p] || "")).toLowerCase();
    if (e.t === "control" && byFile[e.u.split("#")[0]]) byFile[e.u.split("#")[0]]._controls.push(e);
  });

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function terms(q) {
    return q.toLowerCase().slice(0, MAX_QUERY).split(/\s+/).slice(0, MAX_TERMS).filter(function (t) { return t.length > 0; });
  }
  // Mark matches on the plain text, then escape each run, so search terms never touch HTML.
  function highlight(text, ts) {
    text = String(text);
    var lower = text.toLowerCase(), hit = [];
    ts.forEach(function (t) {
      if (t.length < 2) return;
      for (var i = lower.indexOf(t); i >= 0; i = lower.indexOf(t, i + 1)) {
        for (var j = i; j < i + t.length; j++) hit[j] = true;
      }
    });
    var out = "", run = "", on = false;
    for (var k = 0; k <= text.length; k++) {
      var now = k < text.length && !!hit[k];
      if (k === text.length || now !== on) {
        out += on ? "<mark>" + esc(run) + "</mark>" : esc(run);
        run = ""; on = now;
      }
      if (k < text.length) run += text[k];
    }
    return out;
  }
  function matchesFilters(g) {
    return (!state.vendor || g.v === state.vendor) && (!state.practice || g.p === state.practice);
  }
  function score(e, ts, phrase, partial) {
    var s = 0, hits = 0;
    for (var i = 0; i < ts.length; i++) {
      var t = ts[i], hit = false;
      if (e._t.indexOf(t) >= 0) { s += 5; hit = true; }
      if (e._g.indexOf(t) >= 0) { s += 2; hit = true; }
      if (e._s.indexOf(t) >= 0) { s += 1; hit = true; }
      if (hit) hits++; else if (!partial) return 0;
    }
    if (!hits) return 0;
    if (partial) s = s * hits / ts.length;
    if (phrase && e._t.indexOf(phrase) >= 0) s += 6;
    if (e._t.indexOf(ts[0]) === 0) s += 1;
    return s;
  }
  // A product's score: a match on the product itself counts most; then the sum of its matching controls
  function scoreProduct(g, ts, phrase, partial) {
    var own = score(g, ts, phrase, partial), hits = [], sum = 0;
    g._controls.forEach(function (c) {
      var s = score(c, ts, phrase, partial);
      if (s > 0) { hits.push([s, c]); sum += s; }
    });
    if (!own && !hits.length) return null;
    hits.sort(function (a, b) { return b[0] - a[0]; });
    return { g: g, score: (own ? own * 4 + 20 : 0) + Math.min(sum, 60), hits: hits };
  }

  function badge(v) {
    return v ? '<span class="badge badge--' + esc(v) + '">' + esc(VENDORS[v]) + "</span>" : "";
  }
  // hits: matching controls, best first (search only)
  function guideCard(g, ts, hits) {
    var meta = g.n + " controls";
    if (hits && hits.length) {
      meta = hits.length + " matching control" + (hits.length === 1 ? "" : "s") + " of " + g.n;
    }
    return '<a class="guide-card" href="' + esc(g.u) + '">' + badge(g.v) +
      '<span class="guide-card__title">' + highlight(g.ti, ts) + "</span>" +
      '<span class="guide-card__meta">' + meta + "</span>" +
      (hits && hits.length ? '<span class="guide-card__match">' + highlight(hits[0][1].ti, ts) + "</span>" : "") +
      "</a>";
  }

  function renderBrowse() {
    if (!state.practice && !state.vendor && !state.all) {
      status.textContent = "";
      results.innerHTML = "";
      return;
    }
    var guides = PRODUCTS.filter(matchesFilters);
    var html = "";
    Object.keys(PRACTICES).forEach(function (p) {
      var gs = guides.filter(function (g) { return g.p === p; });
      if (!gs.length) return;
      html += '<section class="result-group"><h2 class="result-group__title">' + esc(PRACTICES[p]) + '</h2><div class="guide-grid">' +
        gs.map(function (g) { return guideCard(g, []); }).join("") + "</div></section>";
    });
    var label = [state.practice ? PRACTICES[state.practice] : "", state.vendor ? VENDORS[state.vendor] : ""].filter(Boolean).join(" · ");
    if (!guides.length) {
      html = '<p class="empty">No products yet for ' + esc(label) + '. <button type="button" class="linklike" data-reset>Show all products</button></p>';
    }
    status.textContent = guides.length + " product" + (guides.length === 1 ? "" : "s") + (label ? " for " + label : "");
    results.innerHTML = html;
  }

  function renderSearch() {
    var ts = terms(state.q), phrase = ts.length > 1 ? state.q.trim().toLowerCase() : "";
    var found = [], partial = [];
    PRODUCTS.forEach(function (g) {
      if (!matchesFilters(g)) return;
      var r = scoreProduct(g, ts, phrase, false);
      if (r) found.push(r);
    });
    // Few products match every word of a multi-word search: also offer products matching some of the words
    if (ts.length > 1 && found.length < 6) {
      PRODUCTS.forEach(function (g) {
        if (!matchesFilters(g) || found.some(function (r) { return r.g === g; })) return;
        var r = scoreProduct(g, ts, "", true);
        if (r) partial.push(r);
      });
    }
    function byScore(a, b) { return b.score - a.score; }
    found.sort(byScore); partial.sort(byScore);
    function cards(list) {
      return '<div class="guide-grid">' + list.map(function (r) { return guideCard(r.g, ts, r.hits); }).join("") + "</div>";
    }
    var html = "";
    if (found.length) html += '<section class="result-group">' + cards(found) + "</section>";
    if (partial.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Partly matching</h2>' + cards(partial.slice(0, 12)) + "</section>";
    }
    if (!html) {
      var cve = /cve-\d{4}-\d+/i.test(state.q);
      html = '<p class="empty">No products match “' + esc(state.q) + '”' +
        (state.practice || state.vendor ? ' with these filters. <button type="button" class="linklike" data-reset>Search all products</button>' :
          cve ? '. CVE details are on the current threats pages: <a href="current-threats-cisco.html">Cisco</a>, ' +
            '<a href="current-threats-microsoft.html">Microsoft</a>, <a href="current-threats-paloalto.html">Palo Alto Networks</a>.' :
          ". Try a product name, feature or setting.") + "</p>";
    }
    var n = found.length;
    status.textContent = n + " product" + (n === 1 ? "" : "s") + " for “" + state.q + "”";
    results.innerHTML = html;
  }

  function updateCounts() {
    // Tile meta reflects the vendor filter; vendor counts reflect the practice filter
    root.querySelectorAll(".tile").forEach(function (t) {
      var p = t.dataset.practice;
      var n = PRODUCTS.filter(function (g) { return g.p === p && (!state.vendor || g.v === state.vendor); }).length;
      var all = PRODUCTS.filter(function (g) { return g.p === p; }).length;
      var meta = t.querySelector(".tile__meta");
      if (!all) { meta.textContent = "Coming soon"; return; }
      meta.textContent = n ? n + " product" + (n === 1 ? "" : "s") : "No " + VENDORS[state.vendor] + " products";
      t.classList.toggle("tile--empty", !n);
      t.setAttribute("aria-pressed", String(state.practice === p));
    });
    root.querySelectorAll(".chip").forEach(function (c) {
      var v = c.dataset.vendor;
      c.setAttribute("aria-pressed", String(v ? state.vendor === v : state.all && !state.vendor));
      var span = c.querySelector(".chip__count");
      if (span) {
        span.textContent = PRODUCTS.filter(function (g) { return g.v === v && (!state.practice || g.p === state.practice); }).length;
      }
    });
  }

  function syncUrl() {
    var params = new URLSearchParams();
    if (state.practice) params.set("practice", state.practice);
    if (state.vendor) params.set("vendor", state.vendor);
    else if (state.all) params.set("vendor", "all");
    if (state.q) params.set("q", state.q);
    var qs = params.toString();
    try { history.replaceState(null, "", qs ? "?" + qs : location.pathname); } catch (e) { /* file:// in some browsers */ }
  }

  function render() {
    updateCounts();
    if (state.q.trim()) renderSearch(); else renderBrowse();
    syncUrl();
  }

  root.addEventListener("click", function (ev) {
    var tile = ev.target.closest(".tile");
    var chip = ev.target.closest(".chip");
    if (tile && !tile.disabled) {
      state.practice = state.practice === tile.dataset.practice ? "" : tile.dataset.practice;
      render();
    } else if (chip) {
      state.vendor = chip.dataset.vendor;
      state.all = !state.vendor;
      render();
    } else if (ev.target.closest("[data-reset]")) {
      state.practice = ""; state.vendor = ""; state.all = true;
      render();
    }
  });

  var form = root.querySelector(".search");
  if (form) form.addEventListener("submit", function (ev) { ev.preventDefault(); });

  var timer;
  input.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () { state.q = input.value.slice(0, MAX_QUERY); render(); }, 120);
  });

  // Restore state from the URL (also used by the header search box on other pages)
  var params = new URLSearchParams(location.search);
  state.practice = PRACTICES[params.get("practice")] ? params.get("practice") : "";
  state.vendor = VENDORS[params.get("vendor")] ? params.get("vendor") : "";
  state.all = params.get("vendor") === "all";
  state.q = (params.get("q") || "").slice(0, MAX_QUERY);
  input.value = state.q;
  render();
  if (state.q) {
    input.focus();
    var r = document.getElementById("finder-status");
    if (r && r.scrollIntoView) r.scrollIntoView({ block: "start" });
  }
})();

/* Home page finder: practice tiles + vendor chips + search over window.SEARCH_INDEX. */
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
  var CONTROL_LIMIT = 40, MAX_QUERY = 200, MAX_TERMS = 12;

  // Pre-compute lower-case search text
  INDEX.forEach(function (e) {
    e._t = (e.ti || "").toLowerCase();
    e._s = (e.s || "").toLowerCase();
    e._g = ((e.g || "") + " " + (VENDORS[e.v] || "") + " " + (PRACTICES[e.p] || "")).toLowerCase();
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
  function matchesFilters(e) {
    if (state.vendor && e.v && e.v !== state.vendor) return false;
    if (state.vendor && !e.v && e.t !== "term") return false;
    if (state.practice && e.p !== state.practice) return false;
    return true;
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
    if (e.t === "guide") s += 4;
    if (e._t.indexOf(ts[0]) === 0) s += 1;
    return s;
  }

  function badge(v) {
    return v ? '<span class="badge badge--' + esc(v) + '">' + esc(VENDORS[v]) + "</span>" : "";
  }
  function guideCard(g, ts) {
    return '<a class="guide-card" href="' + esc(g.u) + '">' + badge(g.v) +
      '<span class="guide-card__title">' + highlight(g.ti, ts) + "</span>" +
      '<span class="guide-card__meta">' + g.n + " controls" + (g.g ? " · " + esc(g.g) : "") + "</span></a>";
  }
  function resultItem(e, ts) {
    var kind = { control: "Control", ref: "Reference", term: "Glossary", guide: "Guide", page: "Page" }[e.t];
    return '<li class="result"><a href="' + esc(e.u) + '">' +
      '<span class="result__title">' + highlight(e.ti, ts) + "</span>" +
      (e.s ? '<span class="result__snippet">' + highlight(e.s, ts) + "</span>" : "") +
      '<span class="result__meta">' + badge(e.v) + '<span class="result__kind">' + kind + "</span> " + esc(e.g) + "</span>" +
      "</a></li>";
  }

  function renderBrowse() {
    if (!state.practice && !state.vendor && !state.all) {
      status.textContent = "";
      results.innerHTML = "";
      return;
    }
    var guides = INDEX.filter(function (e) { return e.t === "guide" && matchesFilters(e); });
    var html = "";
    Object.keys(PRACTICES).forEach(function (p) {
      var gs = guides.filter(function (g) { return g.p === p; });
      if (!gs.length) return;
      html += '<section class="result-group"><h2 class="result-group__title">' + esc(PRACTICES[p]) + '</h2><div class="guide-grid">' +
        gs.map(function (g) { return guideCard(g, []); }).join("") + "</div></section>";
    });
    // Threats, licensing, sources and glossary pages (no practice, so hidden when a practice is selected)
    var refs = INDEX.filter(function (e) { return e.t === "page" && matchesFilters(e); });
    if (refs.length && guides.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Reference</h2><div class="guide-grid">' +
        refs.map(function (r) {
          return '<a class="guide-card guide-card--ref" href="' + esc(r.u) + '">' + badge(r.v) +
            '<span class="guide-card__title">' + esc(r.ti) + "</span></a>";
        }).join("") + "</div></section>";
    }
    var label = [state.practice ? PRACTICES[state.practice] : "", state.vendor ? VENDORS[state.vendor] : ""].filter(Boolean).join(" · ");
    if (!guides.length) {
      html = '<p class="empty">No guides yet for ' + esc(label) + '. <button type="button" class="linklike" data-reset>Show all guides</button></p>';
    }
    status.textContent = guides.length + " guide" + (guides.length === 1 ? "" : "s") + (label ? " for " + label : "");
    results.innerHTML = html;
  }

  function renderSearch() {
    var ts = terms(state.q), phrase = state.q.trim().toLowerCase();
    var scored = [], partial = [];
    INDEX.forEach(function (e) {
      if (!matchesFilters(e)) return;
      var s = score(e, ts, ts.length > 1 ? phrase : "", false);
      if (s > 0) scored.push([s, e]);
    });
    scored.sort(function (a, b) { return b[0] - a[0]; });
    // Few exact matches for a multi-word search: also offer entries matching some of the words
    if (ts.length > 1 && scored.length < 6) {
      var seen = scored.map(function (x) { return x[1]; });
      INDEX.forEach(function (e) {
        if (!matchesFilters(e) || seen.indexOf(e) >= 0) return;
        var s = score(e, ts, "", true);
        if (s > 0) partial.push([s, e]);
      });
      partial.sort(function (a, b) { return b[0] - a[0]; });
    }
    var guides = scored.filter(function (x) { return x[1].t === "guide"; }).map(function (x) { return x[1]; });
    var controls = scored.filter(function (x) { return x[1].t === "control"; }).map(function (x) { return x[1]; });
    var refs = scored.filter(function (x) { return x[1].t === "ref" || x[1].t === "term" || x[1].t === "page"; }).map(function (x) { return x[1]; });
    var html = "";
    if (guides.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Guides</h2><div class="guide-grid">' +
        guides.slice(0, 9).map(function (g) { return guideCard(g, ts); }).join("") + "</div></section>";
    }
    if (controls.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Controls <span class="count">' + controls.length + "</span></h2>" +
        '<ol class="results">' + controls.slice(0, CONTROL_LIMIT).map(function (e) { return resultItem(e, ts); }).join("") + "</ol>" +
        (controls.length > CONTROL_LIMIT ? '<p class="more"><button type="button" class="linklike" data-more>Show all ' + controls.length + " controls</button></p>" : "") +
        "</section>";
    }
    if (refs.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Threats, licensing and glossary <span class="count">' + refs.length + "</span></h2>" +
        '<ol class="results">' + refs.slice(0, 15).map(function (e) { return resultItem(e, ts); }).join("") + "</ol></section>";
    }
    if (partial.length) {
      html += '<section class="result-group"><h2 class="result-group__title">Partly matching <span class="count">' + partial.length + "</span></h2>" +
        '<ol class="results">' + partial.slice(0, 15).map(function (x) { return resultItem(x[1], ts); }).join("") + "</ol></section>";
    }
    if (!html) {
      html = '<p class="empty">Nothing matches “' + esc(state.q) + '”' +
        (state.practice || state.vendor ? ' with these filters. <button type="button" class="linklike" data-reset>Search everything</button>' : ". Try a product name, setting or CVE number.") + "</p>";
    }
    var n = guides.length + controls.length + refs.length;
    status.textContent = n + " result" + (n === 1 ? "" : "s") + " for “" + state.q + "”";
    results.innerHTML = html;
  }

  function updateCounts() {
    // Tile meta reflects the vendor filter; vendor counts reflect the practice filter
    root.querySelectorAll(".tile").forEach(function (t) {
      var p = t.dataset.practice;
      var n = INDEX.filter(function (e) { return e.t === "guide" && e.p === p && (!state.vendor || e.v === state.vendor); }).length;
      var all = INDEX.filter(function (e) { return e.t === "guide" && e.p === p; }).length;
      var meta = t.querySelector(".tile__meta");
      if (!all) { meta.textContent = "Guides coming soon"; return; }
      meta.textContent = n ? n + " guide" + (n === 1 ? "" : "s") : "No " + VENDORS[state.vendor] + " guides";
      t.classList.toggle("tile--empty", !n);
      t.setAttribute("aria-pressed", String(state.practice === p));
    });
    root.querySelectorAll(".chip").forEach(function (c) {
      var v = c.dataset.vendor;
      c.setAttribute("aria-pressed", String(v ? state.vendor === v : state.all && !state.vendor));
      var span = c.querySelector(".chip__count");
      if (span) {
        span.textContent = INDEX.filter(function (e) { return e.t === "guide" && e.v === v && (!state.practice || e.p === state.practice); }).length;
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
    } else if (ev.target.closest("[data-more]")) {
      CONTROL_LIMIT = 100000;
      render();
    }
  });

  var form = root.querySelector(".search");
  if (form) form.addEventListener("submit", function (ev) { ev.preventDefault(); });

  var timer;
  input.addEventListener("input", function () {
    clearTimeout(timer);
    timer = setTimeout(function () { state.q = input.value.slice(0, MAX_QUERY); CONTROL_LIMIT = 40; render(); }, 120);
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

/* Product pages: mark the stage currently in view in the stage strip. */
(function () {
  "use strict";
  var links = document.querySelectorAll(".stages .stage");
  var strip = document.querySelector(".stages");
  if (!links.length || !strip) return;
  var heads = [];
  links.forEach(function (a) {
    var h = document.getElementById(a.getAttribute("href").slice(1));
    if (h) heads.push([h, a]);
  });
  // The current stage is the last heading that has reached the bottom of the pinned strip
  function update() {
    var line = strip.getBoundingClientRect().bottom + 64, current = null;
    heads.forEach(function (pair) { if (pair[0].getBoundingClientRect().top <= line) current = pair[1]; });
    links.forEach(function (a) {
      if (a === current) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
    });
  }
  window.addEventListener("scroll", update, { passive: true });
  window.addEventListener("resize", update);
  update();
})();

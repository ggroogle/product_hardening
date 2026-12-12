/* Collapse the contents menu on small screens; it stays open on desktop. */
(function () {
  "use strict";
  if (window.matchMedia && window.matchMedia("(max-width: 900px)").matches) {
    var m = document.querySelector(".sidebar__menu");
    if (m) m.removeAttribute("open");
  }
})();

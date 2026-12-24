// The row "What you'll learn" of a lesson header on a phone (Issue #720;
// docs/atelier.md, "The mobile rule"). Loaded synchronously right after the
// list, so it runs before the first paint. The list is in a native
// <details>, open in the HTML: that is the page of a reader without scripts.
// Below the break point of the header's phone layout (site.css: 576 CSS px)
// the script closes it at load and when the window narrows to it, and opens
// it when the window widens past it. There the summary has nothing to do, so
// it is hidden, for a screen reader too. No request, no storage, no timer.
(function () {
  var outcomes = document.querySelector("details.lesson-outcomes");
  if (!outcomes || !window.matchMedia) { return; }
  var control = outcomes.querySelector("summary");
  var phone = window.matchMedia("(max-width: 575.98px)");
  function fit() {
    outcomes.open = !phone.matches;
    control.hidden = !phone.matches;
  }
  fit();
  phone.addEventListener("change", fit);
})();

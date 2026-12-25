// The row "What you'll learn" of a lesson header (Issues #720 and #786;
// docs/atelier.md, "Lesson reading column"). Loaded synchronously right after
// the list, so it runs before the first paint. The list is in a native
// <details>, open in the HTML: that is the page of a reader without scripts.
// The script closes it at load, at every width; its summary, the number of
// outcomes, opens it. For a print it opens the list and puts it back
// afterwards. No request, no storage, no timer.
(function () {
  var outcomes = document.querySelector("details.lesson-outcomes");
  if (!outcomes) { return; }
  var printing = false;
  outcomes.open = false;
  window.addEventListener("beforeprint", function () {
    printing = !outcomes.open;
    outcomes.open = true;
  });
  window.addEventListener("afterprint", function () {
    if (printing) { outcomes.open = false; }
    printing = false;
  });
})();

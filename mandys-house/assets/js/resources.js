/* Mandy's House — resource page tools: glossary search and A–Z filter,
   FAQ search and expand/collapse.

   Everything works without this file. The full glossary and every FAQ
   answer are already in the HTML; this only hides what does not match a
   filter and opens what does. Loaded from _layouts/page.html on
   /resources/ pages only. */
(function () {
  "use strict";

  var doc = document;

  function textOf(el) {
    return (el.textContent || "").replace(/\s+/g, " ").trim();
  }

  function normalise(value) {
    return (value || "").toLowerCase().replace(/\s+/g, " ");
  }

  function headingBefore(el) {
    var prev = el.previousElementSibling;
    if (prev && prev.tagName === "H2") return prev;
    return null;
  }

  /* ── 1. Glossary: search plus A–Z filter ─────────────────── */
  var glossaryToolbar = doc.querySelector("[data-glossary-toolbar]");

  if (glossaryToolbar) {
    var glossaryLists = Array.prototype.slice.call(doc.querySelectorAll(".glossary"));
    var glossaryTerms = [];

    glossaryLists.forEach(function (list) {
      var heading = headingBefore(list);
      Array.prototype.forEach.call(list.children, function (node) {
        if (node.tagName !== "DT") return;
        var dd = node.nextElementSibling;
        if (!dd || dd.tagName !== "DD") return;
        var name = textOf(node);
        glossaryTerms.push({
          dt: node,
          dd: dd,
          letter: name.charAt(0).toUpperCase(),
          haystack: normalise(name + " " + textOf(dd)),
        });
      });
      list._glossaryHeading = heading;
    });

    var glossarySearch = glossaryToolbar.querySelector("[data-glossary-search]");
    var glossaryLetters = Array.prototype.slice.call(
      glossaryToolbar.querySelectorAll("[data-glossary-letter]")
    );
    var glossaryStatus = glossaryToolbar.querySelector("[data-glossary-status]");
    var activeLetter = "all";

    var lettersWithTerms = {};
    glossaryTerms.forEach(function (term) {
      lettersWithTerms[term.letter] = true;
    });

    glossaryLetters.forEach(function (button) {
      var key = button.getAttribute("data-glossary-letter");
      if (key !== "all" && !lettersWithTerms[key]) {
        button.disabled = true;
      }
    });

    function applyGlossary() {
      var query = glossarySearch ? normalise(glossarySearch.value) : "";
      var shown = 0;

      glossaryTerms.forEach(function (term) {
        var letterOk = activeLetter === "all" || term.letter === activeLetter;
        var queryOk = !query || term.haystack.indexOf(query) !== -1;
        var visible = letterOk && queryOk;
        term.dt.hidden = !visible;
        term.dd.hidden = !visible;
        if (visible) shown += 1;
      });

      glossaryLists.forEach(function (list) {
        var count = list.querySelectorAll("dt:not([hidden])").length;
        var heading = list._glossaryHeading;
        list.hidden = count === 0;
        if (heading) heading.hidden = count === 0;
      });

      if (glossaryStatus) {
        if (!query && activeLetter === "all") {
          glossaryStatus.textContent = "";
        } else if (shown === 0) {
          glossaryStatus.textContent = "No terms match. Try another letter or clear the search.";
        } else {
          glossaryStatus.textContent = shown + " of " + glossaryTerms.length + " terms shown.";
        }
      }
    }

    glossaryLetters.forEach(function (button) {
      button.addEventListener("click", function () {
        activeLetter = button.getAttribute("data-glossary-letter");
        glossaryLetters.forEach(function (other) {
          var on = other === button;
          other.classList.toggle("is-active", on);
          other.setAttribute("aria-pressed", on ? "true" : "false");
        });
        applyGlossary();
      });
    });

    if (glossarySearch) {
      glossarySearch.addEventListener("input", applyGlossary);
      glossarySearch.addEventListener("search", applyGlossary);
    }
  }

  /* ── 2. FAQ: search, expand all, collapse all ────────────── */
  var faqToolbar = doc.querySelector("[data-faq-toolbar]");

  if (faqToolbar) {
    var faqGroups = Array.prototype.slice.call(doc.querySelectorAll(".faq"));
    var faqItems = Array.prototype.slice.call(doc.querySelectorAll(".faq__item"));
    var faqSearch = faqToolbar.querySelector("[data-faq-search]");
    var faqStatus = faqToolbar.querySelector("[data-faq-status]");
    var faqEmpty = doc.querySelector("[data-faq-empty]");
    var faqExpand = faqToolbar.querySelector("[data-faq-expand]");
    var faqCollapse = faqToolbar.querySelector("[data-faq-collapse]");

    faqItems.forEach(function (item) {
      item._faqText = normalise(textOf(item));
    });

    function applyFaq() {
      var query = faqSearch ? normalise(faqSearch.value) : "";
      var shown = 0;

      faqItems.forEach(function (item) {
        var match = !query || item._faqText.indexOf(query) !== -1;
        item.hidden = !match;
        if (match) shown += 1;

        if (!match) {
          if (item.hasAttribute("data-autoopen")) {
            item.open = false;
            item.removeAttribute("data-autoopen");
          }
          return;
        }

        if (query && !item.open) {
          /* A search match the reader cannot see would look like a miss,
             so open it while the query is live and close it again on clear. */
          item.open = true;
          item.setAttribute("data-autoopen", "true");
        } else if (!query && item.hasAttribute("data-autoopen")) {
          item.open = false;
          item.removeAttribute("data-autoopen");
        }
      });

      faqGroups.forEach(function (group) {
        var count = group.querySelectorAll(".faq__item:not([hidden])").length;
        var heading = headingBefore(group);
        group.hidden = count === 0;
        if (heading) heading.hidden = count === 0;
      });

      if (faqEmpty) faqEmpty.hidden = shown !== 0;

      if (faqStatus) {
        if (!query) faqStatus.textContent = "";
        else if (shown === 0) faqStatus.textContent = "No questions match that search.";
        else faqStatus.textContent = "Showing " + shown + " of " + faqItems.length + " answers.";
      }
    }

    if (faqExpand) {
      faqExpand.addEventListener("click", function () {
        faqItems.forEach(function (item) {
          if (item.hidden) return;
          item.open = true;
          item.removeAttribute("data-autoopen");
        });
        if (faqStatus) faqStatus.textContent = "All answers expanded.";
      });
    }

    if (faqCollapse) {
      faqCollapse.addEventListener("click", function () {
        faqItems.forEach(function (item) {
          item.open = false;
          item.removeAttribute("data-autoopen");
        });
        if (faqStatus) faqStatus.textContent = "All answers collapsed.";
      });
    }

    if (faqSearch) {
      faqSearch.addEventListener("input", applyFaq);
      faqSearch.addEventListener("search", applyFaq);
    }
  }
})();

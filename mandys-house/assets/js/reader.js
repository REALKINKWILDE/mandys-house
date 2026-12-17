/* ==========================================================================
   Mandy's House — reader layer
   ---------------------------------
   Three small, local-only reader features, bundled in one deferred file:

     1. Checklists. Task-list checkboxes in the first-week checklist, the
        30-day plan and every guide's Checklist section become tickable, their
        state is saved in localStorage keyed by page path and box index, and a
        toolbar adds a progress count, a print button and a reset.
     2. Reading progress. A guide can be marked read ("Mark as read and
        continue"), read guides get a tick in the sidebar, level hubs and the
        guidebook, and the home page grows a "Continue where you left off"
        card for returning readers.
     3. Print help: the [data-print] buttons call window.print(), and the
        trust-footer and checklist print tidying lives in reader.css.

   Nothing leaves the browser. Storage keys are all prefixed `mh-` and every
   read/write is wrapped in try/catch so private mode degrades to a plain
   page. With JavaScript off none of this runs and the document is unchanged.
   ========================================================================== */

(function () {
  "use strict";

  var doc = document;

  /* Local-only storage. `mh-progress:v1` holds which guides are read (keyed
     by path) plus the last guide finished. `mh-checklist:v1` holds ticked
     boxes keyed by "<path>#<box index>". */
  var PROGRESS_KEY = "mh-progress:v1";
  var CHECKLIST_KEY = "mh-checklist:v1";

  var LEVEL_ORDER = ["starter", "intermediate", "advanced"];
  var GROUP_NAMES = {
    starter: "Starter",
    intermediate: "Intermediate",
    advanced: "Advanced",
    myclub: "My.Club",
    "safety:online": "Staying safe · Online",
    "safety:in-person": "Staying safe · In person",
  };

  var READ_LINK_SELECTOR =
    ".docs__list a[href], .ix__link[href], .plate__link[href], " +
    ".related a[href], .guide-pager__link[href], .pager__link[href]";

  /* ── helpers ─────────────────────────────────────────────────────────── */

  function readJson(key, fallback) {
    try {
      var raw = window.localStorage.getItem(key);
      if (!raw) return fallback;
      var value = JSON.parse(raw);
      return value && typeof value === "object" ? value : fallback;
    } catch (error) {
      return fallback;
    }
  }

  function writeJson(key, value) {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
      return true;
    } catch (error) {
      return false;
    }
  }

  function removeKey(key) {
    try {
      window.localStorage.removeItem(key);
    } catch (error) {}
  }

  function today() {
    return new Date().toISOString().slice(0, 10);
  }

  function formatLong(date) {
    return date.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  }

  var indexEl = doc.getElementById("mh-guide-index");
  var base = indexEl ? indexEl.getAttribute("data-baseurl") || "" : "";

  /* Path without the site baseurl and without a trailing slash, so a link,
     the manifest and the current page agree on one key. */
  function norm(path) {
    if (base && path.indexOf(base) === 0) path = path.slice(base.length);
    if (path.length > 1 && path.charAt(path.length - 1) === "/") path = path.slice(0, -1);
    if (path.charAt(0) !== "/") path = "/" + path;
    return path;
  }

  function keyFromUrl(url) {
    try {
      return norm(new URL(url, window.location.href).pathname);
    } catch (error) {
      return "";
    }
  }

  function pageKey() {
    return norm(window.location.pathname);
  }

  /* ── guide index (only rendered on pages that show progress) ─────────── */

  var guides = [];
  var byKey = {};
  if (indexEl) {
    try {
      var parsed = JSON.parse(indexEl.textContent);
      if (parsed && parsed.guides && parsed.guides.length) guides = parsed.guides;
    } catch (error) {}
  }
  guides.forEach(function (guide) {
    guide.key = keyFromUrl(guide.u);
    if (guide.key) byKey[guide.key] = guide;
  });

  function groupOf(guide) {
    return guide.l ? guide.l : guide.k + ":" + guide.p;
  }

  function groupName(key) {
    return GROUP_NAMES[key] || key;
  }

  var groups = {};
  guides.forEach(function (guide) {
    var key = groupOf(guide);
    if (!groups[key]) groups[key] = [];
    groups[key].push(guide);
  });
  Object.keys(groups).forEach(function (key) {
    groups[key].sort(function (a, b) {
      return a.o - b.o;
    });
  });

  /* ── reading progress ────────────────────────────────────────────────── */

  var progress = readJson(PROGRESS_KEY, { read: {}, last: "" });
  if (!progress.read || typeof progress.read !== "object") progress.read = {};
  if (typeof progress.last !== "string") progress.last = "";

  function isRead(key) {
    return Object.prototype.hasOwnProperty.call(progress.read, key);
  }

  function markRead(key) {
    progress.read[key] = today();
    progress.last = key;
    writeJson(PROGRESS_KEY, progress);
  }

  /* ── show JavaScript-only controls ───────────────────────────────────── */

  doc.querySelectorAll("[data-enhance]").forEach(function (element) {
    element.hidden = false;
  });

  /* ── read ticks in sidebar, hubs and guidebook ───────────────────────── */

  function addReadMarker(link) {
    if (link.getAttribute("data-read") === "true") return;
    link.setAttribute("data-read", "true");
    link.classList.add("is-read");
    var host = link.querySelector(".docs__text, .ix__title, .plate__title") || link;
    var tick = doc.createElement("span");
    tick.className = "reader-tick";
    tick.setAttribute("aria-hidden", "true");
    tick.textContent = "✓";
    host.appendChild(tick);
    var note = doc.createElement("span");
    note.className = "sr-only";
    note.textContent = " (read)";
    host.appendChild(note);
    var row = link.closest ? link.closest("li") : null;
    if (row) row.classList.add("is-read");
  }

  function enhanceReadLinks() {
    if (!guides.length) return;
    doc.querySelectorAll(READ_LINK_SELECTOR).forEach(function (link) {
      var key = keyFromUrl(link.href);
      if (key && isRead(key)) addReadMarker(link);
    });
  }

  function renderNavProgress() {
    var nav = doc.querySelector(".docs__nav");
    var out = doc.querySelector("[data-nav-progress]");
    if (!nav || !out) return;
    var links = nav.querySelectorAll(".docs__list a[href]");
    var total = links.length;
    var read = 0;
    links.forEach(function (link) {
      var key = keyFromUrl(link.href);
      if (key && isRead(key)) read += 1;
    });
    if (!read || !total) {
      out.hidden = true;
      out.textContent = "";
      return;
    }
    out.textContent = read + " of " + total + " read ";
    var reset = doc.createElement("button");
    reset.type = "button";
    reset.className = "reader-linkbtn";
    reset.setAttribute("data-reset-progress", "");
    reset.textContent = "Reset";
    out.appendChild(reset);
    out.hidden = false;
  }

  function setReadButton(control, read) {
    var label = control.querySelector(".reader-finish__label");
    if (label) label.textContent = read ? "Read ✓ — continue" : "Mark as read and continue";
    var box = control.closest ? control.closest(".reader-finish") : null;
    if (box) box.classList.toggle("is-read", read);
  }

  function initMarkRead() {
    doc.querySelectorAll("[data-mark-read]").forEach(function (control) {
      var key = control.getAttribute("data-guide-key");
      key = key ? norm(key) : keyFromUrl(control.href);
      if (!key) return;
      setReadButton(control, isRead(key));
      /* No preventDefault: the control is a link to the next guide, so the
         read state is saved and the browser carries on. */
      control.addEventListener("click", function () {
        markRead(key);
        setReadButton(control, true);
        enhanceReadLinks();
        renderNavProgress();
      });
    });
  }

  /* ── home: "Continue where you left off" ─────────────────────────────── */

  function nextAfter(guide) {
    var list = groups[groupOf(guide)] || [];
    var i;
    for (i = 0; i < list.length; i += 1) {
      if (list[i].o > guide.o && !isRead(list[i].key)) return list[i];
    }
    return null;
  }

  function nextLevelGuide(guide) {
    if (guide.k) return null;
    var start = LEVEL_ORDER.indexOf(guide.l);
    if (start === -1) return null;
    for (var i = start + 1; i < LEVEL_ORDER.length; i += 1) {
      var list = groups[LEVEL_ORDER[i]] || [];
      for (var j = 0; j < list.length; j += 1) {
        if (!isRead(list[j].key)) return list[j];
      }
    }
    return null;
  }

  function continueTarget() {
    if (!progress.last) return null;
    var guide = byKey[progress.last];
    if (!guide) return null;
    return nextAfter(guide) || nextLevelGuide(guide);
  }

  function renderHomeCard() {
    /* Place the card above the hero photo strip, just below the facts bar. */
    var anchor =
      doc.querySelector("main#main > .hero__strip") || doc.querySelector("main#main > .hero");
    if (!anchor || !anchor.parentNode) return;
    if (doc.querySelector(".reader-continue")) return;
    var target = continueTarget();
    if (!target) return;

    var group = groupOf(target);
    var list = groups[group] || [];
    var total = list.length;
    var done = 0;
    list.forEach(function (item) {
      if (isRead(item.key)) done += 1;
    });
    var position = list.indexOf(target) + 1;

    var card = doc.createElement("section");
    card.className = "reader-continue";
    card.setAttribute("aria-labelledby", "reader-continue-title");

    var kicker = doc.createElement("p");
    kicker.className = "reader-continue__kicker";
    kicker.textContent = "Continue where you left off";

    var title = doc.createElement("h2");
    title.className = "reader-continue__title";
    title.id = "reader-continue-title";
    var link = doc.createElement("a");
    link.href = target.u;
    link.textContent = target.t;
    title.appendChild(link);

    var meta = doc.createElement("p");
    meta.className = "reader-continue__meta";
    var bits = [groupName(group)];
    if (total) bits.push("Guide " + position + " of " + total);
    if (target.r) bits.push(target.r + " min read");
    meta.textContent = bits.join(" · ");

    var row = doc.createElement("div");
    row.className = "reader-continue__row";
    var cta = doc.createElement("a");
    cta.className = "btn btn--accent btn--sm";
    cta.href = target.u;
    cta.textContent = "Read it";
    var chain = doc.createElement("span");
    chain.className = "reader-continue__progress";
    chain.textContent =
      done + " of " + total + " " + groupName(group).toLowerCase() + " guides read";
    row.appendChild(cta);
    row.appendChild(chain);

    card.appendChild(kicker);
    card.appendChild(title);
    card.appendChild(meta);
    card.appendChild(row);
    anchor.parentNode.insertBefore(card, anchor);
  }

  /* ── checklists ──────────────────────────────────────────────────────── */

  /* Kramdown builds the aria-label from text nodes, so bold words leave a
     space before the comma ("actions , not just prices"). Rebuild the name
     from the list item's text and tidy the punctuation. */
  function cleanLabel(item) {
    var text = (item.textContent || "").replace(/\s+/g, " ").trim();
    return text.replace(/\s+([.,;:!?])/g, "$1");
  }

  function initChecklists() {
    var prose = doc.querySelector(".prose");
    if (!prose) return;
    var boxes = prose.querySelectorAll("input.task-list-item-checkbox");
    if (!boxes.length) return;

    var key = pageKey();
    var stored = readJson(CHECKLIST_KEY, {});
    var items = [];
    var firstList = null;

    boxes.forEach(function (input, index) {
      var item = input.closest ? input.closest("li") : input.parentNode;
      if (!item) return;
      input.disabled = false;
      input.removeAttribute("disabled");
      input.setAttribute("aria-label", cleanLabel(item));
      var tickKey = key + "#" + index;
      var checked = stored[tickKey] === 1;
      input.checked = checked;
      item.classList.toggle("is-done", checked);
      items.push({ input: input, item: item, key: tickKey });
      if (!firstList && input.closest) firstList = input.closest("ul.task-list, ol.task-list");
    });

    if (!firstList) return;

    var heading = null;
    var node = firstList.previousElementSibling;
    while (node && node !== prose) {
      if (/^H[23]$/.test(node.tagName)) {
        heading = node;
        break;
      }
      node = node.previousElementSibling;
    }

    var bar = doc.createElement("div");
    bar.className = "checklist-bar";
    bar.setAttribute("role", "group");
    bar.setAttribute("aria-label", "Checklist progress and controls");

    var count = doc.createElement("p");
    count.className = "checklist-bar__count";
    count.setAttribute("role", "status");

    var meter = doc.createElement("span");
    meter.className = "checklist-bar__meter";
    meter.setAttribute("aria-hidden", "true");
    var fill = doc.createElement("span");
    fill.className = "checklist-bar__fill";
    meter.appendChild(fill);

    var actions = doc.createElement("div");
    actions.className = "checklist-bar__actions";

    var resetBtn = doc.createElement("button");
    resetBtn.type = "button";
    resetBtn.className = "reader-btn";
    resetBtn.setAttribute("data-reset-checklist", "");
    resetBtn.textContent = "Reset ticks";

    actions.appendChild(resetBtn);
    bar.appendChild(count);
    bar.appendChild(meter);
    bar.appendChild(actions);
    var lists = prose.querySelectorAll("ul.task-list, ol.task-list");
    var lastList = lists.length ? lists[lists.length - 1] : firstList;
    lastList.parentNode.insertBefore(bar, lastList.nextSibling);

    /* Print-only header: name, address, printed date and count. */
    var printHead = doc.createElement("div");
    printHead.className = "print-only print-head";
    var printTitle = doc.createElement("strong");
    printTitle.className = "print-head__title";
    var h1 = doc.querySelector("main h1");
    printTitle.textContent = h1 ? h1.textContent.replace(/\s+/g, " ").trim() : doc.title;
    var printMeta = doc.createElement("span");
    printMeta.className = "print-head__meta";
    var printBrand = doc.createElement("span");
    printBrand.textContent = "Mandy's House · ";
    var printUrl = doc.createElement("span");
    printUrl.textContent = window.location.href + " · ";
    var printDate = doc.createElement("span");
    var printCount = doc.createElement("span");
    printMeta.appendChild(printBrand);
    printMeta.appendChild(printUrl);
    printMeta.appendChild(printDate);
    printMeta.appendChild(printCount);
    printHead.appendChild(printTitle);
    printHead.appendChild(printMeta);
    prose.insertBefore(printHead, prose.firstChild);

    function paintSections() {
      var lists = prose.querySelectorAll("ul.task-list, ol.task-list");
      lists.forEach(function (list) {
        var sectionHead = list.previousElementSibling;
        while (sectionHead && !/^H[23]$/.test(sectionHead.tagName)) {
          sectionHead = sectionHead.previousElementSibling;
        }
        if (!sectionHead || sectionHead === heading) return;
        var inputs = list.querySelectorAll("input.task-list-item-checkbox");
        var done = 0;
        inputs.forEach(function (input) {
          if (input.checked) done += 1;
        });
        var tag = sectionHead.querySelector(".tasklist-count");
        if (!tag) {
          tag = doc.createElement("span");
          tag.className = "tasklist-count";
          sectionHead.appendChild(tag);
        }
        tag.textContent = done + " of " + inputs.length + " done";
      });
    }

    function paint() {
      var done = 0;
      items.forEach(function (entry) {
        if (entry.input.checked) done += 1;
      });
      var total = items.length;
      count.textContent = done + " of " + total + " done";
      fill.style.width = (total ? Math.round((done / total) * 100) : 0) + "%";
      paintSections();
      if (printCount) printCount.textContent = done + " of " + total + " ticked";
    }

    items.forEach(function (entry) {
      entry.input.addEventListener("change", function () {
        if (entry.input.checked) {
          stored[entry.key] = 1;
          entry.item.classList.add("is-done");
        } else {
          delete stored[entry.key];
          entry.item.classList.remove("is-done");
        }
        writeJson(CHECKLIST_KEY, stored);
        paint();
      });
      entry.item.addEventListener("click", function (event) {
        if (event.target.closest && event.target.closest("input, a, button, label")) return;
        entry.input.checked = !entry.input.checked;
        entry.input.dispatchEvent(new Event("change", { bubbles: true }));
      });
    });

    resetBtn.addEventListener("click", function () {
      if (!window.confirm("Clear every tick on this checklist?")) return;
      Object.keys(stored).forEach(function (storedKey) {
        if (storedKey.indexOf(key + "#") === 0) delete stored[storedKey];
      });
      items.forEach(function (entry) {
        entry.input.checked = false;
        entry.item.classList.remove("is-done");
      });
      writeJson(CHECKLIST_KEY, stored);
      paint();
    });

    window.addEventListener("beforeprint", function () {
      printDate.textContent = "Printed " + formatLong(new Date()) + " · ";
    });
    printDate.textContent = "Printed " + formatLong(new Date()) + " · ";

    paint();
  }

  /* ── delegated controls: print and reset progress ────────────────────── */

  doc.addEventListener("click", function (event) {
    var target = event.target && event.target.closest ? event.target : null;
    if (!target) return;

    var printControl = target.closest("[data-print]");
    if (printControl) {
      event.preventDefault();
      window.print();
      return;
    }

    var resetControl = target.closest("[data-reset-progress]");
    if (resetControl) {
      event.preventDefault();
      if (!window.confirm("Clear your reading progress on this device?")) return;
      removeKey(PROGRESS_KEY);
      progress = { read: {}, last: "" };
      window.location.reload();
    }
  });

  /* ── go ──────────────────────────────────────────────────────────────── */

  enhanceReadLinks();
  renderNavProgress();
  initMarkRead();
  initChecklists();
  renderHomeCard();
})();

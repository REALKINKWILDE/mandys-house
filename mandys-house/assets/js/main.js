/* Mandy's House — progressive enhancement only.
   Everything works without this file; this just makes it nicer. */
(function () {
  "use strict";

  var doc = document;
  var root = doc.documentElement;

  /* ── 1. Colour scheme toggle ───────────────────────────── */
  function currentScheme() {
    var set = root.getAttribute("data-theme");
    if (set) return set;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }

  function paintToggle(btn) {
    var next = currentScheme() === "dark" ? "light" : "dark";
    btn.setAttribute("aria-label", "Switch to " + next + " theme");
    btn.removeAttribute("aria-pressed");
  }

  function paintThemeColor() {
    var color = currentScheme() === "dark" ? "#0b070c" : "#fdf6fb";
    doc.querySelectorAll('meta[name="theme-color"]').forEach(function (meta) {
      meta.removeAttribute("media");
      meta.setAttribute("content", color);
    });
  }

  /* Art direction follows the theme. The inline head bootstrap already paints
     every <picture data-picture> for the effective theme — the saved theme,
     otherwise the OS — as the parser reaches it, so the browser requests one
     frame, not two (see _includes/picture.html and _includes/head.html).
     This keeps the manual toggle and a live OS change (no saved theme) in
     step, using the same painter. */
  function paintPictures() {
    var dark = currentScheme() === "dark";
    var paint = window.mhPaintPicture;
    if (typeof paint !== "function") return;
    doc.querySelectorAll("[data-picture]").forEach(function (picture) {
      paint(picture, dark);
    });
  }

  doc.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
    paintToggle(btn);
    btn.addEventListener("click", function () {
      var next = currentScheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("mh-theme", next);
      } catch (e) {}
      paintToggle(btn);
      paintThemeColor();
      paintPictures();
    });
  });

  paintThemeColor();

  // Follow the OS if the visitor has never chosen.
  try {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () {
      if (root.hasAttribute("data-theme")) return;
      doc.querySelectorAll("[data-theme-toggle]").forEach(paintToggle);
      paintThemeColor();
      paintPictures();
    });
  } catch (e) {}

  if (root.hasAttribute("data-theme")) {
    paintPictures();
  }

  /* The skip link targets #main. A browser moves focus to a fragment target
     only when it is focusable — Safari and older AT otherwise leave focus on
     <body> and the next Tab restarts from the header. tabindex="-1" makes it
     programmatically focusable with no layout or tab-order change. */
  var skipTarget = doc.getElementById("main");
  if (skipTarget && !skipTarget.hasAttribute("tabindex")) {
    skipTarget.setAttribute("tabindex", "-1");
  }

  /* ── 2. Mobile drawer: full-screen panel + accordions ────
     The panel, the expanders and the close control are all native
     <details>/<summary>, so the menu works with JavaScript off. This
     adds what markup can't: scroll lock, inert background, focus trap
     and Escape. */
  doc.querySelectorAll("[data-drawer]").forEach(function (drawer) {
    var summary = drawer.querySelector("summary");
    var panel = drawer.querySelector("[data-drawer-panel]");
    if (!summary || !panel) return;

    var behind = [doc.querySelector("main"), doc.querySelector(".site-footer")].filter(Boolean);
    var desktop = window.matchMedia("(min-width: 62.0625rem)");

    function focusables() {
      var inner = Array.prototype.slice.call(
        panel.querySelectorAll('a[href], button, summary, [tabindex]:not([tabindex="-1"])')
      );
      return [summary].concat(inner).filter(function (el) {
        return el.offsetParent !== null;
      });
    }

    function sync() {
      var open = drawer.open;
      doc.documentElement.classList.toggle("drawer-open", open);
      summary.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      behind.forEach(function (el) {
        if (open) el.setAttribute("inert", "");
        else el.removeAttribute("inert");
      });
      if (open) {
        var first = focusables()[1];
        if (first) first.focus({ preventScroll: true });
      }
    }

    drawer.addEventListener("toggle", sync);
    sync();

    // Close after choosing a destination.
    drawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        drawer.open = false;
      });
    });

    doc.addEventListener("keydown", function (event) {
      if (!drawer.open) return;

      if (event.key === "Escape") {
        drawer.open = false;
        summary.focus();
        return;
      }

      if (event.key !== "Tab") return;

      var list = focusables();
      if (!list.length) return;
      var first = list[0];
      var last = list[list.length - 1];
      var active = doc.activeElement;

      if (!panel.contains(active) && active !== summary) {
        event.preventDefault();
        first.focus();
        return;
      }

      if (event.shiftKey && active === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && active === last) {
        event.preventDefault();
        first.focus();
      }
    });

    // Leaving the mobile layout closes it rather than stranding a panel.
    desktop.addEventListener("change", function (event) {
      if (event.matches && drawer.open) drawer.open = false;
    });
  });

  /* ── 2a. Mega menu: intent delay on hover, instant on keyboard focus ──
     CSS :hover used to open the panel the instant a page loaded with the
     pointer resting over the nav. Hover now opens after a short intent
     delay once the pointer has actually moved; keyboard focus-visible
     still opens it immediately. */
  var megaPointerHasMoved = false;
  doc.addEventListener(
    "pointermove",
    function (event) {
      if (event.pointerType !== "touch") megaPointerHasMoved = true;
    },
    { passive: true }
  );

  doc.querySelectorAll(".nav__item--mega").forEach(function (item, index) {
    var trigger = item.querySelector(".nav__link");
    var mega = item.querySelector(".mega");
    if (!trigger || !mega) return;
    if (!mega.id) mega.id = "mega-" + (index + 1);
    trigger.setAttribute("aria-controls", mega.id);
    trigger.setAttribute("aria-expanded", "false");

    var openTimer = 0;
    var closeTimer = 0;
    var setExpanded = function (open) {
      trigger.setAttribute("aria-expanded", open ? "true" : "false");
    };
    var openMenu = function () {
      window.clearTimeout(openTimer);
      window.clearTimeout(closeTimer);
      openTimer = 0;
      item.classList.add("is-open");
      setExpanded(true);
    };
    var closeMenu = function () {
      window.clearTimeout(openTimer);
      window.clearTimeout(closeTimer);
      openTimer = 0;
      item.classList.remove("is-open");
      setExpanded(false);
    };
    var scheduleOpen = function () {
      if (openTimer || item.classList.contains("is-open")) return;
      if (item.classList.contains("mega-dismissed")) return;
      openTimer = window.setTimeout(function () {
        openTimer = 0;
        openMenu();
      }, 180);
    };

    item.addEventListener("pointerenter", function (event) {
      if (event.pointerType === "touch") return;
      window.clearTimeout(closeTimer);
      if (megaPointerHasMoved) scheduleOpen();
    });
    item.addEventListener("pointermove", function (event) {
      if (event.pointerType === "touch") return;
      megaPointerHasMoved = true;
      scheduleOpen();
    });
    item.addEventListener("pointerleave", function () {
      window.clearTimeout(openTimer);
      openTimer = 0;
      window.clearTimeout(closeTimer);
      closeTimer = window.setTimeout(closeMenu, 160);
    });
    item.addEventListener("focusin", function (event) {
      if (item.classList.contains("mega-dismissed")) return;
      if (event.target.matches && event.target.matches(":focus-visible")) {
        openMenu();
      }
    });
    item.addEventListener("focusout", function (event) {
      if (!item.contains(event.relatedTarget)) closeMenu();
    });

    /* Hybrid and touch devices: a first tap on the label opens the panel,
       a second tap follows the link. Mouse clicks and keyboard activation
       (detail === 0) still navigate immediately. */
    var pointerWasTouch = false;
    item.addEventListener("pointerdown", function (event) {
      pointerWasTouch = event.pointerType === "touch" || event.pointerType === "pen";
    });
    trigger.addEventListener("click", function (event) {
      if (event.detail === 0 || !pointerWasTouch) return;
      if (item.classList.contains("mega-dismissed")) {
        item.classList.remove("mega-dismissed");
        return;
      }
      if (!item.classList.contains("is-open")) {
        event.preventDefault();
        openMenu();
      }
    });
  });

  /* ── 2a-2. Guides mega tabs: hover/click/keyboard switch the panel ── */
  doc.querySelectorAll("[data-guides-mega]").forEach(function (root) {
    var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
    if (!tabs.length) return;
    var activate = function (tab, moveFocus) {
      tabs.forEach(function (item) {
        var selected = item === tab;
        item.setAttribute("aria-selected", selected ? "true" : "false");
        item.tabIndex = selected ? 0 : -1;
      });
      panels.forEach(function (panel) {
        if (panel.id === tab.getAttribute("aria-controls")) {
          panel.removeAttribute("hidden");
        } else {
          panel.setAttribute("hidden", "");
        }
      });
      if (moveFocus) tab.focus();
    };
    tabs.forEach(function (tab, index) {
      tab.addEventListener("click", function () {
        activate(tab, true);
      });
      tab.addEventListener("pointerenter", function (event) {
        if (event.pointerType === "touch") return;
        if (tab.getAttribute("aria-selected") !== "true") activate(tab, false);
      });
      tab.addEventListener("keydown", function (event) {
        var target = null;
        if (event.key === "ArrowDown" || event.key === "ArrowRight") {
          target = tabs[(index + 1) % tabs.length];
        } else if (event.key === "ArrowUp" || event.key === "ArrowLeft") {
          target = tabs[(index - 1 + tabs.length) % tabs.length];
        } else if (event.key === "Home") {
          target = tabs[0];
        } else if (event.key === "End") {
          target = tabs[tabs.length - 1];
        }
        if (target) {
          event.preventDefault();
          activate(target, true);
        }
      });
    });
  });

  /* ── 2b. Dismiss mega menus with Escape ───────────────────
     Hover/focus content must be dismissible without moving the
     pointer (WCAG 1.4.13). Escape hides the panel and blurs the
     focused link; hover users get it back on the next mouseleave. */
  doc.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    var open = doc.querySelector(".nav__item--mega.is-open");
    if (!open) return;
    var active = doc.activeElement;
    var hadFocus = !!(active && open.contains(active));
    open.classList.add("mega-dismissed");
    open.classList.remove("is-open");
    if (hadFocus) {
      var trigger = open.querySelector(".nav__link");
      if (trigger) {
        trigger.setAttribute("aria-expanded", "false");
        trigger.focus();
      }
    }
    var clear = function () {
      open.classList.remove("mega-dismissed");
      open.removeEventListener("mouseleave", clear);
      open.removeEventListener("focusin", clear);
    };
    open.addEventListener("mouseleave", clear);
    open.addEventListener("focusin", clear);
  });

  /* ── 2c. Mobile menu groups: link and expander are separate ─
     Every list ships open so the menu works without JavaScript.
     This collapses the groups that are not open and wires each
     expander, without turning the group title into a toggle. */
  doc.querySelectorAll("[data-mn-group]").forEach(function (group) {
    var toggle = group.querySelector("[data-mn-toggle]");
    var panel = group.querySelector("[data-mn-panel]");
    if (!toggle || !panel) return;

    function setOpen(open) {
      group.classList.toggle("is-open", open);
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      panel.hidden = !open;
    }

    setOpen(group.classList.contains("is-open"));

    toggle.addEventListener("click", function () {
      setOpen(!group.classList.contains("is-open"));
    });
  });

  /* ── 3. Scroll-linked chrome: progress + back-to-top ─────
     One passive listener schedules one rAF for both controls. Article
     geometry is cached on resize instead of read on every scroll frame. */
  var bar = doc.querySelector("[data-progress]");
  var article = doc.querySelector(".article__body .prose, .docs__main .prose");
  var toTop = doc.querySelector(".to-top");
  var articleTop = 0;
  var articleHeight = 0;
  var scrollFrame = false;

  var measureArticle = function () {
    if (!article) return;
    var rect = article.getBoundingClientRect();
    articleTop = rect.top + window.scrollY;
    articleHeight = rect.height;
  };

  var paintScroll = function () {
    if (!bar || !article) return;
    var total = articleHeight - window.innerHeight * 0.6;
    var done = Math.min(
      Math.max(window.scrollY - articleTop + window.innerHeight * 0.2, 0),
      Math.max(total, 1)
    );
    /* scaleX rather than width: a width change relayouts the document on
       every scroll frame, a transform is composited on the GPU. */
    bar.style.transform = "scaleX(" + (total > 0 ? done / total : 0).toFixed(4) + ")";
  };

  var queueScroll = function () {
    if (scrollFrame) return;
    scrollFrame = true;
    window.requestAnimationFrame(function () {
      scrollFrame = false;
      if (bar && article && !articleHeight) measureArticle();
      paintScroll();
    });
  };

  /* Schedule measurements after the first paint rather than during script
     evaluation. Reading layout synchronously here forces a full document
     style/layout pass inside the deferred script task, which adds a long
     task on content-heavy pages. The CSS fallbacks cover the brief gap. */
  var scheduleChrome = function (fn) {
    if ("requestIdleCallback" in window) {
      window.requestIdleCallback(fn, { timeout: 1200 });
    } else {
      window.setTimeout(fn, 200);
    }
  };

  if (bar && article) {
    window.addEventListener("scroll", queueScroll, { passive: true });
    window.addEventListener("resize", function () {
      measureArticle();
      queueScroll();
    });
    scheduleChrome(function () {
      measureArticle();
      paintScroll();
      if ("ResizeObserver" in window) {
        new ResizeObserver(function () {
          measureArticle();
          queueScroll();
        }).observe(article);
      }
    });
  }

  /* Show back-to-top once the first viewport has scrolled away. An
     IntersectionObserver avoids reading scrollY on every frame and keeps
     the scroll path free of layout reads. */
  if (toTop) {
    var sentinel = doc.querySelector(".scroll-sentinel");
    if (sentinel && "IntersectionObserver" in window) {
      new IntersectionObserver(
        function (entries) {
          var entry = entries[0];
          toTop.classList.toggle(
            "is-visible",
            !entry.isIntersecting && entry.boundingClientRect.top < 0
          );
        },
        { threshold: 0 }
      ).observe(sentinel);
    } else {
      var topFrame = false;
      window.addEventListener(
        "scroll",
        function () {
          if (topFrame) return;
          topFrame = true;
          window.requestAnimationFrame(function () {
            topFrame = false;
            toTop.classList.toggle("is-visible", window.scrollY > window.innerHeight);
          });
        },
        { passive: true }
      );
    }
  }

  /* ── 4. Back-to-top ────────────────────────────────────── */
  if (toTop) {
    toTop.addEventListener("click", function (event) {
      event.preventDefault();
      var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
      var main = doc.querySelector("#main");
      if (main) {
        if (!main.hasAttribute("tabindex")) main.setAttribute("tabindex", "-1");
        main.focus({ preventScroll: true });
      }
    });
  }

  /* ── 5. Table-of-contents scrollspy ────────────────────── */
  var tocLinks = doc.querySelectorAll(".toc__list a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var map = {};
    tocLinks.forEach(function (link) {
      var id = decodeURIComponent(link.getAttribute("href").slice(1));
      map[id] = link;
    });

    var spy = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (!entry.isIntersecting) return;
          tocLinks.forEach(function (l) {
            l.classList.remove("is-active");
            l.removeAttribute("aria-current");
          });
          var active = map[entry.target.id];
          if (active) {
            active.classList.add("is-active");
            active.setAttribute("aria-current", "location");
          }
        });
      },
      { rootMargin: "-20% 0px -70% 0px" }
    );

    doc.querySelectorAll(".prose h2[id]").forEach(function (h) {
      if (map[h.id]) spy.observe(h);
    });
  }

  /* ── 6. Instant search ───────────────────────────────────
     Every result is a list item already in the page, so search works from a
     static file with no third-party service. Each item carries its own
     metadata (title, description, subtitle, headings and a truncated body
     excerpt) in data attributes; this reads them once into an in-memory
     index, matches every word of the query (AND), scores title > heading >
     description > body, and renders a highlighted snippet plus a deep link to
     the best-matching section. All highlighting is built with DOM text nodes,
     never innerHTML. */
  var form = doc.querySelector("[data-search-form]");
  if (form) {
    var input = form.querySelector("[data-search-input]");
    var list = doc.querySelector("[data-search-list]");
    var status = doc.querySelector("[data-search-status]");
    var empty = doc.querySelector("[data-search-empty]");
    var emptyTitle = doc.querySelector("[data-search-empty-title]");
    var filters = doc.querySelector("[data-search-filters]");
    var levels = doc.querySelector("[data-search-levels]");
    var more = doc.querySelector("[data-search-more]");
    var start = doc.querySelector("[data-search-start]");
    var items = list ? Array.prototype.slice.call(list.children) : [];
    var HEND = "\u241e";
    var PAGE = 24;
    var limit = PAGE;
    var displayed = 0;
    var filter = "all";
    var levelFilter = "all";
    var revealFrom = -1;
    var focusTarget = null;
    var timer;

    var tokenise = function (value) {
      return value
        .toLowerCase()
        .split(/\s+/)
        .filter(function (t) {
          return t.length > 0;
        });
    };

    /* Section ids come from kramdown's GFM parser, so the deep link can be
       worked out from the heading text: lowercase, drop characters that are
       not letters, marks, numbers, underscores, hyphens or spaces, turn
       spaces into hyphens, and add -1, -2 for repeats (the parser's counter
       starts at 0 for the first repeat). */
    var slugify = function (text) {
      var id = text.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\p{Pc}\- \t]/gu, "");
      id = id.replace(/[ \t]/g, "-");
      return id || "section";
    };

    var buildHeadings = function (raw) {
      var out = [];
      var counts = {};
      (raw || "").split(HEND).forEach(function (text) {
        if (!text) return;
        var base = slugify(text);
        var seen = Object.prototype.hasOwnProperty.call(counts, base);
        var n = seen ? counts[base] + 1 : 0;
        counts[base] = n;
        out.push({ id: n > 0 ? base + "-" + n : base, text: text });
      });
      return out;
    };

    var index = items.map(function (li, order) {
      var link = li.querySelector(".search__hit");
      var titleEl = li.querySelector(".search__title");
      var descEl = li.querySelector(".search__desc");
      var metaEl = li.querySelector(".search__meta");
      var title = titleEl ? titleEl.textContent.trim() : "";
      var desc = descEl ? descEl.textContent.trim() : "";
      var meta = metaEl ? metaEl.textContent.trim() : "";
      var sub = li.dataset.sub || "";
      var terms = li.dataset.terms || "";
      var body = li.dataset.body || "";
      var headings = buildHeadings(li.dataset.headings);
      var headingText = headings
        .map(function (h) {
          return h.text;
        })
        .join(" ");
      var metaHay = (title + " " + sub + " " + desc + " " + meta + " " + terms).toLowerCase();
      var hay = metaHay + " " + headingText.toLowerCase() + " " + body.toLowerCase();
      return {
        el: li,
        order: order,
        url: link ? link.getAttribute("href") : "",
        type: li.dataset.type || "",
        level: li.dataset.level || "",
        title: title,
        desc: desc,
        body: body,
        terms: terms,
        headings: headings,
        titleLc: title.toLowerCase(),
        headingLc: headingText.toLowerCase(),
        metaHay: metaHay,
        bodyLc: body.toLowerCase(),
        termsLc: terms.toLowerCase(),
        hay: hay,
        titleEl: titleEl,
        descEl: descEl,
        snippetEl: li.querySelector("[data-search-snippet]"),
        sectionEl: li.querySelector("[data-search-section]"),
      };
    });

    /* Matching is word-start based, not raw substring: "tip" should not match
       "Stripchat", while "geoblock" still matches "geoblocking" and "menu"
       matches "menus". The first character of a match must be at the start of
       a word (a non-letter/digit, or the start of the text). */
    var tokenForms = function (token) {
      var forms = [token];
      if (token.indexOf("-") !== -1) {
        var flat = token.replace(/-/g, "");
        if (flat !== token) forms.push(flat);
      }
      return forms;
    };

    var tokenRegex = function (token) {
      return new RegExp("(^|[^\\p{L}\\p{N}])" + escapeRegExp(token), "iu");
    };

    var hasToken = function (haystack, token) {
      var forms = tokenForms(token);
      for (var i = 0; i < forms.length; i++) {
        if (tokenRegex(forms[i]).test(haystack)) return true;
      }
      return false;
    };

    var tokenIndex = function (haystack, token) {
      var best = -1;
      tokenForms(token).forEach(function (form) {
        var match = tokenRegex(form).exec(haystack);
        if (match) {
          var at = match.index + match[1].length;
          if (best === -1 || at < best) best = at;
        }
      });
      return best;
    };

    var scoreItem = function (item, tokens) {
      var score = 0;
      for (var i = 0; i < tokens.length; i++) {
        var t = tokens[i];
        if (!hasToken(item.hay, t)) return -1;
        if (hasToken(item.titleLc, t)) score += 10;
        if (hasToken(item.headingLc, t)) score += 6;
        if (hasToken(item.metaHay, t)) score += 3;
        if (hasToken(item.bodyLc, t)) score += 1;
      }
      var phrase = tokens.join(" ");
      if (tokens.length > 1 && hasToken(item.titleLc, phrase)) score += 8;
      if (tokens.length > 1 && tokenIndex(item.titleLc, phrase) === 0) score += 6;
      return score;
    };

    var escapeRegExp = function (value) {
      return value.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
    };

    var markTokens = function (text, tokens) {
      var frag = doc.createDocumentFragment();
      if (!tokens.length) {
        frag.appendChild(doc.createTextNode(text));
        return frag;
      }
      var forms = [];
      tokens.forEach(function (token) {
        tokenForms(token).forEach(function (form) {
          if (forms.indexOf(form) === -1) forms.push(form);
        });
      });
      forms.sort(function (a, b) {
        return b.length - a.length;
      });
      var re = new RegExp("(^|[^\\p{L}\\p{N}])(" + forms.map(escapeRegExp).join("|") + ")", "giu");
      var last = 0;
      var match = re.exec(text);
      while (match !== null) {
        var lead = match[1];
        var tokenStart = match.index + lead.length;
        if (match.index > last) {
          frag.appendChild(doc.createTextNode(text.slice(last, match.index)));
        }
        if (lead) frag.appendChild(doc.createTextNode(lead));
        var mark = doc.createElement("mark");
        mark.className = "search__mark";
        mark.textContent = match[2];
        frag.appendChild(mark);
        last = tokenStart + match[2].length;
        if (match.index === re.lastIndex) re.lastIndex++;
        match = re.exec(text);
      }
      if (last < text.length) {
        frag.appendChild(doc.createTextNode(text.slice(last)));
      }
      return frag;
    };

    var findHeading = function (item, tokens) {
      for (var i = 0; i < item.headings.length; i++) {
        var text = item.headings[i].text.toLowerCase();
        for (var j = 0; j < tokens.length; j++) {
          if (hasToken(text, tokens[j])) return item.headings[i];
        }
      }
      return null;
    };

    var buildSnippet = function (item, tokens) {
      var heading = findHeading(item, tokens);
      var sources = [
        { text: item.body, lc: item.bodyLc },
        { text: item.terms, lc: item.termsLc },
      ];
      for (var s = 0; s < sources.length; s++) {
        var body = sources[s].text;
        if (!body) continue;
        var bodyLc = sources[s].lc;
        var best = -1;
        tokens.forEach(function (token) {
          var at = tokenIndex(bodyLc, token);
          if (at !== -1 && (best === -1 || at < best)) best = at;
        });
        if (best === -1) continue;
        var startAt = Math.max(0, best - 70);
        var endAt = Math.min(body.length, best + 130);
        if (startAt > 0) {
          var spaceBefore = body.lastIndexOf(" ", startAt);
          if (spaceBefore !== -1 && spaceBefore > best - 120) startAt = spaceBefore + 1;
        }
        if (endAt < body.length) {
          var spaceAfter = body.indexOf(" ", endAt);
          if (spaceAfter !== -1 && spaceAfter < endAt + 30) endAt = spaceAfter;
        }
        var text =
          (startAt > 0 ? "…" : "") +
          body.slice(startAt, endAt).trim() +
          (endAt < body.length ? "…" : "");
        return { text: text, heading: heading };
      }
      return { text: item.desc, heading: heading };
    };

    var paint = function (item, tokens) {
      if (item.titleEl) {
        item.titleEl.textContent = "";
        item.titleEl.appendChild(markTokens(item.title, tokens));
      }
      if (item.descEl) {
        item.descEl.hidden = false;
        item.descEl.textContent = "";
        item.descEl.appendChild(markTokens(item.desc, tokens));
      }
      if (item.snippetEl) item.snippetEl.hidden = true;
      if (item.sectionEl) {
        item.sectionEl.hidden = true;
        item.sectionEl.removeAttribute("href");
      }
      if (!tokens.length) return;
      var snippet = buildSnippet(item, tokens);
      if (item.snippetEl && snippet.text && snippet.text !== item.desc) {
        item.snippetEl.textContent = "";
        item.snippetEl.appendChild(markTokens(snippet.text, tokens));
        item.snippetEl.hidden = false;
        if (item.descEl) item.descEl.hidden = true;
      }
      if (item.sectionEl && snippet.heading) {
        item.sectionEl.textContent = "";
        item.sectionEl.appendChild(markTokens("§ " + snippet.heading.text, tokens));
        item.sectionEl.setAttribute("href", item.url + "#" + snippet.heading.id);
        item.sectionEl.hidden = false;
      }
    };

    var run = function (reset) {
      if (reset) limit = PAGE;
      var raw = input.value.trim();
      var tokens = tokenise(raw);
      var active = raw !== "" || filter !== "all" || levelFilter !== "all";
      var matches = [];

      index.forEach(function (item) {
        var typeOk =
          filter === "all" ||
          (filter === "guide"
            ? item.type === "guide" || item.type === "hub"
            : item.type === filter);
        var levelOk = levelFilter === "all" || item.level === levelFilter;
        if (!typeOk || !levelOk) return;
        var score = tokens.length ? scoreItem(item, tokens) : 0;
        if (score >= 0) matches.push({ item: item, score: score });
      });

      if (tokens.length) {
        matches.sort(function (a, b) {
          return b.score - a.score || a.item.order - b.item.order;
        });
      }

      var total = matches.length;
      index.forEach(function (item) {
        item.el.hidden = true;
      });
      displayed = Math.min(limit, total);
      focusTarget = null;
      // Re-append in score order: the DOM order is the result order, and
      // appendChild moves rather than copies, so this is one operation per row.
      matches.forEach(function (entry, i) {
        if (list) list.appendChild(entry.item.el);
        if (i < displayed) {
          entry.item.el.hidden = false;
          paint(entry.item, tokens);
        }
      });
      if (revealFrom >= 0 && revealFrom < displayed) {
        focusTarget = matches[revealFrom].item;
      }

      if (start) start.hidden = active;
      if (list) list.hidden = !active;
      if (more) {
        var remaining = total - displayed;
        more.hidden = !active || remaining <= 0;
        more.textContent = "Show " + Math.min(PAGE, remaining) + " more results";
      }
      if (empty) empty.hidden = !active || total !== 0;

      if (status) {
        if (!active) {
          status.textContent = "";
        } else if (total === 0) {
          status.textContent = "No results" + (raw ? " for “" + raw + "”" : "");
        } else {
          var summary = displayed < total ? displayed + " of " + total : String(total);
          summary += total === 1 ? " result" : " results";
          if (raw) summary += " for “" + raw + "”";
          status.textContent = summary;
        }
      }

      if (empty && emptyTitle && !empty.hidden) {
        emptyTitle.textContent = raw
          ? "Nothing on the site uses “" + raw + "” yet."
          : "No pages match these filters yet.";
      }

      try {
        var url = new URL(window.location.href);
        if (raw) url.searchParams.set("q", raw);
        else url.searchParams.delete("q");
        window.history.replaceState(null, "", url);
      } catch (e) {}
    };

    if (more) {
      more.addEventListener("click", function () {
        var before = displayed;
        revealFrom = before;
        limit += PAGE;
        run(false);
        if (more.hidden && focusTarget) {
          var next = focusTarget.el.querySelector(".search__hit");
          if (next) next.focus({ preventScroll: false });
        }
        revealFrom = -1;
      });
    }

    var bindGroup = function (group, attr, apply) {
      if (!group) return;
      group.addEventListener("click", function (event) {
        var btn = event.target.closest("[" + attr + "]");
        if (!btn) return;
        apply(btn.getAttribute(attr));
        group.querySelectorAll("[" + attr + "]").forEach(function (b) {
          var on = b === btn;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        run(true);
      });
    };

    bindGroup(filters, "data-filter", function (value) {
      filter = value;
    });
    bindGroup(levels, "data-level-filter", function (value) {
      levelFilter = value;
    });

    input.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        run(true);
      }, 120);
    });

    input.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && input.value !== "") {
        input.value = "";
        clearTimeout(timer);
        run(true);
      }
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      clearTimeout(timer);
      run(true);
    });

    doc.querySelectorAll("[data-search-term]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        input.value = btn.dataset.searchTerm || "";
        clearTimeout(timer);
        limit = PAGE;
        revealFrom = -1;
        run(true);
        input.focus();
      });
    });

    // Deep link: /search/?q=tip+menu
    var q = new URLSearchParams(window.location.search).get("q");
    if (q) {
      input.value = q;
    }
    run(false);
  }

  /* ── 8. Copy-to-clipboard buttons ────────────────────────
     The button's own label flips to "Copied" for 1.6s, which is a changing
     accessible name on the focused control and inconsistently announced. A
     single sr-only status node carries the confirmation instead. */
  var copyStatus = null;
  var announceCopy = function (message) {
    if (!copyStatus) {
      copyStatus = doc.createElement("span");
      copyStatus.className = "sr-only";
      copyStatus.setAttribute("role", "status");
      copyStatus.setAttribute("aria-live", "polite");
      doc.body.appendChild(copyStatus);
    }
    copyStatus.textContent = "";
    copyStatus.textContent = message;
  };
  doc.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var value = btn.dataset.copy;
      var done = function () {
        var old = btn.textContent;
        btn.textContent = "Copied";
        announceCopy("Copied to clipboard");
        setTimeout(function () {
          btn.textContent = old;
        }, 1600);
      };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(value).then(done, function () {});
      } else {
        var ta = doc.createElement("textarea");
        ta.value = value;
        doc.body.appendChild(ta);
        ta.select();
        try {
          doc.execCommand("copy");
          done();
        } catch (e) {}
        doc.body.removeChild(ta);
      }
    });
  });

  /* ── 10. Photo lightbox ──────────────────────────────────
     Progressive enhancement for gallery links. Without this file the links
     open the full-size image; with it they open the shared <dialog>. Each
     gallery is independent, so previous and next never leave the set. */
  var lightbox = doc.getElementById("lightbox");
  var lbImg = lightbox ? lightbox.querySelector("[data-lightbox-img]") : null;
  var lbStage = lightbox ? lightbox.querySelector("[data-lightbox-stage]") : null;

  if (lightbox && lbImg && lbStage && typeof lightbox.showModal === "function") {
    var lbCaption = lightbox.querySelector("[data-lightbox-caption]");
    var lbPrev = lightbox.querySelector("[data-lightbox-prev]");
    var lbNext = lightbox.querySelector("[data-lightbox-next]");
    var lbStatus = lightbox.querySelector("[data-lightbox-zoom-status]");
    var lbZoomOut = lightbox.querySelector("[data-lightbox-zoom-out]");
    var lbZoomIn = lightbox.querySelector("[data-lightbox-zoom-in]");
    var lbZoomReset = lightbox.querySelector("[data-lightbox-zoom-reset]");
    var ZOOM_STEPS = [1, 1.5, 2, 3, 4];
    var ZOOM_MAX = 4;
    var current = [];
    var lastTrigger = null;
    var zoom = 1;
    var panX = 0;
    var panY = 0;
    var pointers = {};
    var drag = null;
    var pinch = null;
    var suppressClick = false;

    /* The viewer may resolve to the mobile or AVIF frame, whose pixel size
       differs from the desktop JPEG attributes copied from the thumbnail.
       Sync the attributes to the frame that actually loaded so the box keeps
       the real aspect ratio. */
    lbImg.addEventListener("load", function () {
      if (lbImg.naturalWidth && lbImg.naturalHeight) {
        lbImg.setAttribute("width", lbImg.naturalWidth);
        lbImg.setAttribute("height", lbImg.naturalHeight);
      }
    });

    function clamp(value, min, max) {
      return Math.max(min, Math.min(max, value));
    }

    function pointerList() {
      var list = [];
      Object.keys(pointers).forEach(function (id) {
        list.push(pointers[id]);
      });
      return list;
    }

    function pointerCount() {
      return Object.keys(pointers).length;
    }

    function firstPointerId() {
      var ids = Object.keys(pointers);
      return ids.length ? Number(ids[0]) : null;
    }

    function pointDistance(a, b) {
      var dx = a.x - b.x;
      var dy = a.y - b.y;
      return Math.sqrt(dx * dx + dy * dy);
    }

    function pointMid(a, b) {
      return { x: (a.x + b.x) / 2, y: (a.y + b.y) / 2 };
    }

    function stageRect() {
      return lbStage.getBoundingClientRect();
    }

    /* The image's layout size at 100%. A CSS transform does not change
       offsetWidth, so this stays the base for every zoom level. */
    function baseSize() {
      var w = lbImg.offsetWidth;
      var h = lbImg.offsetHeight;
      if (w && h) return { w: w, h: h };
      var rect = lbImg.getBoundingClientRect();
      if (rect.width && zoom) return { w: rect.width / zoom, h: rect.height / zoom };
      var nw = lbImg.naturalWidth;
      var nh = lbImg.naturalHeight;
      var stage = stageRect();
      if (nw && nh && stage.width && stage.height) {
        var fit = Math.min(stage.width / nw, stage.height / nh);
        return { w: nw * fit, h: nh * fit };
      }
      return { w: 0, h: 0 };
    }

    function updateZoomControls(announce) {
      var percent = Math.round(zoom * 100);
      if (lbZoomOut) lbZoomOut.disabled = zoom <= 1;
      if (lbZoomIn) lbZoomIn.disabled = zoom >= ZOOM_MAX;
      if (lbZoomReset) {
        lbZoomReset.textContent = percent + "%";
        lbZoomReset.setAttribute("aria-label", percent + "% zoom. Reset to fit.");
      }
      if (announce && lbStatus) {
        lbStatus.textContent =
          percent === 100
            ? "Zoom reset to 100 percent."
            : "Zoom " + percent + " percent. Drag or use the arrow keys to move the image.";
      }
    }

    function applyTransform(nextZoom, nextX, nextY, announce) {
      zoom = clamp(nextZoom, 1, ZOOM_MAX);
      if (zoom <= 1.001) {
        zoom = 1;
        panX = 0;
        panY = 0;
      } else {
        var rect = stageRect();
        var size = baseSize();
        var limitX = Math.max(0, (size.w * zoom - rect.width) / 2);
        var limitY = Math.max(0, (size.h * zoom - rect.height) / 2);
        panX = clamp(nextX, -limitX, limitX);
        panY = clamp(nextY, -limitY, limitY);
      }
      lbImg.style.transform =
        zoom === 1 ? "" : "translate3d(" + panX + "px, " + panY + "px, 0) scale(" + zoom + ")";
      lbStage.classList.toggle("is-zoomed", zoom > 1);
      if (zoom === 1) lbStage.classList.remove("is-dragging");
      updateZoomControls(announce);
    }

    function resetZoom(announce) {
      applyTransform(1, 0, 0, announce);
    }

    function zoomAt(target, clientX, clientY) {
      var rect = stageRect();
      var next = clamp(target, 1, ZOOM_MAX);
      var fx = typeof clientX === "number" ? clientX - rect.left : rect.width / 2;
      var fy = typeof clientY === "number" ? clientY - rect.top : rect.height / 2;
      var px = (fx - rect.width / 2 - panX) / zoom;
      var py = (fy - rect.height / 2 - panY) / zoom;
      applyTransform(next, fx - rect.width / 2 - px * next, fy - rect.height / 2 - py * next, true);
    }

    function stepZoom(direction) {
      var target = zoom;
      var i;
      if (direction > 0) {
        for (i = 0; i < ZOOM_STEPS.length; i += 1) {
          if (ZOOM_STEPS[i] > zoom + 0.01) {
            target = ZOOM_STEPS[i];
            break;
          }
        }
      } else {
        for (i = ZOOM_STEPS.length - 1; i >= 0; i -= 1) {
          if (ZOOM_STEPS[i] < zoom - 0.01) {
            target = ZOOM_STEPS[i];
            break;
          }
        }
      }
      if (target !== zoom) zoomAt(target);
    }

    function show(index) {
      if (!current.length) return;
      index = clamp(index, 0, current.length - 1);
      var focused = doc.activeElement;
      var trigger = current[index];
      var thumb = trigger.querySelector("img");
      var item = trigger.closest("li");
      var caption = item ? item.querySelector(".gallery__caption") : null;
      var figure = trigger.closest("figure");
      var figcaption = figure ? figure.querySelector("figcaption") : null;
      var text = caption ? caption.textContent.replace(/\s+/g, " ").trim() : "";

      if (thumb) {
        lbImg.src =
          thumb.currentSrc || thumb.getAttribute("src") || trigger.getAttribute("href") || "";
        lbImg.alt = thumb.getAttribute("alt") || "";
        var width = thumb.getAttribute("width");
        var height = thumb.getAttribute("height");
        if (width && height) {
          lbImg.setAttribute("width", width);
          lbImg.setAttribute("height", height);
        }
      } else {
        lbImg.src = trigger.getAttribute("href") || "";
        lbImg.alt = "";
      }

      if (!text && figcaption) text = figcaption.textContent.replace(/\s+/g, " ").trim();
      if (!text && thumb) text = thumb.alt;

      lightbox.dataset.index = String(index);
      if (lbPrev) lbPrev.disabled = index === 0;
      if (lbNext) lbNext.disabled = index === current.length - 1;
      if (lbCaption) {
        lbCaption.textContent = "";
        var count = doc.createElement("span");
        count.className = "lightbox__count";
        count.textContent = "Image " + (index + 1) + " of " + current.length;
        lbCaption.appendChild(count);
        if (text) {
          var copy = doc.createElement("span");
          copy.className = "lightbox__text";
          copy.textContent = text;
          lbCaption.appendChild(copy);
        }
      }
      if (
        (focused === lbPrev && lbPrev && lbPrev.disabled) ||
        (focused === lbNext && lbNext && lbNext.disabled)
      ) {
        var fallback = lightbox.querySelector("[data-lightbox-close]");
        if (fallback) fallback.focus();
      }
      resetZoom(false);
    }

    function open(trigger) {
      var gallery = trigger.closest("[data-gallery]");
      var list = gallery
        ? gallery.querySelectorAll("[data-lightbox]")
        : doc.querySelectorAll("[data-lightbox]");
      current = Array.prototype.slice.call(list);
      lastTrigger = trigger;
      show(current.indexOf(trigger));
      lightbox.showModal();
      var close = lightbox.querySelector("[data-lightbox-close]");
      if (close) close.focus();
    }

    doc.addEventListener(
      "click",
      function (event) {
        var target = event.target;
        if (!target || !target.closest) return;

        var trigger = target.closest("[data-lightbox]");
        if (trigger) {
          if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
          event.preventDefault();
          open(trigger);
          return;
        }

        if (!lightbox.open) return;
        if (suppressClick) {
          suppressClick = false;
          if (target === lightbox || target === lbStage) return;
        }

        if (target.closest("[data-lightbox-zoom-in]")) stepZoom(1);
        else if (target.closest("[data-lightbox-zoom-out]")) stepZoom(-1);
        else if (target.closest("[data-lightbox-zoom-reset]")) resetZoom(true);
        else if (target.closest("[data-lightbox-close]")) lightbox.close();
        else if (target.closest("[data-lightbox-prev]")) {
          show(Number(lightbox.dataset.index || 0) - 1);
        } else if (target.closest("[data-lightbox-next]")) {
          show(Number(lightbox.dataset.index || 0) + 1);
        } else if ((target === lightbox || target === lbStage) && zoom === 1) {
          lightbox.close();
        }
      },
      true
    );

    doc.addEventListener("keydown", function (event) {
      if (!lightbox.open) return;
      if (event.altKey || event.ctrlKey || event.metaKey) return;
      var key = event.key;

      if (key === "+" || key === "=") {
        event.preventDefault();
        stepZoom(1);
        return;
      }
      if (key === "-" || key === "_") {
        event.preventDefault();
        stepZoom(-1);
        return;
      }
      if (key === "0") {
        event.preventDefault();
        resetZoom(true);
        return;
      }

      if (key === "ArrowRight" || key === "ArrowLeft" || key === "ArrowUp" || key === "ArrowDown") {
        event.preventDefault();
        if (zoom > 1) {
          var step = event.shiftKey ? 120 : 40;
          var dx = key === "ArrowRight" ? step : key === "ArrowLeft" ? -step : 0;
          var dy = key === "ArrowDown" ? step : key === "ArrowUp" ? -step : 0;
          applyTransform(zoom, panX + dx, panY + dy, false);
        } else if (key === "ArrowRight" || key === "ArrowLeft") {
          show(Number(lightbox.dataset.index || 0) + (key === "ArrowRight" ? 1 : -1));
        }
      }
    });

    lbStage.addEventListener(
      "pointerdown",
      function (event) {
        if (event.target.closest && event.target.closest("button, a")) return;
        pointers[event.pointerId] = { x: event.clientX, y: event.clientY };
        try {
          lbStage.setPointerCapture(event.pointerId);
        } catch (e) {}
        suppressClick = false;

        if (pointerCount() === 1) {
          drag = {
            id: event.pointerId,
            x: event.clientX,
            y: event.clientY,
            panX: panX,
            panY: panY,
          };
          pinch = null;
        } else if (pointerCount() === 2) {
          var points = pointerList();
          pinch = {
            distance: pointDistance(points[0], points[1]),
            mid: pointMid(points[0], points[1]),
            scale: zoom,
            panX: panX,
            panY: panY,
          };
          drag = null;
          suppressClick = true;
        }
      },
      { passive: true }
    );

    lbStage.addEventListener(
      "pointermove",
      function (event) {
        if (!Object.prototype.hasOwnProperty.call(pointers, event.pointerId)) return;
        pointers[event.pointerId] = { x: event.clientX, y: event.clientY };

        if (pinch && pointerCount() >= 2) {
          var list = pointerList();
          var distance = pointDistance(list[0], list[1]);
          var mid = pointMid(list[0], list[1]);
          if (pinch.distance > 0) {
            var target = clamp(pinch.scale * (distance / pinch.distance), 1, ZOOM_MAX);
            var rect = stageRect();
            var px = (pinch.mid.x - rect.left - rect.width / 2 - pinch.panX) / pinch.scale;
            var py = (pinch.mid.y - rect.top - rect.height / 2 - pinch.panY) / pinch.scale;
            applyTransform(
              target,
              mid.x - rect.left - rect.width / 2 - px * target,
              mid.y - rect.top - rect.height / 2 - py * target,
              false
            );
            event.preventDefault();
          }
          return;
        }

        if (drag && drag.id === event.pointerId) {
          var dx = event.clientX - drag.x;
          var dy = event.clientY - drag.y;
          if (Math.abs(dx) > 3 || Math.abs(dy) > 3) {
            suppressClick = true;
            lbStage.classList.add("is-dragging");
          }
          if (zoom > 1) {
            applyTransform(zoom, drag.panX + dx, drag.panY + dy, false);
            event.preventDefault();
          }
        }
      },
      { passive: false }
    );

    function endPointer(event) {
      if (!Object.prototype.hasOwnProperty.call(pointers, event.pointerId)) return;
      delete pointers[event.pointerId];
      lbStage.classList.remove("is-dragging");
      if (pinch && pointerCount() < 2) pinch = null;
      if (drag && drag.id === event.pointerId) drag = null;
      if (pointerCount() === 1 && zoom > 1) {
        var points = pointerList();
        drag = {
          id: firstPointerId(),
          x: points[0].x,
          y: points[0].y,
          panX: panX,
          panY: panY,
        };
      }
    }

    lbStage.addEventListener("pointerup", endPointer);
    lbStage.addEventListener("pointercancel", endPointer);

    lbImg.addEventListener("dblclick", function (event) {
      event.preventDefault();
      if (zoom > 1) resetZoom(true);
      else zoomAt(2, event.clientX, event.clientY);
    });

    lbImg.addEventListener("load", function () {
      if (lightbox.open) applyTransform(zoom, panX, panY, false);
    });

    window.addEventListener("resize", function () {
      if (lightbox.open && zoom > 1) applyTransform(zoom, panX, panY, false);
    });

    lightbox.addEventListener("close", function () {
      resetZoom(false);
      if (lastTrigger && lastTrigger.focus) lastTrigger.focus();
      lastTrigger = null;
    });
  }

  /* ── 11. Service worker: offline reading + update prompt ──
     The worker URL carries the build version, so a new deploy is a new script
     URL and the browser installs it. The new worker waits instead of taking
     over mid-read; we offer a Refresh button when it is ready. */
  var swMeta = doc.querySelector('meta[name="mh-sw"]');
  var swReload = false;

  function swUrl(base) {
    var meta = doc.querySelector('meta[name="mh-sw-version"]');
    var version = meta ? meta.getAttribute("content") : "";
    if (!version) return base;
    return base + (base.indexOf("?") === -1 ? "?" : "&") + "v=" + encodeURIComponent(version);
  }

  /* Only this app's caches. Cache Storage is origin-wide, so a broad
     `caches.keys()` delete would also wipe other projects hosted on the same
     GitHub Pages origin. */
  function clearAppCaches() {
    if (!("caches" in window)) return Promise.resolve();
    return caches.keys().then(function (keys) {
      return Promise.all(
        keys
          .filter(function (key) {
            return key.indexOf("mh-") === 0;
          })
          .map(function (key) {
            return caches.delete(key);
          })
      );
    });
  }

  function showUpdate(reg) {
    if (doc.querySelector(".sw-update")) return;

    var bar = doc.createElement("div");
    bar.className = "sw-update";
    bar.setAttribute("role", "status");

    var text = doc.createElement("p");
    text.textContent = "A new version of the site is ready.";

    var refresh = doc.createElement("button");
    refresh.type = "button";
    refresh.className = "btn btn--accent btn--sm";
    refresh.textContent = "Refresh now";

    var later = doc.createElement("button");
    later.type = "button";
    later.className = "btn btn--ghost btn--sm";
    later.textContent = "Not now";

    function dismiss() {
      bar.remove();
      doc.body.classList.remove("has-sw-update");
      doc.removeEventListener("keydown", onKey);
    }

    function onKey(event) {
      if (event.key === "Escape") dismiss();
    }

    function hardReload() {
      var reload = function () {
        window.location.reload();
      };
      clearAppCaches().then(reload, reload);
    }

    later.addEventListener("click", dismiss);
    refresh.addEventListener("click", function () {
      if (refresh.disabled) return;
      refresh.disabled = true;
      refresh.textContent = "Updating…";
      swReload = true;

      if (reg.waiting) {
        reg.waiting.postMessage({ type: "SKIP_WAITING" });
        /* controllerchange normally reloads first. If the worker is stuck,
           clear the caches and reload anyway. */
        setTimeout(function () {
          if (swReload) hardReload();
        }, 3000);
        return;
      }

      /* No waiting worker: clear this app's caches and reload from network. */
      hardReload();
    });

    bar.appendChild(text);
    bar.appendChild(refresh);
    bar.appendChild(later);
    doc.body.appendChild(bar);
    doc.body.classList.add("has-sw-update");
    doc.addEventListener("keydown", onKey);
  }

  if (swMeta && "serviceWorker" in navigator) {
    navigator.serviceWorker.addEventListener("controllerchange", function () {
      if (swReload) window.location.reload();
    });

    window.addEventListener("load", function () {
      navigator.serviceWorker
        .register(swUrl(swMeta.getAttribute("content")), { updateViaCache: "none" })
        .then(function (reg) {
          var watchWorker = function (worker) {
            if (!worker) return;
            worker.addEventListener("statechange", function () {
              if (worker.state === "installed" && navigator.serviceWorker.controller) {
                showUpdate(reg);
              }
            });
          };

          if (reg.waiting && navigator.serviceWorker.controller) showUpdate(reg);
          watchWorker(reg.installing);
          reg.addEventListener("updatefound", function () {
            watchWorker(reg.installing);
          });

          /* Check for a new worker on every load, and when a long-lived tab
             becomes visible again. updateViaCache above makes this a network
             check rather than a cached-script check. */
          reg.update().catch(function () {});
          doc.addEventListener("visibilitychange", function () {
            if (doc.visibilityState === "visible") reg.update().catch(function () {});
          });

          /* Ask the worker to cache the offline set in the background: the
             guides, reference pages, tools, topic hubs and newest journal
             posts. Skipped on metered, slow (2g/3g) or low-memory devices.
             Pages and images the reader actually opens are still cached by
             the fetch handler. */
          var connection = navigator.connection || {};
          var slow = /(^|-)(2g|3g)$/.test(connection.effectiveType || "");
          var lowMemory = typeof navigator.deviceMemory === "number" && navigator.deviceMemory < 4;
          var frugal = connection.saveData === true || slow || lowMemory;
          if (!frugal) {
            var warm = function () {
              /* register() resolves before the worker activates, so wait for
                 ready rather than trusting reg.active here. */
              navigator.serviceWorker.ready.then(function (ready) {
                if (ready.active) ready.active.postMessage({ type: "PRECACHE" });
              });
            };
            if ("requestIdleCallback" in window) {
              window.requestIdleCallback(warm, { timeout: 5000 });
            } else {
              setTimeout(warm, 3000);
            }
          }
        })
        .catch(function () {
          /* offline support is an enhancement; ignore failures */
        });
    });
  }

  /* ── 11. Auto-hiding header ────────────────────────────────
     CSS owns the visual state; only scroll *direction* needs JS,
     which CSS has no way to know. Without JS the header is static. */
  var header = doc.querySelector(".site-header");
  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  if (header && !reducedMotion.matches) {
    var lastY = null;
    var headerHidden = false;
    var queued = false;
    var headerDrawers = header.querySelectorAll(".drawer");
    var megaOpen = false;

    /* Whether a mega menu is being hovered is tracked with events instead of
       being asked for with `querySelector('.nav__item--mega:hover')`. A
       selector that depends on the stylesheet makes the browser resolve style
       for the header before it can answer, on every scroll frame — a ~33 ms
       task per scroll in profiling. Event flags cost nothing to read. */
    header.querySelectorAll(".nav__item--mega").forEach(function (item) {
      item.addEventListener("pointerenter", function () {
        megaOpen = true;
      });
      item.addEventListener("pointerleave", function () {
        megaOpen = false;
      });
    });

    var setHeader = function (hide) {
      if (hide === headerHidden) return;
      headerHidden = hide;
      header.classList.toggle("is-hidden", hide);
    };

    /* Keyboard focus and an open mobile drawer both mean "do not slide the
       header away", but neither needs a selector engine to answer. */
    var headerBusy = function () {
      if (megaOpen || header.contains(doc.activeElement)) return true;
      for (var i = 0; i < headerDrawers.length; i++) {
        if (headerDrawers[i].open) return true;
      }
      return false;
    };

    var onHeaderScroll = function () {
      if (queued) return;
      queued = true;

      window.requestAnimationFrame(function () {
        var y = Math.max(0, window.scrollY);
        if (lastY === null) {
          lastY = y;
        }
        var delta = y - lastY;

        if (y < 80) setHeader(false);
        else if (delta > 6 && y > 240 && !headerBusy()) setHeader(true);
        else if (delta < -6) setHeader(false);

        lastY = y;
        queued = false;
      });
    };

    window.addEventListener("scroll", onHeaderScroll, { passive: true });
    header.addEventListener("focusin", function () {
      setHeader(false);
    });
    window.addEventListener("pageshow", function () {
      setHeader(false);
    });
  }

  /* ── 12. Button ripple ──────────────────────────────────────
     CSS already blooms the ripple from the centre on press, so this is
     pure enhancement: it moves the origin to the point that was pressed
     and lets the circle finish after the pointer is released. */
  var rippleSelector = ".btn, .chip, .level-switch__item, .social__link";
  var rippleButtons = doc.querySelectorAll(rippleSelector);

  if (rippleButtons.length && !reducedMotion.matches) {
    var startRipple = function (el, event) {
      var box = el.getBoundingClientRect();
      var x = event.clientX - box.left;
      var y = event.clientY - box.top;

      /* the circle has to reach the furthest corner */
      var dx = Math.max(x, box.width - x);
      var dy = Math.max(y, box.height - y);
      var size = Math.ceil(2 * Math.sqrt(dx * dx + dy * dy));

      el.style.setProperty("--ripple-x", x + "px");
      el.style.setProperty("--ripple-y", y + "px");
      el.style.setProperty("--ripple-size", size + "px");

      el.classList.remove("is-rippling");
      void el.offsetWidth; /* restart the animation */
      el.classList.add("is-rippling");
    };

    rippleButtons.forEach(function (el) {
      el.addEventListener("pointerdown", function (event) {
        if (event.button > 0) return;
        startRipple(el, event);
      });

      el.addEventListener("animationend", function (event) {
        if (event.animationName === "ripple-out") el.classList.remove("is-rippling");
      });
    });
  }
})();

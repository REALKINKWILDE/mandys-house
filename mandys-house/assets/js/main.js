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
    btn.setAttribute("aria-pressed", currentScheme() === "dark" ? "true" : "false");
  }

  /* Art direction follows the theme. Every <picture data-picture> carries
     both URL sets; the markup already handles a dark system preference, and
     this makes the manual toggle do the same thing. */
  function paintPictures() {
    var dark = currentScheme() === "dark";
    doc.querySelectorAll("[data-picture]").forEach(function (picture) {
      picture.querySelectorAll("source").forEach(function (source) {
        var next = dark ? source.dataset.dark : source.dataset.light;
        if (next && source.getAttribute("srcset") !== next) {
          source.setAttribute("srcset", next);
        }
      });
      var img = picture.querySelector("img");
      if (img) {
        var next = dark ? img.dataset.dark : img.dataset.light;
        if (next && img.getAttribute("src") !== next) {
          img.setAttribute("src", next);
        }
      }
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
      paintPictures();
    });
  });

  // Follow the OS if the visitor has never chosen.
  try {
    window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () {
      doc.querySelectorAll("[data-theme-toggle]").forEach(paintToggle);
      paintPictures();
    });
  } catch (e) {}

  paintPictures();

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

  /* ── 2b. Dismiss mega menus with Escape ───────────────────
     Hover/focus content must be dismissible without moving the
     pointer (WCAG 1.4.13). Escape hides the panel and blurs the
     focused link; hover users get it back on the next mouseleave. */
  doc.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    var open = doc.querySelector(".nav__item--mega:hover, .nav__item--mega:focus-within");
    if (!open) return;
    open.classList.add("mega-dismissed");
    if (doc.activeElement && doc.activeElement.blur) doc.activeElement.blur();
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

  /* ── 3. Reading progress ───────────────────────────────── */
  var bar = doc.querySelector("[data-progress]");
  var article = doc.querySelector(".article__body .prose, .docs__main .prose");
  if (bar && article) {
    var tick = function () {
      var rect = article.getBoundingClientRect();
      var total = rect.height - window.innerHeight * 0.6;
      var done = Math.min(Math.max(-rect.top + window.innerHeight * 0.2, 0), Math.max(total, 1));
      /* scaleX rather than width: a width change relayouts the document on
         every scroll frame, a transform is composited on the GPU. */
      bar.style.transform = "scaleX(" + (total > 0 ? done / total : 0).toFixed(4) + ")";
    };
    tick();
    window.addEventListener("scroll", tick, { passive: true });
    window.addEventListener("resize", tick);
  }

  /* ── 4. Back-to-top ────────────────────────────────────── */
  var toTop = doc.querySelector(".to-top");
  if (toTop) {
    var show = function () {
      toTop.classList.toggle("is-visible", window.scrollY > window.innerHeight);
    };
    show();
    window.addEventListener("scroll", show, { passive: true });
    toTop.addEventListener("click", function (event) {
      event.preventDefault();
      window.scrollTo({ top: 0, behavior: "smooth" });
      /* Focusing the skip link would reveal it on screen. Blurring returns
         focus to the document, so the next Tab still starts at the top. */
      toTop.blur();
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
          });
          var active = map[entry.target.id];
          if (active) active.classList.add("is-active");
        });
      },
      { rootMargin: "-20% 0px -70% 0px" }
    );

    doc.querySelectorAll(".prose h2[id]").forEach(function (h) {
      if (map[h.id]) spy.observe(h);
    });
  }

  /* ── 6. Instant search ─────────────────────────────────── */
  var form = doc.querySelector("[data-search-form]");
  if (form) {
    var input = form.querySelector("[data-search-input]");
    var list = doc.querySelector("[data-search-list]");
    var status = doc.querySelector("[data-search-status]");
    var empty = doc.querySelector("[data-search-empty]");
    var filters = doc.querySelector("[data-search-filters]");
    var more = doc.querySelector("[data-search-more]");
    var items = list ? Array.prototype.slice.call(list.children) : [];
    var filter = "all";
    var timer;
    var PAGE = 24;
    var limit = PAGE;

    var say = function (total, displayed) {
      if (!status) return;
      if (!input.value.trim() && filter === "all" && displayed === total) {
        status.textContent = "";
      } else {
        status.textContent = displayed + " of " + total + " results";
      }
    };

    var run = function (reset) {
      if (reset) limit = PAGE;
      var term = input.value.trim().toLowerCase();
      var total = 0;
      var displayed = 0;
      items.forEach(function (li) {
        var typeOk = filter === "all" || li.dataset.type === filter;
        var hay = (li.dataset.search || "").toLowerCase();
        var match = !term || hay.indexOf(term) !== -1;
        var visible = typeOk && match;
        if (visible) {
          total++;
          if (total > limit) {
            li.hidden = true;
          } else {
            li.hidden = false;
            displayed++;
          }
        } else {
          li.hidden = true;
        }
      });
      say(total, displayed);
      if (empty) empty.hidden = total !== 0;
      if (more) {
        var remaining = total - displayed;
        more.hidden = remaining <= 0;
        more.textContent = "Show " + Math.min(PAGE, remaining) + " more";
      }
    };

    if (more) {
      more.addEventListener("click", function () {
        limit += PAGE;
        run(false);
      });
    }

    if (filters) {
      filters.addEventListener("click", function (event) {
        var btn = event.target.closest("[data-filter]");
        if (!btn) return;
        filter = btn.dataset.filter;
        filters.querySelectorAll("[data-filter]").forEach(function (b) {
          b.classList.toggle("is-active", b === btn);
          b.setAttribute("aria-pressed", b === btn ? "true" : "false");
        });
        run(true);
      });
    }

    input.addEventListener("input", function () {
      clearTimeout(timer);
      timer = setTimeout(function () {
        run(true);
      }, 120);
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      run(true);
    });

    // Deep link: /search/?q=tip+menu
    var q = new URLSearchParams(window.location.search).get("q");
    if (q) {
      input.value = q;
    }
    if (q || items.length) run(false);
  }

  /* ── 7. Hero slideshow: autoplay + pause ───────────────── */
  var slider = doc.querySelector("[data-slider]");
  if (slider && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    var radios = slider.querySelectorAll("input[type=radio]");
    var pauseBtn = slider.querySelector("[data-slider-pause]");
    var index = 0;
    var paused = false;
    var timer2 = null;

    var advance = function () {
      index = (index + 1) % radios.length;
      radios[index].checked = true;
    };
    var play = function () {
      if (paused) return;
      if (!timer2) timer2 = setInterval(advance, 7000);
    };
    var stop = function () {
      clearInterval(timer2);
      timer2 = null;
    };
    var paintPause = function () {
      if (!pauseBtn) return;
      pauseBtn.hidden = false;
      pauseBtn.textContent = paused ? "Play slideshow" : "Pause slideshow";
      pauseBtn.setAttribute("aria-pressed", paused ? "true" : "false");
    };
    var setPaused = function (value) {
      paused = value;
      if (paused) stop();
      else play();
      paintPause();
    };

    radios.forEach(function (r, i) {
      r.addEventListener("change", function () {
        index = i;
      });
    });

    if (pauseBtn) {
      pauseBtn.addEventListener("click", function () {
        setPaused(!paused);
      });
      paintPause();
    }

    slider.addEventListener("mouseenter", stop);
    slider.addEventListener("mouseleave", play);
    slider.addEventListener("focusin", stop);
    slider.addEventListener("focusout", play);
    doc.addEventListener("visibilitychange", function () {
      doc.hidden ? stop() : play();
    });
    play();
  }

  /* ── 8. Copy-to-clipboard buttons ──────────────────────── */
  doc.querySelectorAll("[data-copy]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var value = btn.dataset.copy;
      var done = function () {
        var old = btn.textContent;
        btn.textContent = "Copied";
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

  /* ── 10. Service worker: offline reading + update prompt ──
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
    refresh.textContent = "Refresh";

    var later = doc.createElement("button");
    later.type = "button";
    later.className = "btn btn--ghost btn--sm";
    later.textContent = "Later";

    function dismiss() {
      bar.remove();
      doc.body.classList.remove("has-sw-update");
      doc.removeEventListener("keydown", onKey);
    }

    function onKey(event) {
      if (event.key === "Escape") dismiss();
    }

    later.addEventListener("click", dismiss);
    refresh.addEventListener("click", function () {
      if (reg.waiting) {
        swReload = true;
        reg.waiting.postMessage({ type: "SKIP_WAITING" });
      } else {
        window.location.reload();
      }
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
        .register(swUrl(swMeta.getAttribute("content")))
        .then(function (reg) {
          if (reg.waiting && navigator.serviceWorker.controller) showUpdate(reg);

          /* Ask the worker to cache the rest of the site in the background, so
             a single visit is enough to read everything offline. Skipped on
             metered or very slow connections. */
          var connection = navigator.connection || {};
          var frugal =
            connection.saveData === true || /(^|-)2g$/.test(connection.effectiveType || "");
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

          reg.addEventListener("updatefound", function () {
            var installing = reg.installing;
            if (!installing) return;
            installing.addEventListener("statechange", function () {
              if (installing.state === "installed" && navigator.serviceWorker.controller) {
                showUpdate(reg);
              }
            });
          });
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
    var lastY = window.scrollY;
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

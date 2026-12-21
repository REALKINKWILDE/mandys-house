/* Mandy's House — privacy-first toolkit.
   Everything runs in this browser tab: no storage, no cookies, no network
   requests, no tracking. Each calculator works from the numbers typed
   into its own form. The token value is the USD 0.05 that Stripchat states
   for models; every result is gross and arithmetic, not a prediction. */
(function () {
  "use strict";

  var TOKEN_USD = 0.05;
  var doc = document;

  /* ── helpers ───────────────────────────────────────────── */

  function num(value) {
    if (value === "" || value === null) return NaN;
    var n = Number(value);
    return isFinite(n) ? n : NaN;
  }

  function nonNegative(value) {
    var n = num(value);
    if (isNaN(n) || n < 0) return 0;
    return n;
  }

  function clamp(value, min, max) {
    if (isNaN(value)) return min;
    if (value < min) return min;
    if (value > max) return max;
    return value;
  }

  function usd(amount) {
    return (
      "USD " +
      amount.toLocaleString("en-GB", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2,
      })
    );
  }

  function minusUsd(amount) {
    if (amount > 0.005) return "\u2212" + usd(amount);
    return usd(0);
  }

  function count(value, maxFractionDigits) {
    return value.toLocaleString("en-GB", {
      maximumFractionDigits: maxFractionDigits === undefined ? 2 : maxFractionDigits,
    });
  }

  function setText(el, text) {
    if (el) el.textContent = text;
  }

  /* ── live output regions ───────────────────────────────── */

  /* The output blocks carry aria-live="polite" in the markup and every
     keystroke rewrites them, so a screen reader queued the whole label +
     value + note block once per character typed. The visible values still
     update on every input; on load the per-output regions are silenced and
     replaced by one sr-only status node per tool, which announces a short
     "label: value" summary once typing pauses (or immediately for a discrete
     change such as a checkbox). */
  function createAnnouncer(root) {
    var regions = root.querySelectorAll(".tool-out[aria-live], [aria-live].tool-headline__value");
    Array.prototype.forEach.call(regions, function (el) {
      el.removeAttribute("aria-live");
    });

    var node = doc.createElement("p");
    node.className = "sr-only";
    node.setAttribute("role", "status");
    node.setAttribute("aria-live", "polite");
    node.setAttribute("data-tool-live", "");
    root.appendChild(node);

    var timer = null;

    function describe(el) {
      if (!el) return "";
      var labelEl = el.querySelector(".tool-out__label");
      if (!labelEl) {
        var prev = el.previousElementSibling;
        if (prev && prev.classList.contains("tool-out__label")) labelEl = prev;
      }
      var valueEl = el.querySelector(".tool-out__value") || el;
      var label = labelEl ? labelEl.textContent.replace(/\s+/g, " ").trim() : "";
      var value = valueEl.textContent.replace(/\s+/g, " ").trim();
      if (!value) return "";
      return label ? label + ": " + value : value;
    }

    return function announce(el, immediate) {
      if (!el) return;
      clearTimeout(timer);
      var say = function () {
        var text = describe(el);
        if (text) node.textContent = text;
      };
      if (immediate) {
        say();
      } else {
        timer = setTimeout(say, 600);
      }
    };
  }

  /* ── 1. Token calculator ───────────────────────────────── */

  function initTokenCalc() {
    var root = doc.querySelector("[data-token-calc]");
    if (!root) return;

    var tokensInput = root.querySelector("[data-tok-tokens]");
    var usdInput = root.querySelector("[data-tok-usd]");
    var tokensOut = root.querySelector("[data-tok-tokens-out]");
    var tokensNote = root.querySelector("[data-tok-tokens-note]");
    var usdOut = root.querySelector("[data-tok-usd-out]");
    var usdNote = root.querySelector("[data-tok-usd-note]");
    var shareToggle = root.querySelector("[data-tok-share-toggle]");
    var shareFields = root.querySelector("[data-tok-share-fields]");
    var shareInput = root.querySelector("[data-tok-share]");
    var shareOut = root.querySelector("[data-tok-share-out]");
    var shareNote = root.querySelector("[data-tok-share-note]");
    var announce = createAnnouncer(root);
    var tokensRegion = tokensOut.closest(".tool-out");
    var usdRegion = usdOut.closest(".tool-out");
    var shareRegion = shareOut.closest(".tool-out");

    var syncing = false;

    function renderTokens() {
      if (tokensInput.value.trim() === "") {
        setText(tokensOut, "\u2014");
        setText(tokensNote, "Enter a token amount.");
        return 0;
      }
      var tokens = nonNegative(tokensInput.value);
      var value = tokens * TOKEN_USD;
      setText(tokensOut, usd(value));
      setText(tokensNote, count(tokens) + " \u00d7 USD 0.05 = " + usd(value));
      if (!syncing) {
        syncing = true;
        usdInput.value = value.toFixed(2);
        syncing = false;
      }
      return value;
    }

    function renderUsd() {
      if (usdInput.value.trim() === "") {
        setText(usdOut, "\u2014");
        setText(usdNote, "Enter a USD amount.");
        return;
      }
      var dollars = nonNegative(usdInput.value);
      var rawTokens = dollars / TOKEN_USD;
      if (!syncing) {
        syncing = true;
        tokensInput.value = String(Math.round(rawTokens));
        syncing = false;
      }
      var shown = count(rawTokens);
      setText(usdOut, shown + (rawTokens === 1 ? " token" : " tokens"));

      if (Math.abs(rawTokens - Math.round(rawTokens)) < 0.000001) {
        setText(
          usdNote,
          usd(dollars) + " \u00f7 USD 0.05 = " + count(Math.round(rawTokens)) + " tokens"
        );
        return;
      }

      var lower = Math.floor(rawTokens);
      var upper = Math.ceil(rawTokens);
      setText(
        usdNote,
        usd(dollars) +
          " \u00f7 USD 0.05 = " +
          shown +
          " tokens. Whole tokens: " +
          count(lower) +
          " tokens is " +
          usd(lower * TOKEN_USD) +
          "; " +
          count(upper) +
          " tokens is " +
          usd(upper * TOKEN_USD) +
          "."
      );
    }

    function renderShare() {
      if (!shareToggle.checked) return;

      var tokensValue = nonNegative(tokensInput.value) * TOKEN_USD;
      var rawShare = num(shareInput.value);

      if (isNaN(rawShare) || rawShare <= 0) {
        setText(shareOut, "\u2014");
        setText(shareNote, "Enter a share between 1% and 100%.");
        return;
      }

      var share = clamp(rawShare, 1, 100);
      var spend = tokensValue / (share / 100);
      setText(shareOut, usd(spend));
      setText(
        shareNote,
        usd(tokensValue) + " \u00f7 " + count(share) + "% = " + usd(spend) + " of user spending."
      );
    }

    function renderAll() {
      renderTokens();
      renderShare();
    }

    tokensInput.addEventListener("input", function () {
      renderAll();
      announce(tokensRegion);
    });
    usdInput.addEventListener("input", function () {
      renderUsd();
      announce(usdRegion);
    });
    shareInput.addEventListener("input", function () {
      renderShare();
      announce(shareRegion);
    });
    shareToggle.addEventListener("change", function () {
      shareFields.hidden = !shareToggle.checked;
      renderShare();
      announce(shareRegion, true);
    });

    if (shareFields) shareFields.hidden = !shareToggle.checked;
    renderAll();
    renderUsd();
  }

  /* ── 2. Revenue per hour and real net ──────────────────── */

  function initNetCalc() {
    var root = doc.querySelector("[data-net-calc]");
    if (!root) return;

    var hoursInput = root.querySelector("[data-net-hours]");
    var tphInput = root.querySelector("[data-net-tph]");
    var studioInput = root.querySelector("[data-net-studio]");
    var taxInput = root.querySelector("[data-net-tax]");
    var rangeEl = root.querySelector("[data-net-range]");
    var hourlyEl = root.querySelector("[data-net-hourly]");
    var hourlyNote = root.querySelector("[data-net-hourly-note]");
    var studioPctEl = root.querySelector("[data-net-studio-pct]");
    var taxPctEl = root.querySelector("[data-net-tax-pct]");
    var announce = createAnnouncer(root);

    var WEEKS_LOW = 4;
    var WEEKS_HIGH = 4.33;

    function cell(name) {
      return root.querySelector('[data-net-cell="' + name + '"]');
    }

    function hoursValue() {
      return clamp(nonNegative(hoursInput.value), 0, 168);
    }

    function tphValue() {
      return clamp(nonNegative(tphInput.value), 0, 1000000);
    }

    function pctValue(input) {
      return clamp(nonNegative(input.value), 0, 100);
    }

    function monthFor(weeks, hours, tph, studio, tax) {
      var hoursMonth = hours * weeks;
      var tokensMonth = hoursMonth * tph;
      var gross = tokensMonth * TOKEN_USD;
      var studioCut = gross * (studio / 100);
      var afterStudio = gross - studioCut;
      var taxCut = afterStudio * (tax / 100);
      var left = afterStudio - taxCut;
      return {
        hours: hoursMonth,
        tokens: tokensMonth,
        gross: gross,
        studio: studioCut,
        afterStudio: afterStudio,
        tax: taxCut,
        left: left,
      };
    }

    function render() {
      var hours = hoursValue();
      var tph = tphValue();
      var studio = pctValue(studioInput);
      var tax = pctValue(taxInput);

      var low = monthFor(WEEKS_LOW, hours, tph, studio, tax);
      var high = monthFor(WEEKS_HIGH, hours, tph, studio, tax);

      var hourly = tph * TOKEN_USD * (1 - studio / 100) * (1 - tax / 100);

      setText(rangeEl, usd(low.left) + " to " + usd(high.left));
      setText(hourlyEl, usd(hourly));
      setText(
        hourlyNote,
        usd(hourly) +
          " \u00d7 " +
          count(hours, 1) +
          " hours = " +
          usd(hourly * hours) +
          " a week after studio share and reserve, before actual tax and fees."
      );
      setText(studioPctEl, count(studio) + "%");
      setText(taxPctEl, count(tax) + "%");

      setText(cell("hours-low"), count(low.hours, 1));
      setText(cell("hours-high"), count(high.hours, 1));
      setText(cell("tokens-low"), count(Math.round(low.tokens), 0));
      setText(cell("tokens-high"), count(Math.round(high.tokens), 0));
      setText(cell("gross-low"), usd(low.gross));
      setText(cell("gross-high"), usd(high.gross));
      setText(cell("studio-low"), minusUsd(low.studio));
      setText(cell("studio-high"), minusUsd(high.studio));
      setText(cell("after-low"), usd(low.afterStudio));
      setText(cell("after-high"), usd(high.afterStudio));
      setText(cell("tax-low"), minusUsd(low.tax));
      setText(cell("tax-high"), minusUsd(high.tax));
      setText(cell("left-low"), usd(low.left));
      setText(cell("left-high"), usd(high.left));
    }

    function tidy(input, max) {
      input.addEventListener("change", function () {
        input.value = String(clamp(nonNegative(input.value), 0, max));
        render();
        announce(rangeEl, true);
      });
    }

    [hoursInput, tphInput, studioInput, taxInput].forEach(function (input) {
      input.addEventListener("input", function () {
        render();
        announce(rangeEl);
      });
    });

    tidy(hoursInput, 168);
    tidy(tphInput, 1000000);
    tidy(studioInput, 100);
    tidy(taxInput, 100);

    render();
  }

  /* ── 3. Tip Menu builder ───────────────────────────────── */

  var TIP_TEMPLATES = {
    "non-nude": [
      { name: "Say hello, by name", tokens: 5 },
      { name: "Blow a kiss", tokens: 8 },
      { name: "Wink at you", tokens: 12 },
      { name: "Show my outfit", tokens: 15 },
      { name: "Heart hands", tokens: 20 },
      { name: "Come closer to the camera", tokens: 25 },
      { name: "Hold eye contact for ten seconds", tokens: 30 },
      { name: "Play with my hair", tokens: 45 },
      { name: "Cheeky lip bite", tokens: 50 },
      { name: "Slow hip sway", tokens: 60 },
      { name: "Show off my legs", tokens: 70 },
      { name: "Thirty-second dance", tokens: 100 },
      { name: "Outfit change, still dressed", tokens: 125 },
      { name: "One minute of personal attention", tokens: 150 },
      { name: "Choose my next pose", tokens: 175 },
      { name: "Three minutes of attention", tokens: 300 },
      { name: "You are my favourite today", tokens: 500 },
    ],
    soft: [
      { name: "Blow a kiss or wink", tokens: 10 },
      { name: "Soft smile and eye contact", tokens: 20 },
      { name: "Show my feet or stretch", tokens: 30 },
      { name: "Tease my breasts, still covered", tokens: 40 },
      { name: "Slow strip, top only", tokens: 50 },
      { name: "Turn around in lingerie", tokens: 75 },
      { name: "Slow body caress", tokens: 100 },
      { name: "Change into lingerie", tokens: 120 },
      { name: "Soft touch, underwear on", tokens: 150 },
      { name: "Fully nude, slow", tokens: 200 },
      { name: "Soft play, no toys", tokens: 300 },
      { name: "Long sensual session, five minutes", tokens: 400 },
      { name: "Defined soft request", tokens: 500 },
    ],
    teasing: [
      { name: "Say hello", tokens: 5 },
      { name: "Slow wink", tokens: 15 },
      { name: "Show my outfit", tokens: 20 },
      { name: "Bite my lip", tokens: 30 },
      { name: "Playful hip sway", tokens: 45 },
      { name: "Adjust my top", tokens: 55 },
      { name: "Thirty-second dance", tokens: 75 },
      { name: "Turn around and pose", tokens: 85 },
      { name: "Show my thighs", tokens: 95 },
      { name: "Change into lingerie", tokens: 120 },
      { name: "Topless", tokens: 200 },
      { name: "Choose my next pose", tokens: 250 },
      { name: "Nude pose of your choice", tokens: 300 },
      { name: "Shower show, five minutes", tokens: 500 },
    ],
    kink: [
      { name: "Say hello", tokens: 5 },
      { name: "Call you a pet name", tokens: 15 },
      { name: "Collar on", tokens: 50 },
      { name: "Leash on", tokens: 75 },
      { name: "Blindfold on", tokens: 100 },
      { name: "Soft wrist restraint", tokens: 150 },
      { name: "Spanking, per ten strokes", tokens: 175 },
      { name: "Foot worship, two minutes", tokens: 200 },
      { name: "A set of verbal instructions", tokens: 250 },
      { name: "Roleplay scene, five minutes", tokens: 400 },
      { name: "Custom scene outline", tokens: 500 },
      { name: "Roleplay scene, ten minutes", tokens: 700 },
      { name: "Full scene, fifteen minutes", tokens: 1000 },
    ],
  };

  function initTipBuilder() {
    var root = doc.querySelector("[data-tip-builder]");
    if (!root) return;

    var listEl = root.querySelector("[data-tip-list]");
    var templateEl = root.querySelector("[data-tip-template]");
    var addForm = root.querySelector("[data-tip-add]");
    var customName = root.querySelector("[data-tip-custom-name]");
    var customTokens = root.querySelector("[data-tip-custom-tokens]");
    var addError = root.querySelector("[data-tip-add-error]");
    var totalTokensEl = root.querySelector("[data-tip-total-tokens]");
    var totalUsdEl = root.querySelector("[data-tip-total-usd]");
    var countEl = root.querySelector("[data-tip-count]");
    var limitEl = root.querySelector("[data-tip-limit]");
    var previewEl = root.querySelector("[data-tip-preview]");
    var statusEl = root.querySelector("[data-tip-status]");
    var copyTextBtn = root.querySelector("[data-tip-copy-text]");
    var copyCsvBtn = root.querySelector("[data-tip-copy-csv]");
    var printBtn = root.querySelector("[data-tip-print]");
    var happyEl = root.querySelector("[data-tip-happy]");
    var announce = createAnnouncer(root);
    var totalRegion = totalTokensEl.closest(".tool-out");

    var items = [];
    var nextId = 1;

    function make(tag, className) {
      var node = doc.createElement(tag);
      if (className) node.className = className;
      return node;
    }

    function findItem(id) {
      for (var i = 0; i < items.length; i++) {
        if (String(items[i].id) === String(id)) return items[i];
      }
      return null;
    }

    function displayName(item) {
      var name = item.name.trim();
      return name || "Untitled item";
    }

    function includedItems() {
      return items.filter(function (item) {
        return item.included;
      });
    }

    function totalTokens() {
      return includedItems().reduce(function (sum, item) {
        return sum + (Number(item.tokens) || 0);
      }, 0);
    }

    function menuText() {
      var rows = includedItems().map(function (item) {
        return (
          displayName(item) +
          " - " +
          count(item.tokens) +
          (item.tokens === 1 ? " token" : " tokens")
        );
      });
      if (!rows.length) return "No items selected.";
      return "Tip Menu\n\n" + rows.join("\n");
    }

    function csvEscape(value) {
      return '"' + String(value).replace(/"/g, '""') + '"';
    }

    function menuCsv() {
      var lines = ["activity,tokens,usd"];
      includedItems().forEach(function (item) {
        lines.push(
          csvEscape(displayName(item)) +
            "," +
            String(item.tokens) +
            "," +
            (item.tokens * TOKEN_USD).toFixed(2)
        );
      });
      return lines.join("\r\n");
    }

    function renderList() {
      listEl.textContent = "";

      items.forEach(function (item, index) {
        var row = make("li", "tip-row");
        row.setAttribute("data-tip-id", String(item.id));
        if (!item.included) row.classList.add("is-off");

        var pickWrap = make("div", "tip-row__pick");
        var checkbox = make("input");
        checkbox.type = "checkbox";
        checkbox.checked = item.included;
        checkbox.id = "tip-item-" + item.id + "-include";
        checkbox.setAttribute("data-tip-include", "");
        var pickLabel = make("label", "sr-only");
        pickLabel.setAttribute("for", checkbox.id);
        pickLabel.textContent =
          "Include " + displayName(item) + " in the menu, only if you are happy to perform it";
        checkbox.setAttribute("aria-describedby", "tip-list-guidance");
        pickWrap.appendChild(checkbox);
        pickWrap.appendChild(pickLabel);

        var nameWrap = make("div", "tip-row__field");
        var nameLabel = make("label", "sr-only");
        nameLabel.setAttribute("for", "tip-item-" + item.id + "-name");
        nameLabel.textContent = "Activity name for item " + (index + 1);
        var nameInput = make("input");
        nameInput.type = "text";
        nameInput.id = "tip-item-" + item.id + "-name";
        nameInput.maxLength = 80;
        nameInput.autocomplete = "off";
        nameInput.value = item.name;
        nameInput.setAttribute("data-tip-name", "");
        nameWrap.appendChild(nameLabel);
        nameWrap.appendChild(nameInput);

        var tokensWrap = make("div", "tip-row__tokens");
        var tokensLabel = make("label", "sr-only");
        tokensLabel.setAttribute("for", "tip-item-" + item.id + "-tokens");
        tokensLabel.textContent = "Tokens for " + displayName(item);
        var tokensInput = make("input");
        tokensInput.type = "number";
        tokensInput.id = "tip-item-" + item.id + "-tokens";
        tokensInput.min = "0";
        tokensInput.step = "1";
        tokensInput.inputMode = "numeric";
        tokensInput.value = String(item.tokens);
        tokensInput.setAttribute("data-tip-price", "");
        tokensWrap.appendChild(tokensLabel);
        tokensWrap.appendChild(tokensInput);

        var remove = make("button", "tip-row__remove");
        remove.type = "button";
        remove.setAttribute("data-tip-remove", "");
        remove.setAttribute("aria-label", "Remove " + displayName(item));
        remove.textContent = "\u00d7";

        row.appendChild(pickWrap);
        row.appendChild(nameWrap);
        row.appendChild(tokensWrap);
        row.appendChild(remove);
        listEl.appendChild(row);
      });
    }

    function renderTotals() {
      var included = includedItems();
      var tokens = totalTokens();
      var value = tokens * TOKEN_USD;

      setText(totalTokensEl, count(tokens) + (tokens === 1 ? " token" : " tokens"));
      setText(totalUsdEl, usd(value));
      setText(countEl, included.length + " of " + items.length + " items included.");
      setText(previewEl, menuText());

      if (included.length > 50) {
        setText(
          limitEl,
          "You have " +
            included.length +
            " items, over the 50-activity figure in the Tip Menu help article. Trim the list before you paste it into Stripchat."
        );
        limitEl.hidden = false;
      } else if (included.length > 30) {
        setText(
          limitEl,
          "You have " +
            included.length +
            " items. The Tip Menu help article says up to 50 custom activities, while the Broadcasting overview page says up to 30. Check the counter in My Show Controls before you build a menu longer than 30."
        );
        limitEl.hidden = false;
      } else {
        setText(limitEl, "");
        limitEl.hidden = true;
      }
    }

    function loadTemplate(key) {
      var source = TIP_TEMPLATES[key] || [];
      items = source.map(function (item) {
        return { id: nextId++, name: item.name, tokens: item.tokens, included: true };
      });
      resetHappy();
      renderList();
      renderTotals();
    }

    function setStatus(message) {
      if (statusEl) statusEl.textContent = message;
    }

    /* The confirmation box is a speed bump, not a gate on the data: nothing about
       it is stored, and it clears whenever the list of items changes. */
    function happyConfirmed() {
      return !happyEl || happyEl.checked;
    }

    function resetHappy() {
      if (happyEl) happyEl.checked = false;
    }

    function requireHappy() {
      if (happyConfirmed()) return true;
      setStatus(
        "Tick the box to confirm every item on this menu is something you are happy to perform, then try again."
      );
      if (happyEl) happyEl.focus();
      return false;
    }

    function copyValue(text, successMessage) {
      function done() {
        setStatus(successMessage);
      }

      function fallback() {
        var area = doc.createElement("textarea");
        area.value = text;
        area.setAttribute("aria-hidden", "true");
        area.tabIndex = -1;
        doc.body.appendChild(area);
        area.select();

        var copied;
        try {
          copied = doc.execCommand("copy");
        } catch (e) {
          copied = false;
        }
        doc.body.removeChild(area);

        if (copied) {
          done();
        } else {
          setStatus("Could not copy automatically. Select the menu text preview and copy it.");
        }
      }

      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(done, fallback);
      } else {
        fallback();
      }
    }

    /* list interactions, delegated so re-rendering does not rebind rows */

    listEl.addEventListener("input", function (event) {
      var target = event.target;
      var row = target.closest("[data-tip-id]");
      if (!row) return;
      var item = findItem(row.getAttribute("data-tip-id"));
      if (!item) return;

      if (target.hasAttribute("data-tip-name")) {
        item.name = target.value;
        var remove = row.querySelector("[data-tip-remove]");
        if (remove) remove.setAttribute("aria-label", "Remove " + displayName(item));
        renderTotals();
        announce(totalRegion);
      } else if (target.hasAttribute("data-tip-price")) {
        item.tokens = Math.max(0, Math.round(num(target.value) || 0));
        renderTotals();
        announce(totalRegion);
      }
    });

    listEl.addEventListener("change", function (event) {
      var target = event.target;
      var row = target.closest("[data-tip-id]");
      if (!row) return;
      var item = findItem(row.getAttribute("data-tip-id"));
      if (!item) return;

      if (target.hasAttribute("data-tip-include")) {
        item.included = target.checked;
        row.classList.toggle("is-off", !item.included);
        resetHappy();
        renderTotals();
        announce(totalRegion, true);
      } else if (target.hasAttribute("data-tip-price")) {
        item.tokens = Math.max(0, Math.round(num(target.value) || 0));
        target.value = String(item.tokens);
        renderTotals();
        announce(totalRegion, true);
      }
    });

    listEl.addEventListener("click", function (event) {
      var button = event.target.closest("[data-tip-remove]");
      if (!button) return;
      var row = button.closest("[data-tip-id]");
      if (!row) return;

      var id = row.getAttribute("data-tip-id");
      var index = -1;
      items.forEach(function (item, i) {
        if (String(item.id) === String(id)) index = i;
      });
      if (index < 0) return;

      items.splice(index, 1);
      resetHappy();
      renderList();
      renderTotals();

      var buttons = listEl.querySelectorAll("[data-tip-remove]");
      if (buttons.length) {
        buttons[Math.min(index, buttons.length - 1)].focus();
      } else {
        templateEl.focus();
      }
    });

    templateEl.addEventListener("change", function () {
      loadTemplate(templateEl.value);
      setText(addError, "");
      setStatus(
        items.length ? "Template loaded: " + items.length + " items." : "Blank menu loaded."
      );
    });

    addForm.addEventListener("submit", function (event) {
      event.preventDefault();

      var name = customName.value.trim();
      var rawTokens = num(customTokens.value);

      if (!name) {
        setText(addError, "Give the item an activity name.");
        customName.focus();
        return;
      }

      if (isNaN(rawTokens) || rawTokens < 1 || Math.floor(rawTokens) !== rawTokens) {
        setText(addError, "Enter a whole number of tokens greater than 0.");
        customTokens.focus();
        return;
      }

      setText(addError, "");
      items.push({ id: nextId++, name: name, tokens: rawTokens, included: true });
      customName.value = "";
      resetHappy();
      renderList();
      renderTotals();
      customName.focus();
      setStatus("Added " + name + ".");
    });

    copyTextBtn.addEventListener("click", function () {
      if (!includedItems().length) {
        setStatus("No items are included yet. Tick an item first.");
        return;
      }
      if (!requireHappy()) return;
      copyValue(menuText(), "Menu text copied.");
    });

    copyCsvBtn.addEventListener("click", function () {
      if (!includedItems().length) {
        setStatus("No items are included yet. Tick an item first.");
        return;
      }
      if (!requireHappy()) return;
      copyValue(menuCsv(), "CSV copied.");
    });

    printBtn.addEventListener("click", function () {
      if (!requireHappy()) return;
      if (typeof window.print === "function") window.print();
    });

    loadTemplate(templateEl.value);
  }

  /* ── start ─────────────────────────────────────────────── */

  initTokenCalc();
  initNetCalc();
  initTipBuilder();
})();

# CSS Units Guide: `rem`, `em`, and `px`

Use **`rem` as your default** for typography and general layout spacing, switch to **`em`** when spacing should scale directly with a specific component's text size, and reserve **`px`** for fine, fixed visual lines like borders.

**In this codebase:** use `rem` for type, layout spacing and breakpoints; `em` only for button/badge/pill padding and text-relative prose rhythm; `px` only for borders, shadows and hairlines. Never set `font-size` in `px` or `em`; use `rem` (or `clamp()` with `rem` bounds).

## Core Rules

* **`rem` (Root EM):** Relative to the `font-size` of the root `<html>` element (usually `16px` by default). Best for typography, margins, padding, and global layout spacing because it stays consistent and respects user browser accessibility settings.
* **`em`:** Relative to the **parent** element's `font-size` when used on `font-size`, and relative to **the element's own** `font-size` when used on properties like `padding` or `margin`. Best for button or card padding/icons that should scale alongside that specific component's text size. *(Note: Nested `em` font sizes compound, so avoid them for general typography.)*
* **`px` (Pixels):** A fixed CSS length unit that ignores default browser font-size preferences. Best for hairline borders (`1px`, `2px`), box shadows, and small fixed visual accents.

---

## Quick Cheat Sheet

| CSS Property | Best Unit | Why |
| :--- | :--- | :--- |
| **`font-size`** | **`rem`** | Scales predictably across the whole page and respects user browser accessibility settings without compounding. |
| **`margin`** (layout/sections) | **`rem`** | Keeps vertical rhythm and page spacing consistent regardless of local text size changes. |
| **`padding`** (layout/containers) | **`rem`** | Ensures uniform breathing room across cards, modals, and sections. |
| **`padding`** (buttons, badges, pills) | **`em`** | Lets you create "Small", "Medium", and "Large" variants just by changing the element's `font-size`—the padding scales automatically. |
| **`gap`** (Flexbox & Grid) | **`rem`** | Maintains clean, consistent alignment across grid items even if one item has larger text. |
| **`border` / `outline`** | **`px`** | Keeps borders crisp (`1px` or `2px`) so they don't become overly thick or blurry when users zoom text. |
| **`box-shadow`** | **`px`** | Keeps elevation effects subtle and sharp rather than oversized at larger font settings. |
| **`border-radius`** | **`px`** or **`rem`** | Use `px` for sharp, fixed corners (`4px`, `8px`) or `rem` if you want corners to soften proportionally with larger text. |
| **`width` / `max-width`** | **`rem`** (or `%`, `ch`) | Using `rem` (or `ch` for text blocks) ensures containers expand to fit larger text without awkward wrapping. |
| **Media Queries** | **`rem`** | Triggers responsive breakpoints based on user zoom/font size rather than just screen pixels, preventing layout breaks for users with large text. |

---

## Practical Example: A Button Component

Combining all three units in a single component shows how they work together:

```css
.button {
  font-size: 1rem;          /* Respects user's root font size */
  padding: 0.5em 1.25em;    /* Scales automatically if font-size changes */
  margin-bottom: 1.5rem;    /* Consistent spacing from elements below */
  border: 1px solid #333;   /* Stays a crisp 1px line at any size */
  border-radius: 6px;       /* Keeps a clean, consistent corner curve */
}

/* Just changing font-size automatically scales the padding too */
.button--large {
  font-size: 1.25rem;
}
```

# OpenDesign Anti-AI-Slop Standard

Concrete, checkable rules that distinguish "designed by a human who has shipped product" from "default LLM output."

---

## The Seven Cardinal Sins (P0 - Must Fix)

1. **Default Tailwind Indigo as Accent:**
   - Blocked hex values: `#6366f1`, `#4f46e5`, `#4338ca`, `#3730a3`, `#8b5cf6`, `#7c3aed`, `#a855f7`.
   - The active `DESIGN.md` provides `--accent`; use it. Indigo is the textbook AI tell.

2. **Two-Stop "Trust" Gradients on the Hero:**
   - Purple-blue, blue-cyan, indigo-pink.
   - A flat, intentional surface + bold typography beats generic gradients every time.

3. **Emoji as Feature Icons:**
   - Never use `🚀`, `✨`, `💡`, `🔥`, `⚡`, `🎯` inside `<h*>`, `<button>`, `<li>`, or `class*="icon"`.
   - Use 1.6 - 1.8px-stroke monoline SVG icons with `currentColor`.

4. **Sans-Serif on Display Text when Seed Binds a Serif:**
   - `<h1>` and `<h2>` must use `var(--font-display)`, not a hardcoded fallback like Inter or `system-ui`.

5. **Rounded Card with a Colored Left-Border Accent:**
   - The canonical "AI dashboard tile" shape. Drop either the border-radius or the left border.

6. **Invented Metrics:**
   - "10x faster", "99.9% uptime", "3x more productive".
   - Either pull from a real source or use an explicit, labeled placeholder.

7. **Filler Copy:**
   - `Lorem ipsum`, `Feature one / two / three`, `Placeholder text`, `Sample content`.
   - Solve empty sections with composition, not by inventing meaningless words.

---

## Soft Tells (P1 - Should Fix)

- **Standard "Hero → Features → Pricing → FAQ → CTA" sequence with zero variation:** Introduce at least one unconventional section (e.g. full-bleed testimonial quote wall, side-by-side comparison against the status quo, interactive mini-demo).
- **External Placeholder Image CDNs (`unsplash.com`, `placehold.co`, `picsum.photos`):** Fragile and obvious. Use styled CSS shape placeholders with `.ph-img`.
- **More than 12 raw hex values outside `:root`:** Indicates tokens were not honored.
- **`var(--accent)` used more than 2-3 times per viewport:** Overuse dilutes brand hierarchy. Accent should be reserved for the primary action.

---

## Polish Tells (P2 - Nice to Fix)

- **Decorative blob / wave SVG backgrounds:** Meaningless geometry. Replace with purposeful layout structure.
- **Perfect symmetric layout with no visual tension:** Alternating density (one compact section, followed by a breathing section) reads as intentional and human.

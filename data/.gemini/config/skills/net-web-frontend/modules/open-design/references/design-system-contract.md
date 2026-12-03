# OpenDesign DESIGN.md Contract & Token Specification

In OpenDesign, the `DESIGN.md` file is the **brand contract** between product requirements and code output.

---

## 1. Structure of a Canonical DESIGN.md

```markdown
# [Brand / Product Name] Design System

## 1. Aesthetic Direction
- Personality: [e.g. Minimalist Swiss, Warm Editorial, Technical Darkroom]
- Mood: [e.g. Precision, Calm, High-performance]
- Density: [Compact / Balanced / Spacious]

## 2. Color Palette & Tokens
- `--bg-primary`: Main background
- `--bg-secondary`: Card, panel, and surface background
- `--text-primary`: High-contrast headings and body
- `--text-muted`: Captions, timestamps, secondary copy
- `--accent`: Brand call-to-action color (max 2 per screen)
- `--border`: Subtle structural lines
- `--ring`: Accessible focus indicator

## 3. Typography Hierarchy
- Display / Headings: Font family, letter-spacing, line-height
- Body: Font family, scale (14px/16px)
- Monospace / Data: Metrics, code, timestamps

## 4. Components & Elevation
- Radii: Sharp (0px), Subtle (4px-6px), Rounded (12px), Pill (9999px)
- Shadows: Multi-layer ambient shadows instead of harsh solid dropshadows
- Borders: 1px subtle borders (`rgba(255, 255, 255, 0.08)` on dark, `rgba(0, 0, 0, 0.08)` on light)

## 5. Interaction & Motion Rules
- Hover transitions: 150ms-200ms cubic-bezier(0.16, 1, 0.3, 1)
- Active press: 2px scale/translate feedback
- Motion respect: Strictly honor `prefers-reduced-motion`
```

---

## 2. Token Binding in CSS

Every OpenDesign element consumes variables declared in `:root`:

```css
:root {
  --bg-primary: #0a0a0c;
  --bg-secondary: #141418;
  --text-primary: #f4f4f6;
  --text-muted: #8b8b99;
  --accent: #2563eb;
  --border: rgba(255, 255, 255, 0.08);
  --radius-sm: 6px;
  --radius-md: 10px;
  --font-display: 'Inter', -apple-system, sans-serif;
}
```

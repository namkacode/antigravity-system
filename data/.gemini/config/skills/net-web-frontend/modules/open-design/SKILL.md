---
name: open-design
description: "OpenDesign collaborative design agent skill. Builds production-grade, human-crafted UI prototypes, dashboards, presentations (decks), motion graphics (HyperFrames), and design systems following the Anti-AI-Slop standard, DESIGN.md contracts, and tokens.css. Use when designing landing pages, UI prototypes, presentations, dashboards, or when asked to design like Stripe, Linear, Apple, or apply OpenDesign principles."
risk: safe
source: nexu-io/open-design
date_added: "2026-10-18"
---

# OpenDesign — Collaborative AI Design Agent Skill

OpenDesign turns your coding agent into a brand-grade, human-level designer. It enforces strict **Anti-AI-Slop** rules, binds designs to canonical `DESIGN.md` contracts, and builds prototypes, dashboards, decks, and motion graphics.

---

## 1. The OpenDesign Workflow

```
[ Brief ] ──► [ Direction & Brand ] ──► [ DESIGN.md & tokens.css ] ──► [ Artifact Composer ] ──► [ Handoff ]
```

1. **Understand the Brief:** Identify the target audience, product type, and key user actions.
2. **Lock Brand Direction (`DESIGN.md`):**
   - If an existing brand exists: Extract or adopt its `DESIGN.md` (e.g. Stripe, Linear, Apple, GitHub, Vercel).
   - If no brand exists: Choose an intentional aesthetic (Editorial, Minimal Swiss, Cyber-Terminal, Warm Brutalist, Modern SaaS).
3. **Bind Tokens & Craft Rules:** Always read from `--ux-*` or brand tokens. Never hardcode random hex values.
4. **Enforce the Anti-AI-Slop Standards:** Block the 7 cardinal sins (no default `#6366f1` indigo, no emoji icons, no generic purple gradients, no filler copy).
5. **Compose & Render Artifacts:**
   - Single-file self-contained HTML/CSS/JS with inline assets.
   - For components: Port directly into React/Next/Vue/Tailwind with real copy.

---

## 2. The Seven Cardinal Sins of AI Design (Must-Block at P0)

Never generate deliverables containing any of these 7 AI clichés:

1. **Default Tailwind Indigo as Accent:** Never default to `#6366f1`, `#4f46e5`, `#7c3aed`, or `#8b5cf6`. Always use an intentional `--accent` from `DESIGN.md`.
2. **Two-Stop "Trust" Gradients on Heroes:** No lazy purple-to-blue or blue-to-cyan hero gradients. A flat, deep surface with intentional typography beats gradients every time.
3. **Emoji as Feature Icons:** Never put `🚀`, `✨`, `💡`, `🔥`, `⚡` inside headings, buttons, or feature cards. Always use clean, monoline SVGs (1.6px - 1.8px stroke, `currentColor`).
4. **Sans-Serif on Display when Serif is Bound:** Respect typography hierarchy (`var(--font-display)` for H1/H2).
5. **Rounded Card with Colored Left-Border:** Avoid the generic "AI dashboard card" shape (rounded rectangle + thick left border). Pick a clean border or subtle shadow instead.
6. **Invented Metrics:** Never invent fake stats like "10x faster", "99.9% uptime", "3x more productive" without real data. Use labeled placeholders or real domain figures.
7. **Filler Copy:** Never use *Lorem Ipsum*, *Feature 1/2/3*, or *Sample content*. Write short, razor-sharp, product-specific copy.

---

## 3. The 80/20 Rule: Adding "Soul" to Design

Aim for **80% proven patterns + 20% distinctive choice**:
- **One Bold Visual Move:** A memorable typography pairing, an unexpected proportion, or high-contrast negative space.
- **Microcopy with Voice:** A button that says *"Start tracking orders"* beats *"Get started"*.
- **Tactile Micro-interactions:** Buttons that press 2px, cards that tilt with lighting, subtle counters that roll up smoothly.
- **Domain-Specific Details:** Keyboard shortcut badges (`⌘K`), precise status tags, and authentic workflows.

---

## 4. OpenDesign Deliverable Catalogs

### A. Prototypes (Web / Mobile / Desktop)
- **`saas-landing`:** Full SaaS landing page (Hero, real feature showcase, pricing toggle, social proof, FAQ, CTA).
- **`mobile-app`:** Three-screen mobile flow inside an iPhone 15 Pro / Pixel frame.
- **`dashboard`:** Live analytics workspace with sidebar, KPI cards, and data tables.

### B. Decks & Presentations
- **`guizang-ppt`:** Magazine-style horizontal slide deck with WebGL/clean hero layouts.
- **`html-ppt`:** 15 modular deck themes exportable to PDF, PPTX, HTML, or Markdown.

### C. Motion Graphics & Video (HyperFrames)
- Agent-native motion graphics rendered with HTML + CSS + GSAP and exported to frame-exact MP4 (9:16 for Reels/Shorts/TikTok, 16:9 for YouTube).

---

## 5. Connecting with OpenDesign Desktop App (MCP Integration)

If the OpenDesign desktop application is installed, connect Antigravity via:
```bash
od mcp install antigravity
```
* MCP Endpoint: `http://127.0.0.1:7456`
* Provides real-time project file reading, preview streaming, and direct canvas synchronization.

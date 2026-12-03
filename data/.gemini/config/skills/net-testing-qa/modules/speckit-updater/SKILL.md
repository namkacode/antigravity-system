---
name: speckit-updater
description: Update SpecKit templates and configurations safely.
risk: safe
source: community
date_added: "2026-02-27"
---

# SpecKit Updater & Template Sync

This skill helps projects maintain and update their GitHub Spec Kit templates and configurations (`.specify/`) safely without overwriting custom project rules.

## Recommended Usage

To update or initialize SpecKit templates in the current project:

1. **Verify or Initialize `.specify/` Directory:**
   Check if the project has `.specify/memory/constitution.md` and `.specify/specs/`.
   If missing, refer to the `spec-kit` skill (`C:\Users\test123\.gemini\config\skills\spec-kit\SKILL.md`) to bootstrap the directory structure.

2. **Run Official CLI (if installed via uv):**
   ```powershell
   specify update
   ```

3. **Preserve Customizations:**
   Always review changes before overwriting project-specific constitution files or custom task workflows.

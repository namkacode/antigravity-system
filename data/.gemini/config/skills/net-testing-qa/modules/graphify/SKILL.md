---
name: graphify
description: "Turn any codebase, docs, SQL schemas, configs, and PDFs into a queryable local knowledge graph using tree-sitter AST parsing and GraphRAG (graph.html, graph.json, GRAPH_REPORT.md). Use for codebase architecture questions, tracing call/import/inheritance paths, finding god nodes, or querying existing graphify-out/ graphs instead of blind grepping."
license: Apache-2.0
source: "https://github.com/Graphify-Labs/graphify"
date_added: "2026-11-29"
---

# Graphify — Local Tree-sitter Knowledge Graph & GraphRAG Skill

Turn any folder of code, docs, SQL schemas, configs, PDFs, or media into a persistent, navigable knowledge graph (`graphify-out/graph.html`, `graphify-out/graph.json`, `graphify-out/GRAPH_REPORT.md`) with community detection, god-node discovery, and transparent `EXTRACTED` vs `INFERRED` edge provenance.

## Local Runtime (Pre-Installed)

- **CLI executables:** `graphify` and `graphify-mcp` (installed via `uv tool install graphifyy`, 24+ tree-sitter language parsers including C#, TypeScript, JavaScript, Python, PowerShell, Go, Rust, Java, C++, PHP).
- **Zero vector store / zero cloud login required** for local AST code graphs.

## Quick Commands (Verified CLI)

```bash
graphify --help                          # inspect all CLI subcommands
graphify update <path>                   # local tree-sitter AST extraction & graph rebuild (no LLM needed)
graphify path "<nodeA>" "<nodeB>"        # shortest path between two nodes in graphify-out/graph.json
graphify explain "<node>"                # plain-language explanation of a node & its neighbors
graphify section "<heading>"             # extract a Markdown section from indexed docs
graphify watch <path>                    # watch folder and rebuild graph on code changes
graphify export svg|wiki|obsidian        # export graph to SVG, wiki, Obsidian, GraphML, or Neo4j
```

When a repository already contains `graphify-out/graph.json`, query the graph first before blind file grepping (see `references/query.md`).

## Companion Reference Guides (`references/`)

- `references/detailed-guide.md` — Full verbatim upstream Graphify protocol (`824` lines):
  - **Usage** (lines 10–45)
  - **What graphify is for** (lines 46–53)
  - **What You Must Do When Invoked** (lines 54–756)
  - **Interpreter guard for subcommands** (lines 757–774)
  - **For --update and --cluster-only** (lines 775–780)
  - **For /graphify query** (lines 781–792)
  - **For /graphify add and --watch** (lines 793–798)
  - **For the commit hook and native CLAUDE.md integration** (lines 799–804)
  - **Graphify Cloud (hosted)** (lines 805–817)
  - **Honesty Rules** (lines 818–824)
- `references/extraction-spec.md` — AST & semantic extraction schema and `EXTRACTED` vs `INFERRED` edge rules
- `references/query.md` — Querying existing `graphify-out/graph.json` graphs
- `references/update.md` — Incremental `--update` and `--cluster-only` rebuilds
- `references/exports.md` — HTML, SVG, Obsidian, Wiki, GraphML, Neo4j, FalkorDB exports
- `references/add-watch.md` — Adding URLs and `--watch` daemon workflow
- `references/github-and-merge.md` — Cloning repos and multi-repo `merge-graphs`
- `references/hooks.md` — Git hooks & platform integration
- `references/transcribe.md` — Audio/video ingestion notes

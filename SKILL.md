# Codex Necromancer

*Resurrect deleted code, architectural decisions, and development intent by analyzing git history as a 4D timeline.*

Perfect for legacy code maintainers, post-mortems, and security researchers who need to understand *why* code was written.

## Features

✅ **Deleted Code Recovery** — Restore any deleted code with context
✅ **Decision Timeline** — When was error handling added? Performance optimization?
✅ **Intent Inference** — NLP on commit messages to classify changes
✅ **Architecture Evolution** — Track structural changes over time
✅ **Refactoring Detection** — Distinguish refactors from bug fixes
✅ **Co-authorship Analysis** — Who decided what, who reviewed
✅ **Interactive Timeline** — Click any date, see full codebase snapshot
✅ **Narrative Export** — Generate human-readable "why this module evolved"

## Quick Start

```bash
codex timeline [--repo /path/to/repo]
codex recover --commit abc123def456
codex narrative src/core.py
codex refactoring-timeline
```

## Tech Stack

- **tree-sitter** — Language-agnostic AST parsing
- **git-sizer** — Repository history analysis
- **spaCy** — NLP on commit messages
- **Pygments** — Syntax highlighting
- **D3.js / Plotly** — Interactive timeline visualization

## Example Output

```
CORE.PY EVOLUTION TIMELINE

2018-Q2: Initial creation (50 lines)
  commit: Initial module structure
  author: alice

2019-Q1: Error handling added (120 lines)
  commits: 3 commits adding try/catch, logging
  reason: "Better error reporting" (NLP detected: error handling)
  author: bob, alice (reviewed)

2020-Q3: Major refactor (180 lines) 
  commits: 8 commits restructuring codebase
  reason: "Prepare for async" (NLP detected: architectural preparation)
  author: charlie
  note: No feature changes, pure refactoring

2021-Q4: Performance optimization (170 lines)
  commits: 2 commits with caching, lazy loading
  reason: "O(n²) → O(n) optimization" 
  author: diana
  metrics: Speed improvement ~40%

2022-Q2: Deprecated functions removed (140 lines)
  commits: Cleanup, removed support for v1 API
  reason: "Sunset legacy API" (NLP detected: deprecation)

Current: 140 lines, 5 functions
```

## License

MIT

---

**Version:** 1.0.0

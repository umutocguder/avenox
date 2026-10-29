<!-- Created by 11Hopem -->
<!-- Copyright (c) 2026 11Hopem. All rights reserved. -->
<!-- Licensed under 11Hopem Proprietary License. -->

# Avenox Video Radar & AI Engineering Lab - Agent Guidelines

## 1. Project Overview & Mission
- **Project Name:** Avenox (`avenox`)
- **Repository:** `umutocguder/avenox` (Private)
- **Local Directory:** `/Users/umut/mycodespaces/avenox`
- **Owner / Author:** 11Hopem (`Umut Öçgüder <umutocgdr@gmail.com>`)
- **Brand Website:** [11Hopem](https://11hopem.com)
- **IDE Project ID:** `c169c8d2-a090-4ba9-8dac-24f101afd559`
- **Target Channel:** [Avenox AI YouTube (@Avenoxai)](https://www.youtube.com/@Avenoxai)

Avenox is a dedicated research laboratory and automated educational radar engineered to catalog, index, transcribe, and synthesize architectural insights, terminal agent setups, and Second Brain patterns from every video published by Avenox AI.

---

## 2. Architecture & File Structure
```
/Users/umut/mycodespaces/avenox/
├── AGENTS.md                  # System specification & agent rules (This file)
├── CLAUDE.md                  # Claude Code agent pointer (@AGENTS.md)
├── WORKLOG.md                 # AI Handoff Ready development ledger
├── README.md                  # Comprehensive project showcase & syllabus
├── SYLLABUS.md                # Categorized breakdown of all 80 videos
├── .gitignore                 # VCS hygiene
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # Automated CI pipeline
├── assets/
│   └── images/
│       ├── logo.svg           # High-aesthetic vector logo
│       └── favicon.svg        # Optimized favicon
├── src/
│   ├── __init__.py
│   └── radar.py               # Video catalog manager, filter, and study exporter
├── tests/
│   └── test_radar.py          # Automated unit tests (100% passing)
├── scripts/                   # Auxiliary scraping & ingestion scripts
└── data/
    └── videos.json            # 80 indexed videos with metadata & watch status
```

---

## 3. Mandatory Development Rules

### 3.1 Strict English Standard in Code & Artifacts (Rule 3)
- Source code, class and function names, comments, docstrings, commit messages, and test descriptions MUST be 100% English.
- Chat discussions with Umut are conducted strictly in Turkish.

### 3.2 Confidentiality & Company Isolation (Rule 1)
- Strict zero-interaction boundary with `/Users/umut/intetra/*`.
- All code resides solely in `~/mycodespaces/avenox`.

### 3.3 Automated Testing & Zero Untested Code (Rule 8)
- Every feature or modification to `src/` must have automated tests in `tests/`.
- All tests must pass before commits (`python3 -m unittest discover -s tests -v`).

### 3.4 Attribution & Legal Standard (Rule 9)
- All code files must feature the standard `Created by 11Hopem` copyright banner.
- All attribution links must point strictly to `https://11hopem.com`.
- The phrase 'Software Ltd. Şti.' is strictly prohibited.

---

## 4. CLI Commands

### View Learning Progress & Metrics
```bash
python3 -m src.radar metrics
```

### Search Video Catalog
```bash
python3 -m src.radar search "hermes"
python3 -m src.radar search "second brain"
```

### Export Markdown Syllabus
```bash
python3 -m src.radar export
```

### Run Unit Tests
```bash
python3 -m unittest discover -s tests -v
```

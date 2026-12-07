# research-narrative-studio v2.1.0

**Empirical Open-Peer-Review Route Distillation & Auditable Bilingual Framing Skill across Six Major Scientific Disciplines**  
**基于 `12,101` 篇六大学科公开同行评审结果语料蒸馏的科研创新叙事路由与十门禁确定性核验技能包**

---

## Overview / 项目简介

`research-narrative-studio` bridges completed empirical analyses and manuscript drafting. Extending the peer-review outcome distillation paradigm introduced for computer science by Microsoft `ResearchStudio-Idea` (`1,891` conference papers across `31` clusters) to **six major scientific discipline families**, `v2.1.0` distills **`10,210` newly harvested open peer-review papers and `26,278` verbatim referee reports** (`12,101` outcome-grounded papers in total) into **`196` tactical 5-step writing route cards** and **empirically measured 2-move referee anti-patterns ($n \ge 30,\ \Delta p \le -12\text{ pp}$)**.

| Discipline Family | Harvested Open-Review Papers | Verbatim Referee Reports | Positive (`TOP + HC + ACCEPT`) | Deficient / Rejected | Installed Tactical Cards | Flagged $\Delta p \le -12\text{ pp}$ Anti-Patterns |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`EcoEnv`** (Ecology, Biodiversity & Environment) | `1,950` | `4,618` | `1,549` | `401` | `30` (`ECO-C01..30`) | `4` |
| **`EarthHydro`** (Earth System, Hydrology, Climate & GIS) | `1,950` | `3,969` | `1,419` | `531` | `30` (`EHG-C01..30`) | `7` |
| **`EconPolicy`** (Economics, Causal Policy & Governance) | `1,950` | `6,027` | `1,302` | `648` | `30` (`ECN-C01..30`) | `4` |
| **`BioMed`** (Biomedicine, Clinical & Life Sciences) | `2,050` | `6,068` | `1,400` | `650` | `30` (`BMD-C01..30`) | `4` |
| **`PhysEng`** (Physics, Sensing, Instrumentation & Simulation) | `1,950` | `4,644` | `1,586` | `364` | `30` (`PHY-C01..30`) | `8` |
| **`CompAI`** (Machine Learning, Visualization & Cross-AI) | `360` (+ MS `1,891`) | `952` (+ MS corpus) | `247` (+ MS pos) | `113` (+ MS rej) | `46` (`CMP-C00..30`, `CMP-B01..15`) | `12` |

Every workflow enforces **SHA-256 evidence freezing**, **10 deterministic framing & anti-HARKing gates**, **sober mechanism-grounded titles** (forbidding sensational multiplier hype in headlines), and **strict human sovereignty (`selected_option = "DEFERRED_TO_HUMAN"`)**.

## Quickstart / 快速开始

Requires Python 3.10+ (pure standard library; zero third-party runtime dependencies).

```bash
# 1. Run the 38-test deterministic suite
python -B scripts/test_narrative_studio_cli.py

# 2. Freeze completed empirical receipts (SHA-256 byte lock)
python -B scripts/narrative_studio_cli.py lock-ledger --input-json raw_ledger.json --output fact_ledger.locked.json

# 3. Retrieve Top-K discipline-matched empirical 5-step routes & referee anti-patterns
python -B scripts/narrative_studio_cli.py recommend-routes --ledger-json fact_ledger.locked.json --top-k 4 --output recommended_routes.json

# 4. Validate 3–4 orthogonal Option A/B/C cards (bound to sub_pattern_id) & render bilingual gallery
python -B scripts/narrative_studio_cli.py validate-options --ledger-json fact_ledger.locked.json --options-json options.json --output report.json
python -B scripts/narrative_studio_cli.py render-cards --ledger-json fact_ledger.locked.json --options-json options.json --validation-json report.json --output FRAMING_OPTIONS_GALLERY.md

# 5. Lock explicit human choice (supports pure option or --title-from hybrid)
python -B scripts/narrative_studio_cli.py lock-choice --ledger-json fact_ledger.locked.json --options-json options.json --choice B --target-venue "Nature Ecology & Evolution" --output-json LOCKED_NARRATIVE_CONTRACT.json --output-md WRITING_HANDOFF_BRIEF.md
```

## Agent Skill Installation / 智能体全局技能安装

Copy this repository folder into `~/.gemini/config/skills/research-narrative-studio` or `~/.agents/skills/research-narrative-studio` (see [`SKILL.md`](SKILL.md)).

## License & Attribution

MIT License (`© 2026 Chenchen Wang`, ORCID `0009-0005-4884-3861`). Includes adapted CS cluster metadata from Microsoft `ResearchStudio-Idea` under MIT License (`references/disciplines/CompAI/Microsoft-LICENSE.txt`) and DOI-attributed empirical review statistics from CC-BY open peer-review venues.

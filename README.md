# ETHOS: The Permanent Storage-Compute Operational Matrix (`v1.1.0`)

**ETHOS (EBNF Tokenized Human-Centric Open-Source Scripting)** marries **Arweave v2.9+ (`ANS-104`)** permanent storage and **AO Mainnet / HyperBEAM** hyper-parallel compute with a zero-abstraction, native-voice Web3 script interface (`EBNF-IVM-2026`).

- **Genesis Creator:** Charles Fox (`ETHOS-FOUNDER / 0x00-GENESIS-FOX`) — Section 4.7
- **Hard Supply Cap:** `1,000,000,000 (1B)` `$ETHOS` (`10^-8` atomic micro-units; zero minting above cap)
- **Fixed Parity Peg:** `£0.01 = 1 $ETHOS` (`£1.00 = 100 $ETHOS`) via `EBNF-ERASER-2930` (`0.00%` spread)
- **Execution Stack Cap:** `<= 65,536 bytes (64 KB)` non-recursive containers (`EBNF-IVM-2026`)
- **Governance:** Self-terminating Founder veto at Phase II Genesis Compilation; 100% deterministic `ETHOS-CONCILIUM` math (`50/50` partition into `ETHOS-DISENFRANCHISE` & `ETHOS-HUMAGAIA`)
- **Live Portals:** [ethosdepot.com](https://ethosdepot.com) • [EthosMatrix.com](https://EthosMatrix.com) • `genesis.ethos`

---

## Repository Structure

| Directory | Contents |
| :--- | :--- |
| `core-charter/` | Master Charter, Permanent Storage-Compute Operational Matrix, Macro-Reserves Adjunct, Allocation Matrices, Convergence Briefing, Treasury Term Sheet, & 17 Operational Walkthroughs |
| `technical-specs/` | `EBNF-BRIDGE-2930`, `EBNF-HARDWARE-50Y`, `EBNF-LIT-101`, `EBNF-PRINT-2934`, `EBNF-VOICE-102`, `EBNF-SANDBOX-2026` Test Bed & Learning Centre, Field Ops Manual, & 161-Module Public Catalog |
| `runtime-and-tools/` | AO Mainnet Lua Kernel (`ethos_ivm_ao_kernel.lua`), HyperBEAM Device (`hyperbeam_ethos_device.erl`), `ANS-104` Permaweb Deployer, & Python Cohort Validators |
| `web-portal/` | Zero-dependency `ethosdepot.com` / `genesis.ethos` web app (`index.html`), 112-Cohort Directory JSON, & Interactive Test Bed Fixture/Challenge Pack |
| `cohorts-and-blueprints/` | Cohorts 1–112 Playbooks, Validated JSON/XML Feeds, 26 National Welfare Transition Blueprints, Student-Authored Templates, & Everyday User Whitepaper |
| `legal-and-outreach/` | Mutual NDAs (`ETHOS-NDA-2026-GENESIS`), Executive Summaries 1–3, Arweave Core Proposal Brief, & Stakeholder Outreach Emails |

---

## Quick Start

1. **Run Cohort & Container Self-Tests:**
   ```bash
   python3 runtime-and-tools/ethos_cohort_validator.py
   ```
2. **Batch Validate All 112 Cohorts from Markdown:**
   ```bash
   python3 runtime-and-tools/ethos_md_ingestor.py ./cohorts-and-blueprints/cohorts-playbooks ./ethos_exports
   ```
3. **Deploy Web Portal & Test Bed to Arweave (`ANS-104`):**
   ```bash
   cd runtime-and-tools && npm install
   ARWEAVE_JWK_PATH=./genesis_wallet.json node deploy_ethos_permaweb.js ../web-portal
   ```

## Confidentiality & IP Notice
All public-domain open-literacy specifications (`0xCOMMONS`) are licensed under **GNU GPLv3 with the Specialized Commercial Shell Exception** (`Section 3.1`), preserving `Charles Fox (0x00-GENESIS-FOX)` creator attribution (`Section 4.7`). Confidential uncompiled source implementations (`Master_EBNF_Scripts.docx`, Modules `01–161`) are released strictly upon execution of **`legal-and-outreach/ETHOS-NDA-2026-GENESIS.md`**.

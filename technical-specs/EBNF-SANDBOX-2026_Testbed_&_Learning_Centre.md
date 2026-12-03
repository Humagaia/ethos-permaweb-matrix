markdown
# TECHNICAL & CURRICULUM SPECIFICATION: EBNF-SANDBOX-2026
**Document ID:** `EBNF-SANDBOX-2026_Testbed_&_Learning_Centre.md`  
**Companion To:** `ETHOS: The Permanent Storage-Compute Operational Matrix` (Section 12.1.3, Section 12.1.4, Section 23.7, Section 23.8 & Section 24.2) & `ECTSC_Competency_Exam_&_Rubrics_EBNF-LIT-101.md`  
**Primary Modules:** `ETHOS-LIT (0xLIT / EBNF-LIT-101)` • `ETHOS-IVM (EBNF-IVM-2026)` • `ETHOS-VOICE (EBNF-VOICE-102)` • `ETHOS-BOARD (0xBOARD)` • `ETHOS-REPO (0xREPO)` • `ETHOS-PLAYSTORE (0xSTORE-0xCOMMONS)`  
**Target Cohorts:** New Onboarded Members (Cohorts 1–110), Age of Aquarius Vanguard (Cohort 111: 16+ Students, Universities & Adult Learners), Accredited Tutors (Cohort 23), and ECTSC Consultants & Institutional Architects (Cohort 112)  
**Access & Cost Policy:** 100% Free Public-Domain Study Manuals & Local Sandbox • Zero Gas Fees • Zero Permanent Storage Pollution  
**Genesis Creator:** Charles Fox (`ETHOS-FOUNDER / 0x00-GENESIS-FOX`)  

---

## 1. ARCHITECTURAL PURPOSE: ZERO-RISK SCRIPT CREATION & LEARNING

Everyday shopkeepers, tradespeople, students, adult learners, and enterprise consultants need a safe, interactive environment to build, test, and refine custom ETHOS scripts before committing immutable blocks onto the Arweave permaweb. `EBNF-SANDBOX-2026` establishes the **ETHOS Script Test Bed & Interactive Learning Centre**:

1. **Zero-Pollution Ephemeral Execution (`ao.dryrun` Isolation):** All practice scripts, voice compilations, and stress tests execute inside an ephemeral, isolated `<= 65,536-byte (64 KB)` WASM AO dry-run container (`ETHOS-IVM`). Zero test transactions, experimental drafts, or broken scripts are ever pinned to permanent Arweave storage until the creator passes all safety invariants and explicitly executes **Deploy Live**.
2. **Dual-Mode Accessibility (Un-Onboarded Preview vs. Onboarded Interactive Lab):**
   * *Un-Onboarded Open Access (Section 23.8.3):* Anyone worldwide can read, print, or listen (`ETHOS-VOICE`) to all Learning Centre guides and study syntax layouts for free without paying the `£1.00` activation fee.
   * *Onboarded Interactive Test Bed (Section 23.8.4):* Logged-in members (anchored via `ETHOS-IDENTITY` / `TASK-26`) unlock full interactive voice-to-script compilation (`EBNF-VOICE-102`), real-time visual flowcharting (`ETHOS-BOARD`), mock telemetry/surge simulators, and direct `EBNF-LIT-101-EXAM` certification submission.
3. **Offline Village & Classroom Mirroring (`ETHOS-RELAY`):** The entire Learning Centre curriculum, interactive test bed runtime, and synthetic fixture pack are cached locally on neighborhood and rural solar `ETHOS-RELAY` hubs (`0xINFRA-ACCESS`), enabling full hands-on training with zero external internet or satellite bandwidth cost.

---

## 2. FOUR-STAGE EPHEMERAL TEST BED PIPELINE

Every simulation run inside `EBNF-SANDBOX-2026` executes deterministically in four bounded stages:

| Stage | Subsystem | Deterministic Operation | Safety & Privacy Guarantee |
| :--- | :--- | :--- | :--- |
| **Stage 1: Voice, Flowchart, or Code Ingress** | `EBNF-VOICE-102` + `ETHOS-BOARD` + `ETHOS-TEXT` | Accepts natural spoken commands in any language/dialect, drag-and-drop visual flowchart blocks, or raw EBNF text (`[...] <...> ! ^ v`). | **Biometric Purge:** Raw voice audio is processed in local RAM and zeroed in `0 ms` post-parse. |
| **Stage 2: Real-Time 6-Invariant Pre-Linter** | `ETHOS-IVM` + `0xHUMAN-PRIME` + `TASK-26` | Continuously audits the draft container for non-recursive AST compliance, `<= 65,536-byte` stack budget, zero AI coercion bitmasks, zero raw PII, and intact `Section 4.7` attribution headers. | **Instant Plain-Language Diagnostics:** Explains any syntax, byte-overrun, or privacy error aloud in the user's native dialect. |
| **Stage 3: Simulated AO Dry-Run & Surge Injector** | `ao.dryrun` + `ETHOS-ORACLE` (Mock) + `ETHOS-ERASER` (Mock) | Executes the script against simulated `10,000 test $ETHOS` wallets (`£0.01` parity), mock hardware sensor pulses (`kWh`, `pH`, `Temp`), and a simulated `10,000-tx` congestion burst (`S = max(0, Vf - Ti)`). | **Zero Permaweb Bloat:** State mutations stay strictly in ephemeral test RAM; zero real funds or Arweave storage fees are spent. |
| **Stage 4: Promotion to `0xREPO` / `0xPLAYSTORE` or Exam** | `ETHOS-REPO` + `ETHOS-PLAYSTORE` + `EBNF-LIT-101-EXAM` | Once all 6 invariants pass (`100/100`), the user can either submit the script to `EBNF-LIT-101-EXAM` for ECTSC accreditation or sign and deploy it live to `0xREPO` and `0xPLAYSTORE`. | **Permanent Royalty Lock:** Fuses `0x00-GENESIS-FOX` + the creator's anchor key (`Section 4.7`) + optional `Tutor_ECTSC_Key` facilitator tag (`Section 12.1.4`). |

---

## 3. PROGRESSIVE FOUR-LAB LEARNING CENTRE CURRICULUM

Designed for self-paced mastery, accredited tutor workshops (`Cohort 23`), and `Cohort 111` classroom cohorts, the Learning Centre guides learners from zero technical background to institutional systems architecture:

### Lab 1: Voice-First Storefront & Community Voucher Builder (15 Minutes)
* **Target Audience:** New Members (`Cohorts 1–110`), `16+` Youth, Adult Learners (`Cohort 111`), and Local Shopkeepers (`Cohort 17`).
* **Input Method:** Native Voice Alone (`EBNF-VOICE-102`) + Visual Flowchart Mirror (`ETHOS-BOARD`).
* **Hands-On Objective:**
  1. Say: `"ETHOS, open the test bed."`
  2. Speak a 3-item neighborhood storefront (`EBNF-STORE-2929`) priced at `£0.01 = 1 $ETHOS` parity.
  3. Attach a `105%` community subsistence voucher acceptance tag (`ETHOS-VOUCHER`).
  4. Simulate a customer checkout and a `1:1` cash-out swap (`EBNF-ERASER-2930`) with `ETHOS-VOICE` spoken cash confirmation, plus an offline thermal receipt preview (`EBNF-PRINT-2934`).
* **Graduation Milestone:** Readies candidate for **Track 1 (`ECTSC-V1`)** certification.

### Lab 2: Service Bookings, Staged Escrow & Care/Inventory Automation (30 Minutes)
* **Target Audience:** Tradespeople (`Cohorts 37–60`), Freelancers (`ETHOS-GIG`), and Independent Tutors (`Cohort 23`).
* **Input Method:** Voice + Visual Flowchart Blocks (`ETHOS-BOARD`).
* **Hands-On Objective:**
  1. Combine `ETHOS-BOOK` time slots (`ETHOS-CHRONOS`) with a `30/70` or `40/40/20` `ETHOS-ESCROW` `=>` Catalyst Trigger container.
  2. Test a simulated job completion sign-off (`ETHOS-SIGN`) and verify instant `100%` worker payout (`ETHOS-ASSET-FLOW`).
  3. Test a simulated breach condition and watch `ETHOS-DISPUTE` resolve the escrow deterministically without human intervention.

### Lab 3: Legacy Spreadsheet/SQL Migration & Collision-Free Containers (60 Minutes)
* **Target Audience:** Bookkeepers (`Cohort 13`), IT/Admin Pivoters (`Cohorts 1–16`, `Cohort 25`), and SME Solutions Consultants.
* **Input Method:** `ETHOS-SHEET` + `ETHOS-CONNECT` + Template Configuration.
* **Hands-On Objective:**
  1. Load the synthetic 250-row relational inventory/booking CSV from `ETHOS_Testbed_Fixture_&_Challenge_Pack.json`.
  2. Normalize rows into non-recursive `[...]` Shell Containers while verifying total byte footprint remains strictly `<= 65,536 bytes (64 KB)`.
  3. Verify `TASK-26` (`Argon2id + OPRF + SHA-256`) scrubbing of synthetic customer IDs and confirm intact `Section 4.7` creator attribution metadata.
* **Graduation Milestone:** Readies candidate for **Track 2 (`ECTSC-B2`)** certification.

### Lab 4: Sovereign & Enterprise Firewall Sidecar & Macro-Reserve Routing (90 Minutes)
* **Target Audience:** Enterprise Architects, DBAs (`Cohorts 1–8`), and Strategic Ambassador Technical Teams (`Cohort 112`).
* **Input Method:** Full ETHOS Primitive Syntax (`[...] <...> ! ^ v`) + `EBNF-BRIDGE-2930`.
* **Hands-On Objective:**
  1. Configure a mock `EBNF-BRIDGE-2930` private-firewall sidecar ingesting synthetic `ISO 20022` / `OCDS` / `HL7` feeds.
  2. Verify `0 ms` plaintext PII retention in volatile RAM (`TASK-26`) and test the `!` Fracture Modifier circuit breaker against simulated malformed payloads.
  3. Route simulated background velocity yields to `ETHOS-STATE` (`National Pension Eraser`) and verify `60/40` sampling splits (`ETHOS-ASSET-FLOW`) and `50/50` planetary macro-reserve partitions (`ETHOS-DISENFRANCHISE` & `ETHOS-HUMAGAIA`).
* **Graduation Milestone:** Readies candidate for **Track 3 (`ECTSC-A3`)** certification.

---

## 4. ACCREDITED TUTOR SANDBOX MENTORSHIP INTEGRATION (`Section 12.1.4`)

When an onboarded learner enters `EBNF-SANDBOX-2026` inside an accredited educator's classroom or online workshop (`[Tutor_ECTSC_Key] <- <Mirror_Shadow_Mentorship> -> [Student_Anchor]`):
1. **100% Student Ownership:** Every script compiled and deployed from the Test Bed stamps `100%` primary creator attribution onto the student's anchor (`Section 4.7`), routing under-16 yields automatically into Sovereign Parental Asset Split Escrows (`Section 12.1.2`).
2. **Non-Extractive Facilitator & Bounty Triggers:** Passing Lab milestones or clearing `EBNF-LIT-101-EXAM` from a mentored sandbox session automatically attaches the tutor's secondary `Facilitator_ECTSC_Key` tag and triggers an Educational Activation Bounty from the `20%` Ecosystem Incentives Pool plus a verified `ETHOS-DISENFRANCHISE` grant (or chronological `FIFO Retroactive Enfranchisement Claim`).

---

## 5. FORMAL UNCOMPILED EBNF GRAMMAR (`EBNF-SANDBOX-2026`)

```ebnf
(* ========================================================================== *)
(* SPECIFICATION : EBNF-SANDBOX-2026 (Script Test Bed & Learning Centre)      *)
(* SYNTAX        : ETHOS Primitive Syntax Standard v1.0.0 ([...] <...> ! ^ v) *)
(* CONSTRAINTS   : Bounded <= 64 KB Ephemeral Dry-Run | Zero Permaweb Bloat   *)
(* CREATOR       : Charles Fox (ETHOS-FOUNDER / 0x00-GENESIS-FOX) — Sec. 4.7  *)
(* ========================================================================== *)

EBNF_Sandbox_2026_Engine =
    SandboxGenesisHeader ,
    OpenDocsVsOnboardedLabGate ,
    MultiModalScriptComposer ,
    RealTimeSixInvariantPreLinter ,
EphemeralAODryRunAndSurgeSimulator ,
ProductionPromotionAndExamRouter ;
SandboxGenesisHeader =
[ "SPEC:EBNF-SANDBOX-2026|MODULE:ETHOS-LIT(0xLIT)|CREATOR:Charles_Fox_0x00-GENESIS-FOX" ]
< "<-" >
[ "RUNTIME:EBNF-IVM-2026_ao.dryrun|STACK_CAP:64KB|PERMAWEB_POLLUTION:0_Bytes" ] ;
OpenDocsVsOnboardedLabGate =
[ "MODE_A_PUBLIC_DOCS:Unrestricted_Read_Listen_Print(EBNF-LIT-101_Manuals)" ]
< "->" >
[ "Zero_Cost_Open_Commons(Section_23.8.3)" ] ,
[ "MODE_B_INTERACTIVE_TESTBED:Verify_Active_ETHOS-IDENTITY_Anchor(TASK-26)" ]
< "<-" >
[ "OPTIONAL_MENTOR_LINK:[Tutor_ECTSC_Key]<-<Mirror_Shadow_Mentorship>->[Student_Anchor]" ] ! ;
MultiModalScriptComposer =
[ "INPUT_CHANNEL:Voice(EBNF-VOICE-102)|Flowchart(ETHOS-BOARD)|Text(ETHOS-TEXT)|CSV(0xSHEET)" ]
< "->" >
[ "COMPILE_DRAFT:Build_Non_Recursive_[Shell]__Modifier_Container" ] ,
[ "PURGE_VOICE_RAM:Zero_Ephemeral_Audio_Buffers_In_0ms" ] ! ;
RealTimeSixInvariantPreLinter =
[ "CHECK_1_AST:Verify_Non_Recursive_ETHOS_Primitives([...]<...>!_^_v)" ]
< "->" >
[ "CHECK_2_BYTES:Verify_Serialized_Container<=65536_Bytes(Emit_Bytes_Used/65536)" ]
< "->" >
[ "CHECK_3_HUMAN_PRIME:Scan_0xHUMAN-PRIME_Logit_Bitmask(Zero_AI_Coercion)" ]
< "->" >
[ "CHECK_4_ZERO_PII:Verify_TASK-26_Argon2id_OPRF_Or_ZK-AVP_Booleans_Only" ]
< "->" >
[ "CHECK_5_ATTRIBUTION:Verify_0x00-GENESIS-FOX+Creator_Key+£0.01_Parity" ]
< "=>" >
[ "ON_LINTER_WARNING:Emit_Plain_Language_Fix_Prompt_In_User_Dialect(ETHOS-VOICE)" ] ;
EphemeralAODryRunAndSurgeSimulator =
[ "VALIDATED_DRAFT_CONTAINER+Synthetic_Fixtures(ETHOS_Testbed_Fixture_Pack)" ]
< "->" >
[ "DRYRUN_WALLETS:Simulate_10,000_Test_$ETHOS_At_£0.01_Parity" ] ,
[ "DRYRUN_TELEMETRY:Inject_Mock_ETHOS-ORACLE_Sensors_&_10k_Surge_S=max(0,Vf-Ti)" ]
< "=>" >
[ "ISOLATION_GUARD:Discard_All_DryRun_State_Deltas_Post_Test(Zero_Arweave_Pin)" ] ! ;
ProductionPromotionAndExamRouter =
[ "WHEN:All_PreLinter_&DryRun_Checks_Pass==TRUE" ]
< "=>" >
[ "ACTION_A_EXAM:Submit_Container_To_EBNF-LIT-101-EXAM_For_ECTSC_Minting" ] ->
[ "ETHOS-CONCILIUM_Grader" ] ,
[ "ACTION_B_DEPLOY_LIVE:Enclave_Sign&Pin_To_ETHOS-REPO&_ETHOS-PLAYSTORE" ] ->
[ "Arweave_v2.9+_Permanent_Block" ] ;
```

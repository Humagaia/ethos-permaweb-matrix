python
#!/usr/bin/env python3
"""
ETHOS Batch Markdown-to-JSON Ingestion & Validation Pipeline (v1.1.0)
Parses raw Markdown playbook files containing:
  - Cohorts 1–110 : Tier-1 Industry Verticals (Strategy A + Strategy B)
  - Cohort 111    : Tier-0 Age of Aquarius Vanguard (EN, TH, DE, HI, ES, FR)
  - Cohort 112    : Tier-0 Strategic Institutional Ambassadors
Validates every parsed cohort against EBNF-JOB-AD v1.1.0 (64 KB ceiling, ATS linting,
SHA-256 sealing) and exports consolidated JSON and XML feeds.
Genesis Creator: Charles Fox (ETHOS-FOUNDER / 0x00-GENESIS-FOX) — Section 4.7

Usage:
  python3 ethos_md_ingestor.py ./raw_cohorts_markdown ./ethos_exports
"""
import argparse
from pathlib import Path
import re
import sys
from typing import List, Dict, Tuple
from ethos_cohort_validator import (
    StrategyA,
    StrategyB,
    IndustryCohortRecord,
    VanguardLanguagePack,
    VanguardEducationCohortRecord,
    InstitutionalEnvoyCohortRecord,
    AnyCohortRecord,
    validate_any_cohort,
    export_json_manifest,
    export_xml_feed,
    EBNFValidationError,
    MAX_CONTAINER_BYTES,
)

# Regex patterns aligned with the standardized Cohort Markdown Playbook layout
COHORT_HEADER_RE = re.compile(
    r"^###\s+(?:Special\s+)?Cohort\s+(\d+)\b[^\n]*?:\s*(.+)$",
    re.MULTILINE,
)

LANG_HEADER_RE = re.compile(
    r"^####\s+\d+\.\s+(ENGLISH|THAI|GERMAN|HINDI|SPANISH|FRENCH)\b",
    re.MULTILINE | re.IGNORECASE,
)

LANG_CODE_MAP = {
    "ENGLISH": "EN",
    "THAI": "TH",
    "GERMAN": "DE",
    "HINDI": "HI",
    "SPANISH": "ES",
    "FRENCH": "FR",
}


def _clean_md(text: str) -> str:
    """Strips Markdown bold/blockquote/backtick wrappers while preserving UTF-8 text."""
    lines = [re.sub(r"^\s*>\s?", "", line).strip() for line in text.strip().splitlines()]
    joined = " ".join(line for line in lines if line)
    joined = re.sub(r"\*\*(.+?)\*\*", r"\1", joined)
    joined = re.sub(r"`(.+?)`", r"\1", joined)
    return re.sub(r"\s+", " ", joined).strip()


def _extract_between(block: str, start_pattern: str, end_patterns: List[str]) -> str:
    """Extracts text between start_pattern and the earliest matching end_pattern."""
    start_match = re.search(start_pattern, block, re.IGNORECASE | re.MULTILINE)
    if not start_match:
        return ""
    sub = block[start_match.end() :]
    end_idx = len(sub)
    for ep in end_patterns:
        m = re.search(ep, sub, re.IGNORECASE | re.MULTILINE)
        if m and m.start() < end_idx:
            end_idx = m.start()
    return sub[:end_idx].strip()


def _extract_bullets(section_text: str) -> List[str]:
    """Extracts clean bullet items from a Markdown list section."""
    items: List[str] = []
    for line in section_text.splitlines():
        m = re.match(r"^\s*[\*\-]\s+(.+)$", line)
        if m:
            cleaned = _clean_md(m.group(1))
            if cleaned:
                items.append(cleaned)
    return items


def parse_industry_cohort(cid: int, title: str, block: str) -> IndustryCohortRecord:
    """Parses a Tier-1 Industry Cohort block (Cohorts 1–110) into IndustryCohortRecord."""
    clean_title = re.sub(r"^Tier\s+1\s*[—\-–]\s*", "", _clean_md(title)).strip()

    # Profile & container metadata
    profile_raw = _extract_between(
        block,
        r"\*\s+\*\*Profile:\*\*",
        [r"\*\s+\*\*ETHOS Transition Track", r"###\s+Strategy A"],
    )
    target_profiles = [
        p.strip() for p in _clean_md(profile_raw).split(",") if p.strip()
    ] or [clean_title]
    containers = sorted(
        set(
            re.findall(
                r"EBNF-(?:ECOM-2927|STORE-2929|LIT-101|BRIDGE-2930|VOICE-102|SANDBOX-2026)",
                block,
            )
        )
    )
    if not containers:
        containers = ["EBNF-ECOM-2927", "EBNF-STORE-2929", "EBNF-LIT-101"]

    # Channels
    niche_raw = _extract_between(
        block,
        r"Specific:\*\*",
        [r"\*\s+\*\*Vetted Freelance", r"\*\s+\*\*Regional"],
    )
    freelance_raw = _extract_between(
        block, r"Consulting:\*\*", [r"\*\s+\*\*Regional", r"####\s+\*\*1\."]
    )
    regional_raw = _extract_between(block, r"UK\):\*\*", [r"####\s+\*\*1\."])
    niche_boards = [
        b.strip() for b in _clean_md(niche_raw).split(",") if b.strip()
    ] or ["LinkedIn", "Reed"]
    freelance_boards = [
        b.strip() for b in _clean_md(freelance_raw).split(",") if b.strip()
    ] or ["Upwork"]
    regional_boards = (
        ["JobsDB Thailand", "Fastwork.co", "Naukri.com", "StepStone"]
        if regional_raw
        else ["LinkedIn"]
    )

    # Strategy A — Global English Ad
    en_job_title = _clean_md(
        _extract_between(
            block,
            r"\*\s+\*\*Job Title:\*\*",
            [r"\*\s+\*\*Location", r"\*\s+\*\*Description:"],
        )
    )
    en_location = (
        _clean_md(
            _extract_between(
                block, r"\*\s+\*\*Location\s*/\s*Type:\*\*", [r"\*\s+\*\*Description:"]
            )
        )
        or "Remote / Local Field Territory | Independent Contractor"
    )
    en_desc = _extract_between(block, r"\*\s+\*\*Description:\*\*", [r"####\s+\*\*2\."])
    en_hook = _clean_md(
        _extract_between(en_desc, r"^", [r"\*\*Why Partner With ETHOS:\*\*"])
    )
    en_value_props = _extract_bullets(
        _extract_between(
            en_desc, r"\*\*Why Partner With ETHOS:\*\*", [r"\*\*Qualifications:\*\*"]
        )
    )
    en_quals = _extract_bullets(
        _extract_between(
            en_desc, r"\*\*Qualifications:\*\*", [r"\*\*How to Get Started:\*\*"]
        )
    )
    en_cta = _clean_md(
        _extract_between(en_desc, r"\*\*How to Get Started:\*\*", [r"$"])
    )

    # Strategy A — Thailand, India & DACH Localizations
    th_block = _extract_between(block, r"####\s+\*\*2\.", [r"####\s+\*\*3\."])
    th_title = _clean_md(
        _extract_between(th_block, r"\*\s+\*\*Job Title:\*\*", [r"\*\s+\*\*Description:"])
    )
    th_body = _clean_md(
        _extract_between(th_block, r"\*\s+\*\*Description:\*\*", [r"$"])
    )

    in_dach_block = _extract_between(block, r"####\s+\*\*3\.", [r"###\s+Strategy B"])
    in_summary = _clean_md(
        _extract_between(in_dach_block, r"Naukri\.com[^\n]*?\*\*", [r"\*\s+\*\*StepStone"])
    )
    dach_title = _clean_md(
        _extract_between(in_dach_block, r"StepStone[^\n]*?\*\*\s*\*", [r"\*\s*[—\-–]"])
    )
    if "(m/w/d)" not in dach_title:
        dach_title = f"{dach_title} (m/w/d)".strip()
    dach_summary = _clean_md(
        _extract_between(in_dach_block, r"\(m/w/d\)\*\s*[—\-–]", [r"$"])
    )

    # Strategy B — Reddit/Forums + 15s & 60s Video Hooks
    sb_block = _extract_between(
        block, r"###\s+Strategy B", [r"###\s+(?:📋|🏆|Updated ITL|Landmark)"]
    )
    subreddits = sorted(set(re.findall(r"r/[A-Za-z0-9_]+", sb_block))) or [
        "r/smallbusiness"
    ]
    forum_title = _clean_md(
        _extract_between(sb_block, r"\*\s+\*\*Title:\*\*", [r"\*\s+\*\*Body:"])
    )
    forum_body = _clean_md(
        _extract_between(sb_block, r"\*\s+\*\*Body:\*\*", [r"####\s+\*\*2\."])
    )

    v15_block = _extract_between(sb_block, r"Short Version", [r"Long Version"])
    v15_text = _clean_md(
        _extract_between(v15_block, r"On-Screen Text:\*\*", [r"Spoken Audio:"])
    )
    v15_audio = _clean_md(
        _extract_between(v15_block, r"Spoken Audio:\*\*", [r"$"])
    )

    v60_block = _extract_between(sb_block, r"Long Version", [r"$"])
    v60_text = _clean_md(
        _extract_between(v60_block, r"On-Screen Text:\*\*", [r"Spoken Audio:"])
    )
    v60_audio = _clean_md(
        _extract_between(v60_block, r"Spoken Audio:\*\*", [r"$"])
    )

    return IndustryCohortRecord(
        cohort_id=cid,
        vertical_title=clean_title,
        target_profiles=target_profiles,
        legacy_saas_pain=[f"Legacy per-seat/per-unit SaaS tolls in {clean_title}"],
        ethos_containers=containers,
        strategy_a=StrategyA(
            niche_boards=niche_boards,
            freelance_boards=freelance_boards,
            regional_boards=regional_boards,
            en_job_title=en_job_title,
            en_location_type=en_location,
            en_hook=en_hook,
            en_value_props=en_value_props,
            en_qualifications=en_quals,
            en_cta=en_cta,
            th_job_title=th_title,
            th_target_zones=[
                "Sattahip",
                "Phlu Ta Luang",
                "Pattaya",
                "Chon Buri",
                "Rayong",
                "Bangkok",
            ],
            th_body=th_body,
            in_summary=in_summary,
            dach_job_title=dach_title,
            dach_summary=dach_summary,
        ),
        strategy_b=StrategyB(
            subreddits=subreddits,
            forum_title=forum_title,
            forum_body=forum_body,
            video_15s_text=v15_text,
            video_15s_audio=v15_audio,
            video_60s_text=v60_text,
            video_60s_audio=v60_audio,
        ),
    )


def parse_vanguard_cohort(block: str) -> VanguardEducationCohortRecord:
    """Parses Special Cohort 111 (6-language Age of Aquarius Vanguard) into VanguardEducationCohortRecord."""
    lang_matches = list(LANG_HEADER_RE.finditer(block))
    packs: List[VanguardLanguagePack] = []

    for idx, match in enumerate(lang_matches):
        lang_name = match.group(1).upper()
        code = LANG_CODE_MAP[lang_name]
        start = match.end()
        end = (
            lang_matches[idx + 1].start()
            if idx + 1 < len(lang_matches)
            else len(block)
        )
        sub = block[start:end]

        title = _clean_md(
            _extract_between(
                sub,
                r"(?:Title|หัวข้อ|Titel|शीर्षक|Título|Titre):\*\*",
                [r"\*\s+\*\*(?:Body|เนื้อหา|Text|विवरण|Texto|Texte):"],
            )
        )
        body = _clean_md(
            _extract_between(
                sub,
                r"(?:Body|เนื้อหา|Text|विवरण|Texto|Texte):\*\*",
Use code with caution.
[
r"*\s+**(?:15-|วิดีโอสั้น|15-Sekunden|15-सेकंड|Guion de Video de 15|Script Vidéo de 15)"
],
)
)
v15_sub = _extract_between(
sub,
r"(?:15-Second|วิดีโอสั้น 15|15-Sekunden|15-सेकंड|15 Segundos|15 Secondes)",
[
r"(?:60-Second|วิดีโอยาว 1|60-Sekunden|60-सेकंड|60 Segundos|60 Secondes)"
],
)
v15_text = _clean_md(
_extract_between(
v15_sub,
r"(?:On-Screen Text|ข้อความบนจอ|Bildschirmtext|ऑन-स्क्रीन टेक्स्ट|Texto en Pantalla|Texte à l'Écran):**",
[r"*\s+**(?:Spoken Audio|เสียงพากย์|Sprechertext|आवाज़|Audio):"],
)
)
v15_audio = _clean_md(
_extract_between(
v15_sub,
r"(?:Spoken Audio|เสียงพากย์|Sprechertext|आवाज़|Audio):**",
[r"$"],
)
)
v60_sub = _extract_between(
sub,
r"(?:60-Second|วิดีโอยาว 1|60-Sekunden|60-सेकंड|60 Segundos|60 Secondes)",
[r"$"],
)
v60_text = _clean_md(
_extract_between(
v60_sub,
r"(?:On-Screen Text|ข้อความบนจอ|Bildschirmtext|ऑन-स्क्रीन टेक्स्ट|Texto en Pantalla|Texte à l'Écran):**",
[r"*\s+**(?:Spoken Audio|เสียงพากย์|Sprechertext|आवाज़|Audio):"],
)
)
v60_audio = _clean_md(
_extract_between(
v60_sub,
r"(?:Spoken Audio|เสียงพากย์|Sprechertext|आवाज़|Audio):**",
[r"$"],
)
)
packs.append(
VanguardLanguagePack(
language_code=code,
portal_title=title,
portal_body=body,
video_15s_text=v15_text,
video_15s_audio=v15_audio,
video_60s_text=v60_text,
video_60s_audio=v60_audio,
)
)
return VanguardEducationCohortRecord(
cohort_id=111,
mission="Age of Aquarius 25-Year Generational & Adult-Education Vanguard",
scope="EVERY_TYPE_OF_BUSINESS_COMMUNITIES_GOVERNMENTS",
generation_mode="NATIVE_VOICE_ALONE",
target_establishments={
"UK": [
"Handshake UK",
"TargetJobs",
"StudentJob UK",
"WEA Adult Learning",
"Open University",
],
"Thailand": [
"Fastwork.co",
"Dek-D",
"สกร./กศน.",
"มสธ. (STOU)",
"รามคำแหง",
"วิทยาลัยเทคนิคสัตหีบ",
],
"USA_Canada": [
"Handshake",
"SkillsUSA",
"Community College Continuing Ed",
"OLLI",
],
"DACH": [
"Stellenwerk",
"Jobmensa",
"Azubiyo",
"Volkshochschulen (VHS)",
"FernUniversität Hagen",
],
"India": [
"Internshala",
"Unstop",
"IGNOU",
"NSDC/Skill India",
"ITI/Polytechnics",
],
"Spain_LatAm": ["Universia", "CEPA", "UNED", "SENA", "Wuolah"],
"France": ["Jobaviz", "GRETA", "CNAM", "AFPA", "L'Étudiant"],
},
ethos_containers=[
"EBNF-ECOM-2927",
"EBNF-STORE-2929",
"EBNF-LIT-101",
"EBNF-VOICE-102",
],
language_packs=packs,
)
def parse_institutional_cohort(block: str) -> InstitutionalEnvoyCohortRecord:
"""Parses Special Cohort 112 (Strategic Institutional Ambassadors) into InstitutionalEnvoyCohortRecord."""
role_title = _clean_md(
_extract_between(block, r"*\s+**Role Title:**", [r"*\s+**Engagement Scope:"])
)
scope = _clean_md(
_extract_between(
block, r"*\s+**Engagement Scope:**", [r"*\s+**Statesperson Briefing:"]
)
)
briefing = _clean_md(
_extract_between(
block, r"*\s+**Statesperson Briefing:**", [r"###\s+Part 3"]
)
)
p3 = _extract_between(block, r"###\s+Part 3", [r"###\s+📋"])
direct_note = _clean_md(
_extract_between(p3, r"*\s+**Body:**", [r"####\s+**2."])
)
v15_sub = _extract_between(p3, r"Short Version", [r"Long Version"])
v15_text = _clean_md(
_extract_between(v15_sub, r"On-Screen Text:**", [r"Spoken Audio:"])
)
v15_audio = _clean_md(
_extract_between(v15_sub, r"Spoken Audio:**", [r"$"])
)
v60_sub = _extract_between(p3, r"Long Version", [r"$"])
v60_text = _clean_md(
_extract_between(v60_sub, r"On-Screen Text:**", [r"Spoken Audio:"])
)
v60_audio = _clean_md(
_extract_between(v60_sub, r"Spoken Audio:**", [r"$"])
)
return InstitutionalEnvoyCohortRecord(
cohort_id=112,
target_entities=[
"Former Heads of State & Prime Ministers",
"Former Cabinet Ministers & Senior Legislators",
"Sovereign Ambassadors & Trade Commissioners",
"Global Conglomerate Board Chairs & Managing Directors",
],
access_channels={
"Statesperson_Councils": [
"Club de Madrid",
"InterAction Council",
"The Elders",
"CWWL",
],
"Executive_Advisory": [
"Korn Ferry",
"Spencer Stuart",
"Catalant",
"BTG",
"GLG",
],
"Regional_Policy": [
"EEC Policy Advisors",
"KPI",
"House of Lords Policy Circles",
"NITI Aayog",
],
},
ethos_containers=[
"EBNF-ECOM-2927",
"EBNF-STORE-2929",
"EBNF-LIT-101",
"EBNF-BRIDGE-2930",
],
executive_role_title=role_title,
engagement_scope=scope,
executive_briefing=briefing,
direct_note=direct_note,
video_15s_text=v15_text,
video_15s_audio=v15_audio,
video_60s_text=v60_text,
video_60s_audio=v60_audio,
)
def ingest_markdown_directory(input_dir: Path) -> Tuple[List[AnyCohortRecord], List[str]]:
"""Scans all .md/.txt files in input_dir, parses Cohorts 1–112, and validates each container."""
md_files = sorted(list(input_dir.rglob(".md")) + list(input_dir.rglob(".txt")))
if not md_files:
raise FileNotFoundError(f"No .md or .txt files found in {input_dir}")
parsed_by_id: Dict[int, AnyCohortRecord] = {}
audit_errors: List[str] = []
for file_path in md_files:
raw_text = file_path.read_text(encoding="utf-8")
matches = list(COHORT_HEADER_RE.finditer(raw_text))
for idx, m in enumerate(matches):
cid = int(m.group(1))
title = m.group(2).strip()
start = m.start()
end = matches[idx + 1].start() if idx + 1 < len(matches) else len(raw_text)
block = raw_text[start:end]
try:
if 1 <= cid <= 110:
record = parse_industry_cohort(cid, title, block)
elif cid == 111:
record = parse_vanguard_cohort(block)
elif cid == 112:
record = parse_institutional_cohort(block)
else:
audit_errors.append(
f"[{file_path.name}] Unknown cohort_id {cid} skipped."
)
continue
validated = validate_any_cohort(record)
parsed_by_id[cid] = validated
except (EBNFValidationError, Exception) as exc:
audit_errors.append(f"[{file_path.name} | Cohort {cid}] {exc}")
ordered_records = [parsed_by_id[k] for k in sorted(parsed_by_id.keys())]
return ordered_records, audit_errors
def main() -> None:
parser = argparse.ArgumentParser(
description="Batch ingest and validate ETHOS Cohorts 1–112 from Markdown into JSON and XML."
)
parser.add_argument(
"input_dir",
type=Path,
help="Directory containing raw Cohort Markdown (.md/.txt) files",
)
parser.add_argument(
"output_dir",
type=Path,
nargs="?",
default=Path("./ethos_exports"),
help="Output directory for validated JSON and XML feeds (default: ./ethos_exports)",
)
args = parser.parse_args()
records, errors = ingest_markdown_directory(args.input_dir)
args.output_dir.mkdir(parents=True, exist_ok=True)
json_out = args.output_dir / "ethos_all_cohorts_validated.json"
xml_out = args.output_dir / "ethos_all_jobs_feed.xml"
if records:
export_json_manifest(records, json_out)
export_xml_feed(records, xml_out)
print("=== ETHOS BATCH INGESTION SUMMARY ===")
print(f"Validated Cohorts : {len(records)} / 112")
for r in records:
print(
f" - Cohort {r.cohort_id:03d} [{r.cohort_type}] | "
f"{r.byte_size:,}/{MAX_CONTAINER_BYTES:,} B | SHA-256: {r.sha256_digest[:16]}..."
)
if errors:
print(f"\nValidation Warnings/Errors ({len(errors)}):", file=sys.stderr)
for err in errors:
print(f" * {err}", file=sys.stderr)
sys.exit(1)
print(f"\nExported JSON : {json_out}")
print(f"Exported XML  : {xml_out}")
if name == "main":
main()

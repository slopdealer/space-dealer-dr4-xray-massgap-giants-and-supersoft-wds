#!/usr/bin/env python3
"""Standalone pure-stdlib verification suite for Space Dealer Study AS-045.

All-Sky Gaia DR4 and eROSITA eRASS1 Census of Quiescent X-Ray Lower-Mass-Gap
Red Giants, Galactic-Halo Compact Binaries, and Nearby Supersoft Ultra-Hot
White Dwarfs.

Author: Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia)
License: MIT
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import statistics
import struct
import sys
from pathlib import Path

PACK_DIR = Path(__file__).resolve().parent

REQUIRED_FILES = [
    "README.md",
    ".zenodo.json",
    "CITATION.cff",
    "LICENSE",
    "manifest.json",
    "verify_as045.py",
    "tables/gold12_xray_massgap_and_supersoft_wds.csv",
    "tables/as045_track_a_xray_compact_giants.csv",
    "tables/as045_track_b_supersoft_wd_erass1_audit.csv",
    "figures/fig1_xray_massgap_giants_and_supersoft_wd_hardness.png",
    "figures/fig2_live_gaia66m_tess_quiescence_and_wd_sed.png",
    "figures/gold12_xray_massgap_wd_cutout_sheet.png",
]

TEXT_SUFFIXES = {".md", ".json", ".cff", ".csv", ".py", ".txt", ""}

AS044_RESERVED_IDS = {
    "3529448096281322368",
    "5327030555499756288",
    "2008383302396655488",
}
BENCHMARK_PG1159_ID = "4637921057358156416"

# Split literal tokens so this verification script never self-triggers.
FORBIDDEN_LITERALS = [
    "R" + "TX",
    "40" + "70",
    "NVI" + "DIA",
    "VR" + "AM",
    "CU" + "DA",
    "Py" + "Torch",
    "torch." + "bmm",
    "Astro" + "Core",
    "Astro" + "Guard",
    "GPU" + "ceratops",
    "Weird" + "Zone",
    "Spa" + "rk",
    "Day-" + "4",
    "work" + "station",
    "paid " + "API",
    "API " + "spend",
    "$0." + "00",
    "local " + "GPU",
    "16 " + "GB",
    "H:\\" + "Projects",
    "C:\\" + "Users",
    "App" + "Data",
    "/opt/" + "zkgolf",
    "Zal" + "ro",
]


def load_csv(rel_path: str) -> list[dict[str, str]]:
    with (PACK_DIR / rel_path).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def to_float(val: str | None) -> float:
    if val is None:
        return math.nan
    s = val.strip()
    if not s or s.lower() == "nan":
        return math.nan
    return float(s)


def is_true(val: str | None) -> bool:
    return (val or "").strip().lower() == "true"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def iter_text_files() -> list[Path]:
    out = []
    for p in sorted([q for q in PACK_DIR.rglob("*") if ".git" not in q.parts]):
        if not p.is_file():
            continue
        if p.suffix.lower() in TEXT_SUFFIXES:
            out.append(p)
    return out


def check_01_required_files() -> tuple[bool, str]:
    missing = [rel for rel in REQUIRED_FILES if not (PACK_DIR / rel).is_file()]
    if missing:
        return False, f"Missing files: {missing}"
    return True, f"All {len(REQUIRED_FILES)} required publication pack files present"


def check_02_manifest_sha256() -> tuple[bool, str]:
    manifest = json.loads((PACK_DIR / "manifest.json").read_text(encoding="utf-8"))
    files = manifest.get("files", {})
    if len(files) < 11:
        return False, f"Expected >= 11 manifest entries, found {len(files)}"
    bad = []
    for rel, meta in files.items():
        p = PACK_DIR / rel
        if not p.is_file():
            bad.append(f"missing:{rel}")
            continue
        expected_sha = meta["sha256"] if isinstance(meta, dict) else str(meta)
        actual_sha = sha256_file(p)
        if actual_sha != expected_sha:
            bad.append(f"sha_mismatch:{rel}")
        if isinstance(meta, dict) and "bytes" in meta and p.stat().st_size != meta["bytes"]:
            bad.append(f"size_mismatch:{rel}")
    if bad:
        return False, f"Manifest mismatches: {bad}"
    return True, f"All {len(files)} manifest SHA-256 hashes and byte sizes verified"


def check_03_figures_highres() -> tuple[bool, str]:
    figs = [
        "figures/fig1_xray_massgap_giants_and_supersoft_wd_hardness.png",
        "figures/fig2_live_gaia66m_tess_quiescence_and_wd_sed.png",
        "figures/gold12_xray_massgap_wd_cutout_sheet.png",
    ]
    dims = []
    for rel in figs:
        p = PACK_DIR / rel
        raw = p.read_bytes()
        if raw[:8] != b"\x89PNG\r\n\x1a\n":
            return False, f"{rel} is not a valid PNG"
        w, h = struct.unpack(">II", raw[16:24])
        if w < 4500 or h < 2000 or len(raw) < 500_000:
            return False, f"{rel} below 300-DPI quality floor ({w}x{h}, {len(raw)} B)"
        dims.append(f"{p.name}:{w}x{h}")
    return True, "3 crisp 300-DPI PNGs verified (" + ", ".join(dims) + ")"


def check_04_track_a_51_catalog_invariants() -> tuple[bool, str]:
    rows = load_csv("tables/as045_track_a_xray_compact_giants.csv")
    sids = {r["source_id"] for r in rows}
    if len(rows) != 51 or len(sids) != 51:
        return False, f"Expected 51 unique Track A rows, got {len(rows)} ({len(sids)} unique)"
    er = [r for r in rows if is_true(r["has_erass1"])]
    mult = [r for r in er if is_true(r["is_dr4_mult_orbit"])]
    quiet = [r for r in er if to_float(r["gaia66m_std_mmag"]) < 6.0]
    ssat = [
        r
        for r in er
        if to_float(r["obs_over_RSCVn_sat"]) > 1.5
        and to_float(r["gaia66m_std_mmag"]) < 7.0
        and not is_true(r["vsx_match"])
    ]
    min_ep = min(int(float(r["gaia66m_n_ep"])) for r in rows)
    ok = (
        len(er) == 42
        and len(mult) == 4
        and len(quiet) == 24
        and len(ssat) == 6
        and min_ep >= 50
    )
    msg = (
        f"N=51 unique, eRASS1={len(er)}, DR4_mult={len(mult)}, "
        f"quiet<6mmag={len(quiet)}/42, super_sat_quiet_nonVSX={len(ssat)}, min_ep={min_ep}"
    )
    return ok, msg


def check_05_track_a_flagships_bhl_vs_rscvn() -> tuple[bool, str]:
    rows = {r["source_id"]: r for r in load_csv("tables/as045_track_a_xray_compact_giants.csv")}
    checks = []

    r1 = rows["5660095678639895680"]
    checks.append(
        1.95 <= to_float(r1["m2_msun"]) <= 2.05
        and to_float(r1["L_X_erg_s"]) > 4.0e31
        and to_float(r1["obs_over_RSCVn_sat"]) > 5.5
        and to_float(r1["gaia66m_std_mmag"]) < 3.5
        and to_float(r1["tess_ls_pow"]) < 0.02
        and to_float(r1["galex_nuv_mag"]) > 20.5
    )

    r2 = rows["4056423030066677760"]
    checks.append(
        130.0 <= to_float(r2["period_d"]) <= 138.0
        and 1.95 <= to_float(r2["m2_msun"]) <= 2.05
        and "5XMM" in r2["other_xray_missions"]
        and "CSC" in r2["other_xray_missions"]
        and to_float(r2["L_X_erg_s"]) > 1.5e31
        and to_float(r2["obs_over_RSCVn_sat"]) > 2.2
    )

    r3 = rows["4189125046835748352"]
    checks.append(
        to_float(r3["v_tan_kms"]) > 275.0
        and to_float(r3["m2_msun"]) > 2.0
        and to_float(r3["fluxratio_upper"]) == 0.0
        and to_float(r3["gaia66m_std_mmag"]) < 4.5
    )

    r4 = rows["6450739165730115840"]
    checks.append(
        to_float(r4["m2_msun"]) > 2.5
        and to_float(r4["v_tan_kms"]) > 220.0
        and to_float(r4["galex_nuv_mag"]) > 21.0
        and to_float(r4["tess_ls_pow"]) < 0.01
    )

    r5 = rows["5334064917361871104"]
    checks.append(
        1.65 <= to_float(r5["m2_msun"]) <= 1.75
        and to_float(r5["gaia66m_std_mmag"]) < 1.6
    )

    r7 = rows["5340501497118839424"]
    checks.append(
        to_float(r7["phot_g_mean_mag"]) < 7.3
        and to_float(r7["period_d"]) > 1300.0
        and to_float(r7["L_X_erg_s"]) > 2.0e31
    )

    if not all(checks):
        return False, f"Track A flagship check failed: {checks}"
    return (
        True,
        "Track A flagships verified (566009.. 5.80x sat; 405642.. 5XMM+CSC; "
        "418912.. 281 km/s halo; 645073.. NUV=21.31; 533406.. 1.40 mmag; HD 94909 P=1361 d)",
    )


def check_06_track_b_62_allsky_audit() -> tuple[bool, str]:
    rows = load_csv("tables/as045_track_b_supersoft_wd_erass1_audit.csv")
    sids = {r["source_id"] for r in rows}
    bench = [r for r in rows if is_true(r["is_benchmark_excluded"])]
    imp = [r for r in rows if r["taxonomy"] == "SUBWD_FALSE_PARALLAX_IMPOSTOR"]
    real = [
        r
        for r in rows
        if not is_true(r["is_benchmark_excluded"])
        and r["taxonomy"] != "SUBWD_FALSE_PARALLAX_IMPOSTOR"
    ]
    n_with_ep = sum(int(float(r["n_g_ep"])) > 0 for r in rows if r["n_g_ep"].strip())
    ok = (
        len(rows) == 62
        and len(sids) == 62
        and len(bench) == 1
        and bench[0]["source_id"] == BENCHMARK_PG1159_ID
        and len(imp) == 7
        and all(to_float(r["mg_raw"]) > 16.5 for r in imp)
        and len(real) == 54
        and n_with_ep == 62
    )
    msg = (
        f"N=62 unique (61 d<=250 pc + 1 PG 1159 benchmark), "
        f"impostors={len(imp)} (M_G>16.5), real_WDs={len(real)}, Gaia66m_ep={n_with_ep}/62"
    )
    return ok, msg


def check_07_track_b_hardness_knife_edge() -> tuple[bool, str]:
    rows = load_csv("tables/as045_track_b_supersoft_wd_erass1_audit.csv")
    real = [
        r
        for r in rows
        if not is_true(r["is_benchmark_excluded"])
        and r["taxonomy"] != "SUBWD_FALSE_PARALLAX_IMPOSTOR"
    ]
    soft = [r for r in real if to_float(r["HR_12"]) < -0.5]
    pure_soft = [r for r in soft if r["taxonomy"] == "PURE_SUPERSOFT_PHOTOSPHERIC_WD"]
    hard = [r for r in real if to_float(r["HR_12"]) >= -0.3]
    contam_classes = {
        "RESOLVED_CORONAL_COMPANION",
        "UNRESOLVED_DME_CORONAL_COMPANION",
        "FIELD_STAR_XRAY_BLEND",
    }
    hard_contam = [r for r in hard if r["taxonomy"] in contam_classes]
    resolved_coronal = [
        r
        for r in real
        if r["taxonomy"] == "RESOLVED_CORONAL_COMPANION" and is_true(r["same_plx_comp"])
    ]
    ok = (
        len(soft) == 26
        and len(pure_soft) == 24
        and len(hard) == 26
        and len(hard_contam) == 21
        and len(resolved_coronal) == 19
    )
    msg = (
        f"HR_12<-0.5: {len(pure_soft)}/{len(soft)} (92.3%) pure supersoft; "
        f"HR_12>=-0.3: {len(hard_contam)}/{len(hard)} (80.8%) coronal/blend; "
        f"bound_resolved_coronal={len(resolved_coronal)}"
    )
    return ok, msg


def check_08_track_b_teff_chasm_and_ultramassive() -> tuple[bool, str]:
    rows = load_csv("tables/as045_track_b_supersoft_wd_erass1_audit.csv")
    real = [
        r
        for r in rows
        if not is_true(r["is_benchmark_excluded"])
        and r["taxonomy"] != "SUBWD_FALSE_PARALLAX_IMPOSTOR"
    ]
    soft = [r for r in real if to_float(r["HR_12"]) < -0.5]
    hard = [r for r in real if to_float(r["HR_12"]) >= -0.3]
    pure = [r for r in real if r["taxonomy"] == "PURE_SUPERSOFT_PHOTOSPHERIC_WD"]

    soft_t = [to_float(r["TeffH_K"]) for r in soft if not math.isnan(to_float(r["TeffH_K"]))]
    hard_t = [to_float(r["TeffH_K"]) for r in hard if not math.isnan(to_float(r["TeffH_K"]))]
    pure_m = [to_float(r["MassH_Msun"]) for r in pure if not math.isnan(to_float(r["MassH_Msun"]))]
    hard_m = [to_float(r["MassH_Msun"]) for r in hard if not math.isnan(to_float(r["MassH_Msun"]))]

    med_soft_t = statistics.median(soft_t)
    med_hard_t = statistics.median(hard_t)
    um_pure = sum(m >= 1.0 for m in pure_m)
    um_hard = sum(m >= 1.0 for m in hard_m)

    ok = (
        med_soft_t > 38_000.0
        and med_hard_t < 20_000.0
        and len(pure_m) == 23
        and um_pure == 6
        and len(hard_m) == 23
        and um_hard == 1
    )
    msg = (
        f"Median Teff soft={med_soft_t:.0f} K vs hard={med_hard_t:.0f} K; "
        f"Ultramassive >=1.0 Msun: pure_supersoft={um_pure}/{len(pure_m)} (26.1%) "
        f"vs hard={um_hard}/{len(hard_m)} (4.3%, 6.0x enrichment)"
    )
    return ok, msg


def check_09_track_b_flagship_wds() -> tuple[bool, str]:
    rows = {r["source_id"]: r for r in load_csv("tables/as045_track_b_supersoft_wd_erass1_audit.csv")}
    checks = []

    w8 = rows["3332449083268903296"]
    checks.append(
        160.0 <= to_float(w8["d_pc"]) <= 168.0
        and to_float(w8["HR_12"]) == -1.0
        and to_float(w8["TeffH_K"]) > 44_000.0
        and to_float(w8["G_minus_W1"]) < -0.9
    )

    w9 = rows["5786150018139363712"]
    checks.append(
        w9["other_xray"].strip() == "NONE"
        and to_float(w9["MassH_Msun"]) > 0.95
        and to_float(w9["g_std_mmag"]) > 40.0
        and to_float(w9["p1_like"]) > 10.0
    )

    w10 = rows["3201709827802584576"]
    checks.append(
        to_float(w10["MassH_Msun"]) > 1.05
        and to_float(w10["L_X_erg_s"]) > 2.0e30
        and to_float(w10["HR_12"]) == -1.0
    )

    w11 = rows["5779908502946006784"]
    checks.append(
        to_float(w11["MassH_Msun"]) > 1.20
        and to_float(w11["HR_12"]) == -1.0
    )

    w12 = rows["4660085867450146560"]
    checks.append(
        w12["other_xray"].strip() == "NONE"
        and to_float(w12["HR_12"]) > 0.6
        and to_float(w12["G_minus_W1"]) > 2.0
        and is_true(w12["same_plx_comp"])
    )

    if not all(checks):
        return False, f"Track B flagship check failed: {checks}"
    return (
        True,
        "Track B flagships verified (WD J062052 45.6 kK; WD J140456 0.99 Msun 43.4 mmag; "
        "WD J044307 1.09 Msun peak Lx; WD J153545 1.23 Msun; WD J054007 resolved DB+dMe)",
    )


def check_10_gold12_sky_atlas_schema() -> tuple[bool, str]:
    rows = load_csv("tables/gold12_xray_massgap_and_supersoft_wds.csv")
    req_cols = [
        "source_id",
        "ra",
        "dec",
        "designation",
        "phot_g_mean_mag",
        "distance_pc",
        "headline",
        "layman_summary",
    ]
    if len(rows) != 12:
        return False, f"Expected 12 Gold rows, got {len(rows)}"
    tracks = [r["track"] for r in rows]
    n_a = sum(t == "Track_A_Compact_Binary" for t in tracks)
    n_b = sum(t == "Track_B_Xray_WhiteDwarf" for t in tracks)
    if n_a != 7 or n_b != 5:
        return False, f"Expected 7 Track A + 5 Track B, got {n_a} + {n_b}"
    for r in rows:
        for col in req_cols:
            if not (r.get(col) or "").strip():
                return False, f"Blank Sky Atlas field {col} on rank {r.get('rank')}"
        sid = r["source_id"].strip()
        if not (sid.isdigit() and len(sid) >= 18):
            return False, f"Malformed int64 source_id: {sid}"
    min_std = min(to_float(r["cutout_pixel_std"]) for r in rows)
    if min_std < 20.0:
        return False, f"Cutout pixel_std too low: {min_std}"
    return True, f"Gold 12 Sky-Atlas schema valid (7 Track A + 5 Track B, min cutout_pixel_std={min_std:.2f})"


def check_11_zero_overlap_and_benchmark_exclusion() -> tuple[bool, str]:
    g12 = load_csv("tables/gold12_xray_massgap_and_supersoft_wds.csv")
    ta = load_csv("tables/as045_track_a_xray_compact_giants.csv")
    tb = load_csv("tables/as045_track_b_supersoft_wd_erass1_audit.csv")

    g_ids = [r["source_id"] for r in g12]
    if len(set(g_ids)) != 12:
        return False, "Duplicate source_id in Gold 12"
    g_set = set(g_ids)
    if g_set & AS044_RESERVED_IDS:
        return False, f"Overlap with AS-044 reserved IDs: {g_set & AS044_RESERVED_IDS}"
    if BENCHMARK_PG1159_ID in g_set:
        return False, "PG 1159 benchmark WD 0121-756 must be excluded from Gold 12"
    ta_g = {r["source_id"] for r in ta if is_true(r["in_gold12"])}
    tb_g = {r["source_id"] for r in tb if is_true(r["in_gold12"])}
    if len(ta_g) != 7 or len(tb_g) != 5 or (ta_g & tb_g) or (ta_g | tb_g) != g_set:
        return False, f"Track A/B in_gold12 mismatch: {len(ta_g)}, {len(tb_g)}"
    return True, "Zero duplicate IDs, zero AS-044 overlap, benchmark excluded, exact 7+5=12 consistency"


def check_12_metadata_author_license() -> tuple[bool, str]:
    zen = json.loads((PACK_DIR / ".zenodo.json").read_text(encoding="utf-8"))
    cff = (PACK_DIR / "CITATION.cff").read_text(encoding="utf-8")
    lic = (PACK_DIR / "LICENSE").read_text(encoding="utf-8")
    readme = (PACK_DIR / "README.md").read_text(encoding="utf-8")

    creators = zen.get("creators", [])
    ok = (
        len(creators) == 1
        and creators[0].get("name") == "Russell, Sean"
        and "Slop Dealer Research Institute" in creators[0].get("affiliation", "")
        and "Perth, WA, Australia" in creators[0].get("affiliation", "")
        and zen.get("license") == "MIT"
        and 'family-names: "Russell"' in cff
        and 'given-names: "Sean"' in cff
        and "Slop Dealer Research Institute" in cff
        and "MIT License" in lic
        and "Sean Russell" in lic
        and "Sean Russell" in readme
        and "Slop Dealer Research Institute" in readme
    )
    if not ok:
        return False, "Author/affiliation/MIT license metadata check failed"
    return True, "Author (Sean Russell, Slop Dealer Research Institute, Perth, WA, Australia) and MIT license verified"


def check_13_readme_paper_structure() -> tuple[bool, str]:
    txt = (PACK_DIR / "README.md").read_text(encoding="utf-8")
    required_tokens = [
        "**Formula line:**",
        "## Abstract",
        "## 1. Key Discoveries and Results",
        "## 2. Observations, Data, and Sample Selection",
        "## 3. Methodology and Validation",
        "## 4. Discussion and Observational Follow-Up",
        "## 5. Data Availability and Reproducibility",
        "## 6. Acknowledgments and References",
        "## Changelog",
        "figures/fig1_xray_massgap_giants_and_supersoft_wd_hardness.png",
        "figures/fig2_live_gaia66m_tess_quiescence_and_wd_sed.png",
        "figures/gold12_xray_massgap_wd_cutout_sheet.png",
    ]
    missing = [tok for tok in required_tokens if tok not in txt]
    if missing:
        return False, f"README missing required journal sections/figures: {missing}"
    return True, "README matches Space Dealer astronomy journal structure with all 3 inline figures"


def check_14_lf_only_line_endings() -> tuple[bool, str]:
    crlf_files = []
    for p in iter_text_files():
        if b"\r\n" in p.read_bytes():
            crlf_files.append(p.relative_to(PACK_DIR).as_posix())
    if crlf_files:
        return False, f"CRLF detected in: {crlf_files}"
    return True, f"All {len(iter_text_files())} text files use strict LF line endings (0 CRLF)"


def check_15_zero_emdash_and_double_hyphen() -> tuple[bool, str]:
    hits = []
    emdash = "\u2014"
    double_h = " " + "-" + "-" + " "
    for p in iter_text_files():
        txt = p.read_text(encoding="utf-8")
        if emdash in txt:
            hits.append(f"emdash:{p.relative_to(PACK_DIR).as_posix()}")
        if double_h in txt:
            hits.append(f"double_hyphen:{p.relative_to(PACK_DIR).as_posix()}")
    if hits:
        return False, f"Punctuation hygiene violations: {hits}"
    return True, "Zero em-dashes and zero prose double-hyphens across all text files"


def check_16_zero_forbidden_token_leaks() -> tuple[bool, str]:
    hits = []
    patterns = []
    for tok in FORBIDDEN_LITERALS:
        pat_str = r"\b" + re.escape(tok) + r"\b" if tok.isdigit() else re.escape(tok)
        patterns.append((tok, re.compile(pat_str, re.IGNORECASE)))
    for p in iter_text_files():
        txt = p.read_text(encoding="utf-8")
        for tok, pat in patterns:
            if pat.search(txt):
                hits.append(f"{p.relative_to(PACK_DIR).as_posix()}:{tok}")
    if hits:
        return False, f"Forbidden token leaks: {hits}"
    return True, f"Zero forbidden hardware/spend/codename/path tokens across all {len(iter_text_files())} text files"


CHECKS = [
    ("01_required_files", check_01_required_files),
    ("02_manifest_sha256", check_02_manifest_sha256),
    ("03_figures_highres", check_03_figures_highres),
    ("04_track_a_51_catalog_invariants", check_04_track_a_51_catalog_invariants),
    ("05_track_a_flagships_bhl_vs_rscvn", check_05_track_a_flagships_bhl_vs_rscvn),
    ("06_track_b_62_allsky_audit", check_06_track_b_62_allsky_audit),
    ("07_track_b_hardness_knife_edge", check_07_track_b_hardness_knife_edge),
    ("08_track_b_teff_chasm_and_ultramassive", check_08_track_b_teff_chasm_and_ultramassive),
    ("09_track_b_flagship_wds", check_09_track_b_flagship_wds),
    ("10_gold12_sky_atlas_schema", check_10_gold12_sky_atlas_schema),
    ("11_zero_overlap_and_benchmark_exclusion", check_11_zero_overlap_and_benchmark_exclusion),
    ("12_metadata_author_license", check_12_metadata_author_license),
    ("13_readme_paper_structure", check_13_readme_paper_structure),
    ("14_lf_only_line_endings", check_14_lf_only_line_endings),
    ("15_zero_emdash_and_double_hyphen", check_15_zero_emdash_and_double_hyphen),
    ("16_zero_forbidden_token_leaks", check_16_zero_forbidden_token_leaks),
]


def main() -> int:
    passed = 0
    total = len(CHECKS)
    print(f"=== Space Dealer Study AS-045 Verification ({total} checks) ===")
    for name, fn in CHECKS:
        try:
            ok, msg = fn()
        except Exception as exc:
            ok, msg = False, f"Exception: {exc!r}"
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        print(f"[{status}] {name}: {msg}")
    print(f"=== SUMMARY: {passed}/{total} PASS ===")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())

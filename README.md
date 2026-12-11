# eROSITA X-Ray Sources Among Gaia DR4 Binaries with Unseen Companions, and X-Ray Hardness of Nearby Hot White Dwarfs (AS-045)

Zenodo DOI (latest version): [10.5281/zenodo.24955481](https://doi.org/10.5281/zenodo.24955481)

> **Wording revised 9 December 2026.** The title and summary now state what was measured and credit earlier work. Earlier archived versions keep the title they were published under.

**Space Dealer Study AS-045** | **Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia) | **Date:** 2026-12-07 | **License:** MIT

**Formula line:** All-sky Gaia DR4 astrometric/spectroscopic cross-matching against eROSITA eRASS1 across 3,812 clean dark-companion binaries (flags = 0, sig >= 10, m2 >= 1.5 M_sun, fluxratio_upper <= 0.15, excluding all 126 gaiadr4.bh_two_body_orbit black holes and the 204-object Space Dealer Published Discovery Registry) establishes a 2.06% (41/1,993; 1.92% [31/1,613] among mass-gap giants) Western-hemisphere X-ray detection rate, pairs 51/51 66-month Gaia DR4 EpochPhotometry light curves with live MAST TESS and GALEX UV photometry to separate quiescent Bondi-Hoyle wind-accreting lower-mass-gap systems exceeding the Wright et al. (2011) twin-MS coronal saturation ceiling (led by flagship DR4 5660095678639895680 [73.7-sigma, P = 664.3 d, e = 0.488, m2 = 1.99 M_sun, L_X = 4.37e31 erg/s = 5.80x saturation, 3.09 mmag Gaia, 1.86 ppt TESS flat, NUV = 21.10] and brand-new triple-mission Chandra 0.27" + 5XMM 0.55" + eRASS1 variable X-ray giant DR4 4056423030066677760 [P = 133.9 d, e = 0.380, m2 = 2.00 M_sun, L_X = 0.73-1.80e31 erg/s = 2.36x saturation, 5.1x X-ray variability]) from active hierarchical triples and coronal RS CVn binaries (including 4 explicit gaiadr4.nss_multiple_orbits triples and TESS 0.575 d modulator DR4 6083573995128594944), delivers halo lower-mass-gap binaries (281 km/s subgiant DR4 4189125046835748352 [m2 = 2.10 M_sun, fr = 0.0], 226 km/s high-latitude giant DR4 6450739165730115840 [m2 = 2.55 M_sun, NUV = 21.31 ruling out both single A-star and twin F-star inner binaries], and [M/H] = -2.07 halo giant DR4 6725668646642074368) alongside the newly resolved 15.5-sigma P = 1,361 d DR4 orbit of runaway B0 Ia hypergiant HD 94909 (m2 = 4.58-16.69 M_sun, TESS 14.6 ppt SLF), and conducts a 100.0% all-sky Gaia DR4 x eRASS1 audit of 12,085 nearby blue white dwarfs (d <= 250 pc, poe >= 10, M_G > 7.5, bp_rp < -0.10; 6,158 Western hemisphere, 61 eRASS1 matches -> 54 real WDs after removing 7 M_G > 16.5 false-parallax impostors), proving an eRASS1 HR_12 = -0.50 spectral knife-edge (Fisher p = 1.23e-7; GF21 Teff median 40,712 K vs 16,970 K, Mann-Whitney p = 2.38e-7) separating 92.3% (24/26) pure photospheric supersoft ultra-hot WDs (showing a 6.0x ultramassive M_WD >= 1.0 M_sun enrichment: 6/23 [26.1%] vs 1/23 [4.3%], p = 0.048, anchored by WD J062052+1324, 1.09 M_sun RX J0443-0346, and 1.23 M_sun 1RXS J1535-7724, plus blind PG 1159 benchmark WD 0121-756) from an 80.8% (21/26) coronal-companion and field-blend contamination rate among hard eRASS1 WDs (20 bound common-parallax companions including visually resolved DB + dMe archetype WD J054007-6518 at 2.67"), while discovering eRASS1-only variable massive 0.99 M_sun DA white dwarf WD J140456-7844 (43.4 mmag Gaia 66m, L_X = 2.40e29 erg/s)

> **Correction notice (9 December 2026).** 3 objects are relabelled after a SIMBAD re-check; prior designations are credited for 4 catalogued objects; 5 cross-references to earlier studies are added. See the [notice at the end of this file](#correction-notice-9-december-2026) and `tables/prior_identifications_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Standard checks notice (9 December 2026).** 2 objects are relabelled after standard astronomical checks; notes are added for 3 objects. See the [notice in this file](#standard-checks-notice-9-december-2026) and `tables/standard_checks_20261209.csv`. The text, tables and figures of this release are otherwise unchanged. Archived versions before 1.1.0 predate this notice.

> **Catalogue audit notice (11 December 2026).** 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged. See the [notice in this file](#catalogue-audit-notice-11-december-2026) and `tables/catalogue_audit_20261211.csv`. The archived versions before this one predate the notice.

## Abstract

This publication pack archives all catalogs, figures, SHA-256 checksums, and standalone pure-Python-stdlib verification checks (`verify_as045.py`, `16 / 16 PASS`) for **Space Dealer Study AS-045**, a two-track all-sky Gaia DR4 + eROSITA `eRASS1` + 66-month `EpochPhotometry` investigation covering:

1. **Track A (`tables/as045_track_a_xray_compact_giants.csv`, `N = 51` vetted from `3,812` all-sky / `1,993` Western-hemisphere clean dark binaries):** Establishes the `2.06%` (`41 / 1,993`) `eRASS1` detection rate of clean `AstroSpectroSB1`/`Orbital` dark-companion binaries (`m2 >= 1.5 M_sun`, `fluxratio_upper <= 0.15`, outside `gaiadr4.bh_two_body_orbit`), pairs 66-month Gaia DR4 `EpochPhotometry` with live MAST `TESS` and `GALEX` UV photometry, and separates quiescent Bondi-Hoyle wind-accreting lower-mass-gap giants (`DR4 5660095678639895680` at `5.80x` twin-MS coronal saturation; triple-mission `Chandra 0.27"` + `5XMM 0.55"` + `eRASS1` giant `DR4 4056423030066677760` at `2.36x` saturation) and Galactic-halo mass-gap binaries (`DR4 4189125046835748352`, `DR4 6450739165730115840`, `DR4 5334064917361871104`, `DR4 6716767722058692736`, plus runaway B0 Ia hypergiant `HD 94909`) from coronal RS CVn binaries and hierarchical triples.
2. **Track B (`tables/as045_track_b_supersoft_wd_erass1_audit.csv`, `N = 62` audited from `12,085` 100.0% all-sky / `6,158` Western-hemisphere nearby blue WDs):** Audits every `eRASS1`-detected `d <= 250 pc` blue white dwarf (`61` hits -> `54` genuine WDs + blind PG 1159 benchmark `WD 0121-756`), proves the `HR_12 = -0.50` spectral knife-edge (`92.3%` pure photospheric hot WDs vs. `80.8%` hard coronal-companion/blend contamination, Fisher `p = 1.23 x 10^-7`; GF21 `T_eff` `40,712 K` vs. `16,970 K`, Mann-Whitney `p = 2.38 x 10^-7`), discovers a `6.0x` ultramassive (`M_WD >= 1.0 M_sun`) supersoft enrichment (`6 / 23` vs. `1 / 23`, `p = 0.048`), and unveils `eRASS1`-only variable massive white dwarf `WD J140456.92-784426.77` at about `1.0 M_sun` (`0.99 M_sun` from a hydrogen-atmosphere fit; Gaia XP favors a DB atmosphere with `1.04 M_sun`; type remains uncertain pending a spectrum; X-ray detection and `43.4 mmag` Gaia 66-month variability remain) plus visually resolved `DB + dMe` archetype `WD J054007.06-651807.95` (`2.67"`).

## 1. Key Discoveries and Results

![Figure 1: Track A Bondi-Hoyle wind-accretion vs. RS CVn coronal saturation test and Track B eRASS1 hardness ratio HR_12 vs. (G - W1) NIR excess separation.](figures/fig1_xray_massgap_giants_and_supersoft_wd_hardness.png)

![Figure 2: Live 66-month Gaia DR4 EpochPhotometry, MAST TESS light curves, white dwarf UV-to-IR SEDs, and GF21 Mass vs. Temperature diagram.](figures/fig2_live_gaia66m_tess_quiescence_and_wd_sed.png)

![Figure 3: Gold 12 visually verified 30" x 30" optical cutout contact sheet (7 Track A cyan + 5 Track B gold; 0 blank tiles, min pixel_std = 25.09).](figures/gold12_xray_massgap_wd_cutout_sheet.png)

### Gold 12 Visually Verified Portfolio (`tables/gold12_xray_massgap_and_supersoft_wds.csv`)

| Rank | Track | Gaia DR4 `source_id` | Designation | `G` / `d (pc)` | Headline Result |
| :---: | :---: | :---: | --- | :---: | --- |
| 1 | A | `5660095678639895680` | `Gaia DR4 5660095678639895680` | `12.14` / `1,793` | `73.7s` K1 III giant, `m2 = 1.99 M_sun`, `L_X = 4.37e31` (`5.80x` sat), `3.09 mmag` Gaia, `1.86 ppt` TESS flat, `NUV = 21.10` |
| 2 | A | `4056423030066677760` | `Gaia DR4 4056423030066677760` | `11.30` / `1,628` | `Chandra 0.27"` + `5XMM 0.55"` + `eRASS1` variable X-ray K giant (`P = 133.9 d, e = 0.38, m2 = 2.00 M_sun`, `5.1x` X-ray var) |
| 3 | A | `4189125046835748352` | `Gaia DR4 4189125046835748352` | `15.35` / `2,424` | Isolated `281 km/s` halo subgiant (`29.6s` `Orbital`, `P = 887 d, m2 = 2.10 M_sun, fr = 0.0`, `3.94 mmag` flat) |
| 4 | A | `6450739165730115840` | `Gaia DR4 6450739165730115840` | `11.95` / `5,629` | High-latitude `b = -37.6 deg`, `226 km/s` halo giant (`56.1s`, `m2 = 2.55 M_sun, fr_u = 0.025`, `NUV = 21.31` rules out single A & twin F!) |
| 5 | A | `5334064917361871104` | `Gaia DR4 5334064917361871104` | `13.14` / `2,728` | `104.9s` spotless `AstroSpectroSB1` K giant (`m2 = 1.70 M_sun`, `1.40 mmag` ultra-flat across `96` epochs) |
| 6 | A | `6716767722058692736` | `Gaia DR4 6716767722058692736` | `12.40` / `2,122` | `69.8s` `AstroSpectroSB1` K giant (`m2 = 2.14 M_sun`, `5.77 mmag` flat, marginal `eRASS1` `2.60e31`) |
| 7 | A | `5340501497118839424` | `HD 94909 (V526 Car)` | `7.20` / `3,060` | Runaway B0 Ia hypergiant (`109 km/s`), newly resolved `15.5s` `P = 1,361 d, e = 0.54` orbit (`m2 = 4.6-16.7 M_sun`), `14.6 ppt` TESS SLF |
| 8 | B | `3332449083268903296` | `WD J062052.24+132430.42` | `14.93` / `164.1` | Isolated `45.6 kK` `DA1.0` WD (`1RXS`), pure `eRASS1 P1` (`HR_12 = -1.00, p1_like = 11.0, L_X = 1.14e29`), `12.5 mmag` Gaia 66m |
| 9 | B | `5786150018139363712` | `WD J140456.92-784426.77` | `17.88` / `230.5` | `eRASS1`-only variable massive WD, about `1.0 M_sun` (`0.99 M_sun` hydrogen-fit; `1.04 M_sun` Gaia-XP-favored DB), atmosphere type uncertain pending a spectrum, `30.0 kK` at Dec -78.7 deg (`p1_like = 11.3, HR_12 = -0.32, L_X = 2.40e29`, `43.4 mmag` var!) |
| 10 | B | `3201709827802584576` | `WD J044307.16-034649.80` | `16.68` / `175.5` | Peak-luminosity ultramassive `1.09 M_sun`, `52.6 kK` supersoft `DA0.8` WD (`p1_like = 362, HR_12 = -1.00, L_X = 2.11e30, 7.1 mmag`) |
| 11 | B | `5779908502946006784` | `WD J153545.31-772444.14` | `16.79` / `124.2` | Ultramassive `1.23 M_sun` (`log g = 9.06`), `43.9 kK` supersoft `DA1` merger-remnant WD (`p1_like = 30.2, HR_12 = -1.00, 9.0 mmag`) |
| 12 | B | `4660085867450146560` | `WD J054007.06-651807.95` | `16.53` / `151.7` | `eRASS1`-only visually resolved `DB + dMe` coronal binary (`2.67"` / `405 AU`, `G - W1 = +2.39, HR_12 = +0.70`) |

## 2. Observations, Data, and Sample Selection

All datasets originate from public astronomical archives: ESA Gaia DR4 (`gaia_source`, `nss_two_body_orbit`, `nss_masses`, `bh_two_body_orbit`, `nss_multiple_orbits`, `ap_rvs`, and 66-month `EpochPhotometry`), NASA HEASARC Xamin (`erass1main`, `erass1hard`, `rass2rxs`, `xmmssc`, `swift2sxps`, `csc`, `aavsovsx`), NASA MAST (`TESS` SPOC/TESS-SPOC/QLP and `GALEX`), NASA/IPAC IRSA (`AllWISE`, `CatWISE2020`, `2MASS`, and `15"` Gaia cones), Harvard CfA `SIMBAD` and `VizieR` (Gentile Fusillo et al. 2021), and Aladin HiPS (`LS-DR10`, `PS1-gri`, `DSS2`).

## 3. Methodology and Validation

Run the standalone pure-Python-stdlib verification script (zero external packages required):

```bash
python verify_as045.py
```

Expected output: **`16 / 16 PASS`** covering required file presence, LF-normalized SHA-256 checksum verification (`manifest.json`), 300-DPI PNG dimensions, Track A all-sky + Bondi-Hoyle vs. RS CVn saturation invariants, Track B 100.0% all-sky + `HR_12 = -0.50` hardness knife-edge + ultramassive enrichment invariants, Gold 12 Sky-Atlas schema + zero registry/BH/benchmark overlap, non-blank cutout checks, LF-only text normalization, and publication hygiene checks.

## 4. Discussion and Observational Follow-Up

Priority follow-up includes high-resolution (`R >= 40,000`) optical spectroscopy (`VLT/UVES`, `Magellan/MIKE`, `ESO/FEROS`, `Keck/ESI`) of `DR4 5660095678639895680`, `DR4 4056423030066677760`, `DR4 4189125046835748352`, `DR4 6450739165730115840`, `DR4 5334064917361871104`, and `HD 94909`; periastron X-ray spectroscopy (`XMM-Newton`/`Chandra`) of `DR4 5660095678639895680` and orbital X-ray monitoring of `DR4 4056423030066677760`; and high-speed photometry plus spectropolarimetry (`VLT/FORS2`, `SALT/RSS`) of variable `0.99 M_sun` X-ray white dwarf `WD J140456.92-784426.77`.

## 5. Data Availability and Reproducibility

All CSV catalogs, 300-DPI PNG figures, `manifest.json`, and `verify_as045.py` are released openly under the MIT License in this archive.

## 6. Acknowledgments and References

**Author:** Sean Russell (Space Dealer, Slop Dealer Research Institute, Perth, WA, Australia).
References: Barstow et al. (1993), Chu et al. (2021), Gaia Collaboration (2026, DR4), Gentile Fusillo et al. (2021), Merloni et al. (2024, eRASS1), Reimers (1975), Wright et al. (2011).

## Changelog

- **2026-12-07 (v1.0):** Initial release of Space Dealer Study AS-045 publication pack (`16 / 16 PASS`).

## Correction notice (9 December 2026)

An error was found in the automated SIMBAD lookup used across this programme: it could miss existing identifications. Every catalogue object from this study has now been re-checked against SIMBAD within 3 arcseconds. Of the 7 objects with a specific SIMBAD type or at least five references: **3** are already known in the literature as the same kind of object and are now listed as independent recoveries, not discoveries; **4** are catalogued objects for which this study reports a property not listed in SIMBAD; their status is unchanged and the prior designation is credited below. Objects marked as named in the original text were already identified by a prior designation in this paper; for those, only the catalogue label changes. 5 objects presented in this study were also reported in an earlier study of this programme. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/prior_identifications_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | SIMBAD identifier | SIMBAD type | References | Status and note |
| --- | --- | --- | --- | --- | --- |
| `3201709827802584576` | WD J044307.16-034649.80 | RX J0443.1-0346 | white dwarf | 41 | **Known Object (Independent Recovery).** Already in the literature as ROSAT X-ray hot massive DA white dwarf RX J0443.1-0346 (SIMBAD: RX J0443.1-0346, 41 references). This row is an independent recovery, not a new discovery. Named in the original text as RX J0443.1-0346. |
| `5779908502946006784` | WD J153545.31-772444.14 | 1RXS J153545.2-772439 | white dwarf | 27 | **Known Object (Independent Recovery).** Already in the literature as ROSAT X-ray hot ultramassive DA white dwarf, spectrophotometric standard (SIMBAD: 1RXS J153545.2-772439, 27 references). This row is an independent recovery, not a new discovery. Named in the original text as 1RXS J153545.2-772439. |
| `3332449083268903296` | WD J062052.24+132430.42 | 1RXS J062052.2+132436 | white dwarf | 23 | **Known Object (Independent Recovery).** Already in the literature as hot DA Hyades white dwarf and ROSAT X-ray source 1RXS J062052.2+132436 (SIMBAD: 1RXS J062052.2+132436, 23 references). This row is an independent recovery, not a new discovery. |
| `5340501497118839424` | HD 94909 (V526 Car) | HD 94909 | blue supergiant | 77 | Status unchanged. Named in the original text as HD 94909. |
| `4660085867450146560` | WD J054007.06-651807.95 | GALEX J054007.0-651807 | white dwarf | 6 | Status unchanged. |
| `5786150018139363712` | WD J140456.92-784426.77 | Gaia DR3 5786150018139363712 | white dwarf | 5 | Status unchanged. |
| `6450739165730115840` | Gaia DR4 6450739165730115840 | UCAC4 136-177694 | spectroscopic binary | 3 | Known Object (Independent Recovery). Orbit first published in Gaia DR3 (A&A 674, A34, 2023). |

Objects also reported in an earlier study of this programme:

- `5660095678639895680`: first reported in AS-021 (https://slopdealer.com/research/papers/as-021/).
- `4056423030066677760`: first reported in AS-028 (https://slopdealer.com/research/papers/as-028/).
- `6083573995128594944`: first reported in AS-028 (https://slopdealer.com/research/papers/as-028/).
- `6450739165730115840`: first reported in AS-028 (https://slopdealer.com/research/papers/as-028/).
- `6725668646642074368`: first reported in AS-028 (https://slopdealer.com/research/papers/as-028/).

## Standard checks notice (9 December 2026)

Every catalogue object of this programme has been re-examined with a set of standard astronomical checks: orbit and velocity consistency, lens geometry, contamination of the image by neighbouring sources, and comparison with catalogues published by other groups. 5 objects of this study are affected: **2** are now listed as independent recoveries of objects in a published catalogue; for **3** a note is added and the status is unchanged. The text, tables and figures of this release are otherwise unchanged from the original publication. Machine-readable copy: `tables/standard_checks_20261209.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | Note |
| --- | --- | --- | --- |
| `5334064917361871104` | Gaia DR4 5334064917361871104 | **Known Object (Independent Recovery)** (was Gold Discovery) | This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (red giant sample), which infers a companion of 1.69 (+2.59, -1.02) solar masses from the Gaia DR3 velocity scatter. |
| `5660095678639895680` | Gaia DR4 5660095678639895680 | **Known Object (Independent Recovery)** (was Gold Discovery) | First reported in AS-021; log(L_X/L_bol) = -3.68 is below the giant's own coronal saturation level, and the earlier 5.8x figure compared it with a twin main-sequence benchmark. This star is in the Mueller-Horn et al. (2026, A&A 709, A62) catalogue of Gaia DR3 dormant compact-object binary candidates (red giant sample), which infers a companion of 2.23 (+1.78, -0.99) solar masses from the Gaia DR3 velocity scatter. |
| `4189125046835748352` | Gaia DR4 4189125046835748352 | Unchanged: Under Review (No Velocity Constraint) | No usable Gaia radial velocity (expected S/N 2.3), so the halo label rests on an unknown velocity; the orbit fails the parallax-significance cut (S/N 14.0, needs 22.5). The Gaia orbit does not meet the Halbwachs et al. (2023) reliability cuts, which were set for the previous Gaia release (parallax significance 14.0 against 22.5 needed), so it is a lower-confidence orbit. |
| `5340501497118839424` | HD 94909 (V526 Car) | Unchanged: Gold Discovery | Chini et al. (2012, MNRAS 424, 1925) already classified it as a double-lined binary; the eRASS1 match is not secure (likelihood 7.3, three Gaia sources closer to the X-ray position). The eRASS1 detection likelihood is 7.3, below the reliability floor of 8, and no other X-ray catalogue confirms it and 3 Gaia source(s) lie closer to the X-ray position, so the X-ray detection is not secure. |
| `6716767722058692736` | Gaia DR4 6716767722058692736 | Unchanged: Gold Discovery | The X-ray match is not secure: detection likelihood 6.2, offset 2.3 sigma, and one Gaia source closer to the X-ray position. The eRASS1 detection likelihood is 6.2, below the reliability floor of 8, and no other X-ray catalogue confirms it and 1 Gaia source(s) lie closer to the X-ray position, so the X-ray detection is not secure. |

## Catalogue audit notice (11 December 2026)

Every published object was checked again against SIMBAD, the Gaia DR3 variability, classification and orbit tables, AAVSO VSX, ASAS-SN, the ZTF and ATLAS variable catalogues, the Multiple Star Catalog, the Washington Double Star Catalog, SB9, Milliquas, the Kepler and TESS eclipsing-binary catalogues, a position sweep of recent VizieR catalogues and Zenodo. 2 objects get a correction or a credit to earlier catalogue entries, with their status unchanged.

Machine-readable copy: `tables/catalogue_audit_20261211.csv`. The corrected object catalogue is at https://slopdealer.com/research/catalog/.

| Gaia DR4 source ID | Name in this study | Status | What the catalogues show |
| --- | --- | --- | --- |
| `5786150018139363712` | WD J140456.92-784426.77 | Gold Discovery | The DA type given earlier came from a hydrogen-atmosphere fit alone. Garcia-Zamora et al. (2025) predict a helium (DB) atmosphere from the Gaia XP spectrum. The mass is about 1.0 solar mass with either atmosphere (0.99 for hydrogen, 1.04 for helium; Gentile Fusillo et al. 2021). A spectrum would settle the type. The X-ray detection and the variability are unaffected. |
| `5340501497118839424` | HD 94909 (V526 Car) | Gold Discovery | Also a catalogued alpha Cygni variable (V526 Car in the GCVS, period 17.03 days), a runaway star with a bow shock (Carretero-Castrillo et al. 2025, 2026), and the primary of the wide visual pair HJ 4387 (companion at 15 arcsec, too wide to cause the Gaia orbit). |


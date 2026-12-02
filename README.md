<div align="center">

<img src="figures/avdhd_logo.svg" alt="AVDHD Logo" width="84" />

# AVDHD — Journal Paper Companion Artifacts

**Complete Feature Specifications, Architectural Diagrams, Evaluation Screenshots & Reference Tables**  
*Companion Repository for **Forensic Science International: Digital Investigation***

[![Journal](https://img.shields.io/badge/Journal-FSI%3A%20Digital%20Investigation-1D4ED8?style=for-the-badge)](https://www.sciencedirect.com/journal/forensic-science-international-digital-investigation)
[![Supervised Model](https://img.shields.io/badge/Supervised%20Model-26%20Features-10B981?style=for-the-badge)](#table-1-supervised-dll--module-scoring-model-26-features)
[![Few-Shot Classifier](https://img.shields.io/badge/Few--Shot%20Model-28%20Features-8B5CF6?style=for-the-badge)](#table-2-few-shot-prototypical-memory-image-classifier-28-features)
[![Figures & UI](https://img.shields.io/badge/Visuals-8%20Figures%20%E2%80%A2%2010%20Screenshots-F59E0B?style=for-the-badge)](#architectural--methodology-figures)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E?style=for-the-badge)](LICENSE)

> **Author:** Nouman Ilyas ([GitHub @anonveni98](https://github.com/anonveni98))  
> **Institution:** School of Electrical Engineering & Computer Science (SEECS), National University of Sciences and Technology (NUST), Islamabad, Pakistan  
> **Artifact Repository:** [https://github.com/anonveni98/AVDHD-Journal-Artifacts](https://github.com/anonveni98/AVDHD-Journal-Artifacts)

[Artifact Index](#artifact-index--citable-links) • [Table 1 (26 Features)](#table-1-supervised-dll--module-scoring-model-26-features) • [Table 2 (28 Features)](#table-2-few-shot-prototypical-memory-image-classifier-28-features) • [Listing 1](#listing-1-baseline-loading-and-dll-mode-pre-filter) • [Support Set](#few-shot-reference-support-set-n--20) • [Figures](#architectural--methodology-figures) • [Screenshots](#system-screenshots) • [Video Demo](#demonstration-video)

</div>

---

## Purpose & Code Availability

This repository hosts the **official companion artifacts** for the manuscript *"AVDHD: Advanced Volatile Artifact and DLL Hijacking Detection Suite in Windows Memory Forensics"* submitted to **Forensic Science International: Digital Investigation**.

It provides reviewers and readers with verifiable, transparent access to:
1. Complete mathematical and implementation specifications of both learning subsystems (**Table 1: 26-feature Supervised DLL/Module Scorer** and **Table 2: 28-feature Few-Shot Memory-Image Classifier**), verified directly against the implemented models and datasets.
2. High-resolution architectural and methodological **figures** illustrating kernel/user-space parsing, $O(1)$ baseline caching, dual scan modes, Tri-Vector risk fusion, and Few-Shot prototypical metric learning.
3. System **screenshots** across the Web GUI (Dark & Light modes), HTML forensic reports, and Rich Terminal CLI workflows.

> **Note on Source Code Availability:** The full AVDHD implementation repository ([https://github.com/anonveni98/AVDHD](https://github.com/anonveni98/AVDHD)) is currently maintained privately pending journal peer review and publication decisions. This companion repository contains all non-code analytical artifacts, specifications, figures, and visual evidence referenced in the paper.

---

## Artifact Index & Citable Links

Use the direct links below when citing specific tables, specifications, figures, or visual evidence in the manuscript:

| Artifact | Description | Direct Repository Link |
| :--- | :--- | :--- |
| **Repository Root** | Main companion artifact repository | [https://github.com/anonveni98/AVDHD-Journal-Artifacts](https://github.com/anonveni98/AVDHD-Journal-Artifacts) |
| **Complete Specification PDF** | 3-page typeset specification of Table 1 & Table 2 | [`artifacts/AVDHD_Github_Artifacts.pdf`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/AVDHD_Github_Artifacts.pdf) |
| **Listing 1 (Code Listing PDF)** | Supplementary Code Listing: Baseline Loading & DLL-Mode Pre-Filter | [`artifacts/AVDHD_listing.pdf`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/AVDHD_listing.pdf) |
| **Table 1 (Markdown & CSV)** | 26-feature Supervised DLL / Module Scoring Model | [`artifacts/table1_supervised_26_features.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table1_supervised_26_features.md) • [`.csv`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table1_supervised_26_features.csv) |
| **Table 2 (Markdown & CSV)** | 28-feature Few-Shot Memory-Image Classifier & Fisher Weights | [`artifacts/table2_fewshot_28_features.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table2_fewshot_28_features.md) • [`.csv`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table2_fewshot_28_features.csv) |
| **Support Set Listing** | 20-image reference support set (10 Benign vs. 10 Malicious) | [`artifacts/support_set_20_images.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/support_set_20_images.md) |
| **Architectural Figures** | 8 high-resolution PNG diagrams (`Fig. 1` – `Fig. 8`) | [`figures/`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/tree/main/figures) |
| **System Screenshots** | 10 high-resolution Web GUI, Report & CLI captures | [`screenshots/`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/tree/main/screenshots) |
| **Video Walkthrough** | Tool demonstration video *(coming soon)* | [`demo/`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/tree/main/demo) |

---

## Table 1: Supervised DLL / Module Scoring Model (26 Features)

The supervised module scorer (`DLLScoringEngine`) trains a **Random Forest** (`dll_hijack_rf.pkl`; 150 trees, max depth 12, balanced class weights) and a **LightGBM** classifier (`dll_hijack_lgbm.pkl`; 200 estimators, learning rate 0.05, max depth 8, balanced class weights) over the 26-feature schema (`models/feature_names.json`). In the training dataset (`features_dataset.csv`, $n = 51{,}742$ rows: $49{,}332$ benign and $2{,}410$ hijacked), path-context and threat-intelligence indicators account for 100% of fitted model splits; only the 10 synthetic export-forwarding proxy PE binaries contribute non-zero structural PE values during training, while at inference time PE features are populated whenever a module binary is carved from memory via `windows.dumpfiles`.

> **Citable File:** [`artifacts/table1_supervised_26_features.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table1_supervised_26_features.md) | **CSV:** [`artifacts/table1_supervised_26_features.csv`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table1_supervised_26_features.csv)

| # | Group | Feature Name | Type / CSV Range | Extraction Rule / Definition | RF Imp. / LGBM Splits |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | Path Context | `is_system_path` | Binary `{0, 1}` | `1` if normalized lowercase path starts with a trusted Windows prefix (`c:\windows\system32\`, `syswow64\`, `winsxs\`, `program files\`, `program files (x86)\`, `programdata\`, `windows\systemapps\` in training; `scoring_engine.py` adds 8 Windows subpaths); else `0`. | `0.1790` / `83` |
| 2 | Path Context | `is_temp_or_user_dir` | Binary `{0, 1}` | `1` if normalized path contains `appdata`, `temp`, `downloads`, or `users` and `is_system_path = 0`; else `0`. | `0.0561` / `198` |
| 3 | Path Context | `is_same_dir_as_parent_exe` | Binary `{0, 1}` (CSV: `0`) | `1` if `dirname(dll_path) = dirname(host_exe_path)` (non-empty) and `is_system_path = 0`; else `0`. Constant `0` in CSV (`0 / 51,742` non-zero); evaluated live at runtime. | `0.0000` / `0` |
| 4 | Path Context | `is_network_or_unc_path` | Binary `{0, 1}` | `1` if normalized path starts with `\\` or contains `unc\`; else `0`. | `0.0147` / `2` |
| 5 | Path Context | `path_depth` | Integer (`2–10`) | Count of backslash path separators (`\`) after normalizing forward slashes to backslashes. | `0.0268` / `271` |
| 6 | Threat Intel | `is_known_baseline` | Binary `{0, 1}` | `1` if the module matches the clean Windows baseline catalog (`vanilla_windows_*.db`); else `0`. | `0.0383` / `69` |
| 7 | Threat Intel | `is_hijacklibs_target` | Binary `{0, 1}` | `1` if lowercase `dll_name` appears in the ingested HijackLibs catalog (`hijacklibs.json`, or 14-DLL fallback list); else `0`. | `0.1575` / `8` |
| 8 | Threat Intel | `hijacklibs_mismatch` | Binary `{0, 1}` | `1` if `is_hijacklibs_target = 1` and `is_system_path = 0` (vulnerable library loaded outside system directories); else `0`. | `0.2634` / `199` |
| 9 | Threat Intel | `has_known_proxy_vulnerability` | Binary `{0, 1}` | `1` if `is_system_path = 0` and `dll_name` is in `{version.dll, dbghelp.dll, cryptbase.dll, uxtheme.dll, dxgi.dll, wldp.dll}` during training (expanded to 19 targets in `scoring_engine.py`); else `0`. | `0.0003` / `22` |
| 10 | Threat Intel | `mitre_technique_id` | Ordinal `{0, 1, 2, 3}` (CSV: `{0, 1}`) | Encodes ATT&CK mapping: `2` (`T1574.002` side-loading) if `is_same_dir_as_parent_exe = 1` and `is_hijacklibs_target = 1`; `1` (`T1574.001` search-order) if `hijacklibs_mismatch = 1`; `0` otherwise. | `0.2637` / `0` |
| 11 | Static PE | `file_size` | Integer (bytes; CSV: `{0, 5632}`) | File size in bytes on disk (`os.path.getsize`); `0` if absent or `< 64` bytes. Non-zero in 10 synthetic proxy rows in CSV. | `0.0000` / `0` |
| 12 | Static PE | `num_sections` | Integer (CSV: `{0, 3}`) | Count of PE sections (`len(pe.sections)` via `pefile`, or COFF header `NumberOfSections` fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 13 | Static PE | `text_section_entropy` | Float `[0, 8]` (CSV: `{0, 0.1458}`) | Shannon entropy $`H = -\sum_{b=0}^{255} p_b \log_2 p_b`$ of section `.text` or code (first section if absent; first 4,096 bytes in fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 14 | Static PE | `max_section_entropy` | Float `[0, 8]` (CSV: `{0, 7.8034}`) | Maximum Shannon entropy across all parsed PE sections (whole binary in pure-Python fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 15 | Static PE | `has_high_entropy` | Binary `{0, 1}` | `1` if `max_section_entropy > 6.8`; else `0`. Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 16 | Static PE | `num_exported_functions` | Integer (CSV: `0`) | Count of exported symbols in `DIRECTORY_ENTRY_EXPORT.symbols`. Constant `0` in training CSV. | `0.0000` / `0` |
| 17 | Static PE | `has_forwarded_exports` | Binary `{0, 1}` (CSV: `0`) | `1` if `forwarded_export_count > 0` (or `system32` + `.dll` string match in fallback); else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 18 | Static PE | `forwarded_export_count` | Integer (CSV: `0`) | Number of export symbols carrying a non-empty forwarder string (sets `5` on fallback trigger). Constant `0` in CSV. | `0.0000` / `0` |
| 19 | Static PE | `num_imported_functions` | Integer (CSV: `0`) | Total imported functions across all descriptors in `DIRECTORY_ENTRY_IMPORT`. Constant `0` in CSV. | `0.0000` / `0` |
| 20 | Static PE | `num_imported_dlls` | Integer (CSV: `0`) | Number of imported DLL descriptors (`len(DIRECTORY_ENTRY_IMPORT)`). Constant `0` in CSV. | `0.0000` / `0` |
| 21 | Static PE | `suspicious_api_count` | Integer (CSV: `0`) | Count of imported APIs matching a 20-function watchlist (`VirtualAlloc`, `VirtualAllocEx`, `VirtualProtect`, `VirtualProtectEx`, `WriteProcessMemory`, `CreateRemoteThread`, `NtUnmapViewOfSection`, `WinExec`, `ShellExecuteA`, `ShellExecuteW`, `CreateProcessA`, `CreateProcessW`, `LoadLibraryA`, `LoadLibraryW`, `LoadLibraryExA`, `LoadLibraryExW`, `GetProcAddress`, `SetWindowsHookExA`, `SetWindowsHookExW`, `QueueUserAPC`). Constant `0` in CSV. | `0.0000` / `0` |
| 22 | Static PE | `has_authenticode_signature` | Binary `{0, 1}` (CSV: `0`) | `1` if Optional Header Security Directory (`DATA_DIRECTORY[4]`) has `VirtualAddress > 0` and `Size > 0`; else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 23 | Static PE | `size_of_image` | Integer (bytes; CSV: `{0, 32768}`) | PE Optional Header `SizeOfImage` field in bytes. Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 24 | Static PE | `size_of_code` | Integer (bytes; CSV: `0`) | PE Optional Header `SizeOfCode` field in bytes. Constant `0` in CSV. | `0.0000` / `0` |
| 25 | Static PE | `has_tls_callbacks` | Binary `{0, 1}` (CSV: `0`) | `1` if Optional Header TLS Directory (`DATA_DIRECTORY[9]`) has `VirtualAddress > 0` and `Size > 0`; else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 26 | Static PE | `dll_characteristics` | Integer bitmask (CSV: `{0, 352}`) | Raw `OPTIONAL_HEADER.DllCharacteristics` bitmask (ASLR, DEP/NX, CFG, etc.). Non-zero in 10 CSV rows. | `0.0000` / `0` |

---

## Table 2: Few-Shot Prototypical Memory-Image Classifier (28 Features)

The few-shot classifier (`FewShotForensicEngine`) summarizes an entire memory image as a 28-dimensional vector $`\mathbf{x} \in \mathbb{R}^{28}`$ spanning Process/PID (7), Executable (7), Loaded DLL (9), and Composite Cross-Vector (5) indicators. On the $`N = 20`$ support set (10 benign, 10 malicious), each feature is z-score standardized using support mean $`\mu_j`$ and standard deviation $`\sigma_j`$ (clamped to `1.0` when $`\sigma_j = 0`$). Class prototypes $`\mathbf{c}_{\text{ben}}`$ and $`\mathbf{c}_{\text{mal}}`$ equal the standardized class means, and normalized Fisher discriminant weights are given by:

```math
w_j = \frac{\tilde{w}_j}{\sum_{r=1}^{28} \tilde{w}_r}, \qquad \tilde{w}_j = \frac{(\mu_{\text{mal},j}^{(z)} - \mu_{\text{ben},j}^{(z)})^2}{\sigma_{\text{ben},j}^{(z)2} + \sigma_{\text{mal},j}^{(z)2} + 10^{-4}}, \qquad d_k(\mathbf{z}) = \sqrt{\sum_{j=1}^{28} w_j (z_j - c_{k,j})^2}
```

Class probabilities are emitted via softmax over $`-d_k / T`$ with $`T = 1.2`$. Let $`\mathcal{P}`$ denote the enumerated `windows.pslist` process set, $`\mathcal{P}_{\text{inj}}`$ the set of distinct PIDs returned by `windows.malfind` across the top 8 candidate PIDs, $`s_{\text{exe}}(p)`$ the heuristic process score, $`\mathcal{E}_{\text{flag}} = \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 2\}`$, and $`\mathcal{D}_{\text{flag}}`$ the set of DLL instances scoring $`s_{\text{dll}}(d) \ge 30`$ across the inspected PIDs. Asterisks (`*`) mark zero-variance features whose standardization denominator $`\sigma_j`$ is clamped to `1.0`.

> **Citable File:** [`artifacts/table2_fewshot_28_features.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table2_fewshot_28_features.md) | **CSV:** [`artifacts/table2_fewshot_28_features.csv`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/table2_fewshot_28_features.csv)

| # | Group | Feature Name | Formula / Extraction Definition | Support $`\mu \pm \sigma`$ | Weight $`w_j`$ | Empirical Note |
| :-: | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | PID Telemetry | `proc_count` | $`\max(1, \lvert \mathcal{P} \rvert)`$ from `windows.pslist`. | `81.60 ± 12.58` | `0.0008` | Weak separator |
| 2 | PID Telemetry | `proc_anomalous_ratio` | $`\lvert \mathcal{E}_{\text{flag}} \rvert / \text{proc\_count}`$, where $`\mathcal{E}_{\text{flag}} = \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 2\}`$. | `0.038 ± 0.052` | `0.0625` | Core separator |
| 3 | PID Telemetry | `proc_injected_count` | $`\lvert \mathcal{P}_{\text{inj}} \rvert`$: distinct PIDs with `windows.malfind` hits across top 8 candidates. | `0.15 ± 0.48` | `0.0134` | Sparse in support |
| 4 | PID Telemetry | `proc_scripting_count` | Processes whose name is in `SCRIPTING_INTERPRETERS` (12 LOLBin names). | `1.90 ± 1.45` | `0.0006` | Weak separator |
| 5 | PID Telemetry | `proc_masquerading_count` | Processes with name in `STANDARD_SYSTEM_PROCS` and `is_system_path = False`. | `0.00 ± 1.00*` | `0.0000` | Constant 0 |
| 6 | PID Telemetry | `proc_max_risk_score` | $`\max_{p \in \mathcal{P}} \min(25 \cdot s_{\text{exe}}(p), 100)`$. | `66.25 ± 39.75` | `0.0677` | Top 4 weight |
| 7 | PID Telemetry | `proc_high_risk_pid_count` | $`\lvert \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 3\} \rvert`$. | `3.10 ± 4.46` | `0.0559` | Duplicate of #12 |
| 8 | EXE Telemetry | `exe_baseline_violation_count` | Non-trusted processes unrecognized by `is_proc_known` (14-char `EPROCESS` tolerance). | `3.05 ± 4.48` | `0.0521` | Core separator |
| 9 | EXE Telemetry | `exe_baseline_violation_ratio` | `exe_baseline_violation_count / proc_count`. | `0.037 ± 0.052` | `0.0583` | Core separator |
| 10 | EXE Telemetry | `exe_user_dir_count` | Non-trusted processes in user directories (`is_user_dir = True`). | `0.85 ± 0.96` | `0.0186` | Moderate signal |
| 11 | EXE Telemetry | `exe_mean_risk` | Mean heuristic score $`\frac{1}{\lvert \mathcal{P} \rvert} \sum_{p \in \mathcal{P}} s_{\text{exe}}(p)`$ (`0.0` if empty). | `0.215 ± 0.258` | `0.0630` | Top 5 weight |
| 12 | EXE Telemetry | `exe_high_risk_count` | Set equal to `proc_high_risk_pid_count` ($`\lvert \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 3\} \rvert`$). | `3.10 ± 4.46` | `0.0559` | Duplicate of #7 |
| 13 | EXE Telemetry | `exe_unlinked_hidden_count` | `1.0` if $`\lvert \mathcal{P}_{\text{inj}} \rvert > 0 \land \lvert \mathcal{P} \rvert < 30`$; else `0.0`. | `0.00 ± 1.00*` | `0.0000` | Constant 0 |
| 14 | EXE Telemetry | `exe_malware_name_match` | Matches against ATT&CK `T\d{4}` regex, attack paths, or 25 malware keywords. | `0.55 ± 1.47` | `0.0200` | Name-leakage risk |
| 15 | DLL Telemetry | `dll_total_count` | Fixed at `450.0` when `mem_image_path` is set; else $`\max(1, 15 \cdot \lvert \mathcal{D}_{\text{flag}} \rvert)`$. | `450.0 ± 1.00*` | `0.0000` | Constant 450 |
| 16 | DLL Telemetry | `dll_baseline_violation_count` | $`d \in \mathcal{D}_{\text{flag}}`$ whose reasons cite baseline ($`s_{\text{dll}} \ge 30`$). | `3.00 ± 8.06` | `0.0196` | Scaled copy of #17 |
| 17 | DLL Telemetry | `dll_baseline_violation_ratio` | `dll_baseline_violation_count / max(1, dll_total_count)`. | `0.0067 ± 0.0179` | `0.0196` | Equal $`w_j`$ to #16 |
| 18 | DLL Telemetry | `dll_user_dir_count` | $`d \in \mathcal{D}_{\text{flag}}`$ loaded from user-writable paths (`is_user_dir`). | `3.85 ± 7.38` | `0.0317` | Moderate signal |
| 19 | DLL Telemetry | `dll_proxy_target_count` | $`d \in \mathcal{D}_{\text{flag}}`$ matching `KNOWN_PROXY_TARGETS` (19 target DLLs). | `0.20 ± 0.60` | `0.0152` | Identical to #20 |
| 20 | DLL Telemetry | `dll_side_loading_count` | $`d \in \mathcal{D}_{\text{flag}}`$ whose reasons cite proxying or non-system. | `0.20 ± 0.60` | `0.0152` | Identical to #19 |
| 21 | DLL Telemetry | `dll_max_score` | $`\max_{d \in \mathcal{D}_{\text{flag}}} s_{\text{dll}}(d)`$ (`0.0` if $`\mathcal{D}_{\text{flag}} = \emptyset`$; capped at `100`). | `29.25 ± 31.55` | `0.0520` | Core DLL signal |
| 22 | DLL Telemetry | `dll_affected_pids_ratio` | $`\lvert \{\text{pid}(d) : d \in \mathcal{D}_{\text{flag}}\} \rvert / \text{proc\_count}`$. | `0.0137 ± 0.0210` | `0.0163` | Moderate signal |
| 23 | DLL Telemetry | `dll_high_risk_count` | $`\lvert \{d \in \mathcal{D}_{\text{flag}} : s_{\text{dll}}(d) \ge 50\} \rvert`$. | `2.65 ± 7.07` | `0.0199` | Moderate signal |
| 24 | Composite | `composite_artifact_density` | $`(\lvert \mathcal{E}_{\text{flag}} \rvert + \lvert \mathcal{D}_{\text{flag}} \rvert) / \text{proc\_count}`$. | `0.095 ± 0.132` | `0.0726` | Top 3 weight |
| 25 | Composite | `composite_injection_ratio` | $`\lvert \mathcal{P}_{\text{inj}} \rvert / \text{proc\_count}`$. | `0.0017 ± 0.0054` | `0.0134` | Sparse in support |
| 26 | Composite | `composite_threat_magnitude` | $`\min(1.0,\ 0.4 \cdot \text{proc\_max\_risk\_score}/100 + 0.4 \cdot \text{dll\_max\_score}/100 + 0.2\lvert \mathcal{P}_{\text{inj}} \rvert)`$. | `0.412 ± 0.304` | `0.0835` | Top 2 weight |
| 27 | Composite | `composite_baseline_conformance` | $`\max(0.0,\ 1.0 - (\text{exe\_baseline\_violation\_count} + \text{dll\_baseline\_violation\_count}) / \max(10,\ \text{proc\_count} + \text{dll\_total\_count}))`$. | `0.9887 ± 0.0171` | `0.0673` | Benign-higher |
| 28 | Composite | `composite_entropy_index` | $`\min(1.0,\ 0.15 \cdot \text{proc\_high\_risk\_pid\_count} + 0.25\lvert \mathcal{P}_{\text{inj}} \rvert)`$. | `0.343 ± 0.371` | `0.1049` | Highest weight |

---

## Listing 1: Baseline Loading and DLL-Mode Pre-Filter

Supplementary Python implementation of the baseline loader (`load_known_artifacts` in `src/utils/db.py`) and the exact-match DLL-mode pre-filter (`run_dll_mode` in `src/main.py`).

> **Citable PDF:** [`artifacts/AVDHD_listing.pdf`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/AVDHD_listing.pdf)

```python
# src/utils/db.py
def _norm(val):
    if not val:
        return ''
    return str(val).strip().lower().replace('/', '\\')

def load_known_artifacts(conn, table_name=None):
    tbl = get_metadata_table(conn, preferred_table=table_name)
    cur = conn.cursor()
    cur.execute(f"SELECT file_name_lower, file_path_lower FROM {tbl}")
    rows = cur.fetchall()
    names = set()
    name_path = set()
    name_to_paths = {}
    for name, path in rows:
        if not name:
            continue
        n_name = _norm(name)
        n_path = _norm(path)
        names.add(n_name)
        name_path.add((n_name, n_path))
        name_to_paths.setdefault(n_name, set()).add(n_path)
    return names, name_path, name_to_paths

# src/main.py, run_dll_mode (normalize_path applies the same
# normalisation as _norm), once per row of windows.dlllist
name_lower = normalize_path(dll_name)
path_lower = normalize_path(dll_path)
if (name_lower, path_lower) in known_name_path:
    clean_count += 1
    result = {..., "status": "clean", "score": 0,
              "reasons": ["Exact baseline match (pre-filtered)"], ...}
    all_results.append(result)
    continue
```

---

## Few-Shot Reference Support Set ($N = 20$)

> **Citable File:** [`artifacts/support_set_20_images.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/artifacts/support_set_20_images.md)

| Class | Sample IDs | Reference Memory Dumps |
| :---: | :--- | :--- |
| **Benign ($N=10$)** | `BENIGN_01` – `BENIGN_10` | `Clean_njRAT.dmp`, `DESKTOP-BHAU49S-20261005-092145.dmp`, `DESKTOP-FP0CBD7-20260923-090410.dmp`, `ShadowHammer_CLEAN.dmp`, `Shylock_Clean.dmp`, `TrojanCovter_CLEAN_11.dmp`, `Poweliks_11.dmp`, `URLSnif_WikiLoader_DESKTOP-BHAU49S-20261005-102354.dmp`, `PlugXzoo.dmp`, `AgentTesla.dmp` |
| **Malicious ($N=10$)** | `MALICIOUS_01` – `MALICIOUS_10` | `ACRStealer_LummaStelaer_ValleyRAT_DESKTOP-TEQHNA3-20261006-093241.dmp`, `BumbleBee.dmp`, `DarkME_hydra.dmp`, `Emotet-6217dc5a.dmp`, `LokiBot.dmp`, `PikaBot_DESKTOP-5NGUJT2-20260924-053038.dmp`, `VIDAR_DESKTOP-FP0CBD7-20260923-101607.dmp`, `DarkHydrus.dmp`, `njRAT.dmp`, `wannacry.raw` |

---

## Architectural & Methodology Figures

All publication figures are stored in [`figures/`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/tree/main/figures).

### Figure 1 — Graphical Abstract
High-level overview of the AVDHD memory forensics pipeline: ingesting raw `.raw`/`.dmp`/`.vmem` images, performing $O(1)$ baseline triage against compiled Windows & xCyclopedia catalogs, branching into Fast or Deep Scan modes, and applying Tri-Vector ML scoring plus 28-D Few-Shot metric classification.
<p align="center">
  <img src="figures/01_graphical_abstract.png" alt="Figure 1: AVDHD Graphical Abstract" width="95%">
</p>

### Figure 2 — End-to-End System Architecture
Detailed architectural decomposition across offline baseline preparation (Section A), memory input & preprocessing (Section B), baseline triage (Section C), decoupled Fast/Deep execution modes (Section D), artifact-level risk fusion (Section E), dump-level Few-Shot analysis (Section F), and analyst reporting (Section G).
<p align="center">
  <img src="figures/02_system_architecture.png" alt="Figure 2: AVDHD End-to-End System Architecture" width="98%">
</p>

### Figure 3 — Windows Kernel & User-Space Memory Structures
Kernel-space (`_EPROCESS`, `_MMVAD` AVL tree, `_FILE_OBJECT`, `_SECTION_OBJECT_POINTERS`) and user-space (`PEB`, `_PEB_LDR_DATA`, `_LDR_DATA_TABLE_ENTRY`) structures traversed by Volatility 3 plugins (`pslist`, `malfind`, `dumpfiles`, `dlllist`), highlighting 14-character `ImageFileName` truncation and dual-section (`.img` vs. `.dat`) alignment differences.
<p align="center">
  <img src="figures/03_windows_memory_structures.png" alt="Figure 3: Windows Memory Structures" width="92%">
</p>

### Figure 4 — Baseline Compilation & In-Memory Hash Caching
ETL workflow transforming clean Windows 10/11 reference inventories and Strontic xCyclopedia catalogs into deduplicated, indexed SQLite databases (`dll`, `exe`, `com`, `mega`) loaded into three $O(1)$ in-memory hash structures (`known_names`, `known_paths_by_name`, `known_name_path`).
<p align="center">
  <img src="figures/04_baseline_caching.png" alt="Figure 4: Baseline Compilation and In-Memory Hash Caching" width="92%">
</p>

### Figure 5 — Decoupled Dual Scan Engines (Fast vs. Deep)
Comparison of the Fast Scan engine (metadata-only in-memory triage with zero disk writes) and the two-phase Deep Scan engine (candidate manifest followed by selective `windows.dumpfiles` carving, PE offset remapping, SHA-256 hashing, and structural ML scoring).
<p align="center">
  <img src="figures/05_dual_scan_engines.png" alt="Figure 5: Dual Scan Engines" width="92%">
</p>

### Figure 6 — Tri-Vector Analysis & Risk Fusion
Multi-vector scoring architecture combining **Vector 1** (execution path & baseline context), **Vector 2** (HijackLibs vulnerability catalog matching), and **Vector 3** (26-feature structural PE LightGBM / Random Forest inference) into a calibrated risk score and tier.
<p align="center">
  <img src="figures/06_trivector_risk_fusion.png" alt="Figure 6: Tri-Vector Analysis and Risk Fusion" width="90%">
</p>

### Figure 7 — Few-Shot Prototypical Metric Learning Engine
End-to-end pipeline of the small-sample memory-image classifier: support-set prototype construction ($N = 20$), z-score standardization, Fisher discriminant weighting, temperature-calibrated softmax inference ($T = 1.2$), nearest-exemplar retrieval, and Leave-One-Out Cross-Validation (LOOCV).
<p align="center">
  <img src="figures/07_fewshot_metric_learning.png" alt="Figure 7: Few-Shot Metric Learning Engine" width="94%">
</p>

### Figure 8 — Heuristic Triage & Threat Intelligence Corroboration
Local baseline triage and heuristic scoring rules feeding into selective artifact carving, ML PE inference, and external VirusTotal SHA-256 consensus / crowdsourced YARA corroboration.
<p align="center">
  <img src="figures/08_threat_intel_corroboration.png" alt="Figure 8: Heuristic Triage and Threat Intelligence Corroboration" width="94%">
</p>

---

## System Screenshots

All screenshots are stored in [`screenshots/`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/tree/main/screenshots).

### 1. Web Dashboard & Memory Scan Configuration
| **Fig. S1 — Forensic Intelligence Dashboard** | **Fig. S2 — Memory Forensics Scan Configuration** |
| :---: | :---: |
| ![Dashboard Overview](screenshots/01_dashboard_overview.png) | ![Memory Scan Config](screenshots/02_memory_scan_config.png) |
| *Displays active SQLite baseline databases (`DLL`, `EXE`, `COM`, `MEGA`) with record counts and sizes.* | *Scan target selector (`DLL`, `EXE`, `COM`), PID filtering, Fast/Deep mode toggle, and live SSE stream.* |

### 2. Interactive Extraction & Tri-Vector ML Scoring
| **Fig. S3 — Selective Artifact Extraction (Dark Mode)** | **Fig. S4 — Bulk ML Scoring Stream (DarkHydrus / MustangPanda)** |
| :---: | :---: |
| ![DLL Extraction](screenshots/03_dll_extraction_dark.png) | ![ML Scoring Dark](screenshots/04_ml_scoring_dark.png) |
| *Two-phase Deep Scan UI showing ranked suspicious DLLs (e.g., `T1055.001.dll`) with selective carving.* | *Real-time ML scoring across carved `.img` artifacts with risk scores and HTML report generation.* |

| **Fig. S5 — Explainable ML Verdict & MITRE ATT&CK Driver Attribution** |
| :---: |
| ![Explainable ML Verdict](screenshots/05_ml_verdict_explainable.png) |
| *Displays Threat Score (`75% CRITICAL-RISK`), MITRE `T1574.001` mapping, and explainable HijackLibs drivers.* |

### 3. Few-Shot Metric Learning Classifier (PIDs, EXEs & DLLs)
| **Fig. S6 — Few-Shot Execution Stream** | **Fig. S7 — Classification Verdict & Support Exemplars** |
| :---: | :---: |
| ![Few-Shot Stream](screenshots/06_fewshot_stream_dark.png) | ![Few-Shot Verdict](screenshots/07_fewshot_verdict_dark.png) |
| *Live telemetry extraction across anomalous PIDs, baseline EXEs, and suspicious DLLs (`DarkHydrus.dmp`).* | *Benign/Malicious prototype distances, attribution breakdown, $k$-NN support exemplars, and evidence tables.* |

### 4. Threat Intelligence, HTML Report & Rich Terminal CLI
| **Fig. S8 — VirusTotal Threat Intelligence Stream** | **Fig. S9 — Interactive Dark-Mode HTML Forensic Report** |
| :---: | :---: |
| ![VirusTotal Intel](screenshots/08_virustotal_threat_intel.png) | ![HTML Forensic Report](screenshots/09_html_forensic_report.png) |
| *Multi-vendor SHA-256 reputation lookups across carved `.img`/`.dat` binaries (`T1055.001.dll`).* | *Exportable report summarizing baseline anomalies, `windows.malfind` injections, and hex dumps.* |

| **Fig. S10 — Interactive Rich Terminal CLI (`WannaCry` EXE & Malfind Scan)** |
| :---: |
| ![CLI Scan](screenshots/10_cli_terminal_scan.png) |
| *Menu-driven CLI displaying baseline EXE violations (`WannaCry.EXE`, `@WanaDecryptor`) and `PAGE_EXECUTE_READWRITE` injections.* |

---

## Demonstration Video

> **Status:** *Upcoming* — See [`demo/README.md`](https://github.com/anonveni98/AVDHD-Journal-Artifacts/blob/main/demo/README.md). A complete walkthrough video demonstrating end-to-end tool operation will be added here.

---

## Citation

If you use or reference these artifacts, feature tables, or diagrams in your research, please cite:

```bibtex
@mastersthesis{ilyas2026avdhd,
  author  = {Nouman Ilyas},
  title   = {AVDHD: Advanced Volatile Artifact and DLL Hijacking Detection Suite in Windows Memory Forensics},
  school  = {School of Electrical Engineering and Computer Science (SEECS), National University of Sciences and Technology (NUST)},
  address = {Islamabad, Pakistan},
  year    = {2026},
  url     = {https://github.com/anonveni98/AVDHD-Journal-Artifacts}
}
```

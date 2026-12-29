# Table 1: Supervised DLL / Module Scoring Model (26 Features)

**Companion Artifact for *[Journal of Computer Science and Technology (JCST)](https://jcst.ict.ac.cn/)***  
**Model Artifacts:** Random Forest (`dll_hijack_rf.pkl`; 150 trees, max depth 12, balanced class weights) and LightGBM (`dll_hijack_lgbm.pkl`; 200 estimators, learning rate 0.05, max depth 8, balanced class weights) over the 26-feature schema (`models/feature_names.json`).  
**Training Matrix:** `features_dataset.csv` ($n = 51{,}742$ rows: $49{,}332$ benign, $2{,}410$ hijacked).

> In the training dataset, path-context and threat-intelligence indicators account for 100% of fitted model splits; only the 10 synthetic export-forwarding proxy PE binaries contribute non-zero structural PE values during training, while at inference time PE features are populated whenever a module binary is carved from memory via `windows.dumpfiles`.

---

## Complete 26-Feature Specification

### Group A: Execution & Path Context Features (5 Features)

| # | Feature Name | Type / CSV Range | Extraction Rule / Definition | RF Imp. / LGBM Splits |
| :-: | :--- | :--- | :--- | :---: |
| 1 | `is_system_path` | Binary `{0, 1}` | `1` if normalized lowercase path starts with a trusted Windows prefix (`c:\windows\system32\`, `syswow64\`, `winsxs\`, `program files\`, `program files (x86)\`, `programdata\`, `windows\systemapps\` in training; `scoring_engine.py` adds 8 Windows subpaths); else `0`. | `0.1790` / `83` |
| 2 | `is_temp_or_user_dir` | Binary `{0, 1}` | `1` if normalized path contains `appdata`, `temp`, `downloads`, or `users` and `is_system_path = 0`; else `0`. | `0.0561` / `198` |
| 3 | `is_same_dir_as_parent_exe` | Binary `{0, 1}` (CSV: `0`) | `1` if `dirname(dll_path) = dirname(host_exe_path)` (non-empty) and `is_system_path = 0`; else `0`. Constant `0` in CSV (`0 / 51,742` non-zero); evaluated live at runtime. | `0.0000` / `0` |
| 4 | `is_network_or_unc_path` | Binary `{0, 1}` | `1` if normalized path starts with `\\` or contains `unc\`; else `0`. | `0.0147` / `2` |
| 5 | `path_depth` | Integer (`2–10`) | Count of backslash path separators (`\`) after normalizing forward slashes to backslashes. | `0.0268` / `271` |

### Group B: Threat Intelligence & Baseline Features (5 Features)

| # | Feature Name | Type / CSV Range | Extraction Rule / Definition | RF Imp. / LGBM Splits |
| :-: | :--- | :--- | :--- | :---: |
| 6 | `is_known_baseline` | Binary `{0, 1}` | `1` if the module matches the clean Windows baseline catalog (`vanilla_windows_*.db`); else `0`. | `0.0383` / `69` |
| 7 | `is_hijacklibs_target` | Binary `{0, 1}` | `1` if lowercase `dll_name` appears in the ingested HijackLibs catalog (`hijacklibs.json`, or 14-DLL fallback list); else `0`. | `0.1575` / `8` |
| 8 | `hijacklibs_mismatch` | Binary `{0, 1}` | `1` if `is_hijacklibs_target = 1` and `is_system_path = 0` (vulnerable library loaded outside system directories); else `0`. | `0.2634` / `199` |
| 9 | `has_known_proxy_vulnerability` | Binary `{0, 1}` | `1` if `is_system_path = 0` and `dll_name` is in `{version.dll, dbghelp.dll, cryptbase.dll, uxtheme.dll, dxgi.dll, wldp.dll}` during training (expanded to 19 targets in `scoring_engine.py`); else `0`. | `0.0003` / `22` |
| 10 | `mitre_technique_id` | Ordinal `{0, 1, 2, 3}` (CSV: `{0, 1}`) | Encodes ATT&CK mapping: `2` (`T1574.002` side-loading) if `is_same_dir_as_parent_exe = 1` and `is_hijacklibs_target = 1`; `1` (`T1574.001` search-order) if `hijacklibs_mismatch = 1`; `0` otherwise. | `0.2637` / `0` |

### Group C: Static PE Structural & Binary Metadata Features (16 Features)

*Zero-filled unless a carved binary $\ge 64\text{ B}$ is supplied.*

| # | Feature Name | Type / CSV Range | Extraction Rule / Definition | RF Imp. / LGBM Splits |
| :-: | :--- | :--- | :--- | :---: |
| 11 | `file_size` | Integer (bytes; CSV: `{0, 5632}`) | File size in bytes on disk (`os.path.getsize`); `0` if absent or `< 64` bytes. Non-zero in 10 synthetic proxy rows in CSV. | `0.0000` / `0` |
| 12 | `num_sections` | Integer (CSV: `{0, 3}`) | Count of PE sections (`len(pe.sections)` via `pefile`, or COFF header `NumberOfSections` fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 13 | `text_section_entropy` | Float `[0, 8]` (CSV: `{0, 0.1458}`) | Shannon entropy $`H = -\sum_{b=0}^{255} p_b \log_2 p_b`$ of section `.text` or code (first section if absent; first 4,096 bytes in fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 14 | `max_section_entropy` | Float `[0, 8]` (CSV: `{0, 7.8034}`) | Maximum Shannon entropy across all parsed PE sections (whole binary in pure-Python fallback). Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 15 | `has_high_entropy` | Binary `{0, 1}` | `1` if `max_section_entropy > 6.8`; else `0`. Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 16 | `num_exported_functions` | Integer (CSV: `0`) | Count of exported symbols in `DIRECTORY_ENTRY_EXPORT.symbols`. Constant `0` in training CSV. | `0.0000` / `0` |
| 17 | `has_forwarded_exports` | Binary `{0, 1}` (CSV: `0`) | `1` if `forwarded_export_count > 0` (or `system32` + `.dll` string match in fallback); else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 18 | `forwarded_export_count` | Integer (CSV: `0`) | Number of export symbols carrying a non-empty forwarder string (sets `5` on fallback trigger). Constant `0` in CSV. | `0.0000` / `0` |
| 19 | `num_imported_functions` | Integer (CSV: `0`) | Total imported functions across all descriptors in `DIRECTORY_ENTRY_IMPORT`. Constant `0` in CSV. | `0.0000` / `0` |
| 20 | `num_imported_dlls` | Integer (CSV: `0`) | Number of imported DLL descriptors (`len(DIRECTORY_ENTRY_IMPORT)`). Constant `0` in CSV. | `0.0000` / `0` |
| 21 | `suspicious_api_count` | Integer (CSV: `0`) | Count of imported APIs matching a 20-function watchlist (`VirtualAlloc`, `VirtualAllocEx`, `VirtualProtect`, `VirtualProtectEx`, `WriteProcessMemory`, `CreateRemoteThread`, `NtUnmapViewOfSection`, `WinExec`, `ShellExecuteA`, `ShellExecuteW`, `CreateProcessA`, `CreateProcessW`, `LoadLibraryA`, `LoadLibraryW`, `LoadLibraryExA`, `LoadLibraryExW`, `GetProcAddress`, `SetWindowsHookExA`, `SetWindowsHookExW`, `QueueUserAPC`). Constant `0` in CSV. | `0.0000` / `0` |
| 22 | `has_authenticode_signature` | Binary `{0, 1}` (CSV: `0`) | `1` if Optional Header Security Directory (`DATA_DIRECTORY[4]`) has `VirtualAddress > 0` and `Size > 0`; else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 23 | `size_of_image` | Integer (bytes; CSV: `{0, 32768}`) | PE Optional Header `SizeOfImage` field in bytes. Non-zero in 10 CSV rows. | `0.0000` / `0` |
| 24 | `size_of_code` | Integer (bytes; CSV: `0`) | PE Optional Header `SizeOfCode` field in bytes. Constant `0` in CSV. | `0.0000` / `0` |
| 25 | `has_tls_callbacks` | Binary `{0, 1}` (CSV: `0`) | `1` if Optional Header TLS Directory (`DATA_DIRECTORY[9]`) has `VirtualAddress > 0` and `Size > 0`; else `0`. Constant `0` in CSV. | `0.0000` / `0` |
| 26 | `dll_characteristics` | Integer bitmask (CSV: `{0, 352}`) | Raw `OPTIONAL_HEADER.DllCharacteristics` bitmask (ASLR, DEP/NX, CFG, etc.). Non-zero in 10 CSV rows. | `0.0000` / `0` |

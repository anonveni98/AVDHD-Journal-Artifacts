# Table 2: Few-Shot Prototypical Memory-Image Classifier (28 Features)

**Companion Artifact for *[Journal of Computer Science and Technology (JCST)](https://jcst.ict.ac.cn/)***  
**Model Artifact:** `models/fewshot_model.json` ($`N = 20`$ support set: `10` benign, `10` malicious)

## Mathematical Formulation

The few-shot classifier summarizes an entire memory image as a 28-dimensional vector $`\mathbf{x} \in \mathbb{R}^{28}`$ spanning Process/PID (7), Executable (7), Loaded DLL (9), and Composite Cross-Vector (5) indicators. Each feature is z-score standardized using support mean $`\mu_j`$ and standard deviation $`\sigma_j`$ (clamped to `1.0` when $`\sigma_j = 0`$). Class prototypes $`\mathbf{c}_{\text{ben}}`$ and $`\mathbf{c}_{\text{mal}}`$ equal the standardized class means, and normalized Fisher discriminant weights are given by:

```math
w_j = \frac{\tilde{w}_j}{\sum_{r=1}^{28} \tilde{w}_r}, \qquad \tilde{w}_j = \frac{(\mu_{\text{mal},j}^{(z)} - \mu_{\text{ben},j}^{(z)})^2}{\sigma_{\text{ben},j}^{(z)2} + \sigma_{\text{mal},j}^{(z)2} + 10^{-4}}, \qquad d_k(\mathbf{z}) = \sqrt{\sum_{j=1}^{28} w_j (z_j - c_{k,j})^2}
```

Class probabilities are emitted via softmax over $`-d_k / T`$ with $`T = 1.2`$. Let $`\mathcal{P}`$ denote the enumerated `windows.pslist` process set, $`\mathcal{P}_{\text{inj}}`$ the set of distinct PIDs returned by `windows.malfind` across the top 8 candidate PIDs, $`s_{\text{exe}}(p)`$ the heuristic process score, $`\mathcal{E}_{\text{flag}} = \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 2\}`$, and $`\mathcal{D}_{\text{flag}}`$ the set of DLL instances scoring $`s_{\text{dll}}(d) \ge 30`$ across the inspected PIDs.

---

## Complete 28-Feature Specification & Fitted Fisher Weights

*Asterisks (`*`) mark zero-variance features whose standardization denominator $`\sigma_j`$ is clamped to `1.0`.*

### Group 1: Process / PID Telemetry Features (7 Features)

| # | Feature Name | Formula / Extraction Definition | Support $`\mu \pm \sigma`$ | Weight $`w_j`$ | Empirical Note |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 1 | `proc_count` | $`\max(1, \lvert \mathcal{P} \rvert)`$ from `windows.pslist`. | `81.60 ± 12.58` | `0.0008` | Weak separator |
| 2 | `proc_anomalous_ratio` | $`\lvert \mathcal{E}_{\text{flag}} \rvert / \text{proc\_count}`$, where $`\mathcal{E}_{\text{flag}} = \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 2\}`$. | `0.038 ± 0.052` | `0.0625` | Core separator |
| 3 | `proc_injected_count` | $`\lvert \mathcal{P}_{\text{inj}} \rvert`$: distinct PIDs with `windows.malfind` hits across top 8 candidates. | `0.15 ± 0.48` | `0.0134` | Sparse in support |
| 4 | `proc_scripting_count` | Processes whose name is in `SCRIPTING_INTERPRETERS` (12 LOLBin names). | `1.90 ± 1.45` | `0.0006` | Weak separator |
| 5 | `proc_masquerading_count` | Processes with name in `STANDARD_SYSTEM_PROCS` and `is_system_path = False`. | `0.00 ± 1.00*` | `0.0000` | Constant 0 |
| 6 | `proc_max_risk_score` | $`\max_{p \in \mathcal{P}} \min(25 \cdot s_{\text{exe}}(p), 100)`$. | `66.25 ± 39.75` | `0.0677` | Top 4 weight |
| 7 | `proc_high_risk_pid_count` | $`\lvert \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 3\} \rvert`$. | `3.10 ± 4.46` | `0.0559` | Duplicate of #12 |

### Group 2: Executable (EXE) Telemetry Features (7 Features)

| # | Feature Name | Formula / Extraction Definition | Support $`\mu \pm \sigma`$ | Weight $`w_j`$ | Empirical Note |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 8 | `exe_baseline_violation_count` | Non-trusted processes unrecognized by `is_proc_known` (14-char `EPROCESS` tolerance). | `3.05 ± 4.48` | `0.0521` | Core separator |
| 9 | `exe_baseline_violation_ratio` | `exe_baseline_violation_count / proc_count`. | `0.037 ± 0.052` | `0.0583` | Core separator |
| 10 | `exe_user_dir_count` | Non-trusted processes in user directories (`is_user_dir = True`). | `0.85 ± 0.96` | `0.0186` | Moderate signal |
| 11 | `exe_mean_risk` | Mean heuristic score $`\frac{1}{\lvert \mathcal{P} \rvert} \sum_{p \in \mathcal{P}} s_{\text{exe}}(p)`$ (`0.0` if empty). | `0.215 ± 0.258` | `0.0630` | Top 5 weight |
| 12 | `exe_high_risk_count` | Set equal to `proc_high_risk_pid_count` ($`\lvert \{p \in \mathcal{P} : s_{\text{exe}}(p) \ge 3\} \rvert`$). | `3.10 ± 4.46` | `0.0559` | Duplicate of #7 |
| 13 | `exe_unlinked_hidden_count` | `1.0` if $`\lvert \mathcal{P}_{\text{inj}} \rvert > 0 \land \lvert \mathcal{P} \rvert < 30`$; else `0.0`. | `0.00 ± 1.00*` | `0.0000` | Constant 0 |
| 14 | `exe_malware_name_match` | Matches against ATT&CK `T\d{4}` regex, attack paths, or 25 malware keywords. | `0.55 ± 1.47` | `0.0200` | Name-leakage risk |

### Group 3: Loaded DLL Telemetry Features (9 Features)

| # | Feature Name | Formula / Extraction Definition | Support $`\mu \pm \sigma`$ | Weight $`w_j`$ | Empirical Note |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 15 | `dll_total_count` | Fixed at `450.0` when `mem_image_path` is set; else $`\max(1, 15 \cdot \lvert \mathcal{D}_{\text{flag}} \rvert)`$. | `450.0 ± 1.00*` | `0.0000` | Constant 450 |
| 16 | `dll_baseline_violation_count` | $`d \in \mathcal{D}_{\text{flag}}`$ whose reasons cite baseline ($`s_{\text{dll}} \ge 30`$). | `3.00 ± 8.06` | `0.0196` | Scaled copy of #17 |
| 17 | `dll_baseline_violation_ratio` | `dll_baseline_violation_count / max(1, dll_total_count)`. | `0.0067 ± 0.0179` | `0.0196` | Equal $`w_j`$ to #16 |
| 18 | `dll_user_dir_count` | $`d \in \mathcal{D}_{\text{flag}}`$ loaded from user-writable paths (`is_user_dir`). | `3.85 ± 7.38` | `0.0317` | Moderate signal |
| 19 | `dll_proxy_target_count` | $`d \in \mathcal{D}_{\text{flag}}`$ matching `KNOWN_PROXY_TARGETS` (19 target DLLs). | `0.20 ± 0.60` | `0.0152` | Identical to #20 |
| 20 | `dll_side_loading_count` | $`d \in \mathcal{D}_{\text{flag}}`$ whose reasons cite proxying or non-system. | `0.20 ± 0.60` | `0.0152` | Identical to #19 |
| 21 | `dll_max_score` | $`\max_{d \in \mathcal{D}_{\text{flag}}} s_{\text{dll}}(d)`$ (`0.0` if $`\mathcal{D}_{\text{flag}} = \emptyset`$; capped at `100`). | `29.25 ± 31.55` | `0.0520` | Core DLL signal |
| 22 | `dll_affected_pids_ratio` | $`\lvert \{\text{pid}(d) : d \in \mathcal{D}_{\text{flag}}\} \rvert / \text{proc\_count}`$. | `0.0137 ± 0.0210` | `0.0163` | Moderate signal |
| 23 | `dll_high_risk_count` | $`\lvert \{d \in \mathcal{D}_{\text{flag}} : s_{\text{dll}}(d) \ge 50\} \rvert`$. | `2.65 ± 7.07` | `0.0199` | Moderate signal |

### Group 4: Composite Cross-Vector Features (5 Features)

| # | Feature Name | Formula / Extraction Definition | Support $`\mu \pm \sigma`$ | Weight $`w_j`$ | Empirical Note |
| :-: | :--- | :--- | :---: | :---: | :--- |
| 24 | `composite_artifact_density` | $`(\lvert \mathcal{E}_{\text{flag}} \rvert + \lvert \mathcal{D}_{\text{flag}} \rvert) / \text{proc\_count}`$. | `0.095 ± 0.132` | `0.0726` | Top 3 weight |
| 25 | `composite_injection_ratio` | $`\lvert \mathcal{P}_{\text{inj}} \rvert / \text{proc\_count}`$. | `0.0017 ± 0.0054` | `0.0134` | Sparse in support |
| 26 | `composite_threat_magnitude` | $`\min(1.0,\ 0.4 \cdot \text{proc\_max\_risk\_score}/100 + 0.4 \cdot \text{dll\_max\_score}/100 + 0.2\lvert \mathcal{P}_{\text{inj}} \rvert)`$. | `0.412 ± 0.304` | `0.0835` | Top 2 weight |
| 27 | `composite_baseline_conformance` | $`\max(0.0,\ 1.0 - (\text{exe\_baseline\_violation\_count} + \text{dll\_baseline\_violation\_count}) / \max(10,\ \text{proc\_count} + \text{dll\_total\_count}))`$. | `0.9887 ± 0.0171` | `0.0673` | Benign-higher |
| 28 | `composite_entropy_index` | $`\min(1.0,\ 0.15 \cdot \text{proc\_high\_risk\_pid\_count} + 0.25\lvert \mathcal{P}_{\text{inj}} \rvert)`$. | `0.343 ± 0.371` | `0.1049` | Highest weight |

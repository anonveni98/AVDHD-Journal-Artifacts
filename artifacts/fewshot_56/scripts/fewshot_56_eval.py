#!/usr/bin/env python3
"""
Portable 56-image Few-Shot Extraction & Evaluation Script for AVDHD.

Usage (offline reproducibility from shipped 28-D feature cache):
    python3 -I scripts/fewshot_56_eval.py .

Usage (with raw memory dumps + AVDHD source to extract uncached profiles):
    python3 -I scripts/fewshot_56_eval.py . --avdhd-root /path/to/AVDHD --dumps-root /path/to/Memory_Dumps

Folder-qualified cache keys (<folder>___<stem>.json) keep duplicate filenames
(Generated/Benign vs. Generated/TheZoo for AgentTesla.dmp and PlugXzoo.dmp)
strictly separated.
"""

import argparse
import csv
import json
import math
import sys
import time
import warnings
from pathlib import Path

import numpy as np

warnings.filterwarnings("ignore")

FEATURE_COLUMNS = [
    "proc_count",
    "proc_anomalous_ratio",
    "proc_injected_count",
    "proc_scripting_count",
    "proc_masquerading_count",
    "proc_max_risk_score",
    "proc_high_risk_pid_count",
    "exe_baseline_violation_count",
    "exe_baseline_violation_ratio",
    "exe_user_dir_count",
    "exe_mean_risk",
    "exe_high_risk_count",
    "exe_unlinked_hidden_count",
    "exe_malware_name_match",
    "dll_total_count",
    "dll_baseline_violation_count",
    "dll_baseline_violation_ratio",
    "dll_user_dir_count",
    "dll_proxy_target_count",
    "dll_side_loading_count",
    "dll_max_score",
    "dll_affected_pids_ratio",
    "dll_high_risk_count",
    "composite_artifact_density",
    "composite_injection_ratio",
    "composite_threat_magnitude",
    "composite_baseline_conformance",
    "composite_entropy_index",
]

# Fixed 20-image reference support set (10 benign, 10 malicious)
SUPPORT_SPECS = {
    ("Generated/Benign", "Clean_njRAT.dmp"),
    ("Generated/Benign", "DESKTOP-BHAU49S-20261005-092145.dmp"),
    ("Generated/Benign", "DESKTOP-FP0CBD7-20260923-090410.dmp"),
    ("Generated/Benign", "ShadowHammer_CLEAN.dmp"),
    ("Generated/Benign", "Shylock_Clean.dmp"),
    ("Generated/Benign", "TrojanCovter_CLEAN_11.dmp"),
    ("Generated/Benign", "Poweliks_11.dmp"),
    ("Generated/Benign", "URLSnif_WikiLoader_DESKTOP-BHAU49S-20261005-102354.dmp"),
    ("Generated/Benign", "PlugXzoo.dmp"),
    ("Generated/Benign", "AgentTesla.dmp"),
    ("Generated/MalwareBazaar", "ACRStealer_LummaStelaer_ValleyRAT_DESKTOP-TEQHNA3-20261006-093241.dmp"),
    ("Generated/MalwareBazaar", "BumbleBee.dmp"),
    ("Generated/MalwareBazaar", "DarkME_hydra.dmp"),
    ("Generated/MalwareBazaar", "Emotet-6217dc5a.dmp"),
    ("Generated/MalwareBazaar", "LokiBot.dmp"),
    ("Generated/MalwareBazaar", "PikaBot_DESKTOP-5NGUJT2-20260924-053038.dmp"),
    ("Generated/MalwareBazaar", "VIDAR_DESKTOP-FP0CBD7-20260923-101607.dmp"),
    ("Generated/TheZoo", "DarkHydrus.dmp"),
    ("Generated/TheZoo", "njRAT.dmp"),
    ("Downloaded/Malicious", "wannacry.raw"),
}


def wilson_ci(k: int, n: int, z: float = 1.96) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    denom = 1.0 + z**2 / n
    center = (p + z**2 / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z**2 / (4.0 * n)) / n) / denom
    return [round(max(0.0, center - half) * 100.0, 1), round(min(1.0, center + half) * 100.0, 1)]


def metrics_from_preds(y_true: list[int], y_pred: list[int]) -> dict:
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    n = len(y_true)
    acc = (tp + tn) / n if n else 0.0
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    spec = tn / (tn + fp) if (tn + fp) else 0.0
    f1 = 2.0 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    return {
        "n": n,
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "accuracy": round(acc * 100.0, 2),
        "accuracy_ci95": wilson_ci(tp + tn, n),
        "precision": round(prec * 100.0, 2),
        "recall": round(rec * 100.0, 2),
        "specificity": round(spec * 100.0, 2),
        "f1": round(f1 * 100.0, 2),
    }


def fit_and_predict(
    train_recs: list[dict],
    query_rec: dict,
    cols: list[str],
    use_fisher: bool = True,
    k_nn: int | None = None,
) -> tuple[int, float, float, float]:
    X = np.array([[r["features"][c] for c in cols] for r in train_recs], dtype=np.float64)
    y = np.array([r["label"] for r in train_recs], dtype=int)
    mu = np.mean(X, axis=0)
    sd = np.std(X, axis=0)
    sd[sd == 0] = 1.0
    Xn = (X - mu) / sd
    p_ben = np.mean(Xn[y == 0], axis=0)
    p_mal = np.mean(Xn[y == 1], axis=0)
    if use_fisher:
        v_ben = np.var(Xn[y == 0], axis=0)
        v_mal = np.var(Xn[y == 1], axis=0)
        w = ((p_mal - p_ben) ** 2) / (v_ben + v_mal + 1e-4)
        s = np.sum(w)
        w = w / s if s > 0 else np.ones(len(cols)) / len(cols)
    else:
        w = np.ones(len(cols)) / len(cols)

    q = (np.array([query_rec["features"][c] for c in cols], dtype=np.float64) - mu) / sd
    if k_nn is not None:
        dists = np.sqrt(np.sum(((Xn - q) ** 2) * w, axis=1))
        idx = np.argsort(dists)[:k_nn]
        pred = 1 if np.sum(y[idx]) >= (k_nn / 2.0) else 0
        return pred, 0.0, 0.0, 0.5

    db = float(np.sqrt(np.sum(((q - p_ben) ** 2) * w)))
    dm = float(np.sqrt(np.sum(((q - p_mal) ** 2) * w)))
    pm = math.exp(-dm / 1.2) / (math.exp(-db / 1.2) + math.exp(-dm / 1.2))
    return (1 if dm < db or pm >= 0.5 else 0), round(db, 4), round(dm, 4), round(pm, 4)


def extract_missing_profile(avdhd_root: Path, dump_path: Path, db_path: Path, folder: str, name: str, label: int, role: str) -> dict:
    sys.path.insert(0, str(avdhd_root))
    from src.utils.fewshot_engine import get_fewshot_engine

    t0 = time.time()
    eng = get_fewshot_engine()
    prof = eng.extract_forensic_profile(
        mem_image_path=str(dump_path),
        db_path=str(db_path),
        use_cache=False,
    )
    prof["_meta"] = {
        "folder": folder,
        "name": name,
        "label": label,
        "role": role,
        "elapsed_s": round(time.time() - t0, 2),
    }
    return prof


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate AVDHD 28-D few-shot classifier across all 56 valid images.")
    parser.add_argument("supp_dir", nargs="?", default=".", help="Path to supplementary root directory")
    parser.add_argument("--avdhd-root", type=Path, default=None, help="Optional AVDHD source path for uncached dumps")
    parser.add_argument("--dumps-root", type=Path, default=None, help="Optional memory-dumps root directory")
    parser.add_argument("--out", type=Path, default=None, help="Output JSON path (default: <supp_dir>/data/fewshot_56_results.json)")
    args = parser.parse_args()

    supp_dir = Path(args.supp_dir).resolve()
    manifest_csv = supp_dir / "data" / "corpus_manifest.csv"
    cache_dir = supp_dir / "data" / "fewshot_56_cache"
    out_json = args.out or (supp_dir / "data" / "fewshot_56_results.json")

    with manifest_csv.open(newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if "excluded" not in r.get("role", "").lower()]

    profiles = []
    for r in rows:
        folder = r["folder"]
        name = r["name"]
        label = 1 if r["label"].lower() == "malicious" else 0
        role = r["role"]
        stem = Path(name).stem
        safe_key = f"{folder.replace('/', '_')}___{stem}"
        cache_file = cache_dir / f"{safe_key}.json"

        if not cache_file.exists():
            if args.avdhd_root and args.dumps_root:
                dump_path = args.dumps_root / folder / name
                db_path = args.avdhd_root / "databases" / "vanilla_windows_mega.db"
                cache_dir.mkdir(parents=True, exist_ok=True)
                prof = extract_missing_profile(args.avdhd_root, dump_path, db_path, folder, name, label, role)
                cache_file.write_text(json.dumps(prof, indent=2), encoding="utf-8")
            else:
                raise FileNotFoundError(
                    f"Missing cached feature profile {cache_file}. Provide --avdhd-root and --dumps-root to extract."
                )

        data = json.loads(cache_file.read_text(encoding="utf-8"))
        profiles.append({
            "folder": folder,
            "name": name,
            "label": label,
            "label_name": r["label"],
            "role": role,
            "safe_key": safe_key,
            "features": data["features"],
            "raw_process_count": data.get("raw_process_count", 0),
            "flagged_pids_count": len(data.get("flagged_pids", [])),
            "flagged_exes_count": len(data.get("flagged_exes", [])),
            "flagged_dlls_count": len(data.get("flagged_dlls", [])),
            "injected_pids_count": len(data.get("injected_pids", [])),
        })

    support_20 = [r for r in profiles if (r["folder"], r["name"]) in SUPPORT_SPECS]
    heldout_36 = [r for r in profiles if (r["folder"], r["name"]) not in SUPPORT_SPECS]
    assert len(support_20) == 20 and len(heldout_36) == 36, (
        f"Unexpected split sizes: support={len(support_20)}, heldout={len(heldout_36)}"
    )

    cols_all = list(FEATURE_COLUMNS)
    cols_no_leak = [c for c in FEATURE_COLUMNS if c != "exe_malware_name_match"]

    # 1. Held-out 36 evaluation trained on fixed 20-image support set
    heldout_details = []
    y_h = [r["label"] for r in heldout_36]
    p_h_fisher, p_h_noleak, p_h_eq, p_h_1nn, p_h_rule, p_h_ge3, p_h_inj = [], [], [], [], [], [], []
    for r in heldout_36:
        pr, db, dm, pm = fit_and_predict(support_20, r, cols_all, use_fisher=True)
        pr_nl, _, _, _ = fit_and_predict(support_20, r, cols_no_leak, use_fisher=True)
        pr_eq, _, _, _ = fit_and_predict(support_20, r, cols_all, use_fisher=False)
        pr_1nn, _, _, _ = fit_and_predict(support_20, r, cols_all, use_fisher=True, k_nn=1)
        has_flag = 1 if (r["flagged_pids_count"] > 0 or r["flagged_exes_count"] > 0 or r["flagged_dlls_count"] > 0) else 0
        ge3_pids = 1 if r["flagged_pids_count"] >= 3 else 0
        any_inj = 1 if r["injected_pids_count"] >= 1 else 0
        p_h_fisher.append(pr)
        p_h_noleak.append(pr_nl)
        p_h_eq.append(pr_eq)
        p_h_1nn.append(pr_1nn)
        p_h_rule.append(has_flag)
        p_h_ge3.append(ge3_pids)
        p_h_inj.append(any_inj)
        heldout_details.append({
            "folder": r["folder"],
            "name": r["name"],
            "true": r["label_name"],
            "procs": r["raw_process_count"],
            "flagged_pids": r["flagged_pids_count"],
            "flagged_dlls": r["flagged_dlls_count"],
            "injected": r["injected_pids_count"],
            "pred_fisher": "MALICIOUS" if pr else "BENIGN",
            "d_ben": db,
            "d_mal": dm,
            "p_mal": pm,
            "pred_no_name_leak": "MALICIOUS" if pr_nl else "BENIGN",
            "pred_1nn": "MALICIOUS" if pr_1nn else "BENIGN",
            "rule_any_flagged": has_flag,
        })

    # 2. Full 56-image LOOCV
    y_56 = [r["label"] for r in profiles]
    p_56_fisher, p_56_noleak, p_56_eq, p_56_1nn, p_56_3nn, p_56_rule, p_56_ge3, p_56_inj = [], [], [], [], [], [], [], []
    all_56_details = []
    for i, r in enumerate(profiles):
        tr = profiles[:i] + profiles[i + 1 :]
        pr, db, dm, pm = fit_and_predict(tr, r, cols_all, use_fisher=True)
        pr_nl, _, _, _ = fit_and_predict(tr, r, cols_no_leak, use_fisher=True)
        pr_eq, _, _, _ = fit_and_predict(tr, r, cols_all, use_fisher=False)
        pr_1nn, _, _, _ = fit_and_predict(tr, r, cols_all, use_fisher=True, k_nn=1)
        pr_3nn, _, _, _ = fit_and_predict(tr, r, cols_all, use_fisher=True, k_nn=3)
        has_flag = 1 if (r["flagged_pids_count"] > 0 or r["flagged_exes_count"] > 0 or r["flagged_dlls_count"] > 0) else 0
        ge3_pids = 1 if r["flagged_pids_count"] >= 3 else 0
        any_inj = 1 if r["injected_pids_count"] >= 1 else 0
        p_56_fisher.append(pr)
        p_56_noleak.append(pr_nl)
        p_56_eq.append(pr_eq)
        p_56_1nn.append(pr_1nn)
        p_56_3nn.append(pr_3nn)
        p_56_rule.append(has_flag)
        p_56_ge3.append(ge3_pids)
        p_56_inj.append(any_inj)
        all_56_details.append({
            "folder": r["folder"],
            "name": r["name"],
            "role": "support" if (r["folder"], r["name"]) in SUPPORT_SPECS else "query",
            "true": r["label_name"],
            "procs": r["raw_process_count"],
            "flagged_pids": r["flagged_pids_count"],
            "flagged_dlls": r["flagged_dlls_count"],
            "injected": r["injected_pids_count"],
            "loocv_fisher": "MALICIOUS" if pr else "BENIGN",
            "d_ben": db,
            "d_mal": dm,
            "p_mal": pm,
            "loocv_no_leak": "MALICIOUS" if pr_nl else "BENIGN",
            "loocv_1nn": "MALICIOUS" if pr_1nn else "BENIGN",
            "rule_any_flagged": has_flag,
        })

    summary = {
        "counts": {
            "total": len(profiles),
            "benign": sum(1 for r in profiles if r["label"] == 0),
            "malicious": sum(1 for r in profiles if r["label"] == 1),
            "support_20": len(support_20),
            "heldout_36": len(heldout_36),
            "heldout_benign": sum(1 for r in heldout_36 if r["label"] == 0),
            "heldout_malicious": sum(1 for r in heldout_36 if r["label"] == 1),
            "zero_proc_images": [r["folder"] + "/" + r["name"] for r in profiles if r["raw_process_count"] <= 1],
        },
        "heldout_36_eval": {
            "prototype_fisher": metrics_from_preds(y_h, p_h_fisher),
            "prototype_fisher_no_name_leak": metrics_from_preds(y_h, p_h_noleak),
            "prototype_equal_weights": metrics_from_preds(y_h, p_h_eq),
            "1nn": metrics_from_preds(y_h, p_h_1nn),
            "rule_any_flagged": metrics_from_preds(y_h, p_h_rule),
            "rule_ge3_pids": metrics_from_preds(y_h, p_h_ge3),
            "rule_any_injected": metrics_from_preds(y_h, p_h_inj),
        },
        "loocv_56_eval": {
            "prototype_fisher": metrics_from_preds(y_56, p_56_fisher),
            "prototype_fisher_no_name_leak": metrics_from_preds(y_56, p_56_noleak),
            "prototype_equal_weights": metrics_from_preds(y_56, p_56_eq),
            "1nn": metrics_from_preds(y_56, p_56_1nn),
            "3nn": metrics_from_preds(y_56, p_56_3nn),
            "rule_any_flagged": metrics_from_preds(y_56, p_56_rule),
            "rule_ge3_pids": metrics_from_preds(y_56, p_56_ge3),
            "rule_any_injected": metrics_from_preds(y_56, p_56_inj),
        },
        "heldout_details": heldout_details,
        "all_56_details": all_56_details,
    }
    out_json.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(f"Wrote {out_json}")
    print("LOOCV 56 prototype_fisher:", summary["loocv_56_eval"]["prototype_fisher"])
    print("Held-out 36 prototype_fisher:", summary["heldout_36_eval"]["prototype_fisher"])


if __name__ == "__main__":
    main()

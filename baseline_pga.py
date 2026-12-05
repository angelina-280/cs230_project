# baseline_pga.py  (run from ~/cs230_project)
import json
import numpy as np
from scipy.stats import spearmanr

from model.data_loader import load_samples, collect_pgas, group_by_building   # adjust if needed
from reference.Iterations.utils import Params                                              # adjust if needed

params = Params("experiments/base_model/params.json")
samples = load_samples("dev", params)
print("Sample keys:", list(samples[0].keys()))

info = collect_pgas(samples, params)
grid = group_by_building(info)
pga, drift = grid["pga"], grid["drift"]          # shape (n_buildings, n_records)
print(f"Buildings: {pga.shape[0]}, records: {pga.shape[1]}, "
      f"missing pairs: {int(np.isnan(drift).sum())}")
print(f"PGA range: {np.nanmin(pga):.4g} to {np.nanmax(pga):.4g}")


def ranking_metrics(scores, y_true, k=3):
    """Highest score in each row = predicted governing record."""
    scores = np.where(np.isnan(scores), -np.inf, scores)
    true_gov = np.nanargmax(y_true, axis=1)
    pred_gov = np.argmax(scores, axis=1)
    topk = np.argsort(-scores, axis=1)[:, :k]

    rhos = []
    for s, y in zip(scores, y_true):
        ok = np.isfinite(s) & ~np.isnan(y)
        rhos.append(spearmanr(s[ok], y[ok]).correlation)

    acc = np.mean(pred_gov == true_gov)
    return {"governing_acc": float(acc),
            "governing_error": float(1 - acc),
            f"top{k}_acc": float(np.mean([t in row for t, row in zip(true_gov, topk)])),
            "spearman": float(np.nanmean(rhos))}, pred_gov


pga_results, pga_pred = ranking_metrics(pga, drift)

K = pga.shape[1]
random_results = {"governing_acc": 1 / K, "governing_error": 1 - 1 / K,
                  "top3_acc": min(3 / K, 1.0), "spearman": 0.0}

with open("experiments/base_model/metrics_val_best.json") as f:
    model_results = json.load(f)
model_results["governing_error"] = 1 - model_results["governing_acc"]

print(f"\n{'Metric':<18}{'Random':>10}{'PGA rule':>10}{'Model':>10}")
for m in ["governing_acc", "governing_error", "top3_acc", "spearman"]:
    print(f"{m:<18}{random_results[m]:>10.3f}{pga_results[m]:>10.3f}{model_results[m]:>10.3f}")

# How many different records does the PGA rule ever pick?
print("\nDistinct records chosen by PGA rule:", len(np.unique(pga_pred)))

with open("experiments/base_model/metrics_val_pga_baseline.json", "w") as f:
    json.dump(pga_results, f, indent=2)
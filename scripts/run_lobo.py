"""Leave-biochar-out validation: five-fold CV grouped by adsorbent, on the frozen final modelling set.
Same model zoo, weights, nested study-grouped tuning (12 draws), conformal intervals and AD as the main run."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pfasml import validation, features

run = Path(sys.argv[1]); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
frame = pd.read_csv(run / "model_frame.csv")
d = frame[frame["log_kd_mid"].notna() & frame.equilibrium_reached.fillna(False).astype(bool)].copy().reset_index(drop=True)
d["adsorbent_uid"] = d.study_id.astype(str) + "|" + d.adsorbent_id.astype(str)
feats = json.load(open(run / "features.json"))["features"]
w = features.study_weights(d, se_col="log_kd_mid_se")
print("rows", len(d), "studies", d.study_id.nunique(), "adsorbents", d.adsorbent_uid.nunique(), "features", len(feats))
zoo = validation.model_zoo(0, include=("dummy", "ridge", "rf", "xgb", "lgbm"))
cfg = validation.CVConfig(target="log_kd_mid", n_iter=12, seed=0)
fm, preds = validation.run_cv(d, feats, zoo, validation.cv_schemes(d, which=("group_adsorbent",), seed=0), cfg, w)
# how many test adsorbents share a study with training rows (i.e. sibling biochars seen in training)?
fold_share = []
for f, g in preds[preds.model == "rf"].groupby("fold"):
    te_rows = g.row.values; te_st = set(d.study_id.values[te_rows])
    tr_st = set(d.study_id.values[np.setdiff1d(np.arange(len(d)), te_rows)])
    fold_share.append(np.mean([s in tr_st for s in d.study_id.values[te_rows]]))
summ = validation.summarise(preds)
summ.to_csv(out / "cv_summary_lobo.csv", index=False); preds.to_csv(out / "cv_predictions_lobo.csv", index=False)
print(summ[summ.subset.isin(["all", "short"])].round(3).to_string())
print("share of test rows whose study also appears in training:", np.round(fold_share, 3), "mean", round(float(np.mean(fold_share)), 3))
json.dump(dict(share_test_rows_study_in_train=float(np.mean(fold_share))), open(out / "lobo_meta.json", "w"))

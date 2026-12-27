"""Exploratory H3b: DOC in place of divalent cations (same structure as the H3 model)."""
import sys, numpy as np, pandas as pd, statsmodels.formula.api as smf
run = sys.argv[1]; out = sys.argv[2]
m = pd.read_csv(f"{run}/model_frame.csv")
d = m.dropna(subset=["log_kd_mid", "n_CF", "head_sulfonate", "is_short", "ionic_strength_mM", "doc_mg_L", "log_ce_mid"]).copy()
f = ("log_kd_mid ~ n_CF + head_sulfonate + is_short + np.log1p(ionic_strength_mM) + np.log1p(doc_mg_L)"
     " + is_short:np.log1p(doc_mg_L) + log_ce_mid")
r = smf.mixedlm(f, d, groups=d["study_id"]).fit(reml=True, method="lbfgs")
ci = r.conf_int()
t = pd.DataFrame({"coef": r.params, "lo": ci[0], "hi": ci[1], "p": r.pvalues}).drop("Group Var")
t["n_rows"] = len(d); t["n_studies"] = d.study_id.nunique()
t["rows_doc_pos"] = int((d.doc_mg_L > 0).sum()); t["studies_doc_pos"] = d[d.doc_mg_L > 0].study_id.nunique()
t.to_csv(out); print(t.round(4).to_string())

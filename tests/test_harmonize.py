import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pfasml import harmonize as h  # noqa: E402
from pfasml.pfas import descriptor_table, mw  # noqa: E402

REF = descriptor_table()


def test_molecular_weights():
    assert abs(mw("C8HF15O2") - 414.07) < 0.05   # PFOA
    assert abs(mw("C8HF17SO3") - 500.13) < 0.05  # PFOS
    assert abs(mw("C4HF7O2") - 214.04) < 0.05    # PFBA


def test_chain_classes():
    c = REF.set_index("pfas")["chain_class_oecd"]
    assert c["PFHxA"] == "short" and c["PFHpA"] == "short" and c["PFOA"] == "long"
    assert c["PFBS"] == "short" and c["PFHxS"] == "long"


def test_unit_factors():
    assert np.isclose(h.conc_factor("mg/L", 414.07), 1000 / 414.07)
    assert np.isclose(h.q_factor("mg/g", 414.07), 1000 / 414.07)
    assert np.isclose(h.conc_factor("umol/L", 414.07, "mass"), 414.07)


def test_freundlich_recovery_and_kd():
    ce = np.logspace(-3, 0, 6)
    qe = 2.0 * ce ** 0.6
    r = h.fit_freundlich(ce, qe)
    assert np.isclose(r["nF"], 0.6) and np.isclose(r["log_KF"], np.log10(2.0))
    lk, _ = h._logkd_from_freundlich(r["log_KF"], r["nF"], r["cov"], 0.01)
    assert np.isclose(lk, np.log10(2.0 * 0.01 ** 0.6 / 0.01 * 1000))


def test_reported_freundlich_both_conventions_agree():
    exp = pd.DataFrame(dict(experiment_id=["E1", "E2"], pfas=["PFOA", "PFOA"]))
    KF, n = 5.0, 0.7  # q[mg/g] = 5 * Ce[mg/L]^0.7
    iso = pd.DataFrame(dict(experiment_id=["E1", "E2"], model="freundlich", freundlich_KF=KF,
                            freundlich_exponent=[1 / n, n], freundlich_convention=["n_in_1_over_n", "exponent_on_Ce"],
                            KF_q_unit="mg/g", KF_c_unit="mg/L", r2=0.99, ce_min=0.001, ce_max=10,
                            langmuir_qmax=np.nan, langmuir_KL=np.nan, linear_Kd_L_kg=np.nan))
    pts = pd.DataFrame(columns=["experiment_id", "usable_equilibrium", "ce_std", "qe_std", "kd_L_kg"])
    kd = h.derive_kd(exp, pts, iso, REF, ce_refs=(0.01,))
    assert np.isclose(kd.log_kd_ref0[0], kd.log_kd_ref0[1])
    # direct check: Ce_ref 0.01 umol/L = 0.01*414.07/1000 mg/L
    ce_mgL = 0.01 * 414.07 / 1000
    expected = np.log10(KF * ce_mgL ** n / ce_mgL * 1000)  # (mg/g)/(mg/L) -> L/kg
    assert np.isclose(kd.log_kd_ref0[0], expected)


def test_removal_mass_balance_and_censoring():
    exp = pd.DataFrame(dict(experiment_id=["E1"], pfas=["PFBA"], conc_unit="ug/L", dose_g_L=0.5,
                            equilibrium_reached=True))
    pts = pd.DataFrame(dict(point_id=["p1", "p2"], experiment_id="E1", c0=[100.0, 100.0], ce=np.nan, qe=np.nan,
                            qe_unit=np.nan, removal_pct=[60.0, 99.9], below_loq=False))
    s = h.standardise_points(pts, exp, REF, basis="mass")
    assert np.isclose(s.ce_std[0], 40) and np.isclose(s.qe_std[0], 120)  # ug/g
    assert np.isclose(s.kd_L_kg[0], 3000)
    assert bool(s.censored[1]) and not bool(s.censored[0])

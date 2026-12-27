"""S006 Krahn, Cornelissen, Castro, Arp, Asimakopoulos, Wolf, Holmstad, Zimmerman, Sormo (2023) J Hazard Mater 445:130449."""

# Table 2: log KF ((ug/kg)/(ug/L)^nF), nF, r2 ; None = non-significant isotherm
T2 = {
    "SSBC1": {"PFPeA": (4.10, .67, .74), "PFHxA": (4.80, .34, .72), "PFHpA": (5.98, 1.08, .93), "PFOA": (5.73, .65, .95),
              "PFNA": (5.89, .71, .99), "PFDA": (6.00, .35, .86)},
    "SSBC2": {"PFPeA": None, "PFHxA": (3.30, 1.11, .93), "PFHpA": (4.67, .57, .86), "PFOA": (5.12, .60, .99),
              "PFNA": (5.33, .80, .94), "PFDA": (5.61, .61, .99)},
    "WCBC": {"PFPeA": None, "PFHxA": None, "PFHpA": (4.44, .59, .80), "PFOA": (5.06, .39, .90),
             "PFNA": (4.88, .65, .98), "PFDA": (5.22, .45, .94)},
}
# log10 Ce range (ug/L) read from Fig. 1
CER = {
    "SSBC1": {"PFPeA": (0.1, 1.15), "PFHxA": (-0.6, 1.1), "PFHpA": (-2.0, -0.9), "PFOA": (-0.9, 0.5), "PFNA": (-1.9, 0.0),
              "PFDA": (-2.1, 0.5)},
    "SSBC2": {"PFHxA": (0.75, 1.65), "PFHpA": (-1.7, 0.4), "PFOA": (-0.1, 1.4), "PFNA": (-0.4, 0.7), "PFDA": (0.0, 1.2)},
    "WCBC": {"PFHpA": (-0.9, 0.5), "PFOA": (0.1, 2.2), "PFNA": (0.0, 2.3), "PFDA": (0.3, 2.3)},
}


def extract(b):
    sid = b.study(study_id="S006", scope="biochar", doi="10.1016/j.jhazmat.2022.130449", first_author="Krahn", year=2023,
                  journal="Journal of Hazardous Materials", title="Sewage sludge biochars as effective PFAS-sorbents",
                  screen_decision="include", extractor="CL", q_equilibrium_verified=1, q_analytical=1, q_controls=1,
                  q_characterisation=1, q_replication=0, data_availability="in_paper",
                  notes="File labelled 2022 by the user; published 2023 (JHM vol. 445). Freundlich fits (Table 2) for 6 PFCAs "
                        "on 3 biochars, 9-10 single points per isotherm, L/S 500 (2 g/L), 14 d, MQ water.")
    common = dict(pyrolysis_temp_C=700, activation="none", modification_class="none", pore_method="DFT/NLDFT",
                  elemental_basis="unknown", particle_size_um=500.0, adsorbent_class="pristine_biochar")
    A = {
        "SSBC1": dict(feedstock="raw sewage sludge (Ullensaker)", feedstock_class="sewage_sludge", residence_time_h=40 / 60,
                      bet_m2_g=97, co2_ssa_m2_g=165, v_micro_cm3_g=0.047, v_meso_cm3_g=0.153, v_total_cm3_g=0.200,
                      C_wt_pct=29.6, H_wt_pct=1.24, N_wt_pct=1.13, ca_wt_pct=2.1, fe_wt_pct=2.3),
        "SSBC2": dict(feedstock="digested sewage sludge (Lindum)", feedstock_class="sewage_sludge", residence_time_h=20 / 60,
                      bet_m2_g=84, co2_ssa_m2_g=87, v_micro_cm3_g=0.027, v_meso_cm3_g=0.133, v_total_cm3_g=0.160,
                      C_wt_pct=13.5, H_wt_pct=1.05, N_wt_pct=0.82, ca_wt_pct=2.6, fe_wt_pct=18.0),
        "WCBC": dict(feedstock="clean softwood chips (spruce/pine)", feedstock_class="wood", residence_time_h=20 / 60,
                     bet_m2_g=261, co2_ssa_m2_g=683, v_micro_cm3_g=0.186, v_meso_cm3_g=0.160, v_total_cm3_g=0.346,
                     C_wt_pct=91.4, H_wt_pct=1.01, N_wt_pct=0.69, ca_wt_pct=0.80, fe_wt_pct=0.0125),
    }
    aid = {}
    for n, (k, v) in enumerate(A.items(), start=1):
        aid[k] = b.ads(sid, n, name_in_paper=k, commercial=(k == "WCBC"), **common, **v,
                       notes="Table 1/S6. v_micro = CO2-DFT PV (0.4-1.5 nm); v_meso = N2-DFT PV (>1.5 nm); v_total = sum "
                             "(derived). O 'by difference' (57/61/5.5 %) not entered - includes ash. Sieved <1 mm.")
    base = dict(system="single_solute", matrix="deionized", temp_C=23.0, dose_g_L=2.0, contact_time_h=14 * 24.0,
                equilibrium_reached=True, conc_unit="ug/L",
                notes="Milli-Q water, pH not reported; 14 d (equilibrium by citation). L/S 500 v/w = 2 g/L.")
    for m, d in T2.items():
        for p, v in d.items():
            eid = b.exp(sid, aid[m], p, f"{aid[m]}_DI", **base)
            if v is None:
                b.note(sid, "no_fit", f"{m} {p}: isotherm not significant (p > 0.05); no parameters reported.")
                continue
            lk, nF, r2 = v
            lo, hi = CER[m][p]
            b.iso(eid, model="freundlich", freundlich_KF=10 ** lk, freundlich_exponent=nF, freundlich_convention="exponent_on_Ce",
                  KF_q_unit="ug/kg", KF_c_unit="ug/L", r2=r2, ce_min=10 ** lo, ce_max=10 ** hi, source="table",
                  source_location="Table 2 (log KF); Ce range read from Fig. 1 (log axes)")
    b.note(sid, "excluded", "Biochar-soil attenuation experiments (BC-S-PFOA, BC-S-mix) excluded - soil system.")
    b.note(sid, "pending", "BC-mix log Kd* (Table 3, cocktail at highest concentration) not entered: spike concentrations "
                           "(true Table S6) missing from the SI file - the SI table labelled S6 is elemental composition.")
    b.note(sid, "to_digitise", "Fig. 1 isotherm points (log-log, 9-10 per isotherm) would allow refitting.")

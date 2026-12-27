"""Batch 9: digitised figures (24 Dec 2026) + B0058 SI + B0188.

Figures digitised from the embedded raster/vector images (scripts/digitize_bars.py; point detection by erosion of
the dark mask; axes calibrated from tick marks / plot frame). Every value carries source="figure_digitized" and
value_qualifier "approximate" (or a bound). Checks against numbers printed in the text:
  B0050 Fig. 2a  PFBA C34%b 35.0 (text 35.1), B49%b 38.2 (38.4), I900 13.1 (13.2)
  B0059 Fig. S3  no printed values; panels read from the baseline (legend boxes excluded)
  B0061 Fig. 3   AF900 PFOA pH 3 0.392 (0.394), pH 9 0.276 (0.278); PFBA pH 3 0.0969 (0.097) - outline bias ~-0.002
  B0063 Fig. 3   pH 11 HPB700 7.2 (7.37), HPB800 20.2 (19.92); C0 500 HPB700 49.5 (49.63)
  B0067 Fig. 5   qe from Ce by mass balance gives round doses (1-6 g/L) at C0 10 mg/L for GenX/PFHxA/PFTeDA
  B0055 Fig. 4b  PFPeA/PFHxA removal 74.6/82.2 % (text: "over 60 %")
Points that duplicate values already entered from the text are not repeated.
"""
EX = "exclude"
FIG = "figure_digitized"


def _q(v, lo=None, hi=99.5):
    """Removal % -> (value, qualifier)."""
    if hi is not None and v >= hi:
        return hi, "lower_bound"
    return v, "approximate"


def _iso_lin(b, eid, kd_L_g, c0min, c0max, dose, loc):
    from batch6 import _iso_pair
    _iso_pair(b, eid, [("linear", (kd_L_g,), None)], c0min, c0max, dose, "ug/g", "ug/L", loc)
    b.t["isotherms"][-1]["source"] = FIG


def extract(b):
    # ======================================================== B0050 Fig. 2a (competitive, 4 PFAS x 15 sorbents)
    sid = "B0050"
    A = {"F300": 6, "F400": 7, "HAC": 8, "I900": 9, "C15%b": 1, "C34%b": 2, "C42%b": 3, "C57%b": 4, "CK12": 5,
         "B49%b": 10}
    new = [("CK11", "coconut shell", "nutshell_husk", 800.0, 2.0, "chemical_koh", 800.0, "biomass:KOH 1:1, 800 C 2 h, HCl washed"),
           ("CP11", "coconut shell", "nutshell_husk", 500.0, 1.0, "chemical_h3po4", 500.0,
            "H3PO4 impregnation 48 h (lower dose), 500 C 1 h, washed"),
           ("CP12", "coconut shell", "nutshell_husk", 500.0, 1.0, "chemical_h3po4", 500.0,
            "H3PO4 impregnation 48 h (higher dose), 500 C 1 h, washed"),
           ("B14%b", "bamboo", "grass", 600.0, 2.0, "physical_steam", 900.0, "14 % burn-off"),
           ("B67%b", "bamboo", "grass", 600.0, 2.0, "physical_steam", 900.0, "67 % burn-off")]
    ids = {k: f"{sid}_A{v}" for k, v in A.items()}
    for n, (nm, feed, fc, T, rt, act, aT, nt) in enumerate(new, start=11):
        ids[nm] = b.ads(sid, n, name_in_paper=nm, adsorbent_class="activated_biochar", feedstock=feed,
                        feedstock_class=fc, pyrolysis_temp_C=T, residence_time_h=rt, activation=act,
                        activation_temp_C=aT, modification_class="none",
                        notes=f"Section 2.1; {nt}; not characterised in SI Table S2 (only in Fig. 2a)")
    fig2a = {  # sorbent: (PFBA, HFPO-DA, PFHxS, PFOA) removal %
        "F300": (12.4, 42.0, 92.5, 90.2), "F400": (9.2, 38.0, 96.5, 92.4), "HAC": (9.7, 45.1, 97.2, 92.4),
        "I900": (None, 59.6, 95.2, 93.2), "C15%b": (3.1, 23.0, 62.8, 48.3), "C34%b": (None, 86.5, 98.5, 98.8),
        "C42%b": (30.7, 91.4, 99.2, 99.7), "C57%b": (26.5, 91.9, 99.5, 99.7), "CK11": (7.6, 77.2, 99.0, 99.0),
        "CK12": (4.7, 72.2, 99.3, 99.2), "CP11": (-1, 58.3, 64.4, 48.5), "CP12": (-1, 47.6, 69.4, 61.9),
        "B14%b": (3.1, 22.0, 69.2, 52.1), "B49%b": (None, 91.0, 98.8, 99.3), "B67%b": (24.0, 95.0, 99.2, 99.2)}
    for nm, vals in fig2a.items():
        for p, v in zip(("PFBA", "HFPO-DA", "PFHxS", "PFOA"), vals):
            if v is None:   # already entered from the text (batch6)
                continue
            if v < 0:       # bar too short to detect (< ~1 %)
                v, qual = 1.0, "upper_bound"
            else:
                v, qual = _q(v)
            eid = b.exp(sid, ids[nm], p, f"{ids[nm]}_mix", system="mixture", n_pfas_in_mixture=4, matrix="deionized",
                        ph=7.5, temp_C=22.0, dose_g_L=0.05, contact_time_h=168.0, equilibrium_reached=True,
                        conc_unit="ug/L", c0_min=500.0, c0_max=500.0, notes="20 mg in 400 mL; PFBA/HFPO-DA/PFHxS/PFOA")
            b.pt(eid, 1, c0=500.0, removal_pct=v, dose_g_L=0.05, value_qualifier=qual, source=FIG,
                 source_location="Fig. 2a (digitised; bar tops, y-axis ticks 0-100 %)")
    b.note(sid, "digitised", "Fig. 2a: 57 removal values added (3 text values not repeated); CP11/CP12 PFBA bars "
                             "< 1 % entered as upper bounds; >= 99.5 % as lower bounds.")

    # ======================================================== B0059 Fig. S3 (linear log Kd, L/g)
    sid = "B0059"
    s3 = {"BC400": {"PFBA": .98, "PFPeA": 1.00, "PFHxA": 1.10, "PFHpA": 1.22, "PFOA": 1.30, "PFNA": 1.54,
                    "PFBS": 1.25, "PFPeS": 1.59, "PFHxS": 1.94, "PFHpS": 2.50, "PFOS": 2.97, "PFNS": 3.52},
          "BC700": {"PFBA": 1.00, "PFPeA": 1.04, "PFHxA": 1.17, "PFHpA": 1.30, "PFOA": 1.45, "PFNA": 1.77,
                    "PFBS": 1.32, "PFPeS": 1.67, "PFHxS": 2.09, "PFHpS": 2.82, "PFOS": 3.45, "PFNS": 4.32}}
    for n, (bc, d) in enumerate(s3.items(), start=1):
        aid = f"{sid}_A{n}"
        for p, logkd in d.items():
            eid = b.exp(sid, aid, p, f"{aid}_iso", system="mixture", n_pfas_in_mixture=12, matrix="deionized",
                        ph=6.5, temp_C=20.0, dose_g_L=0.1667, contact_time_h=24.0, equilibrium_reached=True,
                        conc_unit="ug/L", c0_min=1.0, c0_max=200.0,
                        notes="12-PFAS mixture; 1:6 mg/mL; measured equilibrium pH 6.5; linear model retained by AICc")
            _iso_lin(b, eid, round(10 ** logkd, 3), 1.0, 200.0, 0.1667,
                     f"Fig. S3 (digitised log Kd {logkd} L/g)")
    b.note(sid, "caution", "Long-chain PFSAs on BC700 (log Kd up to 4.3 L/g) imply Ce far below any MQL at 0.167 g/L - "
                           "the linear Kd is extrapolated there; short-chain values are unaffected.")

    # ======================================================== B0061 Fig. 3 (pH 3-9; 100 ug/L; 0.25 g/L)
    sid = "B0061"
    f3 = {"PFOA": {3: (.3614, .3414, .390, None), 4: (.1942, .2515, .3161, .3594), 5: (.1629, .2108, .3101, .3501),
                   7: (.0896, .1615, .2162, .3141), 9: (.0803, .1482, .1982, None)},
          "PFBA": {3: (.0019, .0106, .0341, None), 4: (.0010, .0103, .0154, .0759), 5: (0.0, .0043, .0075, .0561),
                   7: (.0021, .0087, .0096, .0141), 9: (0.0, 0.0, 0.0, 0.0)}}
    for p, byph in f3.items():
        for ph, qs in byph.items():
            for n, q in enumerate(qs, start=1):
                if q is None:   # AF900 values already entered from the text
                    continue
                aid = f"{sid}_A{n}"
                eid = b.exp(sid, aid, p, f"{aid}_pH{ph}", system="single_solute", matrix="deionized", ph=float(ph),
                            temp_C=23.0, dose_g_L=0.25, contact_time_h=120.0, equilibrium_reached=True,
                            conc_unit="ug/L", c0_min=100.0, c0_max=100.0, notes="40 mL, 10 mg biochar")
                loc = f"Fig. 3{'A' if p == 'PFOA' else 'B'} (digitised, pH {ph})"
                if q == 0.0:   # no visible bar; text: 'nearly zero'
                    b.pt(eid, 1, c0=100.0, removal_pct=0.5, dose_g_L=0.25, value_qualifier="upper_bound", source=FIG,
                         source_location=loc + "; no bar visible -> removal <= 0.5 %")
                    continue
                ce = 100.0 - q * 1000.0 * 0.25
                b.pt(eid, 1, c0=100.0, ce=round(ce, 3), qe=round(q * 1000.0, 2), qe_unit="ug/g", dose_g_L=0.25,
                     value_qualifier="approximate", source=FIG, source_location=loc + "; Ce by mass balance")
    b.note(sid, "digitised", "Fig. 3: 34 values added (AF300-AF900, pH 3-9); bar-top read ~0.002 mg/g low vs text.")

    # ======================================================== B0063 Fig. 3a (initial pH 3-11) and 3b (C0 1-500 ug/L)
    sid = "B0063"
    f3a = {"HPB700": (62.0, 36.4, 16.7, 11.5, 7.2), "HPB800": (98.5, 98.0, 95.3, 93.0, 20.2),
           "HPB900": (100.1, 100.0, 99.9, 99.9, 74.9)}
    f3b = {"HPB700": (98.1, 92.6, 92.9, 87.6, None), "HPB800": (100.0, 100.1, 100.3, 100.1, 99.9),
           "HPB900": (100.0, 100.0, 100.0, 100.0, None)}
    for nm, n in (("HPB700", 4), ("HPB800", 5), ("HPB900", 6)):
        aid = f"{sid}_A{n}"
        for ph, r in zip((3, 5, 7, 9, 11), f3a[nm]):
            v, qual = _q(r)
            eid = b.exp(sid, aid, "PFBS", f"{aid}_pH{ph}", system="single_solute", matrix="deionized", ph=float(ph),
                        temp_C=25.0, dose_g_L=0.4, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L",
                        c0_min=500.0, c0_max=500.0, notes="10 mg in 25 mL; INITIAL pH (equilibrium pH not reported)")
            b.pt(eid, 1, c0=500.0, removal_pct=v, dose_g_L=0.4, value_qualifier=qual, source=FIG,
                 source_location=f"Fig. 3a (digitised, initial pH {ph})")
        for c0, r in zip((1.0, 20.0, 50.0, 100.0, 500.0), f3b[nm]):
            if r is None:   # 500 ug/L values already entered from the text
                continue
            v, qual = _q(r)
            eid = b.exp(sid, aid, "PFBS", f"{aid}_C0", system="single_solute", matrix="deionized", temp_C=25.0,
                        dose_g_L=0.4, contact_time_h=48.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=c0,
                        c0_max=c0, notes="10 mg in 25 mL; pH not adjusted")
            b.pt(eid, 1, c0=c0, removal_pct=v, dose_g_L=0.4, value_qualifier=qual, source=FIG,
                 source_location=f"Fig. 3b (digitised, C0 {c0:g} ug/L)")
    b.note(sid, "digitised", "Fig. 3a (15) and 3b (13) removal values; >= 99.5 % as lower bounds.")

    # ======================================================== B0067 Fig. 5 isotherm points (C0 10 mg/L, dose varied)
    sid = "B0067"
    f5 = {("HFPO-DA", 1): [(4720.5, .883), (5697.1, 1.080), (6511.3, 1.168), (7168.2, 1.422)],
          ("HFPO-DA", 2): [(4275.5, .960), (5204.3, 1.205), (6013.2, 1.995), (6680.8, 3.329)],
          ("PFHxA", 1): [(3812.0, 1.549), (4819.8, 1.729), (5869.5, 2.067), (7194.7, 2.334)],
          ("PFOA", 2): [(737.2, 1.472), (1299.7, 2.605), (1882.2, 3.769)],
          ("PFDA", 1): [(9.8, 3.363), (11.0, 4.180), (17.3, 8.327), (172.4, 16.399)],
          ("PFTeDA", 1): [(53.5, 3.346), (65.3, 4.178), (80.2, 8.320), (430.9, 15.991)],
          ("PFTeDA", 2): [(156.1, 3.290), (162.2, 4.128), (513.6, 7.940), (746.2, 15.442)]}
    for (p, n), pts in f5.items():
        aid = f"{sid}_A{n}"
        eid = b.exp(sid, aid, p, f"{aid}_iso", system="single_solute", matrix="deionized", temp_C=None,
                    contact_time_h=24.0, equilibrium_reached=True, conc_unit="ug/L", c0_min=10000.0, c0_max=10000.0,
                    notes="Section 2 methods: 30-250 mg biochar in 50 mL MilliQ at C0 10 mg/L; per-point dose "
                          "back-calculated from (C0-Ce)/qe")
        for k, (ce, q) in enumerate(pts, start=1):
            dose = round((10000.0 - ce) / (q * 1000.0), 2)
            b.pt(eid, k, c0=10000.0, ce=ce, qe=round(q * 1000.0, 1), qe_unit="ug/g", dose_g_L=dose,
                 value_qualifier="approximate", source=FIG,
                 source_location=f"Fig. 5 (digitised point {k}; implied dose {dose} g/L)")
    b.note(sid, "digitised", "Fig. 5 points entered for GenX (PW, DS), PFHxA-PW, PFOA-DS, PFDA-PW, PFTeDA (PW, DS). "
                             "Not entered: PFOS (both; qe needs dose 0.15 g/L, below the 0.6 g/L minimum), PFOA-PW "
                             "(implied 0.3 g/L), PFHxA-DS and PFDA-DS (identical Ce values 1134/1252/2624/5659 ug/L "
                             "in both panels - probable copy).")
    b.note(sid, "caution", "Methods state C0 10 mg/L for isotherms; the batch-8 note citing 0.5-40 mg/L refers to the "
                           "kinetic/other tests.")

    # ======================================================== B0055 Fig. 4b (C3-C12 PFCAs, 50 ug/L, 0.2 g/L, 60 min)
    sid = "B0055"
    aid = f"{sid}_A1"
    f4b = [("PFPrA", .847, True), ("PFBA", .524, False), ("PFPeA", .254, False), ("PFHxA", .178, False)]
    f4b += [(p, None, True) for p in ("PFHpA", "PFOA", "PFNA", "PFDA", "PFUnDA", "PFDoDA")]
    for p, cc0, eq in f4b:
        eid = b.exp(sid, aid, p, f"{aid}_50ug", system="single_solute", matrix="deionized", temp_C=25.0,
                    dose_g_L=0.2, contact_time_h=1.0, equilibrium_reached=eq, conc_unit="ug/L", c0_min=50.0,
                    c0_max=50.0, notes="20 mg in 100 mL; pH not stated; 60-min value of a kinetic run"
                                       + ("" if eq else " - C/C0 still falling at 60 min (Kd underestimated)"))
        if cc0 is None:
            b.pt(eid, 1, c0=50.0, removal_pct=95.0, dose_g_L=0.2, value_qualifier="lower_bound", source=FIG,
                 source_location="Fig. 4b (digitised; n >= 6 markers all at C/C0 <= 0.05 at 60 min)")
        else:
            b.pt(eid, 1, c0=50.0, removal_pct=round((1 - cc0) * 100, 1), dose_g_L=0.2, value_qualifier="approximate",
                 source=FIG, source_location=f"Fig. 4b (digitised C/C0 {cc0} at 60 min)")
    b.note(sid, "digitised", "Fig. 4b: n in CnF2n+1COOH = 2-11 is C3 (PFPrA) to C12 (PFDoDA), not TFA.")

    # ======================================================== B0058 SI received - nothing usable
    b.note("B0058", "si_checked", "SI received: Table S2 Sips fits only (qmax mg/g, KS ~1e-7-1e-4, Ce unit not given). "
                                  "With Ce in ug/L uptake is ~0; with ng/L GAC PFOS removes more than dosed at 5 ug/L. "
                                  "Not entered. Next step: digitise main-text Fig. 4 isotherm points.")

    # ======================================================== B0188 Liu & Qi 2026 - review, exclude
    b.study(study_id="B0188", scope="biochar", doi="10.3390/separations13100276", first_author="Liu", year=2026,
            journal="Separations", title="Design of an advanced biochar material for removing short-chain PFAS "
            "from water", screen_decision=EX,
            exclusion_reason="review", extractor="CL",
            notes="Perspective/review, no new data. Snowball candidates in its reference list: Wang 2023 Water Res "
                  "229:119467; Meservey 2024 Chemosphere 365:143331; Goranov 2024 Chemosphere 355:141750; "
                  "Fabregat-Palau 2022 Chemosphere 302:134733; Guo 2024 STOTEN 955:176926; Saawarn 2024 Chemosphere "
                  "360:142397; Kabiri 2023 STOTEN 875:162653; Song 2024 Chemosphere 363:142760.")

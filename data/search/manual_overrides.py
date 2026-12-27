"""Manual title/abstract decisions (CL, 24 Dec 2026) layered on the rule-based pre-screen.

Keyed by DOI (or a title prefix for records without one). Each value: (decision, reason_or_tier).
Run: python data/search/manual_overrides.py data/search/screening_2026-12-24.csv data/search/screening_2026-12-24.xlsx
"""
import sys
import pandas as pd

EX = "exclude"
R1, R2, R3, R4 = ("retrieve", "1 short-chain + pHpzc/micropore"), ("retrieve", "2 short-chain"), \
    ("retrieve", "3 long-chain + pHpzc/micropore"), ("retrieve", "4 other")
AC = ("AC extension (if tables)", "")
SEC = ("secondary source", "prior ML / data-driven study - read for comparison and for data")
MAYBE = ("maybe (column - check for batch data)", "")

O = {
    # --- promoted
    "10.1016/j.cej.2026.181355": R1,   # Mian 2026 subnanopores + PZC + short-chain: core H1/H2 paper
    "10.1016/j.cej.2025.172418": R2,   # PFBS, high-T biochar
    "10.1002/rem.70041": R2,           # 13 biochars, static batch, PFBS/PFPeA
    "10.1016/j.jece.2020.103744": R1,  # 44 sorbents incl. biochars, Kd, short chains
    "10.1016/j.cej.2018.04.042": R2,   # pyrogenic carbonaceous materials, Kd for zwitterionic/anionic
    "10.1016/j.jece.2025.119989": SEC, # ML prediction of PFAS removal by biochar
    "10.1016/j.isci.2024.111140": SEC, # data-driven PFCA removal by biochar
    # --- AC block
    "10.1021/acs.est.3c10590": (EX, "electric-field / kinetics study"),
    "10.1002/rem.70017": (EX, "field barrier model"),
    "10.1016/j.chemosphere.2021.129869": (EX, "occurrence study"),
    "10.1016/j.apsusc.2017.12.191": (EX, "membrane, not sorption"),
    "10.1038/s41598-025-11051-5": AC,
    "10.1016/j.jwpe.2023.103965": AC,
    "10.1021/acsestwater.4c00919": (EX, "GAC column (RSSCT) only"),
    # --- soil / plant / wetland / sediment systems
    **{d: (EX, "soil/plant/wetland/sediment system") for d in [
        "10.1016/j.jhazmat.2026.144090", "10.1016/j.jhazmat.2026.142119", "10.1016/j.jenvman.2025.127938",
        "10.1002/jeq2.20658", "10.1016/j.jhazmat.2025.138662", "10.1021/acs.est.6c09192", "10.1016/j.cej.2025.167257",
        "10.1016/j.agwat.2025.110041", "10.1021/acsestengg.6c00294", "10.1016/j.hazl.2026.100188",
        "10.1016/j.jenvman.2026.131363", "10.1021/acsenvironau.6c00004", "10.1016/j.hazadv.2026.101559",
        "10.1016/j.cej.2025.161721", "10.1016/j.scitotenv.2025.180430", "10.1016/j.envpol.2023.122530",
        "10.1016/j.envadv.2022.100217", "10.1016/j.chemosphere.2020.126072", "10.1016/j.ecoenv.2019.01.128",
        "10.1016/j.envpol.2024.123616", "10.1016/j.jhazmat.2026.143685", "10.1016/j.jwpe.2026.110927",
        "10.1016/j.jece.2025.118241", "10.1016/j.ecoenv.2021.112346", "10.1021/es303024x", "10.1016/j.jenvman.2021.113069",
        "10.1016/j.scitotenv.2022.161178", "10.3390/su17083359"]},
    # --- column / filter / field
    **{d: (EX, "column, filter or field study only") for d in [
        "10.1016/j.watres.2024.121811", "10.1039/d3ew00767g", "10.1016/j.jclepro.2022.134244",
        "10.1021/acs.est.3c01260", "10.1016/j.watres.2025.123547", "10.1002/aws2.1281"]},
    # --- not sorption of PFAS / other
    **{d: (EX, "degradation, catalysis or other process") for d in [
        "10.1016/j.jenvman.2026.130835", "10.1016/j.jece.2026.126268", "10.1016/j.cej.2026.179844",
        "10.1016/j.biortech.2025.133728", "10.1016/j.seppur.2025.135446", "10.1002/anie.6397678",
        "10.1021/acsestwater.6c00571", "10.1016/j.jwpe.2026.110547", "10.1016/j.jaap.2026.107972",
        "10.1016/j.jechem.2025.06.016", "10.1002/wer.10863"]},
    **{d: (EX, "not PFAS (dye, phosphate, other)") for d in [
        "10.1016/j.molliq.2025.128925", "10.1016/j.seppur.2026.137760", "10.1016/j.seppur.2024.128108",
        "10.1016/j.seppur.2023.123438", "10.1016/j.matpr.2023.01.258"]},
    **{d: (EX, "review, chapter, editorial or news") for d in [
        "10.1016/j.coesh.2025.100686", "10.1002/clem.16", "10.1016/j.seppur.2026.139186", "10.1016/b978-0-12-822225-6.00005-1",
        "10.1016/j.biortech.2026.136372", "10.1002/9781394420247.ch2", "10.1061/9780784486931.073",
        "10.1016/j.molliq.2025.128688", "10.1016/j.envres.2024.120575", "10.1016/b978-0-323-99889-5.00012-8",
        "10.1007/978-981-16-8367-1_11"]},
    "10.1007/s00894-025-06491-9": (EX, "computational only (no experiments)"),
    # --- keep but check
    "10.1016/j.jece.2025.119244": MAYBE, "10.1061/jswbay.sweng-668": MAYBE, "10.1021/acsenvironau.2c00037": MAYBE,
    "10.1016/j.dib.2019.104569": MAYBE, "10.1016/j.chemosphere.2020.126403": MAYBE,
    "10.1016/j.psep.2026.109433": R4, "10.1016/j.watres.2025.124569": R2, "10.1016/j.jhazmat.2025.137742": R2,
    "10.1061/9780784486931.011": MAYBE, "10.1016/j.nbt.2025.11.011": MAYBE,
    # --- false negatives recovered from rule-based exclusions (spot check)
    "10.1016/j.envres.2025.122395": R2,  # Study on the effect of alginate coated Ca-Fe bimetallic comp
    "10.1021/acs.est.5c15517": MAYBE,  # Deciphering Physicochemical Principles Guiding PFAS Adsorpti
    "10.1039/d6cc03980d": MAYBE,  # Interfacial carbonization synthesis of iron-doped carbon nan
    "10.1016/j.chemosphere.2022.136155": R3,  # Batch and fixed bed sorption of low to moderate concentratio
    "10.1016/j.watres.2022.118146": MAYBE,  # Leveraging DOM UV absorbance and fluorescence to accurately 
    "10.1021/acs.est.6c03640": MAYBE,  # Zerovalent Iron-Loaded Biochar Coupled with Ball Milling for
    "10.1016/j.jwpe.2025.107829": R2,  # Enhanced removal of short-chain perfluoroalkyl substance usi
    "10.1016/j.chemosphere.2024.141750": R3,  # Using the benzenepolycarboxylic acid (BPCA) method to assess
    "10.1016/j.scitotenv.2024.177668": R3,  # Mechanistic insights into adsorption-desorption of PFOA on b
    "10.1002/nse2.20137": MAYBE,  # Cost effective and efficient technique for removing per- and
    "10.1016/j.cej.2026.178300": SEC,  # Unraveling the adsorption mechanism of PFAS on biochar: A cr
    "10.1016/j.jwpe.2025.107102": R4,  # Behavior and mechanism of perfluorooctane sulfonate (PFOS) r
    "10.1089/ees.2020.0173": MAYBE,  # Biochar Water Treatment for Control of Organic Micropollutan
    "10.1016/j.cej.2025.168638": MAYBE,  # Rapid and efficient removal of aqueous perfluorooctane sulfo
    "10.1016/j.chemosphere.2024.142760": MAYBE,  # Enhanced sorption and destruction of PFAS by biochar-enabled
    "10.1016/j.scitotenv.2019.06.450": MAYBE,  # Removal of pharmaceutical compounds, artificial sweeteners, 
    # --- ScienceDirect batch (24 Dec 2026)
    **{d: R4 for d in ["10.1016/j.susmat.2026.e01857", "10.1016/j.matlet.2025.138050", "10.1016/j.rineng.2026.112527",
                       "10.1016/j.eti.2026.105048", "10.1016/j.ces.2025.121215", "10.1016/j.jhazmat.2014.03.045",
                       "10.1016/j.jenvman.2024.120839", "10.1016/j.jece.2026.122508"]},
    "10.1016/j.susmat.2026.e01857": R2,   # coffee-ground AC, short- and long-chain
    "10.1016/j.jhazmat.2014.03.045": R3,  # bamboo-derived GAC (Deng 2015)
    **{d: SEC for d in ["10.1016/j.wroa.2026.100587", "10.1039/d5ra07898a", "10.1016/j.seppur.2025.132089",
                        "10.1016/j.envres.2022.114286", "10.1016/j.jwpe.2026.111368", "10.1016/j.jece.2026.126335"]},
    **{d: ("secondary source", "review - mine for snowball leads") for d in ["10.1016/j.eti.2017.11.005", "10.1016/j.biortech.2026.134618"]},
    **{d: AC for d in ["10.1016/j.watres.2026.127210", "10.1016/j.jhazmat.2026.141781"]},
    **{d: MAYBE for d in ["10.1016/j.biombioe.2025.108208", "10.1016/j.envpol.2024.125237"]},
    **{d: (EX, "review, chapter, editorial or news") for d in ["10.1016/b978-0-443-43856-1.00004-6", "10.1016/j.rechem.2025.103000",
                       "10.1016/b978-0-443-43856-1.00005-8", "10.1016/b978-0-443-33046-9.00006-8"]},
    **{d: (EX, "soil/plant/wetland/sediment system") for d in ["10.1016/j.teengi.2025.100031", "10.1016/j.jwpe.2024.106425",
                       "10.1016/j.envpol.2022.120941", "10.1016/j.jhazmat.2021.125171", "10.1016/j.envpol.2025.126928",
                       "10.1016/j.jece.2023.109509", "10.1016/j.scitotenv.2024.172055", "10.1016/j.jhazmat.2026.142558"]},
    **{d: (EX, "degradation, catalysis or other process") for d in ["10.1016/j.jece.2025.117933", "10.1016/j.watres.2025.124009",
                       "10.1016/j.envres.2025.122862", "10.1016/j.watres.2023.119947"]},
    **{d: (EX, "column, filter or field study only") for d in ["10.1016/j.scitotenv.2025.178944"]},
    **{d: (EX, "not PFAS (dye, phosphate, other)") for d in ["10.1016/j.ensm.2023.103124", "10.1016/j.scitotenv.2021.152547",
                       "10.1016/j.apsusc.2026.169205", "10.1016/j.seppur.2026.141317"]},
    **{d: (EX, "other sorbent (MOF/resin/clay/...)") for d in ["10.1016/j.chemosphere.2026.144966", "10.1016/j.seppur.2025.132575"]},
    # --- Web of Science (copied result list)
    "10.5281/zenodo.18668930": ("secondary source", "dataset - batch tests, 7 sorbents, borehole water; check whether a biochar is included"),
    "10.5281/zenodo.18668931": (EX, "duplicate version of Zenodo dataset 18668930"),
    "10.1016/j.chemosphere.2015.04.085": ("retrieve", "4 other"),   # Kupryianchyk 2016: Kd PFOS/PFOA/PFHxS on AC + 2 biochars (rule false negative)
    "10.3390/separations13100276": ("retrieve", "2 short-chain"),         # Liu & Qi 2026: short-chain biochar design - confirm not a review
}
TITLE = {"world-first sewage-treatment trial": (EX, "review, chapter, editorial or news"),
         "the impact of biochar&apos;s physicochemical": (EX, "duplicate of B0078 (HTML apostrophe in WoS title)"),
         "soil amendment with biochar reduces the uptake and translocation": (EX, "soil/plant system")}


def norm(d):
    return str(d).lower().replace("https://doi.org/", "").strip()


csv_path, xlsx_path = sys.argv[1:3]
df = pd.read_csv(csv_path, dtype=str).fillna("")
df["manual"] = ""
for i, r in df.iterrows():
    hit = O.get(norm(r.doi_link))
    if hit is None:
        for k, v in TITLE.items():
            if r.title.lower().startswith(k):
                hit = v
    if hit:
        dec, extra = hit
        df.at[i, "decision"] = dec
        if dec == "retrieve":
            df.at[i, "tier"] = extra
            df.at[i, "screen_reason"] = "manual override (recovered)"
        else:
            df.at[i, "tier"] = ""
            if dec == "exclude":
                df.at[i, "screen_reason"] = extra
            elif extra:
                df.at[i, "screen_reason"] = extra
        df.at[i, "manual"] = "CL"
order = {"retrieve": 0, "maybe (column - check for batch data)": 1, "AC extension (if tables)": 2, "secondary source": 3,
         "already in workbook": 4, "exclude": 5}
df["_o"] = df.decision.map(order)
df["priority_score"] = df.priority_score.astype(float)
df = df.sort_values(["_o", "tier", "priority_score", "year"], ascending=[True, True, False, False]).drop(columns="_o")
# assign B-numbers: keep IDs already given; new candidates continue after the highest existing one
want = df.decision.isin(["retrieve", "maybe (column - check for batch data)", "AC extension (if tables)", "secondary source"])
df.loc[~want, "assign_id"] = df.loc[~want, "assign_id"].where(df.loc[~want, "assign_id"] == "", "")
used = [int(x[1:]) for x in df.assign_id if str(x).startswith("B")]
n = max(used) + 1 if used else 46
for i in df.index[want & (df.assign_id == "")]:
    df.at[i, "assign_id"] = f"B{n:04d}"; n += 1
df.to_csv(csv_path, index=False)

pr = pd.read_excel(xlsx_path, sheet_name="prisma_counts")
pr = pr[~pr.step.str.contains("decision|excluded|retrieve tier|after manual")]
rows = [("after manual title/abstract check:", "")]
rows += [(f"decision: {k}", v) for k, v in df.decision.value_counts().items()]
rows += [(f"  excluded - {k}", v) for k, v in df[df.decision == "exclude"].screen_reason.value_counts().items()]
rows += [(f"  retrieve tier {k}", v) for k, v in df[df.decision == "retrieve"].tier.value_counts().sort_index().items()]
pr = pd.concat([pr, pd.DataFrame(rows, columns=["step", "n"])], ignore_index=True)
with pd.ExcelWriter(xlsx_path) as w:
    df.to_excel(w, sheet_name="screening", index=False)
    pr.to_excel(w, sheet_name="prisma_counts", index=False)
print(pr.to_string(index=False))

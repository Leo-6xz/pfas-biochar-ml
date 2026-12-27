"""Tiny helper to accumulate extraction rows with automatic IDs."""
from collections import defaultdict

import pandas as pd


class Book:
    def __init__(self):
        self.t = defaultdict(list)
        self.log = []          # (study_id, kind, text)
        self._e = defaultdict(int)

    def study(self, **kw):
        self.t["studies"].append(kw)
        return kw["study_id"]

    def ads(self, sid, n, **kw):
        aid = f"{sid}_A{n}"
        self.t["adsorbents"].append(dict(adsorbent_id=aid, study_id=sid, **kw))
        return aid

    def exp(self, sid, aid, pfas, cs, **kw):
        self._e[sid] += 1
        eid = f"{sid}_E{self._e[sid]:03d}"
        base = dict(experiment_id=eid, study_id=sid, adsorbent_id=aid, pfas=pfas, condition_set_id=cs)
        base.update(kw)
        self.t["experiments"].append(base)
        return eid

    def iso(self, eid, **kw):
        self.t["isotherms"].append(dict(experiment_id=eid, **kw))

    def pt(self, eid, k, **kw):
        self.t["points"].append(dict(point_id=f"{eid}_P{k}", experiment_id=eid, **kw))

    def note(self, sid, kind, text):
        self.log.append(dict(study_id=sid, kind=kind, text=text))

    def frames(self):
        return {k: pd.DataFrame(v) for k, v in self.t.items()}

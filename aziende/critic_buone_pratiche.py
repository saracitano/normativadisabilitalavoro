#!/usr/bin/env python3
"""Critic strutturale delle 24 buone pratiche; non certifica efficacia o obbligatorietà."""
import json
from pathlib import Path
DEFAULT=Path(__file__).with_name("buone_pratiche.json")
def inspect(dataset):
    errors=[];warnings=[]; ids=set(); refs=set(dataset["sources"])
    for p in dataset["practices"]:
        if p["id"] in ids:errors.append("ID duplicato "+p["id"])
        ids.add(p["id"])
        for src in p["source_refs"]:
            if src not in refs:errors.append(p["id"]+" source missing "+src)
        if not p["related_action_ids"]:errors.append(p["id"]+" missing action")
        if not p["evaluation"]:errors.append(p["id"]+" no indicators")
        warnings.append(p["id"]+": verificare normativa alla data di applicazione, esiti e adattamento individuale")
    return {"count":len(ids),"cases":len(dataset.get("additional_cases",[])),
            "errors":errors,"warnings":warnings,
            "effectiveness_certified":False,"legal_validity_certified":False}
def main():
    report=inspect(json.loads(DEFAULT.read_text(encoding="utf-8")))
    print(json.dumps(report,indent=2,ensure_ascii=False))
    raise SystemExit(1 if report["errors"] else 0)
if __name__=="__main__":main()

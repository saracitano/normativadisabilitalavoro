#!/usr/bin/env python3
"""Critic evidence map: no false claims of effect size or causal transfer."""
import json, argparse
from pathlib import Path
DEFAULT=Path(__file__).with_name("evidenze.json")
DESCRIPTIVE={"scoping_review","revisione_sistematica_configurativa","revisione_sistematica_esperienze"}
def inspect(data,practices):
    errors=[];warnings=[];evidence_ids={x["id"] for x in data["studies"]}
    action_ids={x["id"] for x in practices["actions"]}
    if len(evidence_ids)!=len(data["studies"]): errors.append("id_studio_duplicato")
    for x in data["studies"]:
        for action in x["actions"]:
            if action not in action_ids:errors.append(f"{x['id']}:azione_sconosciuta:{action}")
        if x["design"] in DESCRIPTIVE and x["inference"]=="causale_nel_contesto_origine":
            errors.append(f"{x['id']}:attribuzione_causale_impropria")
        if "73.4%" in x["quantitative"] and "NON" not in x["quantitative"]:
            errors.append(f"{x['id']}:rischio_tasso_successo_errato")
        if x["inference"]=="causale_nel_contesto_origine":
            warnings.append(f"{x['id']}:trasportabilita_da_valutare")
    for case in practices["cases"]:
        if case["impact_verified"] is True:
            warnings.append(f"{case['id']}:richiede_revisione_documentale_indipendente")
        else:
            warnings.append(f"{case['id']}:nessuna_prova_indipendente_di_efficacia")
    for a in data["action_assessments"]:
        if a["action_id"] not in action_ids:errors.append("azione_non_esistente:"+a["action_id"])
        for ref in a["evidence_ids"]:
            if ref not in evidence_ids:errors.append("evidenza_non_esistente:"+ref)
        if a.get("effectiveness_not_certified") is not True:
            errors.append("certificazione_automatica_vietata:"+a["action_id"])
    return {"studies":len(data["studies"]),"indicators":len(data["indicators"]),
            "mapped_actions":len(data["action_assessments"]),
            "company_impact_certified":False,"automatic_causality_certified":False,
            "errors":errors,"warnings":warnings,
            "status":"non_valido" if errors else "coerente_strutturalmente_con_revisioni_richieste"}
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--evidence",default=str(DEFAULT))
    p.add_argument("--practices",default=str(Path(__file__).with_name("pratiche.json")))
    a=p.parse_args()
    evidence=json.loads(Path(a.evidence).read_text(encoding="utf-8"))
    practices=json.loads(Path(a.practices).read_text(encoding="utf-8"))
    print(json.dumps(inspect(evidence,practices),ensure_ascii=False,indent=2))
if __name__=="__main__":main()

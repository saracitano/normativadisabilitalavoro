#!/usr/bin/env python3
"""Validazione riproducibile di collegamenti azione-norma e qualità dell'evidenza.

Non certifica vigenza né efficacia delle pratiche.
"""
import argparse,json
from pathlib import Path
from urllib.parse import urlparse

ALLOWED={"obbligo_giuridico","obbligo_condizionato","procedura_normata",
         "procedura_normata_condizionata","attuazione_possibile_di_obbligo",
         "buona_prassi_volontaria","buona_prassi_o_disciplina_specifica"}
def inspect(data):
    errors=[];warnings=[]
    norms={x["id"] for x in data["norms"]}
    actions={x["id"] for x in data["actions"]}
    if len(norms)!=len(data["norms"]):errors.append("norm_id_duplicati")
    if len(actions)!=len(data["actions"]):errors.append("action_id_duplicati")
    for action in data["actions"]:
        if action["legal_class"] not in ALLOWED:errors.append(action["id"]+":classe_sconosciuta")
        for ref in action["norm_ids"]:
            if ref not in norms:errors.append(action["id"]+":norma_mancante:"+ref)
        if not action.get("suggested_indicators"):warnings.append(action["id"]+":indicatori_non_definiti")
        if action["legal_class"] in {"obbligo_giuridico","obbligo_condizionato"}:
            warnings.append(action["id"]+":verificare_presupposti_e_articolo_esatto")
        if action["review_state"]!="validato_giuridicamente":
            warnings.append(action["id"]+":classificazione_non_validata")
    for case in data["cases"]:
        host=urlparse(case["url"]).hostname
        if not host or not case["url"].startswith("https://"):
            errors.append(case["id"]+":fonte_non_https")
        for ref in case["actions"]:
            if ref not in actions:errors.append(case["id"]+":azione_mancante:"+ref)
        if not case.get("impact_verified"):
            warnings.append(case["id"]+":esito_non_validato_indipendentemente")
    return {"actions":len(data["actions"]),"cases":len(data["cases"]),"norms":len(data["norms"]),
            "errors":errors,"warnings":warnings,
            "legal_vigency_certified":False,"business_impact_certified":False,
            "status":"non_valido" if errors else "coerente_strutturalmente_con_revisioni_richieste"}
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--file",default="aziende/pratiche.json")
    args=parser.parse_args()
    data=json.loads(Path(args.file).read_text(encoding="utf-8"))
    report=inspect(data)
    print(json.dumps(report,indent=2,ensure_ascii=False))
    raise SystemExit(1 if report["errors"] else 0)
if __name__=="__main__": main()

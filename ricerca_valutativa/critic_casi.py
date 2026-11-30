#!/usr/bin/env python3
"""Critic audit casi aziendali. Gli esiti reali richiedono dati autorizzati.
I dati pubblicati di default sono P0, e non vengono promossi automaticamente.
"""
import argparse,json
from pathlib import Path
DEFAULT=Path(__file__).with_name("AUDIT-11-CASI-2026.json")
TIERS={"P0","P1","P2","P3","P4"}
MISSING="non_disponibile_nel_repository"
def assess(data):
    errors=[];notes=[]
    records=data.get("records",[])
    ids=[r.get("case_id") for r in records]
    if len(ids)!=len(set(ids)):errors.append("case_id_duplicati")
    for record in records:
        name=record.get("case_id","?")
        if not record.get("public_sources"):
            errors.append(name+":mancano_fonti")
        for source in record.get("public_sources",[]):
            if not source["url"].startswith("https://"):
                errors.append(name+":url_non_https")
        if record.get("impact_validated") is True and not record.get("internal_documents_verified"):
            errors.append(name+":impatto_senza_documenti")
        if record.get("impact_validated") is True and not record.get("longitudinal_employee_data_verified"):
            errors.append(name+":impatto_senza_followup")
        if record.get("impact_validated") is True and not record.get("independent_worker_interviews_verified"):
            notes.append(name+":manca_verifica_qualitativa_indipendente")
        if record.get("data_access")==MISSING:
            notes.append(name+":dati_interni_non_acquisiti")
    return {"cases":len(records),"verified_independent_impacts":sum(bool(r.get("impact_validated")) for r in records),
      "files_with_employee_data":sum(bool(r.get("longitudinal_employee_data_verified")) for r in records),
      "errors":errors,"review_notes":notes,
      "level":"P0_solo_documentazione_pubblica" if not any(r.get("internal_documents_verified") for r in records) else "livelli_misti_da_revisionare"}
def evaluate_aggregate(row):
    """Check proposed aggregate outputs. No calculation from person-level data."""
    errors=[]
    required=("program_id","cohort_year","eligible_n","hired_n","hired_followup_eligible_n",
              "employed_12m_n","lost_to_followup_n","source_reference","review_status")
    for k in required:
        if k not in row: errors.append("missing:"+k)
    if errors:return errors
    counts=[row[k] for k in required if k.endswith("_n")]
    if any(not isinstance(n,int) or isinstance(n,bool) or n<0 for n in counts):
        errors.append("conteggi_invalidi")
        return errors
    if row["hired_n"]>row["eligible_n"]:
        errors.append("assunzioni_superano_eleggibili")
    if row["hired_followup_eligible_n"]>row["hired_n"]:
        errors.append("followup_supera_assunti")
    if row["employed_12m_n"]>row["hired_followup_eligible_n"]:
        errors.append("occupati_superano_coorte")
    if not row["source_reference"]:
        errors.append("manca_provenienza")
    if row["review_status"] not in {"non_verificato","verificato_da_revisore"}:
        errors.append("review_status_sconosciuto")
    if row["review_status"]=="verificato_da_revisore" and not row.get("reviewer") :
        errors.append("verifica_senza_revisore")
    return errors
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--audit",default=str(DEFAULT))
    args=parser.parse_args()
    report=assess(json.loads(Path(args.audit).read_text(encoding="utf-8")))
    print(json.dumps(report,indent=2,ensure_ascii=False))
    raise SystemExit(1 if report["errors"] else 0)
if __name__=="__main__":main()

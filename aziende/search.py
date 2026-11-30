#!/usr/bin/env python3
"""Cerca pratiche aziendali con riferimento alle norme e ai casi documentati.
La ricerca NON determina applicabilità giuridica individuale.
"""
import argparse,json,re
from pathlib import Path
DEFAULT=Path(__file__).with_name("pratiche.json")
def query(data,text,stage=None,legal_class=None):
    words=[w for w in re.findall(r"[^\W_]+",text.casefold()) if len(w)>2]
    norme={x["id"]:x for x in data["norms"]}
    cases=data["cases"]
    out=[]
    for a in data["actions"]:
        if stage and stage!=a["stage"]:continue
        if legal_class and legal_class!=a["legal_class"]:continue
        hay=" ".join([a["name"],a["stage"],a["implementation"],a["scope"],*a["actors"]]).casefold()
        score=sum(2 if w in a["name"].casefold() else 1 if w in hay else 0 for w in words)
        if words and not score:continue
        out.append({
            "id":a["id"],"name":a["name"],"stage":a["stage"],
            "legal_class":a["legal_class"],"implementation":a["implementation"],
            "review_state":a["review_state"],"score":score,
            "norms":[{"id":i,"description":norme[i]["relation"],"url":norme[i]["url"],
                      "article":norme[i]["article"],"verification":norme[i]["status"]}
                     for i in a["norm_ids"]],
            "documented_examples":[{"name":c["name"],"url":c["url"],
                 "impact_verified":c["impact_verified"]} for c in cases if a["id"] in c["actions"]],
            "notice":"Indicazione operativa; verificare il caso concreto e il testo vigente."
        })
    return sorted(out,key=lambda a:(-a["score"],a["id"]))
def main():
    p=argparse.ArgumentParser()
    p.add_argument("text",nargs="?",default="")
    p.add_argument("--stage")
    p.add_argument("--legal-class")
    p.add_argument("--file",default=str(DEFAULT))
    a=p.parse_args()
    data=json.loads(Path(a.file).read_text(encoding="utf-8"))
    print(json.dumps({"query":a.text,"results":query(data,a.text,a.stage,a.legal_class),
       "disclaimer":"Proposta informativa, non parere legale. Nessuna vigenza automatica."},
       ensure_ascii=False,indent=2))
if __name__=="__main__":main()

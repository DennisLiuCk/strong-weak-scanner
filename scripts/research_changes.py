"""Record changes between two *published* graph payloads. No DB, no inferred sales."""
import argparse
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
FOLDER = ROOT / "notes/research_changes"


def graph_at(ref):
    if not re.fullmatch(r"[a-f0-9]{40}", ref):
        raise ValueError("請提供完整提交 SHA")
    raw = subprocess.check_output(["git","show",ref+":research.html"],cwd=ROOT)
    lib,_ = json.JSONDecoder().raw_decode(raw.decode().split("const LIB=",1)[1])
    return lib["asOf"], {e["id"]: e for g in lib["knowledgeGraph"]["graphs"] for e in g["edges"]}


def compare(before, after):
    changes = {}
    for key in sorted(before.keys() | after.keys()):
        if key not in before or key not in after:
            changes[key] = "新收錄" if key in after else "已移除"
            continue
        a,b = before[key], after[key]
        if (a["from"],a["to"]) != (b["from"],b["to"]):
            changes[key] = "關係端點調整"
            continue
        delta = []
        for k,title in (("relationLabel","關係"),("commercialStageLabel","商業階段"),
                        ("evidenceLabel","證據"),("materialityLabel","材料性")):
            if a.get(k) != b.get(k):
                delta.append(f"{title}：{a.get(k) or '—'} → {b.get(k) or '—'}")
        if not delta and any(a.get(k)!=b.get(k) for k in ("claimRefs","noteRefs","financialAssessmentIds")):
            delta.append("引用變動，判定未變")
        if delta:
            changes[key] = "；".join(delta)
    return changes


def record(start, end):
    earlier, a = graph_at(start)
    later, b = graph_at(end)
    if earlier > later or start == end:
        raise ValueError("基準先後順序錯誤")
    subprocess.run(["git","merge-base","--is-ancestor",start,end],cwd=ROOT,check=True)
    data = dict(start=start, end=end, since=earlier, until=later, changes=compare(a,b))
    FOLDER.mkdir(exist_ok=True)
    path = FOLDER / (later+"-"+end[:12]+".json")
    with path.open("x",encoding="utf8",newline="\n") as handle:
        json.dump(data,handle,ensure_ascii=False,indent=2)
        handle.write("\n")
    print(path.name, earlier, later,len(data["changes"]))


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("start")
    p.add_argument("end")
    args=p.parse_args()
    record(args.start,args.end)

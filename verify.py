"""Offline verification of the published report and its companion files."""
import csv
import io
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent


def check(test, message):
    if not test:
        raise ValueError(message)


def read_data():
    html = (BASE / "index.html").read_text(encoding="utf-8")
    embedded = re.search(r'<script id="data" type="application/json">(.*?)</script>', html, re.S)
    check(embedded, "Missing embedded report data")
    raw = json.loads(embedded[1])["raw"]
    check(len(raw) == 12, "Expected 12 datasets")
    tables = {}
    for key, content in raw.items():
        is_json = key in ("paired", "phy")
        name = "scienceone-" + key + (".json" if is_json else ".csv")
        encoding = "utf-8" if is_json else "utf-8-sig"
        check((BASE / "data" / name).read_bytes() == content.encode(encoding), name)
        tables[key] = json.loads(content) if is_json else list(csv.DictReader(io.StringIO(content)))
    print("OK: all 12 files match the HTML downloads")
    return tables


def scores(tables):
    common = gaps = 0
    for key in ("score21", "score3", "score4"):
        answers = {"ScienceOne": {}, "GPT-6.2 Sol": {}}
        for row in tables[key]:
            if row.get("口径", "主卷分数") != "主卷分数":
                continue
            name = row.get("model") or row["模型"]
            name = "ScienceOne" if "ScienceOne" in name else name
            if name not in answers:
                continue
            question = row.get("assignment") or row["题号"]
            score = row.get("score", row.get("得分", row.get("实得")))
            maximum = row.get("max_score") or row.get("分值") or row["上限"]
            check(question not in answers[name], (key, name, question))
            answers[name][question] = None if score == "" else float(score) == float(maximum)
        api, sol = answers.values()
        check(api.keys() == sol.keys() and len(api) == 7, key)
        for q in sol:
            check(sol[q], (key, q, "Sol"))
            if api[q] is None:
                check(key == "score3" and q in ("1", "4"), (key, q, "missing"))
                gaps += 1
            else:
                check(api[q], (key, q, "ScienceOne"))
                common += 1
    check((common, gaps) == (19, 2), "Main exams")
    statuses = [r["status"] for r in tables["phy"]]
    check(len(statuses) == 10 and statuses.count("pass") == 7 and statuses.count("length") == 3,
          "Physics cases")
    print(f"OK: {common} shared full scores, {gaps} missing. Physics: 7/10, 3 truncated")


def tokens(tables):
    # Use the archived flags for standard single-message requests and first occurrences.
    rows = tables["tokens"]
    inputs = [r for r in rows if r["standard"] == r["first"] == "True" and int(r["prompt"] or 0) > 0]
    streams = [r for r in rows if r["streamed"] == "True" and int(r["chunks"] or 0) >= 10]
    check((len(inputs), len(streams)) == (46, 42), "Sample counts")
    for model, expected in [("o200k_base", (46, 41)), ("Omni", (7, 2))]:
        n = sum(int(r["prompt"]) == int(r[model + "_in_len"]) + 6 for r in inputs)
        m = sum(r[model + "_stream_match"] == "1" for r in streams)
        check((n, m) == expected, (model, n, m))
        print(f"OK: {model}: inputs {n}/{len(inputs)}, streaming boundaries {m}/{len(streams)}")
    a, b = tables["paired"]
    check(a["text"] == b["text"] and len(a["text"]) == 562, "Output pair")
    check(sorted(len(x["blocks"]) for x in (a, b)) == [16, 46], "Block counts")
    check(all(sum(x["blocks"]) == len(x["text"]) for x in (a, b)), "Block lengths")
    print("OK: identical 562-character outputs, 16 and 46 blocks")


if __name__ == "__main__":
    data = read_data()
    scores(data)
    tokens(data)

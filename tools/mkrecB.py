#!/usr/bin/env python3
"""Build unit records from a compact text spec and append via tools/add_record.py.
Usage: python3 tools/mkrecB.py SPECFILE
Spec: blocks separated by blank lines; first line 'n|printed_number|ahnika|kind|scan_pages|printed_page';
following lines: the deva text (lines joined by a space) and optional lines starting
'U:' uncertain, 'N:' note, 'F:' footnote as 'marker|text'."""
import json, sys, subprocess
recs = []
for block in open(sys.argv[1], encoding="utf-8").read().strip().split("\n\n"):
    lines = [l for l in block.split("\n") if l.strip()]
    n, pn, ah, kind, sp, pp = lines[0].split("|")
    r = {"n": int(n), "printed_number": pn or None, "ahnika": int(ah), "kind": kind,
         "deva": "", "scan_page": [int(x) for x in sp.split(",")], "printed_page": pp,
         "uncertain": [], "notes": [], "footnotes": []}
    body = []
    for l in lines[1:]:
        if l.startswith("U:"): r["uncertain"].append(l[2:].strip())
        elif l.startswith("N:"): r["notes"].append(l[2:].strip())
        elif l.startswith("F:"):
            m, t = l[2:].strip().split("|", 1); r["footnotes"].append({"marker": m.strip(), "text": t.strip()})
        else: body.append(l.strip())
    r["deva"] = " ".join(body)
    recs.append(r)
subprocess.run(["python3", "tools/add_record.py", "passB/text.json"], input=json.dumps(recs, ensure_ascii=False), text=True, check=True)

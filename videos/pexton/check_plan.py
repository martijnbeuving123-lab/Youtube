"""Cue phrases in order, page phrases on the page, caption widths. ~/kvenv/bin/python videos/pexton/check_plan.py"""
import sys, json; sys.path.insert(0, "videos/pexton"); import comps as c; from plan import PLAN
for b in json.load(open("videos/pexton/beats.json")):
    last = -1
    for s in PLAN[b["id"]]:
        i = b["text"].lower().find(s[0].lower())
        if i < 0 or i < last: print(b["id"], "CUE", s[0])
        last = i
        if s[1] == "page":
            q = [c.nrm(x) for x in s[3].split() if c.nrm(x)]; w = [c.nrm(x[0]) for x in c.words(s[2]) if c.nrm(x[0])]
            if not any(w[k:k + len(q)] == q for k in range(len(w))): print(b["id"], "PAGE", s[2], s[3], [p for p in range(1, 10) if (lambda W: any(W[k:k + len(q)] == q for k in range(len(W))))([c.nrm(x[0]) for x in c.words(p) if c.nrm(x[0])])])

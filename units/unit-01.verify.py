"""Checks every number and code output in Unit 1 notes.

Each ```python block in the notes is run and its stdout must equal the
```text block right after it. Every number in the results-portal effort model
(1.1 example, 1.3 example, 1.3 try and its answer, Q11 answer) is read from the
notes text, recomputed, and compared; the interactive page's data must match.
Standard library only.
"""
import contextlib
import io
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-01.md").read_text()
page = (HERE.parent / "interactive" / "weakest-link.html").read_text()


def grab(pattern, what):
    m = re.search(pattern, md)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [int(g) for g in m.groups()]


# --- Code blocks: run each and compare with its printed output ---
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 1, f"expected 1 code/output pair, found {len(pairs)}"
for i, (code, shown) in enumerate(pairs, 1):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, f"<block {i}>", "exec"), {"__name__": f"block{i}"})
    got = buf.getvalue().rstrip()
    assert got == shown.rstrip(), f"block {i} output differs:\n--- notes\n{shown}\n--- actual\n{got}"

# --- Model data, read from the notes (the true values are fixed here) ---
KEYS = ["password", "wifi", "phish", "server", "room"]
base = dict(zip(KEYS, grab(
    r"guess a staff password, (\d+); sniff the hostel Wi-Fi \(capture its traffic\), (\d+); phish a staff member \(fool them with a fake message\), (\d+); "
    r"exploit the unpatched web server, (\d+); walk into the server room, (\d+)", "1.1 starting efforts")))
assert base == {"password": 2, "wifi": 3, "phish": 4, "server": 6, "room": 8}, f"1.1 efforts changed: {base}"

b = grab(r"HTTPS adds (\d+) to Wi-Fi; strong passwords add (\d+) to password; two-factor login adds (\d+) to "
         r"password and (\d+) to phishing; phishing training adds (\d+) to phishing; monthly patching adds (\d+) "
         r"to server; lock and CCTV add (\d+) to server room", "1.3 control bonuses")
controls = {"https": {"wifi": b[0]}, "strong": {"password": b[1]}, "2fa": {"password": b[2], "phish": b[3]},
            "training": {"phish": b[4]}, "patch": {"server": b[5]}, "lock": {"room": b[6]}}
assert b == [57, 38, 20, 16, 6, 44, 22], f"1.3 bonuses changed: {b}"


def effort(chosen):
    e = dict(base)
    for c in chosen:
        for k, v in controls[c].items():
            e[k] += v
    return e


# 1.1 example "Finding the easiest way into the results portal"
*listed, shown_min = grab(r"the minimum of (\d+), (\d+), (\d+), (\d+) and (\d+) is (\d+)", "1.1 minimum")
assert listed == list(base.values()) and shown_min == min(base.values()) == 2

# 1.3 example "Choosing controls for the results portal"
e = effort(["https"])
assert grab(r"Wi-Fi rises to (\d+), but the minimum is still (\d+)", "1.3 step 1") == [e["wifi"], min(e.values())] == [60, 2]
e = effort(["https", "strong"])
assert min(e, key=e.get) == "phish"
assert grab(r"Password rises to (\d+); the minimum is now (\d+) \(phishing\)", "1.3 step 2") == [e["password"], min(e.values())] == [40, 4]
e = effort(list(controls))
s3 = grab(r"Password (\d+), Wi-Fi (\d+), phishing (\d+) \+ (\d+) \+ (\d+) = (\d+), server (\d+), server room (\d+)\. "
          r"The minimum is (\d+): phishing", "1.3 step 3")
assert s3 == [e["password"], e["wifi"], base["phish"], controls["2fa"]["phish"], controls["training"]["phish"],
              e["phish"], e["server"], e["room"], min(e.values())], s3
assert min(e, key=e.get) == "phish" and e["phish"] == 26
assert grab(r"rose from (\d+) hours to (\d+)", "1.3 conclusion") == [min(base.values()), min(e.values())]

# 1.3 try "Your turn: forgetting two-factor login" and its answer
e = effort([c for c in controls if c != "2fa"])
assert grab(r"Password is now (\d+) \+ (\d+) = (\d+) hours", "1.3 try") == [base["password"], controls["strong"]["password"], e["password"]]
ans = grab(r"Phishing = (\d+) \+ (\d+) = (\d+) hours \(no two-factor bonus of (\d+)\)\. Wi-Fi = (\d+) \+ (\d+) = (\d+); "
           r"server = (\d+) \+ (\d+) = (\d+); server room = (\d+) \+ (\d+) = (\d+)\. The minimum is (\d+) hours", "1.3 try answer")
assert ans == [base["phish"], controls["training"]["phish"], e["phish"], controls["2fa"]["phish"],
               base["wifi"], controls["https"]["wifi"], e["wifi"], base["server"], controls["patch"]["server"], e["server"],
               base["room"], controls["lock"]["room"], e["room"], min(e.values())], ans
assert min(e, key=e.get) == "phish" and e["phish"] == 10
assert grab(r"costs (\d+) hours instead of (\d+)", "1.3 try answer end") == [10, 26]

# Q11 model answer quotes the same figures
assert grab(r"(\d+)-hour password path", "Q11 password path") == [2]
assert grab(r"easiest path costs (\d+) hours; without two-factor login it falls to (\d+) hours", "Q11 numbers") == [26, 10]

# --- The interactive page uses the same data ---
for k, v in base.items():
    assert re.search(rf"id: '{k}', name: '[^']+', base: {v} }}", page), f"page base for {k} differs from notes"
page_add = {cid: dict((k, int(v)) for k, v in re.findall(r"(\w+): (\d+)", add))
            for cid, add in re.findall(r"id: '(\w+)', name: '[^']+', kind: '[^']+', method: '[^']+', add: \{([^}]*)\}", page)}
for cid, add in controls.items():
    assert page_add.get(cid) == add, f"page control {cid}: {page_add.get(cid)} vs notes {add}"

print("unit-01.verify.py: all checks passed")

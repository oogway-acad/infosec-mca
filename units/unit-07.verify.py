"""Checks every number and code output in Unit 7 notes.

Each ```python block is run and its stdout must equal the ```text block after it.
GDPR fines and 72-hour deadlines (7.1 example, try, check answer, Q5) and the
ethics scores (7.2 example, table, try and its answer) are read from the notes
text and recomputed; the interactive page's case data must match the notes.
Standard library only.
"""
import contextlib
import io
import re
from datetime import datetime, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-07.md").read_text()
page = (HERE.parent / "interactive" / "ethics-scorecard.html").read_text()


def grab(pattern, what, conv=int):
    m = re.search(pattern, md)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [conv(g) for g in m.groups()]


def num(s):
    return int(s.replace(",", "").replace("+", ""))


# --- Code blocks: run each and compare with its printed output ---
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 2, f"expected 2 code/output pairs, found {len(pairs)}"
for i, (code, shown) in enumerate(pairs, 1):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, f"<block {i}>", "exec"), {"__name__": f"block{i}"})
    got = buf.getvalue().rstrip()
    assert got == shown.rstrip(), f"block {i} output differs:\n--- notes\n{shown}\n--- actual\n{got}"


def gdpr_cap(turnover_m, pct, floor_m):
    """Maximum fine in € million: the higher of pct% of turnover and the fixed amount."""
    share = turnover_m * pct / 100
    return share, max(share, floor_m)


def deadline(text):
    t = datetime.strptime(text, "%A %d %B %Y %H:%M")
    assert t.strftime("%A") == text.split()[0], f"weekday wrong in '{text}'"
    return (t + timedelta(hours=72)).strftime("%A %-d %B %Y %H:%M")


# --- 7.1 example "A Nepali company under GDPR: fine and deadline" ---
[t] = grab(r"worldwide turnover last year was €([\d,]+) million", "example turnover", num)
pct, share, cap = grab(r"(\d+)% of €[\d,]+ million = €([\d,]+) million\. The rule says \"whichever is higher\", so the cap is €([\d,]+) million", "example step 3", num)
assert pct == 4 and (share, cap) == gdpr_cap(t, 4, 20), (t, share, cap)
aware = grab(r"On (\w+ \d+ \w+ \d{4}) at (\d\d:\d\d) its security team", "example awareness time", str)
due = grab(r"72 hours from awareness: \w+ \d\d:\d\d \+ 72 hours = (\w+ \d+ \w+ \d{4}) at (\d\d:\d\d)", "example step 2", str)
assert deadline(" ".join(aware)) == " ".join(due), (aware, due)
t2, share2, cap2 = grab(r"€([\d,]+) million turnover, 4% = €([\d,]+) million, which is higher than €20 million, so the cap is €([\d,]+) million", "example step 4", num)
assert (share2, cap2) == gdpr_cap(t2, 4, 20) and share2 > 20, (t2, share2, cap2)
# the deadline code block uses the same moment as the example text
assert "datetime(2026, 3, 6, 16, 30)" in md and " ".join(aware) == "Friday 6 March 2026 16:30"

# --- 7.1 try "Your turn: the lower tier" and its answer ---
[tt] = grab(r"firm with a turnover of €([\d,]+) million breaks a lesser", "try turnover", num)
tw = grab(r"becomes aware of a breach on (\w+ \d+ \w+ \d{4}) at (\d\d:\d\d)", "try awareness time", str)
s, c = grab(r"\(1\) 2% of €[\d,]+ million = €([\d,]+) million, which is higher than €10 million, so the maximum fine is €([\d,]+) million", "try answer fine", num)
assert (s, c) == gdpr_cap(tt, 2, 10) and s > 10, (tt, s, c)
td = grab(r"\(2\) \w+ \d+ \w+ \d{4} \d\d:\d\d \+ 72 hours = (\w+ \d+ \w+ \d{4}) at (\d\d:\d\d)", "try answer deadline", str)
assert deadline(" ".join(tw)) == " ".join(td), (tw, td)
assert grab(r"1\. (2)% of €([\d,]+) million = €([\d,]+) million\. Compare", "try prompt", num) == [2, tt, s]

# --- 7.1 check answer 3 and Q5 ---
for label, pat in (("7.1 check 3", r"(\d+)% of €([\d,]+) million = €([\d,]+) million, which is lower than €20 million\. The rule is \"whichever is higher\", so the maximum fine is €([\d,]+) million"),
                   ("Q5", r"\*\*Q5\.\*\* (\d+)% of €([\d,]+) million = €([\d,]+) million\. This is higher than €20 million, so the maximum fine is €([\d,]+) million")):
    p, tv, sh, cp = grab(pat, label, num)
    assert p == 4 and (sh, cp) == gdpr_cap(tv, 4, 20), (label, tv, sh, cp)
assert re.search(r"€400 million turnover commits", md) and re.search(r"turnover of €1,000 million and commits", md)

# --- 7.2 example "Case study: keystroke logging in the college lab" ---
def scores_line(label):
    m = re.search(rf"{label} = ([+-]?\d+) ([+-]) (\d+) ([+-]) (\d+) = ([+-]?\d+)", md)
    assert m, f"no score sum for option {label}"
    a, s1, b, s2, c, tot = m.groups()
    vals = [int(a), int(b) * (1 if s1 == "+" else -1), int(c) * (1 if s2 == "+" else -1)]
    return vals, int(tot)

lab = {}
for o in "ABC":
    vals, tot = scores_line(o)
    assert sum(vals) == tot, f"option {o}: {vals} sums to {sum(vals)}, notes say {tot}"
    lab[o] = vals
best = max(lab, key=lambda k: sum(lab[k]))
assert grab(r"The highest total is (\w) \(\+(\d+)\)", "example best", str) == [best, str(sum(lab[best]))]
lab_breaks = {"A": ["R1", "R2", "R3"], "B": [], "C": ["R4"]}
assert "A breaks R1, R2 and R3. B breaks none. C breaks R4." in md
clean = [o for o, b in lab_breaks.items() if not b]
assert clean == [best] == ["B"] and "Both methods choose **B**" in md

# table after the example repeats the same numbers
rows = re.findall(r"^\| ([ABC])\. [^|]+\| ([+-]?\d+) \| ([+-]?\d+) \| ([+-]?\d+) \| ([+-]?\d+) \| ([^|]+) \|$", md, re.M)
assert len(rows) == 3, f"expected 3 table rows, found {len(rows)}"
for o, a, b, c, tot, br in rows:
    assert [int(a), int(b), int(c)] == lab[o] and int(tot) == sum(lab[o]), f"table row {o}"
    assert [x.strip() for x in br.split(",")] == (lab_breaks[o] or ["none"]), f"table rules {o}"

# --- 7.2 try "Your turn: the quiet fix" and its answer ---
d_e = grab(r"D = ([+-]\d+), ([+-]\d+), ([+-]\d+); E = ([+-]\d+), ([+-]\d+), ([+-]\d+)\.", "try scores")
fix = {"D": d_e[:3], "E": d_e[3:]}
assert grab(r"The total for D is done: (\d+) - (\d+) \+ (\d+) = \+(\d+)", "try D total") == [3, 2, 1, sum(fix["D"])]
e1, e2, e3, et = grab(r"\(1\) E: (-?\d+) \+ (\d+) - (\d+) = (-?\d+)\.", "try answer E total")
assert [e1, e2, -e3] == fix["E"] and et == sum(fix["E"]) == 0
dt, et2 = grab(r"D \(\+(\d+)\) is higher than E \((-?\d+)\)", "try answer comparison")
assert (dt, et2) == (sum(fix["D"]), sum(fix["E"])) and dt > et2
a, b, c, newd, et3 = grab(r"D's total becomes (\d+) - (\d+) \+ (\d+) = (-?\d+), lower than E's (-?\d+)", "try answer what-if")
assert [a, -b, c] == [fix["D"][0], -5, fix["D"][2]] and newd == a - b + c == -1 and newd < et3 == sum(fix["E"])
assert re.search(r"customers' score for option D from (-\d+) to (-\d+)", md).groups() == (str(fix["D"][1]), "-5")
fix_breaks = {"D": ["R2", "R4"], "E": []}
assert "D breaks R2" in md and "R4 (the company fails" in md and "E breaks no rule" in md

# --- The interactive page uses the same cases ---
page_opts = {o: ([int(x) for x in sc.split(",")], re.findall(r"'(R\d)'", br))
             for o, sc, br in re.findall(r"\{ id: '([A-E])', name: '[^']+', scores: \[([^\]]*)\], breaks: \[([^\]]*)\] \}", page)}
for o, vals in {**lab, **fix}.items():
    assert page_opts.get(o, (None,))[0] == vals, f"page scores for {o}: {page_opts.get(o)} vs notes {vals}"
for o, br in {**lab_breaks, **fix_breaks}.items():
    assert page_opts[o][1] == br, f"page rules for {o}: {page_opts[o][1]} vs notes {br}"

# --- ETA penalties in the offences table, and Q7's model answer that quotes them ---
rows = {k: (int(y), num(r)) for k, y, r in re.findall(r"^\| [^|]+\(s\. (\d+)\) \| [^|]+ \| (\d) years?, Rs ([\d,]+) or both \[verify\] \|$", md, re.M)}
assert rows == {"44": (3, 200000), "45": (3, 200000), "46": (3, 200000), "47": (5, 100000), "48": (2, 10000), "52": (2, 100000)}, rows
assert (f"up to {rows['45'][0]} years, Rs {rows['45'][1]:,} or both for unauthorized access, and up to "
        f"{rows['47'][0]} years, Rs {rows['47'][1]:,} or both for publishing illegal material") in md
# Option B gives notice and gets consent, so it keeps R1 as worded here and on the page
r1 = "collect personal data only with notice and consent"
assert r1 in md and r1 in page.lower() and "students accept this lab-use policy at login" in md

print("unit-07.verify.py: all checks passed")

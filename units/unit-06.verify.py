"""Checks every number in Unit 6 notes.

The ```python block is run and its stdout must equal the ```text block after
it. Every figure in the 6.2 example, the 6.2 try and its answer, the 6.2 check
answer, Q2 and Q12 is read from the notes text, recomputed and compared. The
interactive page's data must match the notes. Standard library only.
"""
import contextlib
import io
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-06.md").read_text()
page = (HERE.parent / "interactive" / "risk-ale-calculator.html").read_text()

N = r"(−?[\d,]+(?:\.\d+)?)"  # a number as printed: 1,500,000 or 0.6 or −175,000


def num(s):
    return float(s.replace(",", "").replace("−", "-"))


def grab(pattern, what):
    m = re.search(pattern.replace("#", N), md)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [num(g) for g in m.groups()]


def same(got, want, what):
    assert len(got) == len(want) and all(abs(g - w) < 1e-9 for g, w in zip(got, want)), \
        f"{what}: notes {got} vs computed {want}"


# --- Code block: run it and compare with its printed output ---
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 1, f"expected 1 code/output pair, found {len(pairs)}"
code, shown = pairs[0]
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(compile(code, "<block 1>", "exec"), {"__name__": "block1"})
assert buf.getvalue().rstrip() == shown.rstrip(), f"code output differs:\n{shown}\n---\n{buf.getvalue()}"

# --- 6.2 example "Risk analysis for a savings cooperative" ---
av_srv, av_lap = grab(r"records, valued at Rs #.*?An office laptop with member files, Rs #\.", "assets")
ef_r, aro_r, ef_d, aro_d, ef_t, aro_t = grab(
    r"Ransomware: EF #, ARO #\. Disk failure: EF #, ARO #\. Laptop theft: EF #, ARO #\.", "EF and ARO")
# the code block must use the same data as the example text
assert f'("Ransomware",   {int(av_srv):_}, {ef_r}, {aro_r})' in code, "code ransomware row differs from text"
assert f'("Disk failure", {int(av_srv):_}, {ef_d}, {aro_d})' in code, "code disk row differs from text"
assert f'("Laptop theft",   {int(av_lap):_}, {ef_t}, {aro_t})' in code, "code laptop row differs from text"

ale = lambda av, ef, aro: round(round(av * ef) * aro)
before = {"r": ale(av_srv, ef_r, aro_r), "d": ale(av_srv, ef_d, aro_d), "t": ale(av_lap, ef_t, aro_t)}
s = grab(r"ransomware SLE = # × # = #, ALE = # × # = #\. The total ALE is Rs #\.", "step 4")
same(s, [av_srv, ef_r, round(av_srv * ef_r), round(av_srv * ef_r), aro_r, before["r"], sum(before.values())], "step 4")
assert sum(before.values()) == 525_000

cost_b, ef_r2, ef_r3, ef_d2, ef_d3 = grab(
    r"offline backup, tested monthly, costs Rs # a year; it lowers EF for ransomware from # to # and for disk failure from # to #\.",
    "backup control")
assert (ef_r2, ef_d2) == (ef_r, ef_d)
cost_l, ef_t2, ef_t3 = grab(r"cable lock costs Rs # a year; it lowers the theft EF from # to #", "laptop control")
assert ef_t2 == ef_t

after_r, after_d = ale(av_srv, ef_r3, aro_r), ale(av_srv, ef_d3, aro_d)
red_b = before["r"] + before["d"] - after_r - after_d
s = grab(r"ransomware ALE falls from # to # and disk failure from # to #, a reduction of #\. "
         r"Net benefit = # − # = #; risk leverage = # / # = #\.", "step 6 backup")
same(s, [before["r"], after_r, before["d"], after_d, red_b, red_b, cost_b, red_b - cost_b,
         red_b, cost_b, round(red_b / cost_b, 2)], "step 6 backup")
after_t = ale(av_lap, ef_t3, aro_t)
red_l = before["t"] - after_t
s = grab(r"Laptop control: ALE falls from # to #, a reduction of #; net benefit = # − # = #; "
         r"risk leverage = # / # = #\.", "step 6 laptop")
same(s, [before["t"], after_t, red_l, red_l, cost_l, red_l - cost_l, red_l, cost_l, round(red_l / cost_l, 2)],
     "step 6 laptop")
assert red_b - cost_b > red_l - cost_l > 0  # "both worth buying; the backup comes first"

# --- 6.2 try "the Rs 400,000 monitoring service" and its answer ---
cost_m, aro_r2, aro_r3, sle_r, aro_r4, ale_m = grab(
    r"monitoring service costs Rs # a year and lowers the ransomware ARO from # to #\. .*?"
    r"new ransomware ALE is # × # = #\.", "try")
assert aro_r2 == aro_r and aro_r4 == aro_r3 and sle_r == round(av_srv * ef_r)
same([ale_m], [round(sle_r * aro_r3)], "try ALE")
red_m = before["r"] - ale_m
s = grab(r"The ALE reduction is # − # = #\. The net benefit is # − # = #\. The risk leverage is # / # = #\.",
         "try answer")
same(s, [before["r"], ale_m, red_m, red_m, cost_m, red_m - cost_m, red_m, cost_m, round(red_m / cost_m, 2)],
     "try answer")
same(grab(r"ransomware ALE more \(by #\)", "try answer backup"), [before["r"] - after_r], "try answer backup")

# --- 6.2 check answer 1 ---
s = grab(r"ARO = 1/4 = #\. ALE = # × # = Rs # a year\.", "6.2 check 1")
q = grab(r"A risk has SLE Rs # and happens once every four years", "6.2 check 1 question")
same(s, [0.25, q[0], 0.25, q[0] * 0.25], "6.2 check 1")

# --- Q2 ---
av = grab(r"\*\*Q2\.\*\* An asset worth Rs # loses a quarter", "Q2")[0]
s = grab(r"EF = #, so SLE = # × # = Rs #\. ARO = #, so ALE = # × # = Rs # a year\.", "Q2 answer")
same(s, [0.25, av, 0.25, av * 0.25, 2, av * 0.25, 2, av * 0.25 * 2], "Q2 answer")

# --- Q12 case study ---
av12, cost_a, ef_a, cost_bb = grab(
    r"valued at Rs #\. The IT head .*? Option A, an offline backup system, costs Rs # a year and lowers the exposure "
    r"factor to #\. Option B, a managed firewall and IDS service, costs Rs # a year", "Q12 question")
ef0, aro0, aro_b = 0.5, 1 / 4, 1 / 10  # "half", "once every four years", "once every ten years"
assert "destroy half the value each time and strikes once every four years" in md
assert "lowers the rate to once every ten years" in md
sle0 = av12 * ef0
ale0 = sle0 * aro0
s = grab(r"AV = Rs #, EF = #, so SLE = Rs #\. ARO = 1/4 = #, so ALE = # × # = Rs # a year\.", "Q12 before")
same(s, [av12, ef0, sle0, aro0, sle0, aro0, ale0], "Q12 before")
sle_a = av12 * ef_a
ale_a = sle_a * aro0
s = grab(r"SLE = # × # = Rs # and ALE = # × # = Rs #\. Reduction = # − # = Rs #\. Net benefit = # − # = Rs #\. "
         r"Risk leverage = # / # = #\.", "Q12 option A")
same(s, [av12, ef_a, sle_a, sle_a, aro0, ale_a, ale0, ale_a, ale0 - ale_a, ale0 - ale_a, cost_a,
         ale0 - ale_a - cost_a, ale0 - ale_a, cost_a, round((ale0 - ale_a) / cost_a, 2)], "Q12 option A")
ale_b = sle0 * aro_b
s = grab(r"ARO falls to 1/10 = #, so ALE = # × # = Rs #\. Reduction = # − # = Rs #\. Net benefit = # − # = −Rs #\. "
         r"Risk leverage = # / # = #\.", "Q12 option B")
same(s, [aro_b, sle0, aro_b, ale_b, ale0, ale_b, ale0 - ale_b, ale0 - ale_b, cost_bb,
         -(ale0 - ale_b - cost_bb), ale0 - ale_b, cost_bb, round((ale0 - ale_b) / cost_bb, 2)], "Q12 option B")
assert ale0 - ale_a - cost_a > 0 > ale0 - ale_b - cost_bb  # "choose Option A"

# --- The interactive page uses the same data ---
def page_row(rx, what):
    m = re.search(rx, page)
    assert m, f"page row missing: {what}"
    return [float(g) for g in m.groups()]

same(page_row(r"id: 'r', name: 'Ransomware', av: (\d+), ef: ([\d.]+), aro: ([\d.]+)", "ransomware"),
     [av_srv, ef_r, aro_r], "page ransomware")
same(page_row(r"id: 'd', name: 'Disk failure', av: (\d+), ef: ([\d.]+), aro: ([\d.]+)", "disk"),
     [av_srv, ef_d, aro_d], "page disk")
same(page_row(r"id: 't', name: 'Laptop theft', av: (\d+), ef: ([\d.]+), aro: ([\d.]+)", "laptop"),
     [av_lap, ef_t, aro_t], "page laptop")
same(page_row(r"id: 'backup', .*?cost: (\d+), set: \{ r: \{ ef: ([\d.]+) \}, d: \{ ef: ([\d.]+) \} \}", "backup"),
     [cost_b, ef_r3, ef_d3], "page backup")
same(page_row(r"id: 'laptop', .*?cost: (\d+), set: \{ t: \{ ef: ([\d.]+) \} \}", "laptop control"),
     [cost_l, ef_t3], "page laptop control")
same(page_row(r"id: 'monitor', .*?cost: (\d+), set: \{ r: \{ aro: ([\d.]+) \} \}", "monitoring"),
     [cost_m, aro_r3], "page monitoring")

print("unit-06.verify.py: all checks passed")

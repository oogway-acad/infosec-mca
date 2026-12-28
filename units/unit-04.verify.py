"""Checks every number and code output in Unit 4 notes.

Each ```python block is run in order in one namespace (the notes tell students
to run the 4.4 blocks in one file) and its stdout must equal the ```text block
right after it. Numbers in the two-phase update example, try and Q7, the
tracker example, try, Q8 and Q11, and the binary-search answer are read from
the notes text and recomputed (inference figures from the notes' own sqlite3
table). The interactive pages must use the same data. Standard library only.
"""
import contextlib
import io
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-04.md").read_text()
INTER = HERE.parent / "interactive"


def grab(pattern, what, text=md):
    m = re.search(pattern, text)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [int(g.replace(",", "").replace("−", "-")) for g in m.groups()]


NUM = r"(−?[\d,]+)"

# --- Code blocks: run each in order and compare with its printed output ---
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 11, f"expected 11 code/output pairs, found {len(pairs)}"
ns = {"__name__": "unit04"}
for i, (code, shown) in enumerate(pairs, 1):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, f"<block {i}>", "exec"), ns)
    got = buf.getvalue().rstrip()
    assert got == shown.rstrip(), f"block {i} output differs:\n--- notes\n{shown}\n--- actual\n{got}"

# --- 4.2 example "Two-phase update for the paper order" ---
stock, reorder_pt, budget, price, req = grab(
    rf"Stock {NUM} boxes, reorder point {NUM} boxes \(below this, the store orders more\), Accounts budget Rs {NUM}, "
    rf"price Rs {NUM} a box\. Accounts orders {NUM} boxes", "4.2 example data")
assert (stock, reorder_pt, budget, price, req) == (107, 100, 25000, 350, 50)
assert grab(rf"Check stock: {NUM} ≥ {NUM}", "step 2") == [stock, req] and stock >= req
t_stock = stock - req
assert grab(rf"T-stock = {NUM} − {NUM} = {NUM}\.", "step 3") == [stock, req, t_stock]
cost = req * price
t_budget = budget - cost
assert budget >= cost
assert grab(rf"cost {NUM} × {NUM} = Rs {NUM} and check the budget: {NUM} ≥ {NUM}\. T-budget = {NUM} − {NUM} = Rs {NUM}",
            "step 4") == [req, price, cost, budget, cost, budget, cost, t_budget]
assert grab(rf"Since {NUM} < {NUM}, set T-reorder = yes", "step 5") == [t_stock, reorder_pt] and t_stock < reorder_pt
assert grab(rf"Copy T-stock to stock \({NUM}\), T-budget to budget \(Rs {NUM}\)", "step 7") == [t_stock, t_budget]
assert grab(rf"stock shows {NUM} but budget still Rs {NUM}\. .*?stock {NUM} again \(not {NUM}\), budget Rs {NUM}\.",
            "failure in step 7") == [t_stock, budget, t_stock, t_stock - req, t_budget]

# --- 4.2 try "the Library order" and its answer ---
lib_budget, lib_req = grab(rf"Library \(budget Rs {NUM}\) orders {NUM} boxes", "4.2 try")
assert grab(rf"T-stock = {NUM} − {NUM} = \.\.\.", "4.2 try T-stock") == [t_stock, lib_req]
assert grab(rf"the cost is {NUM} × {NUM} = \.\.\.", "4.2 try cost") == [lib_req, price]
s2, c2 = t_stock - lib_req, lib_req * price
b2 = lib_budget - c2
assert s2 >= 0 and b2 >= 0
assert grab(rf"T-stock = {NUM} − {NUM} = {NUM}\. Cost = {NUM} × {NUM} = Rs {NUM}\. T-budget = {NUM} − {NUM} = Rs {NUM}\. "
            rf"Since {NUM} < {NUM}, the reorder flag is set\.", "4.2 try answer") == [
    t_stock, lib_req, s2, lib_req, price, c2, lib_budget, c2, b2, s2, reorder_pt]
assert grab(rf"stock = {NUM}, budget = Rs {NUM}\. If the commit phase recalculated \"stock − {NUM}\" on the repeat, "
            rf"stock would become {NUM} − {NUM} = {NUM}", "4.2 try answer end") == [s2, b2, lib_req, s2, lib_req, s2 - lib_req]

# --- Q7 model answer repeats the example ---
q7 = re.search(r"Model answer: A two-phase update.*", md).group(0)
assert grab(rf"has {NUM} boxes of paper, the reorder point is {NUM}, and Accounts, with a budget of Rs {NUM}, orders {NUM} boxes at Rs {NUM}",
            "Q7 data", q7) == [stock, reorder_pt, budget, req, price]
assert grab(rf"{NUM} ≥ {NUM}, so T-stock = {NUM}; cost {NUM} ≤ {NUM}, so T-budget = Rs {NUM}; {NUM} < {NUM}", "Q7 intent", q7) == [
    stock, req, t_stock, cost, budget, t_budget, t_stock, reorder_pt]
assert grab(rf"copies {NUM}, Rs {NUM} and yes", "Q7 commit", q7) == [t_stock, t_budget]
assert grab(rf"stock {NUM}, not {NUM}\.", "Q7 end", q7) == [t_stock, t_stock - req]

# --- 4.3 binary search figures quoted in the answer ---
secret, asked = (int(x) for x in re.search(r"salary = (\d+), found with (\d+) yes/no", md).groups())
assert grab(rf"needed only {NUM} answers to narrow {NUM} to {NUM} down to the exact salary of {NUM}", "4.3 answer") == [
    asked, 0, 100000, secret]

# --- 4.4 inference figures, from the notes' own table ---
stat, N = ns["stat"], ns["N"]


def q(where, expr="SUM(fine)"):
    return stat(expr, where)


def size(where):
    return stat("COUNT(*)", where)


def amounts(col, where):
    return [r[0] for r in ns["db"].execute(f"SELECT {col} FROM students WHERE {where} ORDER BY rowid")]


M, MK = "gender = 'M'", "gender = 'M' AND NOT hall = 'Kanchenjunga'"
F, FK = "gender = 'F'", "gender = 'F' AND NOT hall = 'Kanchenjunga'"

# example "Finding a tracker for Hari's scholarship" (n = 2)
assert grab(r"First split\.\*\* C1 = hall = 'Kanchenjunga' \(size (\d+)\), T = women in Kanchenjunga \(size (\d+)\)",
            "Hari step 2") == [size("hall = 'Kanchenjunga'"), size("gender = 'F' AND hall = 'Kanchenjunga'")]
assert grab(r"C1 = gender = 'M' \((\d+) men\), T = men not in Kanchenjunga \((\d+)\)", "Hari step 3") == [size(M), size(MK)]
assert 2 <= size(M) <= N - 2 and 2 <= size(MK) <= N - 2
m = re.search(r"q\(C1\) = (\d+(?: \+ \d+)+) = (\d+); q\(T\) = (\d+(?: \+ \d+)+) = (\d+); q\(C\) = (\d+) − (\d+) = (\d+)\.", md)
assert m, "Hari step 4 sentence missing"
terms1 = [int(x) for x in m.group(1).split(" + ")]
termsT = [int(x) for x in m.group(3).split(" + ")]
assert terms1 == amounts("aid", M) and sum(terms1) == int(m.group(2)) == q(M, "SUM(aid)")
assert termsT == amounts("aid", MK) and sum(termsT) == int(m.group(4)) == q(MK, "SUM(aid)")
hari = q("name = 'Hari'", "SUM(aid)")
assert [int(m.group(5)), int(m.group(6)), int(m.group(7))] == [q(M, "SUM(aid)"), q(MK, "SUM(aid)"), hari] == [11000, 9000, 2000]

# try "a general tracker for Januka's fine" and its answer
C, T, NT = "(gender = 'F' AND hall = 'Kanchenjunga')", "hall = 'Annapurna'", "NOT hall = 'Annapurna'"
assert grab(r"T = hall = 'Annapurna' \((\d+) records; 2n = (\d+) ≤ (\d+) ≤ N − 2n = (\d+)\)", "4.4 try") == [size(T), 4, size(T), N - 4]
s_ct, s_cnt = size(f"{C} OR {T}"), size(f"{C} OR {NT}")
assert grab(r"= (\d+) records\.\.\.", "4.4 try hint") == [s_ct]
assert grab(r"Kiran = (\d+) records; C OR NOT T = .*? = (\d+) records\. Both are in (\d+) to (\d+)", "4.4 try answer sizes") == [
    s_ct, s_cnt, 2, N - 2]
qa = [q(f"{C} OR {T}"), q(f"{C} OR {NT}"), q(T), q(NT)]
m = re.search(r"q\(C OR T\) = (\d+(?: \+ \d+)+) = (\d+)\. q\(C OR NOT T\) = (.*?) = (\d+)\. q\(T\) = (\d+) and q\(NOT T\) = (\d+)\. "
              r"q\(C\) = (\d+) \+ (\d+) − (\d+) − (\d+) = (\d+)", md)
assert m, "4.4 try answer sums missing"
assert sorted(int(x) for x in m.group(1).split(" + ")) == sorted(amounts("fine", f"{C} OR {T}"))
assert sorted(int(x) for x in re.findall(r"\d+", m.group(3))) == sorted(amounts("fine", f"{C} OR {NT}"))
got = [int(m.group(k)) for k in (2, 4, 5, 6, 7, 8, 9, 10, 11)]
januka = q("name = 'Januka'")
assert got == qa + qa + [januka], got
assert qa[0] + qa[1] - qa[2] - qa[3] == januka == 200

# Q8 model answer: individual tracker for Deepa's fine
q8 = re.search(r"Model answer: With n = 2 and N = 10.*", md).group(0)
EF, FE = "gender = 'F' AND hall = 'Everest'", "gender = 'F' AND NOT hall = 'Everest'"
assert grab(r"N = (\d+), only query sets of size (\d+) to (\d+)", "Q8 range", q8) == [N, 2, N - 2]
assert size(EF) == 1
m = re.search(r"has size (\d+), so it is allowed: SUM\(fine\) = (\d+(?: \+ \d+)+) = (\d+)\. .*? has size (\d+), also allowed: "
              r"SUM\(fine\) = (\d+(?: \+ \d+)+) = (\d+)\. Then q\(C\) = q\(C1\) − q\(T\) = (\d+) − (\d+) = (\d+)\. Deepa's fine is Rs (\d+)", q8)
assert m, "Q8 numbers missing"
assert int(m.group(1)) == size(F) and [int(x) for x in m.group(2).split(" + ")] == amounts("fine", F) and int(m.group(3)) == q(F)
assert int(m.group(4)) == size(FE) and [int(x) for x in m.group(5).split(" + ")] == amounts("fine", FE) and int(m.group(6)) == q(FE)
deepa = q("name = 'Deepa'")
assert [int(m.group(k)) for k in (7, 8, 9, 10)] == [q(F), q(FE), deepa, deepa]

# Q11 model answer quotes the 4.4 figures
q11 = re.search(r"Model answer: \*\*Inference\*\*.*?\*\*Evaluation\.\*\*", md, re.S).group(0)
assert grab(r"returns Rs (\d+), which is Januka's", "Q11 direct", q11) == [januka]
ev, evm = "hall = 'Everest'", "hall = 'Everest' AND gender = 'M'"
avg_e, avg_m = q(ev, "AVG(aid)"), q(evm, "AVG(aid)")
m = re.search(r"Everest hall \(([\d,]+) over (\d+) students = ([\d,]+)\) minus that of Everest men \(([\d,.]+) over (\d+) = ([\d,]+)\) gives Deepa's Rs ([\d,]+)", q11)
assert m, "Q11 mean attack missing"
f = lambda x: float(x.replace(",", ""))
assert f(m.group(1)) == avg_e and int(m.group(2)) == size(ev) and f(m.group(3)) == avg_e * size(ev)
assert f(m.group(4)) == round(avg_m, 2) and int(m.group(5)) == size(evm) and f(m.group(6)) == round(avg_m * size(evm))
assert f(m.group(7)) == q("name = 'Deepa'", "SUM(aid)") == avg_e * size(ev) - round(avg_m * size(evm))
assert grab(r"subtracts: (\d+) − (\d+) = (\d+) gives Januka's", "Q11 tracker", q11) == [q(F), q(FK), januka]
r500 = ns["rounded"]
assert grab(r"rounding \(the tracker gave (\d+) − (\d+) = (\d+) instead of (\d+)\)", "Q11 rounding", q11) == [
    r500(q(F)), r500(q(FK)), r500(q(F)) - r500(q(FK)), januka]

# --- Prose figures that repeat the 4.4 results ---
assert grab(r"so the group's \"total fine\" is her fine, Rs (\d+)", "4.4 direct attack") == [januka]
assert grab(r"answered two padded ones: (\d+) − (\d+) = (\d+)\.", "4.4 tracker prose") == [q(F), q(FK), januka]
assert grab(r"\*\*Q3\.\*\* .*?Kanchenjunga hall\" is Rs (\d+)", "Answer Q3") == [januka]
deepa_aid = q("name = 'Deepa'", "SUM(aid)")
assert grab(r"\"Deepa's scholarship is Rs ([\d,]+)\.\"", "4.3 example") == [deepa_aid]
assert grab(r"With n = 2 \(sizes (\d+) to (\d+) allowed\)", "Hari example") == [2, N - 2]
# Q8 general tracker alternative (T = Annapurna)
GT, GNT = "hall = 'Annapurna'", "NOT hall = 'Annapurna'"
Cd = f"({EF})"
gq = [q(f"{Cd} OR {GT}"), q(f"{Cd} OR {GNT}"), q(GT), q(GNT)]
assert grab(r"q\(C OR T\) = (\d+) and q\(C OR NOT T\) = (\d+), q\(T\) = (\d+) and q\(NOT T\) = (\d+), so q\(C\) = (\d+) \+ (\d+) − (\d+) − (\d+) = (\d+)\.",
            "Q8 general tracker", q8) == gq + gq + [deepa]
sizes8 = [size(F), size(FE), size(f"{Cd} OR {GT}"), size(f"{Cd} OR {GNT}"), size(GT), size(GNT)]
assert grab(r"every query above has between (\d+) and (\d+) records", "Q8 sizes", q8) == [min(sizes8), max(sizes8)]
# Q11 n-item k-percent example
m = re.search(r"Everest-women aid cell \(one student, Rs ([\d,]+)\).*?it has (\w+) students, but its total of Rs ([\d,]+) is all Asha's", md)
assert m, "Q11 n-item k-percent example missing"
af = "gender = 'F' AND hall = 'Annapurna'"
assert f(m.group(1)) == deepa_aid and size(af) == 2 and m.group(2) == "two"
assert f(m.group(3)) == q(af, "SUM(aid)") == q("name = 'Asha'", "SUM(aid)")
# Q12 small-cell example
tb, dia, tot = grab(r"one TB patient aged 60\+ costing Rs ([\d,]+) and four diabetes patients costing Rs ([\d,]+), with a row total of Rs ([\d,]+)", "Q12 data")
assert tb + dia == tot and grab(r"Hiding only the TB cell is not enough: ([\d,]+) − ([\d,]+) = ([\d,]+) rebuilds", "Q12 rebuild") == [tot, dia, tb]

# --- 4.5: the U user's count of papers, from the first view() output ---
u_line = re.search(r"```text\nU \[(.*?)\]\nC \[", md).group(1)
assert grab(r"The U view has one record, so the answer is (\d+), though (\d+) exist", "4.5 example") == [
    u_line.count("('"), len(re.search(r"```text\nU .*?\nS \[(.*?)\]\n", md, re.S).group(1).split("), ("))]

# --- Interactive pages use the same data ---
lab = (INTER / "inference-lab.html").read_text()
page_rows = re.findall(r"\['(\w+)', '([MF])', '(\w+)', (\d+), (\d+)\]", lab)
db_rows = [tuple(map(str, r)) for r in ns["db"].execute("SELECT * FROM students ORDER BY rowid")]
assert page_rows == db_rows, f"inference-lab table differs from notes:\n{page_rows}\n{db_rows}"
assert re.search(r"ROUND_STEP = (\d+)", lab).group(1) == "500"

tpu = (INTER / "two-phase-update.html").read_text()
want = {"stock": stock, "reorder": reorder_pt, "price": price, "accounts": budget, "order": req,
        "library": lib_budget, "libraryOrder": lib_req}
for k, v in want.items():
    m = re.search(rf"\b{k}: (\d+)", tpu)
    assert m and int(m.group(1)) == v, f"two-phase-update.html {k} differs from notes ({m and m.group(1)} vs {v})"

print("unit-04.verify.py: all checks passed")

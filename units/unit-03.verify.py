"""Checks every number, decision and code output in Unit 3 notes.

Each ```python block in the notes is run and its stdout must equal the
```text block right after it. Every number in the worked examples, try
answers and numerical model answers is read from the notes text with a regex,
recomputed here, and compared, so a wrong number planted in the notes fails.
The interactive pages' data must match the notes. Standard library only.
"""
import contextlib
import io
import math
import re
import stat
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-03.md").read_text()
PAGES = HERE.parent / "interactive"


def num(s):
    return float(s.replace(",", ""))


def grab(pattern, what, flags=0):
    m = re.search(pattern, md, flags)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [num(g) for g in m.groups()]


def text_of(pattern, what):
    m = re.search(pattern, md, re.S)
    assert m, f"notes no longer contain: {what}"
    return m.group(1)


def close(a, b, rel=5e-4):
    return abs(a - b) <= rel * max(abs(a), abs(b), 1e-12)


# --- Code blocks: every python block is followed by its output, run and compare ---
blocks = re.findall(r"^```(\w*)\n(.*?)^```", md, re.S | re.M)
envs = {}
n_py = 0
for k, (lang, body) in enumerate(blocks):
    if lang != "python":
        continue
    n_py += 1
    assert k + 1 < len(blocks) and blocks[k + 1][0] == "text", f"python block {n_py} has no ```text output after it"
    env = {"__name__": f"block{n_py}"}
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(body, f"<block {n_py}>", "exec"), env)
    got, shown = buf.getvalue().rstrip(), blocks[k + 1][1].rstrip()
    assert got == shown, f"python block {n_py} output differs:\n--- notes\n{shown}\n--- actual\n{got}"
    envs[n_py] = env
assert n_py == 9, f"expected 9 python blocks, found {n_py}"
call_greet, salami_env, paging, blp_env, totp_env = envs[1]["call_greet"], envs[3], envs[4], envs[9], envs[8]

# --- 3.2 Tracing the Kathmandu overflow by hand ---
letters, nbytes = grab(r'"Kathmandu" has (\d+) letters; with the ending zero byte, `strcpy` writes (\d+) bytes', "3.2 step 1")
assert letters == len("Kathmandu") and nbytes == letters + 1
b = text_of(r"The four bytes are now `([0-9a-f ]+)`", "3.2 step 4 bytes")
frame = bytearray(8) + bytearray(bytes.fromhex("3a114000"))
frame[0:10] = b"Kathmandu\0"
assert b == frame[8:12].hex(" "), b
assert text_of(r"Read lowest byte first, that is `(0x[0-9a-f]+)`", "3.2 step 4 address") == f"{int.from_bytes(frame[8:12], 'little'):#010x}"
assert "0x00400075" in call_greet("Kathmandu")

# --- 3.2 try "a 64-bit stack frame" and its answer ---
buf_n, fp_n, ret_n, typed = grab(r"`char buf\[(\d+)\];`\. Above it are an (\d+)-byte saved frame pointer and then an (\d+)-byte return address\. A user types (\d+) letters", "3.2 try")
total = typed + 1
assert grab(r"`strcpy` writes (\d+) bytes, numbered 0 to (\d+)\. Bytes 0 to (\d+) fill `buf`", "3.2 try step 1") == [total, total - 1, buf_n - 1]
a = grab(r"(\d+) letters \+ 1 zero byte = (\d+) bytes, numbered 0 to (\d+)\. Bytes 0 to (\d+) fill `buf`; bytes (\d+) to (\d+) land in the saved "
         r"frame pointer; bytes (\d+) to (\d+) land in the return address, so (\d+) of its (\d+) bytes", "3.2 try answer")
ret_start = buf_n + fp_n
assert a == [typed, total, total - 1, buf_n - 1, buf_n, ret_start - 1, ret_start, total - 1, total - ret_start, ret_n], a
assert grab(r"The first return-address byte is byte (\d+), which is written when the copy has at least (\d+) bytes; with the zero byte that is (\d+) letters",
            "3.2 try answer part 3") == [ret_start, ret_start + 1, ret_start]

# --- 3.2 Changing the price in a web address ---
qty, price, total1 = grab(r"(\d+) phones at Rs ([\d,]+) each: total Rs ([\d,]+)", "3.2 price step 1")
assert total1 == qty * price
cheap, total2 = grab(r"`price=(\d+)`\. The server multiplies what it receives: total Rs ([\d,]+)", "3.2 price step 2")
assert total2 == qty * cheap
assert grab(r"The shop loses Rs ([\d,]+) on one order", "3.2 price step 3") == [total1 - total2]
assert grab(r"a buyer who edits the address to `price=(\d+)` pays Rs ([\d,]+) instead of Rs ([\d,]+) for two phones", "Q8 answer") == [cheap, total2, total1]

# --- 3.3 How fast did Slammer spread? ---
dt, hosts = grab(r"doubled about every ([\d.]+) seconds, and it reached about ([\d,]+) hosts", "3.3 Slammer data")
d = math.ceil(math.log2(hosts))
assert grab(r"\$2\^\{(\d+)\} = ([\d,]+)\$ is less than ([\d,]+), and \$2\^\{(\d+)\} = ([\d,]+)\$ is more, so (\d+) doublings", "3.3 Slammer step 2") == \
    [d - 1, 2 ** (d - 1), hosts, d, 2 ** d, d]
t = grab(r"(\d+) × ([\d.]+) s = ([\d.]+) s, about ([\d.]+) minutes", "3.3 Slammer step 3")
assert t[:3] == [d, dt, d * dt] and t[3] == round(d * dt / 60, 1), t

# --- 3.3 try "a slower worm" and its answer ---
step_min, vuln = grab(r"A worm doubles every (\d+) minutes and ([\d,]+) machines are vulnerable", "3.3 try")
d2 = math.ceil(math.log2(vuln))
assert grab(r"\$2\^\{(\d+)\} = ([\d,]+)\$\. Is that enough", "3.3 try hint") == [d2 - 1, 2 ** (d2 - 1)]
ans = grab(r"\$2\^\{(\d+)\} = ([\d,]+)\$ is less than ([\d,]+), so it is not enough\. \$2\^\{(\d+)\} = ([\d,]+)\$ is at least ([\d,]+), so (\d+) doublings "
           r"are needed: (\d+) × (\d+) = (\d+) minutes = (\d+) hours", "3.3 try answer")
assert ans == [d2 - 1, 2 ** (d2 - 1), vuln, d2, 2 ** d2, vuln, d2, d2, step_min, d2 * step_min, d2 * step_min / 60], ans

# --- 3.4 How big is a salami? ---
assert grab(r"The four accounts above lose less than 1 paisa each; together ([\d.]+) paisa", "3.4 salami step 1") == [float(salami_env["skimmed"] * 100)]
accts, avg, months, paisa, rupees = grab(r"A bank with ([\d,]+) accounts, paid monthly: [\d,]+ × ([\d.]+) × (\d+) = ([\d,]+) paisa a year, that is Rs ([\d,]+)", "3.4 salami step 3")
assert paisa == accts * avg * months and rupees == paisa / 100

# --- 3.4 Leaking a key through a slow channel ---
tick, rate = grab(r"checked once every ([\d.]+) s, so the channel carries (\d+) bits per second", "3.4 covert step 1")
assert rate == 1 / tick
bits, bits2 = grab(r"A (\d+)-bit RSA private key \(Unit 2\) is ([\d,]+) bits", "3.4 covert step 2")
b2, r2, secs = grab(r"([\d,]+) ÷ (\d+) = ([\d.]+) seconds, under 4 minutes", "3.4 covert step 3")
assert bits2 == b2 == bits and r2 == rate and secs == bits / rate and secs < 240

# --- 3.7 Base and bounds ---
base, bounds = grab(r"base register ([\d,]+) and bounds register ([\d,]+)", "3.7 base/bounds")
for prog, ok in [(1500, True), (2300, False)]:
    p = f"{prog:,}"
    got = grab(rf"Physical = ([\d,]+) \+ {p} = ([\d,]+)\.", f"3.7 address {p}")
    assert got == [base, base + prog] and ((base + prog) < bounds) == ok
assert "It is below 42,000, so the access is allowed" in md and "It is not below 42,000, so the hardware traps" in md

# --- 3.7 Segmentation table, sentence and try answer ---
seg = {int(s): (num(b_), num(l_)) for s, b_, l_ in re.findall(r"^\| (\d) \| \w+ \| ([\d,]+) \| ([\d,]+) \|", md, re.M)}
assert seg == {0: (10000, 4000), 1: (20000, 3000)}, seg
assert grab(r"Address \(1, 2,500\) becomes ([\d,]+) \+ 2,500 = ([\d,]+)\. Address \(1, ([\d,]+)\) traps, because offset [\d,]+ is not less than the length ([\d,]+)", "3.7 segments") == \
    [seg[1][0], seg[1][0] + 2500, 3200, seg[1][1]] and 3200 >= seg[1][1]
off_bad, = grab(r"\(0, ([\d,]+)\): offset [\d,]+ is not less than CODE's length", "3.7 try (0, 4,100)")
assert off_bad >= seg[0][1] and grab(r"CODE's length ([\d,]+), so the hardware traps", "3.7 try length") == [seg[0][1]]
assert grab(r"physical address ([\d,]+) \+ ([\d,]+) = ([\d,]+)\.", "3.7 try (0, 3,999)") == [seg[0][0], 3999, seg[0][0] + 3999] and 3999 < seg[0][1]

# --- 3.7 Translating a paged address (example, try answer) ---
P, table = paging["PAGE"], paging["page_table"]
listed = text_of(r"the page table maps pages ([\d, ]+) to frames", "3.7 page list")
frames = text_of(r"to frames ([\d, ]+)\.", "3.7 frame list")
assert dict(zip(map(int, re.split(r", ", listed)), map(int, re.split(r", ", frames)))) == table


def page_line(addr, pg_size, tbl, what):
    pg, off = divmod(addr, pg_size)
    a_, s_ = f"{addr:,}", f"{pg_size:,}"
    got = grab(rf"{a_} ÷ {s_} = (\d+) remainder ([\d,]+)", what)
    assert got == [pg, off], (what, got)
    if pg in tbl:
        f = tbl[pg]
        got = grab(rf"{f} × {s_} \+ {off:,} = ([\d,]+) \+ {off:,} = ([\d,]+)", what + " combine")
        assert got == [f * pg_size, f * pg_size + off], (what, got)


page_line(13000, P, table, "3.7 example 13,000")
page_line(20000, P, table, "3.7 example 20,000")
assert 20000 // P not in table
page_line(9500, P, table, "3.7 try 9,500")

# Q10 (its own page table)
q10 = text_of(r"\*\*Q10\.\*\* (.*?)\*\[", "Q10")
size = int(num(re.search(r"pages of ([\d,]+) bytes", q10).group(1)))
qt = {int(a_): int(b_) for a_, b_ in re.findall(r"(\d+) → (\d+)", q10)}
assert qt == {0: 6, 1: 3, 2: 11}, qt
for addr in [3000, 5000, 7000]:
    page_line(addr, size, qt, f"Q10 {addr}")
assert 7000 // size not in qt and "page 3, which is not in the page table" in md

# --- 3.8 permission bits ---
assert stat.filemode(stat.S_IFREG | 0o640)[1:] == "rw-r-----"
assert "`grades.csv` is owned by user `ram`, group `faculty`, mode 640" in md
assert grab(r"Group r-x = 4 \+ 1 = (\d); others = (\d)\. Mode (\d+) \(`rwxr-x---`\)", "3.8 try 1") == [5, 0, 750]
assert stat.filemode(stat.S_IFREG | 0o750)[1:] == "rwxr-x---"
for what, pat in [("3.8 try 2", r"754 = 7 \(rwx\), 5 \(r-x\), 4 \(r--\): `([rwx-]+)`"), ("Q7", r"754 is `([rwx-]+)`")]:
    assert text_of(pat, what) == stat.filemode(stat.S_IFREG | 0o754)[1:], what

# --- 3.9 password policies (example, Q11, Q14) ---
R = 1e10
assert "tests $10^{10}$ guesses per second" in md
YEAR = 31557600


def sci(x):
    m_, e_ = f"{x:.3e}".split("e")
    return m_, int(e_)


def check_policy(C, L, what):
    N, H = C ** L, L * math.log2(C)
    m_, e_ = sci(N)
    got = text_of(rf"\$N = {C}\^\{{?{L}\}}? = ([\d.]+ \\times 10\^\{{\d+\}})\$", what)
    assert got == f"{m_} \\times 10^{{{e_}}}", (what, got)
    return N, H


N, H = check_policy(26, 8, "3.9 policy 1")
assert grab(r"26\^8 = 2\.088 \\times 10\^\{11\}\$, \$H = ([\d.]+)\$ bits\. Worst case ([\d.]+) seconds; on average ([\d.]+) seconds", "3.9 step 1") == \
    [round(H, 1), round(N / R, 1), round(N / R / 2, 1)]
N, H = check_policy(62, 8, "3.9 policy 2")
assert grab(r"62\^8 = 2\.183 \\times 10\^\{14\}\$, \$H = ([\d.]+)\$ bits\. Worst case ([\d,]+) seconds, about ([\d.]+) hours", "3.9 step 2") == \
    [round(H, 1), round(N / R), round(N / R / 3600, 1)]
N, H = check_policy(95, 12, "3.9 policy 3")
m_, e_ = sci(N / R)
assert grab(rf"95\^\{{12\}} = 5\.404 \\times 10\^\{{23\}}\$, \$H = ([\d.]+)\$ bits\. Worst case \$([\d.]+) \\times 10\^\{{(\d+)\}}\$ seconds, about ([\d.]+) million years", "3.9 step 3") == \
    [round(H, 1), float(m_), e_, round(N / R / YEAR / 1e6, 1)]
pin, lock = grab(r"A 6-digit PIN has only \$10\^(\d)\$ values, but with lockout allowing (\d+) guesses a day, trying all takes", "3.9 step 4")
assert grab(r"trying all takes ([\d,]+) days, about ([\d.]+) years", "3.9 step 4 result") == [math.floor(10 ** pin / lock), round(10 ** pin / lock * 86400 / YEAR, 1)]

# 3.9 try "a passphrase" and its answer
W = 7776
for words, pat in [(4, r"For 4 words: \$N = 7776\^4 = ([\d.]+) \\times 10\^\{(\d+)\}\$, \$H = ([\d.]+)\$ bits, worst case \$([\d.]+) \\times 10\^\{(\d+)\}\$ seconds"),
                   (5, r"For 5 words: \$N = 7776\^5 = ([\d.]+) \\times 10\^\{(\d+)\}\$, \$H = 5 \\log_2 7776 = ([\d.]+)\$ bits, worst case \$N / 10\^\{10\} = ([\d.]+) \\times 10\^\{(\d+)\}\$ seconds")]:
    N, H = W ** words, words * math.log2(W)
    mN, eN = sci(N)
    mT, eT = sci(N / R)
    assert grab(pat, f"3.9 passphrase {words} words") == [float(mN), eN, round(H, 1), float(mT), eT], words
assert grab(r"\(about ([\d.]+) days\) at", "3.9 try days") == [round(W ** 4 / R / 86400, 1)]
assert grab(r"= about ([\d.]+) years \(about (\d+) years on average\)", "3.9 try answer years") == [round(W ** 5 / R / YEAR, 1), round(W ** 5 / R / YEAR / 2)]
assert grab(r"1 year = ([\d,]+) seconds", "year") == [YEAR]

# Q4, Q11, Q14
assert grab(r"Worst case: \$10\^6 / 1,000\$ = ([\d,]+) seconds, about ([\d.]+) minutes \(about ([\d.]+) minutes on average\)", "Q4") == \
    [1e6 / 1000, round(1e6 / 1000 / 60, 1), round(1e6 / 1000 / 120, 1)]
assert grab(r"\$2\.183 \\times 10\^\{14\} / 10\^\{10\}\$ = ([\d,]+) seconds, about ([\d.]+) hours", "Q11") == [round(62 ** 8 / R), round(62 ** 8 / R / 3600, 1)]
assert grab(r"Eight lowercase letters give only \$26\^8 = 2\.088 \\times 10\^\{11\}\$ possibilities\. Offline at \$10\^\{10\}\$ guesses per second, every password falls within ([\d.]+) seconds",
            "Q14") == [round(26 ** 8 / R, 1)]

# --- 3.9 Choosing a fingerprint threshold ---
gen = [int(x) for x in text_of(r"10 genuine attempts, scoring ([\d, ]+), and", "genuine").split(", ")]
imp = [int(x) for x in text_of(r"10 impostor attempts, scoring ([\d, ]+)\.", "impostor").split(", ")]
assert len(gen) == len(imp) == 10
for thr in (60, 72):
    rej = [g for g in gen if g < thr]
    acc = [s for s in imp if s >= thr]
    frr, far = 100 * len(rej) // len(gen), 100 * len(acc) // len(imp)
    part = text_of(rf"\*\*Threshold {thr}\.\*\* (.*?)\n", f"threshold {thr}")
    assert re.search(rf"FRR = (?:{len(rej)}/10 = )?{frr}%", part) and re.search(rf"FAR = (?:{len(acc)}/10 = )?{far}%", part), (thr, part)
    assert all(str(g) in part for g in rej + acc), (thr, part)

# --- 3.9 TOTP matches the RFC 6238 test value quoted in the text ---
quoted, = grab(r"published test value \((\d+) at time 59 seconds\)", "TOTP RFC value")
assert totp_env["totp"](b"12345678901234567890", 59) == "94287082" == f"{int(quoted)}"

# --- 3.10 Chinese Wall example and try answer ---
CLASS = {"Himal Bank": "bank", "Sagar Bank": "bank", "Everest Telecom": "tel", "Gandaki Mobile": "tel"}


def wall(requests):
    seen, out = [], []
    for c in requests:
        ok = all(CLASS[s] != CLASS[c] or s == c for s in seen)
        out.append("allowed" if ok else "denied")
        if ok:
            seen.append(c)
    return out


ex = re.findall(r"\*\*Read ([A-Z][a-z]+ [A-Z][a-z]+)(?: again)?\.\*\* .*?(allowed|\*\*denied\*\*)", md)
assert [c for c, _ in ex] == ["Himal Bank", "Everest Telecom", "Sagar Bank", "Himal Bank"], ex
assert [v.strip("*") for _, v in ex] == wall([c for c, _ in ex])
ans = text_of(r"### 3\.10 .*?\*\*Your turn:\*\* (.*?)\n", "3.10 try answer")
seq = re.findall(r"(Gandaki Mobile|Everest Telecom|Sagar Bank|Himal Bank): .*?(allowed|denied)", ans)
assert [c for c, _ in seq] == ["Gandaki Mobile", "Everest Telecom", "Sagar Bank", "Himal Bank"]
assert [v for _, v in seq] == wall([c for c, _ in seq]), seq

# --- 3.11 BLP / Biba: example steps and try answer agree with the notes' own code ---
blp, biba = blp_env["blp"], blp_env["biba"]
major = ("Secret", {"Nuclear"})
steps = re.findall(r"^\d\. \*\*(Read|Write) \((.*?), \{(.*?)\}\)\.\*\* (.*)$", md, re.M)
assert len(steps) == 4, steps
for op, lvl, comps, line in steps:
    obj = (lvl, set(filter(None, comps.split(", "))))
    b_ok, i_ok = blp(major, obj, op.lower()), biba(major, obj, op.lower())
    if b_ok and not i_ok:
        assert re.search(r"BLP allows.*Biba forbids", line), line
    elif i_ok and not b_ok:
        assert re.search(r"BLP forbids.*Biba allows", line), line
    else:
        assert not b_ok and not i_ok and "Both models forbid" in line, line
clerk = ("Confidential", {"Crypto"})
ans = text_of(r"### 3\.11 .*?\*\*Your turn:\*\* (.*?)\n", "3.11 try answer")
parts = re.split(r"\([abc]\) ", ans)[1:]
cases = [("read", ("Unclassified", set())), ("write", ("Secret", {"Crypto"})), ("write", ("Confidential", set()))]
for part, (op, obj) in zip(parts, cases):
    b_word = "allows" if blp(clerk, obj, op) else "forbids"
    i_word = "allows" if biba(clerk, obj, op) else "forbids"
    assert re.search(rf"BLP {b_word}", part) and re.search(rf"Biba {i_word}", part), part
# 3.10 check 1: (Secret, {Crypto}) may not read (Confidential, {Nuclear})
assert not blp(("Secret", {"Crypto"}), ("Confidential", {"Nuclear"}), "read")

# --- Interactive pages use the notes' data ---
page = (PAGES / "buffer-overflow.html").read_text()
assert "const RET = [0x3a, 0x11, 0x40, 0x00]" in page and 'bytes.fromhex("3a114000")' in md
assert "Array(8).fill(0)" in page and "char name[8];" in md
# glibc-style canary: first byte zero, so an 8-letter name (zero byte lands on it) does not abort
assert "const CANARY = [0x00," in page and "its first byte is zero" in md
page = (PAGES / "password-guessing.html").read_text()
assert "['cLower', 26], ['cUpper', 26], ['cDigit', 10], ['cSym', 33]" in page and 26 + 26 + 10 + 33 == 95
assert "const WORDS = 7776, YEAR = 31557600" in page and "$('rate').value = '1e10'" in page
page = (PAGES / "security-models.html").read_text()
levels = re.search(r"const LEVELS = (\[.*?\]);", page).group(1).replace("'", '"')
assert levels == re.search(r"^LEVELS = (\[.*?\])$", md, re.M).group(1), levels

print("unit-03.verify.py: all checks passed")

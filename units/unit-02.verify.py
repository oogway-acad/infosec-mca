"""Checks every number and code output in Unit 2 notes.

1. Each ```python block is run and its stdout must equal the ```text block after it.
2. Every hand calculation written in a fixed form anywhere in the notes is
   recomputed: letter shifts, Caesar/Vigenère/one-time-pad/columnar results,
   4-bit and byte XORs, S-box lookups, GF(2^8) products, modular powers,
   products and remainders, "a = b × c + d" divisions.
3. Named results (Feistel trace, AES round 1 against FIPS-197, RSA, DH,
   brute-force times) are read from the notes and recomputed.
4. The interactive pages use the same data as the notes.
Needs the `cryptography` package (the unit's labs use it).
"""
import contextlib
import io
import math
import re
import warnings
from collections import Counter
from functools import reduce
from pathlib import Path

warnings.simplefilter("ignore")
HERE = Path(__file__).resolve().parent
md = (HERE / "unit-02.md").read_text()
PAGES = HERE.parent / "interactive"
ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def grab(pattern, what, text=md):
    m = re.search(pattern, text, re.S)
    assert m, f"notes no longer contain the sentence for: {what}"
    return m.groups()


def all_of(pattern, least, what):
    found = re.findall(pattern, md)
    assert len(found) >= least, f"{what}: expected at least {least} matches, found {len(found)}"
    return found


# ---------- 1. code blocks ----------
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 16, f"expected 16 code/output pairs, found {len(pairs)}"
for i, (code, shown) in enumerate(pairs, 1):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(compile(code, f"<block {i}>", "exec"), {"__name__": f"block{i}"})
    got = buf.getvalue().rstrip()
    assert got == shown.rstrip(), f"block {i} output differs:\n--- notes\n{shown}\n--- actual\n{got}"


# ---------- 2. generic hand calculations ----------
def caesar(t, k):
    return "".join(ABC[(ABC.index(c) + k) % 26] if c in ABC else c for c in t)


def vig(p, k):
    return "".join(ABC[(ABC.index(c) + ABC.index(k[i % len(k)])) % 26] for i, c in enumerate(p))


def columnar(p, key):
    n = len(key)
    p += "X" * (-len(p) % n)
    rows = [p[i:i + n] for i in range(0, len(p), n)]
    order = sorted(range(n), key=lambda i: (key[i], i))
    return " ".join("".join(r[i] for r in rows) for i in order)


# letter arithmetic: "T (19) + M (12) = 31 − 26 = 5 (F)", "W (22) + 3 = 25 (Z)"
for a, an, b, bn, s, red, res in all_of(
        r"\b([A-Z]) \((\d+)\) \+ (?:([A-Z]) \()?(\d+)\)? = (\d+)(?: − 26 = (\d+))? \(([A-Z])\)", 18, "letter sums"):
    assert ABC.index(a) == int(an), f"{a} is not {an}"
    if b:
        assert ABC.index(b) == int(bn), f"{b} is not {bn}"
    assert int(an) + int(bn) == int(s), f"{an} + {bn} != {s}"
    final = int(red) if red else int(s)
    if red:
        assert int(s) - 26 == final
    assert final < 26 and ABC[final] == res, f"{final} is not {res}"
for p, k, c in all_of(r"`([A-Z ]+)` with \$k = (\d+)\$ gives `([A-Z ]+)`", 1, "Caesar"):
    assert caesar(p, int(k)) == c, (p, k, c)
for p, k, c in all_of(r"`([A-Z]+)` with key `([A-Z]+)` gives `([A-Z]+)`", 3, "Vigenère / pad"):
    assert vig(p, k) == c, (p, k, c)
for p, k, c in all_of(r"`([A-Z]+)` under key `([A-Z]+)` gives `([A-Z ]+)`", 1, "columnar"):
    assert columnar(p, k) == c, (p, k, c)
k, c, p = grab(r"key `([A-Z]+)`, that key turns `([A-Z]+)` into `([A-Z]+)`", "pad other key")
assert vig(p, k) == c

# XOR chains, binary or hex: "ad ⊕ 35 ⊕ 53 ⊕ 45 = 8e"
xors = all_of(r"(?<!• )(?<!⊕ )\b((?:[0-9a-f]{2}|[01]{4}) (?:⊕ (?:[0-9a-f]{2}|[01]{4}) )+)= ([0-9a-f]{2}|[01]{4})\b",
              24, "XORs")
for chain, res in xors:
    parts = chain.split(" ⊕ ")
    base = 2 if len(res) == 4 else 16
    val = reduce(lambda x, y: x ^ y, (int(v.strip(), base) for v in parts))
    assert val == int(res, base), f"{chain}= {res} (should be {val:x})"


def xt(a):
    a <<= 1
    return a ^ 0x11B if a & 0x100 else a


def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a, b = xt(a), b >> 1
    return r


def aes_sbox(a):
    inv = 0 if a == 0 else next(b for b in range(1, 256) if gmul(a, b) == 1)
    r = 0x63
    for i in range(5):
        r ^= ((inv << i) | (inv >> (8 - i))) & 0xFF
    return r


for a, b, r in all_of(r"\b([0-9a-f]{2}) • ([0-9a-f]{2}) = ([0-9a-f]{2})\b", 5, "GF products"):
    assert gmul(int(a, 16), int(b, 16)) == int(r, 16), f"{a} • {b} != {r}"
for a, r in all_of(r"S-box\(([0-9a-f]{2})\) = ([0-9a-f]{2})", 5, "AES S-box"):
    assert aes_sbox(int(a, 16)) == int(r, 16), f"S-box({a}) != {r}"

# modular arithmetic in LaTeX
for b, e, n, r in all_of(r"(\d+)\^\{(\d+)\} \\bmod (\d+) = (\d+)", 20, "modular powers"):
    assert pow(int(b), int(e), int(n)) == int(r), f"{b}^{e} mod {n} != {r}"
for a, b, n, r in all_of(r"(\d+) \\times (\d+) \\bmod (\d+) = (\d+)", 10, "modular products"):
    assert int(a) * int(b) % int(n) == int(r), f"{a}×{b} mod {n} != {r}"
for a, n, r in all_of(r"(?<!\\times )(?<![\d}])(-?\d+) \\bmod (\d+) = (\d+)", 2, "remainders"):
    assert int(a) % int(n) == int(r), f"{a} mod {n} != {r}"
for a, b, r in all_of(r"(\d+) \\times (\d+) = (\d+)", 4, "products"):
    assert int(a) * int(b) == int(r), f"{a}×{b} != {r}"
for b, e, r in all_of(r"(\d+)\^(\d+)\$? = (\d+)(?![\^\d])", 4, "small powers"):
    assert int(b) ** int(e) == int(r), f"{b}^{e} != {r}"
for a, q, d, r in all_of(r"\b(\d+) = (\d+) × (\d+) \+ (\d+)\b", 10, "divisions"):
    assert int(q) * int(d) + int(r) == int(a), f"{a} != {q}×{d}+{r}"
for a, b, c, d in all_of(r"\b(\d+) = (\d+) − (\d+) × (\d+)\b", 2, "Euclid back-substitution"):
    assert int(b) - int(c) * int(d) == int(a)
for a, rest in all_of(r"\b(\d+) = ((?:\d+ \+ )+\d+)\b", 3, "sums"):
    assert sum(int(x) for x in rest.split(" + ")) == int(a), f"{a} != {rest}"
for a, b in all_of(r"gcd\((\d+), (\d+)\) = 1\b", 2, "gcd = 1"):
    assert math.gcd(int(a), int(b)) == 1
for k, f in all_of(r"\$(\d+)! = ([\d{},]+)\$", 2, "factorials"):
    assert math.factorial(int(k)) == int(re.sub(r"[{},]", "", f)), k


# ---------- 3. named results ----------
# 2.1 frequency example
ct = grab(r"Eve intercepts this message.*?`([A-Z ]+)`", "frequency ciphertext")[0]
top, other = (int(x) for x in grab(r"O appears (\d+) times; no other letter appears more than (\d+) times", "counts"))
cnt = Counter(c for c in ct if c in ABC).most_common(2)
assert cnt[0] == ("O", top) and cnt[1][1] == other, cnt
o, e_, k = (int(x) for x in grab(r"\$k = (\d+) - (\d+) = (\d+)\$", "frequency key"))
assert (o, e_) == (ABC.index("O"), ABC.index("E")) and k == o - e_
assert caesar(ct, -k) == grab(r"the whole message reads `([A-Z ]+)`", "decrypted")[0]
assert grab(r"that is, about \$4 \\times 10\^\{(\d+)\}\$, or about \$2\^\{(\d+)\}\$", "26! size") == \
    (str(len(str(math.factorial(26))) - 1), str(round(math.log2(math.factorial(26)))))
assert grab(r"\| \$26!\$, about \$2\^\{(\d+)\}\$", "26! table")[0] == "88"
assert round(math.log2(math.factorial(26))) == 88

# 2.2 columnar example
assert grab(r"column order is ([\d ]+) under Z E B R A S", "column order")[0].split() == \
    [str(sorted("ZEBRAS").index(c) + 1) for c in "ZEBRAS"]
assert columnar("WEAREDISCOVEREDFLEEATONCE", "ZEBRAS") == grab(r"5\. \*\*Ciphertext\*\*: `([A-Z ]+)`", "ZEBRAS")[0]
assert grab(r"Bikash knows there are (\d+) letters and (\d+) columns, so each column has (\d+) letters", "decrypt") == ("30", "6", "5")
assert grab(r"\$6! = (\d+)\$ column orders", "6!")[0] == str(math.factorial(6))
assert grab(r"\$8! = (\d+)\$ orders", "8!")[0] == str(math.factorial(8))
assert grab(r"Step 1 gives `([A-Z]+)` \((\d+) letters\)", "try letters") == ("MEETMEATTHELIBRARY", "18")

# 2.3 brute force
assert grab(r"\$2\^\{56\}\$ = ([\d,]+) keys", "2^56")[0].replace(",", "") == str(2 ** 56)
years56 = 2 ** 56 / 1e9 / 3600 / 24 / 365
assert grab(r"trying them all takes about ([\d.]+) years; on average", "DES years")[0] == f"{years56:.1f}"
years128 = 2 ** 128 / 1e12 / 3600 / 24 / 365
m, ex = grab(r"takes about \$([\d.]+) \\times 10\^\{(\d+)\}\$ years", "AES years")
assert f"{years128:.1e}" == f"{m}e+{ex}", years128
ages = years128 / 1.38e10  # age of the universe in years, about 7.8e8
assert grab(r"years, nearly a (billion) times the age of the universe", "universe ratio")[0] == "billion" and 5e8 < ages < 1e9, ages
assert grab(r"at least 2048 bits \(about (\d+) decimal digits\)", "RSA digits")[0] == str(len(str(2 ** 2047)))
assert grab(r"it is \$2\^\{(\d+)\}\$ times more work", "ratio")[0] == str(128 - 56)
assert grab(r"\$100 \\times 99 / 2 = (\d+)\$", "pairs")[0] == str(100 * 99 // 2)
assert grab(r"about \$([\d.]+) \\times 10\^\{(\d+)\}\$\. Special", "Q5 keys") == ("7.2", "16")
assert f"{2 ** 56:.1e}" == "7.2e+16"

# 2.4 Feistel: S-box from the notes, then trace
srow = grab(r"\| S \| ([\d |]+)\|\n", "toy S-box row")[0]
S = [int(x) for x in srow.split("|")]
s1 = [[int(x) for x in r.split("|")] for r in re.findall(r"\| Row \d \| ([\d |]+)\|", md)]
DES_S1 = [  # FIPS 46-3, S-box S1, typed once here
    [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
    [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
    [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
    [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
]
assert s1 == DES_S1, "S1 table must match FIPS 46-3"
assert S == s1[0], "toy S-box must be S1 row 0"
for i, v, b in all_of(r"S\[(\d+)\] = (\d+) = ([01]{4})", 5, "S lookups"):
    assert S[int(i)] == int(v) == int(b, 2), f"S[{i}] = {v} = {b}"
for b, v in all_of(r"= ([01]{4}), which is (\d+)", 4, "binary values"):
    assert int(b, 2) == int(v)
bits, row, col, out, outb = grab(r"input ([01]{6}) has outer bits.*?row \d+ = (\d+).*?column (\d+)\. S1 gives (\d+), output ([01]{4})", "S1 lookup")
assert int(bits[0] + bits[-1], 2) == int(row) and int(bits[1:5], 2) == int(col)
assert s1[int(row)][int(col)] == int(out) == int(outb, 2)


def feistel(L, R, keys):
    trace = []
    for k in keys:
        f = S[R ^ k]
        L, R = R, L ^ f
        trace.append((k, L ^ k, f, L, R))
    return (R, L), trace


L0, R0, k1, k2, k3 = grab(r"Plaintext `([01]{4}) ([01]{4})`, so .*?Subkeys \$K_1\$ = ([01]{4}), \$K_2\$ = ([01]{4}), \$K_3\$ = ([01]{4})", "Feistel setup")
keys = [int(x, 2) for x in (k1, k2, k3)]
(cl, cr), tr = feistel(int(L0, 2), int(R0, 2), keys)
assert f"{cl:04b} {cr:04b}" == grab(r"the ciphertext is `([01 ]+)`", "Feistel ciphertext")[0]
rows = re.findall(r"\| (\d) \| ([01]{4}) \| ([01]{4}) \| ([01]{4}) \| ([01]{4}) \| ([01]{4}) \|", md)
(pl, pr), tr = feistel(cl, cr, keys[::-1])
assert [tuple(f"{x:04b}" for x in t) for t in tr] == [r[1:] for r in rows], "decryption table"
assert f"{pl:04b} {pr:04b}" == f"{L0} {R0}" == grab(r"the output is `([01 ]+)`, the original", "decrypt result")[0]
(tl, tr_), _ = feistel(0b0011, 0b1100, [0b0101, 0b1110])
assert grab(r"Encrypt plaintext `([01 ]+)` with two rounds, \$K_1\$ = ([01]{4}) and \$K_2\$ = ([01]{4})", "try setup") == ("0011 1100", "0101", "1110")
assert f"{tl:04b} {tr_:04b}" == grab(r"so the ciphertext is `([01 ]+)`\.", "try answer")[0]

# 2.5 AES round 1 against FIPS-197 (Appendix C.1)
ex = grab(r"(::: \{\.example title=\"Round 1 of AES-128.*?\n:::)", "AES example")[0]
states = re.findall(r"`([0-9a-f]{32})`", ex)
key = bytes(range(16))
pt = bytes.fromhex("00112233445566778899aabbccddeeff")
assert grab(r"Appendix C\.1 uses key `([0-9a-f]+)` and plaintext `([0-9a-f]+)`", "FIPS inputs") == (key.hex(), pt.hex())
s0 = bytes(a ^ b for a, b in zip(pt, key))
sb = bytes(aes_sbox(x) for x in s0)
sr = bytes(sb[(i + 4 * (i % 4)) % 16] for i in range(16))   # state is column-major


def mixcol(c):
    return [gmul(2, c[0]) ^ gmul(3, c[1]) ^ c[2] ^ c[3], c[0] ^ gmul(2, c[1]) ^ gmul(3, c[2]) ^ c[3],
            c[0] ^ c[1] ^ gmul(2, c[2]) ^ gmul(3, c[3]), gmul(3, c[0]) ^ c[1] ^ c[2] ^ gmul(2, c[3])]


mc = b"".join(bytes(mixcol(sr[i:i + 4])) for i in range(0, 16, 4))
w = [list(key[i:i + 4]) for i in range(0, 16, 4)]
t = w[3][1:] + w[3][:1]
t = [aes_sbox(x) for x in t]
t[0] ^= 1
w.append([a ^ b for a, b in zip(w[0], t)])
for i in range(5, 8):
    w.append([a ^ b for a, b in zip(w[i - 4], w[i - 1])])
rk1 = bytes(sum(w[4:8], []))
ark = bytes(a ^ b for a, b in zip(mc, rk1))
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes  # noqa: E402
enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
final = enc.update(pt) + enc.finalize()
assert states == [x.hex() for x in (s0, sb, sr, mc, rk1, ark, final)], states
assert grab(r"the first column is (\w\w \w\w \w\w \w\w)\. Row 0", "SB col")[0].split() == [f"{x:02x}" for x in sb[:4]]
r1, r1s = grab(r"row 1 \((\w\w \w\w \w\w \w\w)\) rotates to (\w\w \w\w \w\w \w\w)", "row 1")
assert r1.split() == [f"{sb[1 + 4 * j]:02x}" for j in range(4)] and r1s.split() == [f"{sr[1 + 4 * j]:02x}" for j in range(4)]
assert grab(r"The first column is now (\w\w \w\w \w\w \w\w)\.", "MC input")[0].split() == [f"{x:02x}" for x in sr[:4]]
col = [0xDB, 0x13, 0x53, 0x45]
assert grab(r"= ad ⊕ 35 ⊕ 53 ⊕ 45 = (\w\w)\. The second", "try first byte")[0] == f"{mixcol(col)[0]:02x}"
assert grab(r"The second output byte is (\w\w)\.", "try answer")[0] == f"{mixcol(col)[1]:02x}"
bits = grab(r"AES change (\d+) of its (\d+) output bits", "avalanche 2.3")
assert bits == ("62", "128") and grab(r"One flipped input bit changed (\d+) output bits", "avalanche 2.5")[0] == "62"
assert grab(r"The (\d+)-byte message became (\d+) bytes: (\d+) bytes of ciphertext plus a (\d+)-byte tag", "GCM size") == \
    (str(len(b"Exam at 10 am")), str(len(b"Exam at 10 am") + 16), str(len(b"Exam at 10 am")), "16")

# 2.6 RSA and DH, and 2.7 signatures
assert grab(r"\$n = 5 \\times 11 = (\d+)\$ and \$\\varphi\(n\) = 4 \\times 10 = (\d+)\$", "RSA n") == ("55", "40")
assert grab(r"\$d = -13 \\bmod 40 = (\d+)\$", "RSA d")[0] == str(pow(3, -1, 40))
assert grab(r"So \$c = (\d+)\$\.\n6\.", "RSA c")[0] == str(pow(9, 3, 55))
assert grab(r"\$14\^\{27\} \\bmod 55 = (\d+)\$: Bikash recovers", "RSA m")[0] == "9"
assert grab(r"Then \$n = (\d+)\$ and \$\\varphi\(n\) = (\d+)\$\. Extended", "try n") == ("91", "72")
assert grab(r"so \$d = (\d+)\$\. Check: \$5 \\times 29", "try d")[0] == str(pow(5, -1, 72))
assert grab(r"\$10\^\{5\} \\bmod 91 = \d+\$, so \$c = (\d+)\$", "try c")[0] == str(pow(10, 5, 91))
assert grab(r"Both hold \$s = (\d+)\$; Eve saw only (\d+), (\d+), (\d+) and (\d+)", "DH") == \
    (str(pow(5, 6 * 15, 23)), "23", "5", str(pow(5, 6, 23)), str(pow(5, 15, 23)))
assert grab(r"\$13\^\{27\} \\bmod 55 = (\d+)\$\. Bikash sends the document with signature (\d+)", "sign") == ("7", "7")
assert grab(r"signature on another document is \$s = (\d+)\$, and Asha's hash of the document she received is (\d+)", "sig try") == ("2", "8")
assert pow(2, 3, 55) == 8 and "so the signature is valid" in md
assert grab(r"giving \$d = (\d+)\$\. Check: \$7 \\times 3", "Q10 d")[0] == str(pow(7, -1, 20))
assert grab(r"So \$5\^\{7\} \\bmod 33 = (\d+)\$ and \$c = (\d+)\$", "Q10 c") == (str(pow(5, 7, 33)),) * 2
assert grab(r"Both hold the shared key (\d+)\.", "Q11")[0] == str(pow(2, 12, 11))
assert grab(r"Ciphertext: `([A-Z]+)`\.", "Q2")[0] == caesar("HELP", 3)
assert grab(r"Caesar with \$k = 3\$ turns `([A-Z ]+)` into `([A-Z ]+)`", "Q12 Caesar")[1] == caesar("ATTACK AT DAWN", 3)
p, c = grab(r"key `ZEBRAS` turns `([A-Z]+)` into `([A-Z ]+)`", "Q12 columnar")
assert columnar(p, "ZEBRAS") == c
assert grab(r"\$4\^\{3\} \\bmod 55 = (\d+)\$, since", "Q7")[0] == str(pow(4, 3, 55))

# ---------- 4. interactive pages use the notes' data ----------
fe = (PAGES / "feistel-toy.html").read_text()
assert re.search(r"const S = \[([\d, ]+)\]", fe).group(1).replace(" ", "") == ",".join(map(str, S)), "Feistel page S-box"
assert re.search(r"DEFAULT = \{ plain: '(\d{8})', keys: \['(\d{4})', '(\d{4})', '(\d{4})'\] \}", fe).groups() == \
    (L0 + R0, k1, k2, k3), "Feistel page defaults"
rs = (PAGES / "rsa-toy.html").read_text()
assert re.search(r"RSA_DEFAULT = \{ p: (\d+), q: (\d+), e: (\d+), m: (\d+) \}", rs).groups() == ("5", "11", "3", "9")
assert re.search(r"DH_DEFAULT = \{ p: (\d+), g: (\d+), a: (\d+), b: (\d+) \}", rs).groups() == ("23", "5", "6", "15")
cc = (PAGES / "classical-ciphers.html").read_text()
assert "'ATTACK AT DAWN'" in cc and "'LXFOPVEFRNHR'" in cc and "'DWWDFN DW GDZQ'" in cc

# DH example: Asha's public value; square-and-multiply counts by hand
assert int(grab(r"So \$A = (\d+)\$", "DH A")[0]) == pow(5, 6, 23)
NUM = {"three": 3, "four": 4, "five": 5, "six": 6}
sq, mu = grab(r"that is (\w+) squarings and (\w+) multiplications in place of 26", "sq-and-mult counts")
assert (NUM[sq], NUM[mu]) == (27 .bit_length() - 1, bin(27).count("1") - 1), (sq, mu)

print("unit-02.verify.py: all checks passed")

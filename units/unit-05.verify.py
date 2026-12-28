"""Checks every number and code output in Unit 5 notes.

Each ```python block in the notes is run and its stdout must equal the ```text
block right after it. The firewall rule table, packets and decisions (5.3
example, try, Q9), the amplification figures (5.1 example, try, Q6), the
anomaly thresholds (5.4 example, try), the toy PGP and Diffie-Hellman figures
quoted in prose (5.7, 5.8) and the ESP sizes (5.9 example, try, Q12) are read
from the notes text and recomputed independently. The interactive page's rules
and packets must match the notes. Standard library only.
"""
import contextlib
import io
import math
import re
import statistics
from ipaddress import ip_address, ip_network
from pathlib import Path

HERE = Path(__file__).resolve().parent
md = (HERE / "unit-05.md").read_text()
page = (HERE.parent / "interactive" / "firewall-rules.html").read_text()


def grab(pattern, what, conv=int):
    m = re.search(pattern, md)
    assert m, f"notes no longer contain the sentence for: {what}"
    return [conv(g) for g in m.groups()]


num = lambda s: float(s.replace(",", ""))

# --- Code blocks: run each and compare with its printed output ---
pairs = re.findall(r"```python\n(.*?)```\s*```text\n(.*?)```", md, re.S)
assert len(pairs) == 5, f"expected 5 code/output pairs, found {len(pairs)}"
spaces = {}
for i, (code, shown) in enumerate(pairs, 1):
    buf, ns = io.StringIO(), {"__name__": f"block{i}"}
    with contextlib.redirect_stdout(buf):
        exec(compile(code, f"<block {i}>", "exec"), ns)
    got = buf.getvalue().rstrip()
    assert got == shown.rstrip(), f"block {i} output differs:\n--- notes\n{shown}\n--- actual\n{got}"
    spaces[i] = ns

# --- 5.1 amplification: "A DNS amplification attack on a college link" ---
Q, R, rate, link = grab(r"DNS queries of (\d+) bytes.*?Each reply is ([\d,]+) bytes\. The bots send (\d+) Mbit/s.*?link is (\d+) Mbit/s",
                        "5.1 example data", num)
k = R / Q
assert grab(r"\$k = (\d+) / (\d+) = (\d+)\$\. Each byte", "5.1 step 1", num) == [R, Q, k] and k == 50
assert grab(r"\$(\d+) \\times (\d+) = (\d+)\$ Mbit/s arrive", "5.1 step 2", num) == [k, rate, k * rate]
assert grab(r"(\d+) / (\d+) = (\d+), so the flood is (\d+) times", "5.1 step 3", num) == [k * rate, link, k * rate / link, k * rate / link]
# try and its answer
tq, tr, trate, tlink = grab(r"Each request is (\d+) bytes and each reply is ([\d,]+) bytes\. They send (\d+) Mbit/s of requests at a company with a (\d+) Mbit/s link",
                            "5.1 try data", num)
tk = tr / tq
assert grab(r"The factor is \$k = ([\d,]+) / (\d+) = \$", "5.1 try start", num) == [tr, tq]
assert grab(r"\$k = 1750 / 50 = (\d+)\$\. The victim receives \$(\d+) \\times (\d+) = (\d+)\$ Mbit/s\. That is (\d+) / (\d+) = ([\d.]+) times",
            "5.1 try answer", num) == [tk, tk, trate, tk * trate, tk * trate, tlink, tk * trate / tlink]
assert tk * trate > tlink and "the link is full" in md
# Q6
q6 = grab(r"\*\*Q6\.\*\* An attacker sends (\d+)-byte requests to a server that replies with ([\d,]+) bytes", "Q6 data", num)
assert grab(r"\*\*Q6\.\*\* \$k = R / Q = (\d+) / (\d+) = (\d+)\$", "Q6 answer", num) == [q6[1], q6[0], q6[1] / q6[0]]

# --- 5.3 firewall: rule table read from the notes ---
rows = re.findall(r"^\| (\d) \| (allow|deny) \| (\w+) \| (\S+) \| (\S+) \| (\S+) \|$", md, re.M)
assert [int(r[0]) for r in rows] == [1, 2, 3, 4, 5, 6], f"rule table rows: {rows}"
TABLE = [tuple(r[1:]) for r in rows]
assert TABLE == spaces[2]["RULES"], "code RULES differ from the notes table"
FIXED = [TABLE[2]] + TABLE[:2] + TABLE[3:]


def decide(rules, proto, src, dst, port):
    # independent of the notes' code: explicit field checks
    for n, (action, rp, rs, rd, rport) in enumerate(rules, 1):
        ok_p = rp == "any" or rp == proto
        ok_s = rs == "any" or ip_address(src) in ip_network(rs)
        ok_d = rd == "any" or ip_address(dst) in ip_network(rd)
        ok_port = rport == "any" or int(rport) == port
        if ok_p and ok_s and ok_d and ok_port:
            return f"{n} {action}"
    return "default deny"


pk = r"(tcp|udp) from ([\d.]+) to ([\d.]+) port (\d+)"
packets = {}
for name, proto, src, dst, port, n, action in re.findall(
        r"\*\*Packet ([A-E])\*\*: " + pk + r"\..*?\*\*Rule (\d) (allow|deny)\.\*\*", md):
    packets[name] = (proto, src, dst, int(port))
    assert decide(TABLE, *packets[name]) == f"{n} {action}", f"5.3 example packet {name}: notes say rule {n} {action}"
assert sorted(packets) == list("ABCDE"), f"5.3 example packets found: {sorted(packets)}"
assert decide(FIXED, *packets["B"]) == "1 deny" and "Then packet B matches the new rule 1 and is denied" in md
# try: packets F-H and the answers
for name, proto, src, dst, port in re.findall(r"Packet ([FGH]): " + pk, md):
    packets[name] = (proto, src, dst, int(port))
ans = dict(re.findall(r"Packet ([FGH]):.*?\*\*rule (\d \w+)\*\*", md.split("### 5.3 Firewalls")[-1]))
assert ans == {n: decide(FIXED, *packets[n]) for n in "FGH"}, f"5.3 try answers {ans}"
# Q9 packets and answers
q9 = re.search(r"\*\*Q9\.\*\*.*?\(a\) (.*?); \(b\) (.*?); \(c\) (.*?)\. Then", md).groups()
q9a = dict(re.findall(r"\(([abc])\).*?\*\*rule (\d \w+)\*\*", md.split("**Q9.** Marking points")[1].split("**Q10.**")[0]))
for letter, text in zip("abc", q9):
    proto, src, dst, port = re.fullmatch(pk, text).groups()
    assert q9a[letter] == decide(TABLE, proto, src, dst, int(port)), f"Q9 ({letter})"

# --- 5.4 anomaly detection ---
base = [int(x) for x in re.search(r"baseline = \[([\d, ]+)\]", md).group(1).split(",")]
mu, sd = statistics.mean(base), statistics.pstdev(base)
assert grab(r"mean ([\d.]+) and standard deviation ([\d.]+), so the threshold is ([\d.]+) \+ 3 × ([\d.]+), printed as ([\d.]+)",
            "5.4 example step 1", float) == [round(mu, 2), round(sd, 2), round(mu, 2), round(sd, 2), round(mu + 3 * sd, 2)]
assert grab(r"Window with (\d+)\.\*\* Below ([\d.]+): normal", "5.4 step 2", float) == [6, round(mu + 3 * sd, 2)] and 6 <= mu + 3 * sd
assert grab(r"Window with (\d+)\.\*\* Also above ([\d.]+)", "5.4 step 4", float) == [9, round(mu + 3 * sd, 2)] and 9 > mu + 3 * sd
m4 = grab(r"from 3 to 4 removes this alert \(threshold about ([\d.]+)\)", "5.4 step 5", float)[0]
assert m4 == round(mu + 4 * sd, 2) and 9 <= m4
tb = [int(x) for x in grab(r"baseline is (\d+), (\d+), (\d+), (\d+), (\d+) failed logins", "5.4 try data")]
tmu, tsd = statistics.mean(tb), statistics.pstdev(tb)
assert grab(r"The mean is ([\d.]+)\.", "5.4 try mean", float) == [tmu]
assert grab(r"deviations from the mean are (-?\d+), (-?\d+), (-?\d+), (-?\d+), (-?\d+)", "5.4 try deviations") == [x - tmu for x in tb]
t = tmu + 3 * tsd
a = grab(r"squared deviations are (\d+), (\d+), (\d+), (\d+), (\d+), which sum to (\d+), so \$\\sigma = \\sqrt\{(\d+)/(\d+)\} = ([\d.]+)\$\. "
         r"\$T = ([\d.]+) \+ 3 \\times ([\d.]+) = ([\d.]+)\$", "5.4 try answer", float)
sq = [(x - tmu) ** 2 for x in tb]
assert a == sq + [sum(sq), sum(sq), len(tb), round(tsd, 2), tmu, round(tsd, 2), round(t, 2)], a
assert grab(r"A window of (\d+) is normal; (\d+) raises an ALERT", "5.4 try verdict") == [14, 16] and 14 <= t < 16

# --- 5.7 toy PGP figures quoted in prose ---
ns = spaces[4]
h, sig, wrapped = ns["h"], ns["signature"], ns["wrapped_key"]
assert grab(r"reduced to fit the toy key, is (\d+)\. Alice's private key turns it into the signature (\d+)", "5.7 step 1") == [h, sig]
assert grab(r"Session key (\d+) under Bob's public key \((\d+), (\d+)\) becomes (\d+)\. Only Bob's private key (\d+) turns (\d+) back into (\d+)",
            "5.7 step 2") == [ns["session_key"], ns["bob_e"], ns["bob_n"], wrapped, ns["bob_d"], wrapped, ns["session_key"]]
assert grab(r"\$(\d+)\^\{(\d+)\} \\bmod (\d+)\$", "5.7 step 3") == [sig, ns["alice_e"], ns["alice_n"]]
assert pow(sig, ns["alice_e"], ns["alice_n"]) == h
p_, q_ = 47, 59  # Alice's primes stated in the code comment; keys must be consistent
assert p_ * q_ == ns["alice_n"] and ns["alice_e"] * ns["alice_d"] % ((p_ - 1) * (q_ - 1)) == 1
assert 61 * 53 == ns["bob_n"] and ns["bob_e"] * ns["bob_d"] % (60 * 52) == 1
assert grab(r"sees the wrapped key (\d+).*?To get (\d+) from (\d+) they need Bob's private key (\d+), which needs the factors of (\d+)",
            "5.7 answer 2") == [wrapped, ns["session_key"], wrapped, ns["bob_d"], ns["bob_n"]]

# --- 5.8 toy Diffie-Hellman figures quoted in prose ---
d = spaces[5]
key = pow(d["B"], d["a"], d["p"])
assert grab(r"An eavesdropper sees (\d+), (\d+), (\d+) and (\d+), but not (\d+) or (\d+), so it cannot compute the key (\d+)",
            "5.8 prose") == [d["p"], d["g"], d["A"], d["B"], d["a"], d["b"], key]
assert grab(r"client picks secret (\d+) and the server picks (\d+); they send (\d+) and (\d+) and both compute key (\d+)",
            "5.8 answer 2") == [d["a"], d["b"], d["A"], d["B"], key]


# --- 5.9 ESP sizes ---
def esp(total, mode, ip_hdr=20, esp_hdr=8, iv=16, trailer=2, icv=16, block=16):
    data = total if mode == "tunnel" else total - ip_hdr
    enc = math.ceil((data + trailer) / block) * block
    return data, data + trailer, enc, enc - data - trailer, ip_hdr + esp_hdr + iv + enc + icv


size = grab(r"original IPv4 packet of (\d+) bytes: a 20-byte IP header and (\d+) bytes", "5.9 example data")
assert size[1] == size[0] - 20
dt, wt, et, pt, tt = esp(size[0], "tunnel")
assert grab(r"The whole packet: (\d+) bytes\. With the trailer: (\d+) \+ 2 = (\d+)\. The next multiple of 16 is (\d+), so padding is (\d+) bytes",
            "5.9 step 1") == [dt, dt, wt, et, pt]
assert grab(r"New IP header 20 \+ ESP header 8 \+ IV 16 \+ encrypted (\d+) \+ ICV 16 = (\d+) bytes", "5.9 step 2") == [et, tt]
dr, wr, er, pr, trn = esp(size[0], "transport")
assert grab(r"Only the (\d+)-byte TCP segment\. With the trailer: (\d+) \+ 2 = (\d+)\. The next multiple of 16 is (\d+), so padding is (\d+) bytes",
            "5.9 step 3") == [dr, dr, wr, er, pr]
assert grab(r"Original IP header 20 \+ ESP header 8 \+ IV 16 \+ encrypted (\d+) \+ ICV 16 = (\d+) bytes", "5.9 step 4") == [er, trn]
assert grab(r"Tunnel mode costs (\d+) bytes more here, the price", "5.9 step 5") == [tt - trn]
assert grab(r"A (\d+)-byte packet still fits a 1500-byte", "5.9 step 5 MTU") == [tt] and tt <= 1500 < esp(1500, "tunnel")[4]
# try and its answer
tsz = grab(r"An original IPv4 packet is (\d+) bytes \(20-byte header, (\d+)-byte TCP segment\)", "5.9 try data")
assert tsz[1] == tsz[0] - 20
assert grab(r"Tunnel mode: (\d+) \+ 2 = (\d+); the next multiple of 16 is \.\.\.", "5.9 try start") == list(esp(tsz[0], "tunnel")[:2])
for mode, pat in (("tunnel", r"\*\*Your turn:\*\* Tunnel mode: (\d+) \+ 2 = (\d+); the next multiple of 16 is (\d+), so padding is (\d+) bytes; total 20 \+ 8 \+ 16 \+ (\d+) \+ 16 = (\d+) bytes"),
                  ("transport", r"bytes\. Transport mode: (\d+) \+ 2 = (\d+); the next multiple of 16 is (\d+), so padding is (\d+) bytes; total 20 \+ 8 \+ 16 \+ (\d+) \+ 16 = (\d+) bytes")):
    dd, ww, ee, pp, tot = esp(tsz[0], mode)
    assert grab(pat, f"5.9 try answer {mode}") == [dd, ww, ee, pp, ee, tot], mode
# Q12
q12 = grab(r"for a (\d+)-byte original IPv4 packet with a 20-byte header", "Q12 data")[0]
dd, ww, ee, pp, tot = esp(q12, "tunnel")
assert grab(r"whole (\d+)-byte packet; (\d+) \+ 2 = (\d+); the next multiple of 16 is (\d+), so padding is (\d+) bytes\. Total = 20 \(new IP header\) \+ 8 \+ 16 \+ (\d+) \+ 16 = \*\*(\d+) bytes\*\*",
            "Q12 tunnel") == [dd, dd, ww, ee, pp, ee, tot]
dd2, ww2, ee2, pp2, tot2 = esp(q12, "transport")
assert grab(r"the (\d+)-byte TCP segment; (\d+) \+ 2 = (\d+); the next multiple of 16 is (\d+), so padding is (\d+) bytes\. Total = 20 \(original IP header\) \+ 8 \+ 16 \+ (\d+) \+ 16 = \*\*(\d+) bytes\*\*",
            "Q12 transport") == [dd2, dd2, ww2, ee2, pp2, ee2, tot2]
assert grab(r"Tunnel mode costs (\d+) bytes more here, mainly", "Q12 difference") == [tot - tot2]

# --- The interactive page uses the same rules and packets ---
draft = re.search(r"const DRAFT = \[(.*?)\];", page, re.S).group(1)
assert [tuple(x.split()) for x in re.findall(r"'([^']+)'", draft)] == TABLE, "page DRAFT differs from the notes table"
assert "const FIXED = [DRAFT[2], DRAFT[0], DRAFT[1], DRAFT[3], DRAFT[4], DRAFT[5]];" in page
page_pk = {n: (p, s, d_, int(port)) for n, p, s, d_, port in
           re.findall(r"([A-H]): \['(\w+)', '([\d.]+)', '([\d.]+)', (\d+)\]", page)}
assert page_pk == packets, f"page packets differ from notes: {page_pk} vs {packets}"

print("unit-05.verify.py: all checks passed")

# Unit 3: Program Security — Teacher Guide

## At a glance
**Hours:** 10 theory hours, taught as ten 60-minute sessions. **Labs:** two of the ten course labs belong to this unit. Lab 5 (flaw-finding tools: flawfinder, RATS) comes after session 5. Lab 4 (authentication: password storage or Kerberos) comes after session 8.

**Learning objectives**
1. Explain how nonmalicious errors and malicious code (virus, worm, Trojan, rootkit, bot, trapdoor, salami, covert channel) harm a system.
2. Trace a buffer overflow byte by byte, and read flawfinder output for C code.
3. Choose developmental, OS and administrative controls for a given program.
4. Calculate physical addresses under base/bounds, segmentation and paging, and say when the hardware traps.
5. Compare permission bits, ACLs and capabilities. Calculate password-guessing time and biometric FAR/FRR.
6. Decide accesses under Bell-LaPadula, Biba, Clark-Wilson and Chinese Wall.
7. Evaluate a trusted OS using the reference monitor, the TCB, design principles, TCSEC and Common Criteria.

**Hardest ideas**
- The zero byte counts. An 8-letter name already overflows `char name[8]` (3.2, Kathmandu example).
- BLP and Biba point in opposite directions, and some labels are *incomparable*, so both models deny (3.11, example step 4).
- A salt stops precomputed tables. It does not slow down guessing one user's password. Only a slow hash changes $R$ (3.9).

## Session plan

### Session 1 (60 min): Secure programs (3.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions | Before you start |
| 5-12 | Hook: Heartbleed and Mirai, then Figure 3.1 as the map of the unit | The big picture |
| 12-27 | Mini-lecture: fee-app story; error, fault, failure (Figure 3.2); penetrate-and-patch table; Landwehr table | 3.1 |
| 27-37 | Pairs: the "Error, fault or failure in the fee app?" example. Cover step 4 and let pairs name the flaw type | 3.1 example |
| 37-47 | 3.1 check Q1-Q3 done alone, then compared (Q3 is a validation error) | 3.1 check |
| 47-55 | The "passed all its tests" misconception: ask for one input nobody would test on the fee app | 3.1 misconception |
| 55-60 | Exit ticket | |

### Session 2 (60 min): Buffer overflow (3.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: error vs fault vs failure; one Landwehr category | 3.1 |
| 5-17 | Mini-lecture: stack frame and return address (Figure 3.3), the `greet.c` program and both runs (canary, no canary) | 3.2 |
| 17-27 | Board: trace the Kathmandu overflow byte by byte with the Python model | 3.2 example |
| 27-40 | **Interactive page `buffer-overflow.html`.** Canary off, type `Kathmandu`. The class predicts the four return-address bytes, then press **Copy all** (`75 00 40 00`). Canary on: predict `Lalitpur`, then `Kathmandu`, and press **Step** to check. Finish with **checked copy: reject if too long** | 3.2 interactive box |
| 40-48 | ConcepTest 1 | |
| 48-55 | "Your turn: a 64-bit stack frame" (bytes 16-23 frame pointer, 24-30 return address; 7 bytes; 24 letters) | 3.2 try box |
| 55-60 | Exit ticket; walk through the defenses table for homework | Defenses table |

### Session 3 (60 min): Incomplete mediation, TOCTTOU, malware kinds (3.2, 3.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.2 check Q1; name two overflow defenses and the limit of each | 3.2 |
| 5-15 | Incomplete mediation: edit `price=45000` in the URL live on the board (loss Rs 89,100) | 3.2 example |
| 15-25 | TOCTTOU on Figure 3.4. Act it out: one student "checks", another swaps a card before the first "writes" | Figure 3.4 |
| 25-30 | The three-error summary table; 3.2 check Q2 and Q3 | 3.2 |
| 30-45 | Mini-lecture: malware definitions, cracked-video-editor story, how a virus attaches (Figure 3.5), boot-sector, memory-resident and macro viruses | 3.3 |
| 45-55 | Quick sort: read out ten short descriptions, and the class calls the kind (virus, worm, Trojan, rootkit, bot, logic bomb) | 3.3 definition |
| 55-60 | Exit ticket | |

### Session 4 (60 min): Signatures, worms, targeted code (3.3, 3.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.3 check Q1; the virus/worm misconception | 3.3 |
| 5-13 | Run the signature program. The class predicts both columns for `variant` before the output | 3.3 code |
| 13-23 | Morris worm; the Slammer example (17 doublings, 144.5 s); "Your turn: a slower worm" (18 doublings, 9 hours) | 3.3 example, try box |
| 23-33 | Trapdoors (sendmail debug mode, Thompson, xz); salami program and "How big is a salami?" (Rs 12,000 a year) | 3.4 |
| 33-45 | Covert channels: storage vs timing; act out Figure 3.6 with a door that is open (0) or shut (1); key-leak example (204.8 s) | 3.4, Figure 3.6 |
| 45-55 | 3.4 check Q1-Q3 in pairs | 3.4 check |
| 55-60 | Exit ticket | |

### Session 5 (60 min): Controls against program threats (3.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one salami fact, one storage channel, one timing channel | 3.4 |
| 5-18 | Mini-lecture: developmental, OS and administrative controls; Figure 3.7 | 3.5 |
| 18-33 | Show `login.c` and ask the class to find the two flaws *before* showing the flawfinder output. Then read the output line by line (risk level, CWE) and walk through "Fixing the flaws flawfinder found" | 3.5 flawfinder, example |
| 33-43 | The "Finds / Misses" table. Ask: which control would catch the fee-app fault from 3.1? (Not the static tool) | 3.5 table, misconception |
| 43-53 | 3.5 check Q1-Q3 | 3.5 check |
| 53-60 | Exit ticket; brief for Lab 5 | Lab 5 |

### Session 6 (60 min): OS protection and memory protection (3.6, 3.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one Lab 5 finding, plus 3.5 check Q2 | 3.5 |
| 5-15 | Protected objects, four kinds of separation, levels of protection (Figure 3.8); campus example | 3.6 |
| 15-27 | Fence; base and bounds (Figure 3.9) with the worked example (41,500 allowed; 42,300 traps) | 3.7 |
| 27-35 | Segmentation table: (1, 2,500), (1, 3,200), write to (0, 100) | 3.7 Segmentation |
| 35-45 | Paging formula and Figure 3.10; "Translating a paged address" (37,576; page 4 traps) | 3.7 example |
| 45-53 | ConcepTest 2; then "Your turn: paging and segments" (21,788; trap; 13,999) | 3.7 try box |
| 53-60 | Exit ticket | |

### Session 7 (60 min): File protection (3.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.7 check Q1-Q3 | 3.7 |
| 5-17 | Mini-lecture: all-none, group protection, octal modes, setuid; run the `stat.filemode` program | 3.8 |
| 17-27 | "Who can do what to grades.csv?"; then "Your turn: permission bits" (750; `rwxr-xr--`) | 3.8 example, try box |
| 27-42 | Matrix, ACL and capability (Figure 3.11). Students write the ACL of `timetable.pdf` and the capability list of `hari` | 3.8 matrix |
| 42-52 | ACL vs capability table; 3.8 check Q2 and Q3 | 3.8 |
| 52-60 | Exit ticket | |

### Session 8 (60 min): User authentication (3.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: write 640 as `rwx`; who reads the ACL, who holds the capability | 3.8 |
| 5-15 | Factors, password attacks, online vs offline; salted slow hash program (same password, two hashes) | 3.9 |
| 15-25 | Entropy formulas and "Comparing three password policies" | 3.9 example |
| 25-35 | **Interactive page `password-guessing.html`.** Lowercase, length 8, rate 1e10/s: the class predicts the worst case (about 21 s). Predict again for adding uppercase and digits, then for 4 more lowercase characters. Switch the rate to "480 per day" and predict | 3.9 interactive box |
| 35-40 | ConcepTest 3 | |
| 40-48 | Fingerprint threshold example (60 vs 72) | 3.9 biometrics |
| 48-55 | TOTP in two minutes; Kerberos on Figure 3.12 | 3.9 |
| 55-60 | Exit ticket; brief for Lab 4 | Lab 4 |

### Session 9 (60 min): Policies and models (3.10, 3.11)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 3.9 check Q1-Q3 | 3.9 |
| 5-17 | Mini-lecture: MAC vs DAC; military labels and "dominates"; Clark-Wilson; separation of duty | 3.10 |
| 17-27 | Chinese Wall (Figure 3.13) example, then "Your turn: a second consultant" | 3.10 example, try box |
| 27-37 | Lattice (Figure 3.14); BLP and Biba rules; run the model program and discuss line 4 | 3.11 |
| 37-47 | **Interactive page `security-models.html`.** Subject (Secret, {Nuclear}), object (Confidential, {}). The class predicts BLP and Biba for read and write. Then remove Nuclear from the subject, add Crypto to the object, and predict again | 3.11 interactive box |
| 47-55 | ConcepTest 4; "Your turn: Bell-LaPadula decisions" as homework | 3.11 try box |
| 55-60 | Exit ticket | |

### Session 10 (60 min): Trusted OS design, assurance, examples (3.12-3.14)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: BLP rules, Biba rules, one incomparable pair | 3.11 |
| 5-18 | Reference monitor and TCB (Figure 3.15); Saltzer-Schroeder table; least-privilege web-server example | 3.12 |
| 18-28 | Assurance methods; TCSEC table; Common Criteria (Figure 3.16) and the EAL misconception | 3.13 |
| 28-38 | SELinux contexts and Windows tokens (Figure 3.17); the mapping example | 3.14 |
| 38-55 | In-class activity (below) | Q14 |
| 55-60 | Exit ticket; set Q13 as revision | Practice questions |

## ConcepTests

**1. (3.2)** In the notes' Python model, `name[8]` is followed by the return address bytes `3a 11 40 00`. A user types `Lalitpur` (8 letters). What happens?
- A. It fits exactly; the return address is unchanged
- B. strcpy rejects it, because it is too long
- C. **The zero byte overwrites `3a`; the function returns to 0x00401100** (correct)
- D. The program crashes inside strcpy

A: students forget the ending zero byte. B: students think strcpy checks the size. D: students think the damage shows at copy time, not at return.

**2. (3.7)** Page size 4,096; page table {0→2, 1→7, 2→5, 3→9}. Logical address 8,200 maps to:
- A. 8,200
- B. **20,488** (correct)
- C. 28,680
- D. A trap, because 8,200 is larger than the page size

A: students think the program address is the physical address. C: they look up the wrong row (page 1 → frame 7). D: they compare the whole address, not the offset, with the page size.

**3. (3.9)** A site adds a unique random salt to each user's fast SHA-256 hash. An attacker steals the file and wants only Ram's password. What has the salt changed?
- A. Guessing is now impossible
- B. Each guess now costs 100,000 times more
- C. **One precomputed table no longer cracks everyone, but guessing Ram's password alone is just as fast** (correct)
- D. Nothing, because the salt is stored in the file

A: students treat a salt as encryption. B: students mix up a salt with a slow hash. D: students think a salt works only if it is secret.

**4. (3.11)** A major with label (Secret, {Nuclear}) asks to read a file labelled (Secret, {Crypto}). What do BLP and Biba decide?
- A. BLP allows, because the ranks are equal
- B. BLP denies, Biba allows
- C. **Both deny, because the labels are incomparable** (correct)
- D. Both allow, because no write is involved

A: students compare ranks only and ignore compartments. B: students assume the two models always give opposite answers. D: students think only writes are controlled.

## In-class activity
**Municipality tax website (groups of three, 17 minutes, session 10).** Use practice question Q14.

**Think (3 min):** Alone, each student names the error or weakness in incidents (a) to (d), using this unit's terms.
**Group (9 min):** For each incident the group writes: the Unit 1 term (vulnerability, threat or attack), the unit term, one control and its section number. Then the group ranks the four fixes in priority order.
**Share (5 min):** Two groups present their ranking. The class challenges one choice.

**Expected output:** (a) incomplete mediation: recompute the amount on the server (3.2). (b) buffer overflow from a long file name: bounds checks, flawfinder, canaries and ASLR (3.2, 3.5). (c) unsalted fast hashes of 8 lowercase letters fall in about 21 seconds at $10^{10}$/s: salted slow hashes, a longer policy, forced resets (3.9). (d) running as root breaks least privilege: run as an unprivileged user, and add SELinux type enforcement (3.12, 3.14). A good ranking puts (d) and (c) high, because root turns (b) into total compromise, and the stolen hashes are already in the attacker's hands.

## Exit ticket
- **Session 1:** Define fault and failure. Why is a quick patch risky?
- **Session 2:** How many bytes does strcpy write for a 6-letter name? Name one defense that detects an overflow and one that prevents it.
- **Session 3:** Why are browser checks not security? What is the gap in TOCTTOU?
- **Session 4:** Why does one changed byte beat a hash signature? Give one storage channel.
- **Session 5:** What does a clean flawfinder report prove? Fix `printf(input)`.
- **Session 6:** Base 30,000, bounds 31,000: is program address 1,200 allowed? Why does a fence not protect users from each other?
- **Session 7:** Write 750 as `rwx`. Which is easier to revoke, an ACL entry or a capability?
- **Session 8:** What does a salt stop? Raising a biometric threshold moves FAR and FRR which way?
- **Session 9:** State "no read up, no write down" and say which model it is. Why does Chinese Wall need history?
- **Session 10:** Give the three properties of a reference monitor. Does EAL7 mean "more secure than EAL4"?

## Common sticking points
- **The zero byte.** Students count letters, not bytes. Give each student a strip of 8 squares and a 9th square marked `\0`. They write "Lalitpur" one letter per square, and the `\0` square has nowhere to go.
- **BLP vs Biba direction.** Draw one vertical arrow. BLP: information may flow only *up* (secrets never sink). Biba: information may flow only *down* (dirt never rises). Then derive the read and write rules from the arrow, not from memory. Pfleeger's names for the Biba rules differ from other books (see 3.11), so accept either name if the rule is right.
- **Incomparable labels.** Use two keys: a Nuclear key and a Crypto key. A Secret officer holding one key cannot open a Secret box that needs the other key.
- **ACL vs capability.** An ACL is the guest list at the door. A capability is a ticket in your pocket. Cancelling a guest is easy; recalling every copied ticket is hard.
- **Salt vs slow hash.** A salt changes *which* table works. A slow hash changes $R$. Write $T = N/R$ on the board and point at the letter each control changes.
- **FAR/FRR.** A higher threshold is a stricter guard: fewer strangers get in (FAR down), and more residents are turned away (FRR up).
- **Labs.** The flawfinder output in 3.5 was run here. RATS output and the SELinux session are marked [verify]. The notes do not give Kerberos commands, so set up the Lab 4 Kerberos realm (or the password-storage option using the 3.9 code) on the lab VMs once before class.

## Assignment idea
**Audit and harden a small C program** (pairs, 2-3 pages plus screenshots). Build on Lab 5 and 3.9.
1. Take a given 40-line C login program that reads a user name and checks a password. Run flawfinder and RATS. Tabulate each hit: line, risk level, CWE, and whether it is a real fault.
2. Fix every real fault. Re-run both tools and show the clean result (regression).
3. Name one flaw the tools cannot find (for example, a trusted client value or a TOCTTOU), and say which control from the 3.5 table would find it.
4. Replace the program's plain-text password check with a salted slow hash (Python `hashlib.pbkdf2_hmac` is fine). Calculate the worst-case guessing time for the program's password policy at $10^{10}$ guesses per second.

| Criterion | Marks |
|---|---|
| Tool hits read and classified correctly | 4 |
| Faults fixed, regression run shown | 4 |
| A flaw the tools miss, with the right control | 3 |
| Salted slow hash and correct guessing-time calculation | 3 |
| Clear writing and screenshots | 1 |
| **Total** | **15** |

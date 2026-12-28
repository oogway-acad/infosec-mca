# Unit 3: Program Security — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 3.1 Secure programs | 60 min | Easy | "passed all tests, so secure" | Error, fault, failure, real app |
| 3.2a Buffer overflow | 60 min | Hard | forgetting the zero byte | Trace a 64-bit stack frame |
| 3.2b Incomplete mediation and TOCTTOU | 30 min | Medium | trusting browser checks | Practice Q8 |
| 3.3 Viruses and other malware | 50 min | Easy | virus vs worm | Worm doubling time |
| 3.4 Targeted malicious code | 40 min | Medium | "one bit at a time is harmless" | Salami and covert-channel sums |
| 3.5 Controls against program threats | 60 min | Medium | "flawfinder found nothing, so safe" | Audit and harden C code |
| 3.6 OS protection: objects and methods | 15 min | Easy | "separation means no sharing" | Pick a protection level |
| 3.7 Memory and address protection | 45 min | Hard | program vs physical address | Practice Q10 (paging) |
| 3.8 File protection | 60 min | Medium | ACL vs capability revocation | Practice Q9 |
| 3.9a Passwords and guessing time | 40 min | Hard | salt vs slow hash | Practice Q11 |
| 3.9b Biometrics, OTP and Kerberos | 20 min | Medium | which way FAR, FRR move | Choose a threshold |
| 3.10 Security policies | 25 min | Medium | why Chinese Wall needs history | Second consultant decisions |
| 3.11 Models of security | 35 min | Hard | BLP vs Biba direction | BLP and Biba decisions |
| 3.12 Trusted OS design | 20 min | Medium | "trusted means secure" | Practice Q6, Q13 (design) |
| 3.13–3.14 Assurance and examples | 40 min | Medium | "higher EAL = more secure" | Practice Q14 (case study) |

**Needs from before:** Units 1–2, OS paging and permissions, C strings and the stack. **Sets up:** Unit 4 (database access control, inference), Unit 5 (networks).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.1 Secure programs

*60 min · Session 1 · Easy*

::: keyidea
A secure program does what it should **and nothing more**. A human error creates a fault in the code; the fault causes a failure only when it runs.
:::

**Open with.** Heartbleed (2014): one unchecked length field let attackers read server memory. Mirai (2016): factory passwords on cameras. Neither broke Unit 2's cryptography; both went around it. Show Figure 3.1 as the map of the unit.

**Board example.** The fee app: a student pays Rs 10 for a Rs 45,000 fee by editing the web address. Draw Figure 3.2 and fill it in: *error*, the developer trusted the browser's amount; *fault*, `amount` is never compared with the fee table; *failure*, the receipt says "Paid in full". Flaw type: inadvertent validation error. Fix the fault (recompute on the server), not just this refund.

**Ask the class.**

1. "A calculator routine divides by the wrong variable, but nobody ever divides. Fault or failure?" → **a fault with no failure yet**. A "failure" answer means they mix the developer's view with the user's.
2. "Why can a quick patch make things worse?" → **it fixes the symptom, not the cause, and can add new faults through side effects**. If they say "patches are always good", show the penetrate-and-patch table.
3. "Changing `roll=17` to `roll=18` shows another student's marks. Which Landwehr category?" → **inadequate identification and authentication** (also a validation error). Accept either with a reason.

::: misconception
"It passed all its tests, so it is secure." Tests check what testers expected. Ask the class for one input nobody would test on the fee app: that is the security question. Testing shows faults are present, never that they are absent.
:::

**Check before moving on.** "Define fault and failure. Why is a quick patch risky?" (incorrect code vs wrong behavior seen by the user; fixes the symptom, can add faults)

**Assign.**

- **Easy:** 3.1 check questions 1-3 in the notes.
- **Core:** Pick an app you use (bus booking, wallet). Invent one human error, the fault it leaves and the failure a user sees, and name its Landwehr category. *Rubric: error, fault, failure correctly separated (3), category right (1), fix removes the fault, not the symptom (1).*
- **Stretch:** Give one inadvertent flaw from each of three Landwehr rows, from apps students know.

**Use.** Notes 3.1, Figures 3.1 and 3.2, penetrate-and-patch and Landwehr tables · Exam: Q14 (a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2a Buffer overflow

*60 min · Session 2 · Hard*

::: keyidea
`strcpy` copies until the zero byte, ignoring buffer size. Extra bytes overwrite the **return address**, so the function "returns" where the attacker's bytes point.
:::

**Open with.** Show `greet.c` output twice: canary on, `*** stack smashing detected ***`; `-fno-stack-protector`, `Segmentation fault`. Chosen bytes instead of `A`s mean a jump to attacker code.

**Board example.** Figure 3.3: `name[8]`, then return address `3a 11 40 00` (lowest byte first). "Kathmandu": 9 letters + `\0` = 10 bytes. Bytes 0-7 fill `name`; byte 8 `u` (`75`) and byte 9 `00` replace `3a 11`: `0x00400075`, hijacked by a town name. Interactive page: canary off, predict the four bytes, **Copy all**; canary on, predict `Lalitpur`, `Kathmandu`, **Step** to check.

**Ask the class.**

1. ConcepTest 1: "`Lalitpur` (8 letters) into `name[8]`, return address `3a 11 40 00`?" → **the zero byte overwrites `3a`; returns to 0x00401100**. "Fits exactly" = forgot the zero byte; "rejects it" = thinks strcpy checks size; "crashes inside strcpy" = expects damage at copy, not return.
2. "Bytes strcpy writes for a 6-letter name?" → **7**. Six = counting letters, not bytes.
3. "Canary or NX: which detects, which prevents running stack code?" → **canary detects; NX refuses stack code**. Then each one's limit (defenses table).

::: misconception
Students count letters. Hand out strips of 8 squares plus a 9th marked `\0`; written one letter per square, "Lalitpur" leaves `\0` nowhere to go.
:::

**Check before moving on.** "Why does an 8-letter name overflow `char name[8]`?" (it needs 9 bytes with `\0`)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** "Your turn: a 64-bit stack frame" (`buf[16]`, 8-byte frame pointer, 8-byte return address, 30 letters). *Rubric: 31 bytes (1), bytes 16-23 frame pointer (1), bytes 24-30 return address, 7 bytes (2), smallest is 24 letters (1).*
- **Stretch:** Per defenses-table row, an attack its "Limit" allows.

**Use.** Notes 3.2, Figure 3.3, defenses table · Interactive: Buffer overflow: watch strcpy overwrite the return address · Exam: Q1, Q14 (b).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.2b Incomplete mediation and TOCTTOU

*30 min · Session 3 · Medium*

::: keyidea
Never trust data you did not create. **Validate every input on the server**, and **check and use an object in one step**.
:::

**Open with.** Write on the board: `https://shop.example.com/buy?item=phone&qty=2&price=45000`. Ask what a buyer could change. Then edit it live to `price=450`.

**Board example.** Normal order: 2 × Rs 45,000 = Rs 90,000. Edited: the server multiplies what it receives, Rs 900. Loss Rs 89,100 on one order, nothing odd in the logs. Fix: look up the price in the server's own table; check `qty` is a sensible whole number. Then Figure 3.4: a root program checks that the user may write `/tmp/report`; the attacker swaps it for a link to `/etc/passwd`; root writes over the password file. Fix: open first (refusing links), then check the *opened* file, or use a private copy.

**Ask the class.**

1. "JavaScript checks that a mark is between 0 and 100. Enough?" → **No: incomplete mediation**. The user controls the browser and can turn off JavaScript or send the request directly. "Yes" means they think client checks are security.
2. "A program checks permissions on Monday and writes on Tuesday. What can go wrong?" → **the file is replaced, linked or its rights changed in between: TOCTTOU**. Blank looks: act it out (one student checks, another swaps a card before the write).
3. "Which error is a race condition?" → **TOCTTOU**. Picking incomplete mediation shows they mix "unchecked" with "checked too early".

::: misconception
"The browser already validated it." Browser checks are for convenience, never security. Ask: who owns the browser? The attacker does.
:::

**Check before moving on.** "Why are browser checks not security? What is the gap in TOCTTOU?" (the user controls the browser; the time between check and use)

**Assign.**

- **Easy:** 3.2 check questions 2 and 3; fill in the three-error summary table from memory.
- **Core:** Practice Q8. *Rubric (5): incomplete mediation defined (1) with example (1); TOCTTOU as a race (1) with example (1); a control for each (1).*
- **Stretch:** Practice Q14 (a): name the error, the goal broken and the server-side fix.

**Use.** Notes 3.2, Figure 3.4, three-error table · Exam: Q8, Q14 (a).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.3 Viruses and other malicious code

*50 min · Sessions 3–4 · Easy*

::: keyidea
Malware is classified by **how it spreads** (virus, worm), **how it tricks** (Trojan), **how it hides** (rootkit) and **what it does** (bomb, bot). Real malware combines several.
:::

**Open with.** A student installs a "free" cracked video editor. It works. Two weeks later their Facebook posts scam links. It was a Trojan horse that installed a bot, protected by a rootkit.

**Board example.** Draw Figure 3.5: appended, surrounding, integrated. Then run the signature program: the class predicts both columns for `variant` first. Output: `hash match: False  pattern match: True`. One changed byte beats a hash signature; hence behavior detection. Then Slammer: doubling every 8.5 s, about 75,000 hosts [verify]; 2^17 = 131,072 is the first power above it, so 17 × 8.5 = 144.5 s, about 2.4 minutes.

**Ask the class.**

1. "A Word file on a USB stick has a macro that copies itself into every document you open. Virus, worm or Trojan?" → **virus (macro/document virus)**. "Worm" means they miss that it needs a host and does not spread over the network by itself.
2. "Why does a polymorphic virus beat hash signatures?" → **it changes its bytes each copy, and one changed byte changes the whole hash**.
3. "Why must defenses against fast worms be in place before the attack?" → **a worm infects all vulnerable machines in minutes, faster than anyone can patch**.

::: misconception
"A virus and a worm are the same." Quick sort: read out ten short descriptions; the class calls the kind. Keep asking: "Does it need a host file? Does it need a person?"
:::

**Check before moving on.** "Why does one changed byte beat a hash signature?" (the hash changes completely, so it is not on the list)

**Assign.**

- **Easy:** Practice Q2.
- **Core:** "Your turn: a slower worm" (doubles every 30 min, 250,000 vulnerable). *Rubric: 2^17 judged not enough (1), 18 doublings (2), 9 hours (2).*
- **Stretch:** Explain why the doubling model overestimates Slammer's real speed, using the notes' "compare with reality" step.

**Use.** Notes 3.3, Figure 3.5, signature program · Exam: Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.4 Targeted malicious code

*40 min · Session 4 · Medium*

::: keyidea
Targeted code hides inside normal function: **trapdoors** skip checks, **salamis** steal too little to notice, **covert channels** leak through mechanisms never meant for communication.
:::

**Open with.** Trapdoors: the `sendmail` debug mode the Morris worm used, Thompson's compiler that plants a trapdoor in `login` and in its own copies ("Reflections on Trusting Trust"), and the 2024 `xz` backdoor.

**Board example.** Salami: show the rounding program's output (four accounts, 1.855 paisa in a month). Scale up: 200,000 accounts × about 0.5 paisa × 12 = 1,200,000 paisa = Rs 12,000 a year. Then Figure 3.6: the Trojan locks a shared file (1) or leaves it unlocked (0); the spy tries to lock it. At one check per 0.1 s = 10 bits/s, a 2,048-bit RSA key leaks in 204.8 s, under 4 minutes.

**Ask the class.**

1. "Why do debugging hooks become security problems?" → **they skip normal checks; if left in, they are trapdoors for anyone who knows**. If they say "they slow the program", redirect to the Morris worm.
2. "Why don't customers notice a salami, while an auditor does?" → **each loses under a paisa and totals still balance; the auditor reads the rounding code**.
3. "Give a storage and a timing channel on a shared computer." → **storage: creating/deleting or locking a file; timing: heavy CPU (1) vs idle (0)**. Swapped answers mean they mix "presence of an object" with "speed".

::: misconception
"One bit at a time is harmless." Act out Figure 3.6 with a door: open is 0, shut is 1. Then do the 204.8-second key sum. Passwords and keys are short.
:::

**Check before moving on.** "Give one storage channel." (locking a shared file, or creating/deleting a file)

**Assign.**

- **Easy:** Practice Q3; 3.4 check questions 1-3.
- **Core:** Recompute the salami for 500,000 accounts paid monthly, and the key-leak time for a channel of 4 bits per second. *Rubric: method (2), each result (1 each), one control from the targeted-code table (1).*
- **Stretch:** For each row of the targeted-code table, explain why its control works.

**Use.** Notes 3.4, Figure 3.6, salami program, targeted-code table · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.5 Controls against program threats

*60 min · Session 5 · Medium*

::: keyidea
Program security is **built in** (design, reviews, testing, static analysis), **enforced at run time** by the OS and **kept honest** by administrative rules such as separation of duties.
:::

**Open with.** "You cannot test security into a program at the end." Show Figure 3.7: one control per life-cycle stage.

**Board example.** Show `login.c` and let the class find the two flaws *before* the output. Then read the flawfinder output line by line: line 6 `strcpy` [4] CWE-120 → `snprintf(name, sizeof name, "%s", input)`; line 7 `printf(input)` [4] CWE-134 → `printf("%s", input)`; line 5 `char` [2], not a fault by itself. Re-run (regression): level-4 hits gone. RATS reports similar warnings with High/Medium/Low severity [verify].

**Ask the class.**

1. "Which control most likely finds a deliberate trapdoor?" → **peer review (formal inspection) plus configuration control**. "Testing" misses that a trapdoor does nothing until a secret input arrives.
2. "Why is `printf(input)` risky?" → **the input becomes the format: `%x` reads and `%n` writes stack memory**.
3. "Which control would catch the fee-app fault from 3.1?" → **code inspection or testing, not the static tool**. Saying "flawfinder" shows they think tools see logic flaws.

::: misconception
"A clean flawfinder report means no flaws." It means no *known risky patterns*. Use the Finds / Misses table: a missing price check or a salami in neat arithmetic is invisible to it.
:::

**Check before moving on.** "What does a clean flawfinder report prove? Fix `printf(input)`." (only no known risky patterns; `printf("%s", input)`)

**Assign.**

- **Easy:** 3.5 check questions 1-3.
- **Core:** Audit and harden a C login program (pairs): run flawfinder and RATS, tabulate hits, fix, re-run, name a flaw the tools miss, add a salted slow hash and its guessing time. *Rubric (15): hits classified (4), fixes with regression (4), missed flaw and control (3), hash and time (3), writing (1).*
- **Stretch:** Map each developmental control to the Unit 3 flaw it is best at finding.

**Use.** Notes 3.5, Figure 3.7, Finds / Misses table · Lab 5: flawfinder, RATS · Exam: Q14 (b).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.6 OS protection: objects and methods

*15 min · Session 6 · Easy*

::: keyidea
The OS guards shared objects (memory, devices, programs, networks, data) by **separation** (physical, temporal, logical, cryptographic) and by **controlled sharing**.
:::

**Open with.** A college server runs a hundred students' programs at once. None may read another's memory or delete the shared exam schedule. What does the OS protect, and how?

**Board example.** Draw Figure 3.8 as a ladder: no protection → isolation → share all or nothing → share via access limitation → share by capabilities → limit use of an object. Then the campus cases: lab printer, temporal separation (one job at a time in a queue); assignment folders, access limitation (owner and course teacher only); final question paper, cryptographic plus physical separation.

**Ask the class.**

1. "A bank runs interest only after branches close. Which separation?" → **temporal**. "Physical" means they think separation is always about different machines.
2. "Access limitation vs limit use: the difference?" → **who may access vs what they may do after access (view, not print)**.
3. "Why is finer granularity useful and costly?" → **shares exactly what is needed, but more rules to store and check**. This sets up Unit 4's field-level control.

::: misconception
"Separation means no sharing at all." Isolation is one rung on the ladder. Point at the upper rungs: most of the OS's work is controlled sharing.
:::

**Check before moving on.** "Name the four kinds of separation." (physical, temporal, logical, cryptographic)

**Assign.**

- **Easy:** 3.6 check questions 1-3.
- **Core:** For three campus resources not in the notes (a projector, a shared drive, a results database), name the protected object type, the separation kind and the protection level. *Rubric: object type (1 each), separation or level justified (1 each).*
- **Stretch:** Explain where a Kerberos ticket or file handle fits on the Figure 3.8 ladder.

**Use.** Notes 3.6, Figure 3.8, separation table, campus example.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.7 Memory and address protection

*45 min · Session 6 · Hard*

::: keyidea
Hardware **translates and checks every address** (fence, base/bounds, segments, pages) and **traps** when a program reaches outside its own memory.
:::

**Open with.** "A buggy student program writes to address 0. May it overwrite the OS?" Never. And the check must be hardware: billions of references a second.

**Board example.** Base/bounds (Figure 3.9): base 40,000, bounds 42,000. Address 1,500 → 41,500, allowed; 2,300 → 42,300, trap; 0 → 40,000, its own first byte. Segment table: (1, 2,500) → 22,500; (1, 3,200) traps (length 3,000); write to (0, 100) traps (execute only). Paging (Figure 3.10), page 4,096, table {0→2, 1→7, 2→5, 3→9}: 13,000 = page 3, offset 712 → 9 × 4,096 + 712 = 37,576; 20,000 = page 4 → trap.

**Ask the class.**

1. ConcepTest 2: "Logical 8,200 maps to?" → **20,488**. 8,200 = they think the program address is physical; 28,680 = wrong row (page 1 → frame 7); "trap" = compared the whole address, not the offset, with the page size.
2. "Why is a fence not enough on a multi-user system?" → **it separates only the OS from users; users can still touch each other**.
3. "Segmentation vs paging on fragmentation and meaning?" → **segments: meaningful rights, external fragmentation; pages: no fragmentation outside pages, coarse rights**.

::: misconception
"The program address is the physical address." Write "address 1,000" for two programs with different bases and compute both physical addresses side by side.
:::

**Check before moving on.** "Base 30,000, bounds 31,000: is program address 1,200 allowed?" (no: 31,200 is not below 31,000)

**Assign.**

- **Easy:** "Your turn: paging and segments" (9,500 → 21,788; (0, 4,100) traps; (0, 3,999) execute → 13,999).
- **Core:** Practice Q10. *Rubric (5): method (2), each address right (1 each; 7,000 traps).*
- **Stretch:** Explain why the non-executable stack of 3.2 is just a page's execute bit turned off.

**Use.** Notes 3.7, Figures 3.9 and 3.10, methods table · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.8 File protection

*60 min · Session 7 · Medium*

::: keyidea
File rights form an **access control matrix**, stored by column as **ACLs** (who may use this object) or by row as **capabilities** (what this subject may use).
:::

**Open with.** The teacher's `grades.csv`: she edits it, other teachers read it, students get nothing. How does the OS record that?

**Board example.** Run the `stat.filemode` program: 640 → `-rw-r-----`, 4755 → `-rwsr-xr-x`. `grades.csv`, owner `ram`, group `faculty`, 640: ram edits (6), sita in faculty reads (4), student hari gets 0. The head of department outside `faculty`? Group bits cannot say it; an ACL can. Then Figure 3.11 and the matrix: students write the ACL of `timetable.pdf` and hari's capability list.

**Ask the class.**

1. "Which is easier to revoke, an ACL entry or a capability?" → **ACL entry: edit one list**. "Capability" shows they forget copies may have been passed around. Guest list at the door vs ticket in your pocket.
2. "Why does `/usr/bin/passwd` need setuid?" → **users must change their own password in a file only root may write**.
3. "Write 640 as `rwx`." → **`rw-r-----`**. Errors mean they have not split it into three digits.

::: misconception
"Permission bits and ACLs are unrelated." The nine bits are a fixed ACL with exactly three entries: owner, group, others. A full ACL allows any number.
:::

**Check before moving on.** "Write 750 as `rwx`. Which is easier to revoke?" (`rwxr-x---`; an ACL entry)

**Assign.**

- **Easy:** Practice Q7; "Your turn: permission bits" (750; `rwxr-xr--`).
- **Core:** Practice Q9. *Rubric (5): matrix (1), ACL as a column with example (1), capability as a token and list as a row (1), revocation (1), delegation (1).*
- **Stretch:** Explain why setuid programs must be written with care, linking to TOCTTOU (3.2).

**Use.** Notes 3.8, Figure 3.11, matrix, ACL vs capability table · Exam: Q7, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.9a Passwords and guessing time

*40 min · Session 8 · Hard*

::: keyidea
Measure strength by the attacker's work: $N = C^L$ guesses at rate $R$, $T_{worst} = N/R$. A **salt** stops precomputed tables; only a **slow hash** (or lockout) changes $R$.
:::

**Open with.** "If an attacker logs in as the teacher, the permission bits work perfectly, for the attacker." Then the salted-hash program: same password `dashain2081`, two different hashes.

**Board example.** At $10^{10}$ guesses/s on stolen fast, unsalted hashes: 8 lowercase, $26^8$, 37.6 bits, 20.9 s worst; 8 letters and digits, $62^8$, 47.6 bits, about 6.1 hours; 12 printable, $95^{12}$, 78.8 bits, about 1.7 million years. Online: a 6-digit PIN at 480 guesses a day takes 2,083 days, about 5.7 years. Then the interactive page: lowercase, length 8, 1e10/s; predict (about 21 s). Predict again for uppercase and digits, then 4 more lowercase, then "480 per day".

**Ask the class.**

1. ConcepTest 3: "Salted fast hash, the attacker wants only Ram's password. What changed?" → **one table no longer cracks everyone, but guessing Ram alone is just as fast**. "Impossible" = salt as encryption; "100,000 times slower" = salt mixed up with slow hash; "nothing, it's stored" = thinks salts must be secret.
2. "Online vs offline: which does lockout stop?" → **online only**; offline runs on the stolen file.
3. "`Kathmandu@2081` is 14 characters. Strong?" → **No: a common pattern dictionary tools try early**. The formula assumes random choice.

::: misconception
"Salt slows guessing." Draw $T = N/R$: length raises $N$; slow hashes and lockout lower $R$; a salt changes neither, only which table works.
:::

**Check before moving on.** "What does a salt stop?" (one precomputed table cracking every user)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Practice Q11. *Rubric (5): offline attack (1), $62^8$ and time (1), effect of no salt (1), salts (1), slow hashes and length (1).*
- **Stretch:** "Your turn: a passphrase" for 5 words (about 90.1 years worst case).

**Use.** Notes 3.9, entropy formulas, policy comparison · Interactive: Password guessing: how long would an attacker need? · Lab 4 (password-storage option) · Exam: Q4, Q11, Q14 (c).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.9b Biometrics, OTP and Kerberos

*20 min · Session 8 · Medium*

::: keyidea
Combine factors of **different kinds** (know, have, are). Biometrics trade **FAR against FRR** through the threshold; OTPs and Kerberos tickets keep the secret off the network.
:::

**Open with.** A biometric reader never says yes or no: it gives a match score, and the system picks a threshold.

**Board example.** Hostel door, 10 genuine scores (92, 88, 75, 81, 58, 95, 69, 85, 90, 63) and 10 impostor scores (12, 35, 61, 28, 44, 52, 19, 70, 31, 40). Threshold 60: FRR 10% (58), FAR 20% (61, 70). Threshold 72: FRR 30%, FAR 0%. A stranger inside is worse than a retry, so choose 72. Then two minutes on TOTP (HMAC of the 30-second window; RFC 6238 test value 94287082) and Kerberos on Figure 3.12: AS, TGT, TGS, service ticket, authenticator.

**Ask the class.**

1. "Raise the threshold: FAR and FRR move which way?" → **FAR down, FRR up**. Backwards answers: a higher threshold is a stricter guard.
2. "FAR 1%, FRR 15%, customers complain. Raise or lower?" → **lower; cost: higher FAR**.
3. "Why a timestamp in each Kerberos authenticator?" → **so a copied ticket cannot be replayed; needs synchronized clocks**. "To expire the password" shows they think the password travels.

::: misconception
"Biometrics are the strongest factor." Use the factor table: a copied fingerprint cannot be changed, and every threshold accepts some impostors or rejects some residents.
:::

**Check before moving on.** "Raising a biometric threshold moves FAR and FRR which way?" (FAR down, FRR up)

**Assign.**

- **Easy:** 3.9 check questions 2 and 3.
- **Core:** Using the hostel scores, find FAR and FRR at threshold 65 and say whether it beats 72 for a bank vault. *Rubric: FRR right (1), FAR right (1), choice justified by which error is worse (2).*
- **Stretch:** Explain why the password never crosses the network in Kerberos, step by step on Figure 3.12.

**Use.** Notes 3.9, Figure 3.12, factor table, TOTP program · Lab 4: Kerberos.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.10 Security policies

*25 min · Session 9 · Medium*

::: keyidea
A trusted OS starts from an **exact policy**: military policy protects secrecy by rank and need-to-know; commercial policies protect integrity (Clark-Wilson, separation of duty) and avoid conflicts of interest (Chinese Wall).
:::

**Open with.** "Keep data safe" means different things to an army and a bank. Then MAC vs DAC: central rules owners cannot change, vs owners decide.

**Board example.** Clearance dominates classification only with a rank at least as high **and** every compartment. Then Figure 3.13: an auditor reads Himal Bank (allowed), Everest Telecom (allowed), Sagar Bank (**denied**, competitor), Himal Bank again (allowed). Writing into Everest Telecom: denied, she has read another company's unsanitized data. Clark-Wilson in one line: CDIs change only through certified TPs, given as (user, TP, CDIs) triples.

**Ask the class.**

1. "Clearance (Secret, {Crypto}) reads (Confidential, {Nuclear})?" → **denied: no Nuclear compartment**. "Allowed" means they compare ranks only.
2. "In Clark-Wilson, why not edit a CDI with a text editor?" → **only certified TPs may change CDIs; an editor could leave invalid data**.
3. "Why does Chinese Wall depend on history, but military policy does not?" → **it depends on what you already read; military compares fixed labels**.

::: misconception
"A security policy is the password rules document." Here a policy is a precise statement of allowed accesses, exact enough to model mathematically in 3.11.
:::

**Check before moving on.** "Why does Chinese Wall need history?" (the wall depends on which company in a class you read first)

**Assign.**

- **Easy:** 3.10 check questions 1-3.
- **Core:** "Your turn: a second consultant" (Gandaki Mobile, Everest Telecom, Sagar Bank, Himal Bank). *Rubric: each decision right with reason (1 each).*
- **Stretch:** Practice Q12. *Rubric (5): BLP (1), Chinese Wall (1), applied to the firm (2), conclusion (1).*

**Use.** Notes 3.10, Figure 3.13, policy table · Exam: Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.11 Models of security

*35 min · Session 9 · Hard*

::: keyidea
**Bell-LaPadula**: no read up, no write down (secrets never sink). **Biba**: no read down, no write up (dirt never rises). Both rest on the lattice "dominates" relation.
:::

**Open with.** Draw one vertical arrow. BLP: information flows only up. Biba: only down. Derive the read and write rules from the arrow, not from memory.

**Board example.** Figure 3.14 lattice, then the major (Secret, {Nuclear}): read (Confidential, {}): BLP yes, Biba no; read (Top Secret, {Nuclear}): BLP no, Biba yes; write (Confidential, {}): BLP no, Biba yes; read (Secret, {Crypto}): incomparable, both no. Run the model program and discuss line 4. Then the interactive page with the same subject and (Confidential, {}): predict, then remove Nuclear, add Crypto, predict again.

**Ask the class.**

1. ConcepTest 4: "(Secret, {Nuclear}) reads (Secret, {Crypto})?" → **both deny: incomparable**. "BLP allows" = ranks only; "BLP denies, Biba allows" = assumes the models are always opposite; "both allow" = thinks only writes are controlled.
2. "Why is the \*-property needed?" → **a Trojan in a Secret session could copy Secret data into an Unclassified file**.
3. "What does HRU mean for a designer?" → **no general algorithm decides whether a right can leak; keep protection simple (like take-grant)**.

::: misconception
Incomparable labels: two keys, Nuclear and Crypto. A Secret officer with one key cannot open a Secret box that needs the other. Pfleeger's names for the Biba rules differ from other books: accept either name if the rule is right.
:::

**Check before moving on.** "State 'no read up, no write down' and name the model." (Bell-LaPadula)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** "Your turn: Bell-LaPadula decisions" (clerk (Confidential, {Crypto})). *Rubric: (a), (b), (c) each with BLP and Biba right (1 each), (c) explains the missing Crypto (1).*
- **Stretch:** 3.11 check question 2: give an incomparable pair and what BLP allows between them.

**Use.** Notes 3.11, Figure 3.14, model program, models table · Interactive: Bell-LaPadula and Biba: may this subject read or write? · Exam: Q5, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.12 Trusted OS design

*20 min · Session 10 · Medium*

::: keyidea
A trusted OS enforces its policy through a **reference monitor** that is tamperproof, always invoked and small enough to verify, inside a **minimal TCB** built on least privilege and the other Saltzer-Schroeder principles.
:::

**Open with.** "A policy says what to enforce. Now the OS must enforce it on every access, and be small enough that we can believe it." Draw Figure 3.15: subject → reference monitor (with policy database) → object or refused, plus audit log.

**Board example.** The college results website runs as root: an overflow (3.2) gives the whole server. Least privilege: run as `www-data`, reading pages and writing only its log folder. Fail-safe default: its database account may `SELECT`, not `UPDATE`. Complete mediation: check each request against the logged-in roll number, never the URL. The same overflow now gives only `www-data`'s rights.

**Ask the class.**

1. "The three properties of a reference monitor, and what breaks without each?" → **tamperproof (attacker rewrites it), always invoked (attacker skips it), small enough to analyze (nobody can trust it)**.
2. "Why keep the TCB small?" → **every part must be correct; fewer parts, fewer flaws, and it can be verified**.
3. "What is the trusted path on Windows?" → **Ctrl+Alt+Del, always handled by the OS, so a fake login box cannot steal the password**.

::: misconception
"Trusted means secure." Trusted means we have *evidence* it enforces the policy and we *depend* on it. The TCB is exactly the part whose failure breaks security, so keep it small.
:::

**Check before moving on.** "Give the three properties of a reference monitor." (tamperproof, always invoked, small enough to analyze and test)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** For each Saltzer-Schroeder principle, give one example from your college's systems that follows or breaks it. *Rubric: 8 principles, 1 mark each for a correct, specific example.*
- **Stretch:** Practice Q13, the trusted-OS and reference-monitor parts (first 5 marks of its marking points).

**Use.** Notes 3.12, Figure 3.15, design principles table · Exam: Q6, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 3.13–3.14 Assurance and implementation examples

*40 min · Session 10 · Medium*

::: keyidea
Assurance comes from testing, penetration testing, formal verification and validation, certified by **TCSEC** (D to A1) and today **Common Criteria** (EAL1-EAL7). SELinux and Windows apply the theory in real kernels.
:::

**Open with.** A vendor says "military-grade secure". How can a bank that cannot read the source decide? Show the TCSEC table, then Figure 3.16: Protection Profile → Security Target → lab tests the TOE → EAL.

**Board example.** Product A: EAL4+ against the General Purpose OS Protection Profile. Product B: EAL6, own Security Target, no PP. Check the claims match the bank's threats first, then compare EALs. Then the mapping: SELinux, central MAC policy, type enforcement, LSM hooks as the reference monitor; Windows, DACLs plus integrity levels (Biba's no write up), Security Reference Monitor (Figure 3.17). Multics was evaluated at B2 in 1985 [verify]; SELinux came from the NSA in 2000 [verify]. The `ls -Z` session was not run here [verify].

**Ask the class.**

1. "Does EAL7 mean more secure than EAL4?" → **No: an EAL measures depth of evaluation of the claims**. "Yes" means they ignore what was claimed.
2. "What does B1 add over C2?" → **labels and mandatory access control (BLP)**.
3. "Web server runs as root. Can SELinux help?" → **Yes: type enforcement is mandatory; `httpd_t` still cannot read `shadow_t`**. "No" mixes up MAC with DAC.

::: misconception
"Formal verification is the best, so verify everything." Its cost grows fast with code size; only small kernels (seL4, 2009) are verified.
:::

**In-class activity (17 min, think-group-share).** Practice Q14, municipality tax site. Alone (3): name the weakness in (a)-(d). Groups of three (9): Unit 1 term, unit term, one control with section number; rank the fixes. Share (5): two groups present. Expected: (a) incomplete mediation; (b) overflow; (c) about 21 s for 8 lowercase; (d) root breaks least privilege. Rank (d) and (c) high.

**Check before moving on.** "Explain the PP and the ST." (needs for a product type; the vendor's claims for its TOE)

**Assign.**

- **Easy:** 3.13 and 3.14 check questions.
- **Core:** Practice Q14 written up. *Rubric (10): (a)-(d) 2 each, priority justified (2).*
- **Stretch:** Practice Q13 as revision.

**Use.** Notes 3.13 and 3.14, Figures 3.16 and 3.17, TCSEC, EAL and system tables · Exam: Q13, Q14.

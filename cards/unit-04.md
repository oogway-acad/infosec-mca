# Unit 4: Database Security — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 4.1 Database security requirements | 60 min | Easy | "the OS protects the files, so the database is safe" | Match problems to requirements and controls |
| 4.2 Two-phase update and reliability | 60 min | Medium | redoing the commit phase by *recalculating* | Trace the Library order through a crash |
| 4.3 Sensitive data and disclosure | 35 min | Medium | "no value shown, so nothing disclosed" | Classify five disclosures |
| 4.4a Inference: direct and indirect attacks | 25 min | Medium | the mean attack with groups larger than n | Direct, count and mean attack on the hostel table |
| 4.4b Trackers and inference controls | 60 min | Hard | "the tracker asks the forbidden question" | Inference audit of your own table |
| 4.5 Multilevel database and polyinstantiation | 25 min | Hard | polyinstantiation feels like a bug | Read a multilevel table as U, C and S |
| 4.6 Proposals for multilevel security | 35 min | Medium | "an integrity lock keeps data secret" | Choose a design for a case |

**Needs from before:** DBMS course (SQL, `GROUP BY`, `SUM`/`AVG`, transactions); Unit 1 C-I-A; Units 1–2 hashes and keys; Unit 3 Bell-LaPadula and trusted parts. **Sets up:** Unit 5 (Security in Networks), where the syllabus's "Security in Network" for this unit is taught.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.1 Database security requirements

*60 min · Session 1 · Easy*

::: keyidea
A secure database keeps data correct physically, logically and element by element, records who did what, shows each user only what they may see after proving who they are, and stays available.
:::

**Open with.** The college database in "The big picture": marks, fees, scholarships and hostel fines in one place. Ask: "The statistics office sees only totals. Can it learn one student's fine?" Leave it open until session 3.

**Board example.** Draw Figure 4.2: seven requirements under three goals. Then run the `CHECK` and trigger program live. Class predicts first: score 95 is **rejected** (`CHECK constraint failed`); the audit table gets one row, `(17, 54, 56)`. Explain the pass-through problem with "average fine": it reads every record but returns one number.

**Ask the class.**

1. "A clerk types a fee of Rs −500. Which requirement breaks?" → **Element integrity**; control is a field check. "Logical integrity" means they mix up one value with the structure.
2. "Why does a DBMS need its own login?" → **It runs as an ordinary program; the OS sees one file**. A blank look means the OS/DBMS layering is not clear.
3. "A fire destroys the server and its only copy?" → **Physical integrity**; off-site backup plus change log. "Availability" is half right: push for the integrity requirement.

::: misconception
"If the OS protects the database files, the database is secure." Ask: "What can the OS *not* express?" It cannot let a clerk read fees but not marks, or stop users combining allowed totals.
:::

**Check before moving on.** "Give one example each of physical, logical and element integrity." (fire/disk failure; roll number changed in students but not marks; score 95 out of 60)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** For the hostel database, write one problem that breaks each of the seven requirements and a control for it. *Rubric (14): right requirement (1 each), sensible control (1 each).*
- **Stretch:** Add a second trigger to the notes' program that refuses any change lowering a score by more than 10. Say which kind of monitor (4.2) this is.

**Use.** Notes 4.1, Figures 4.1, 4.2, "Matching problems to requirements" · Exam: Q1, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.2 Two-phase update and reliability

*60 min · Session 2 · Medium*

::: keyidea
Prepare everything first (shadow values), mark the point of no return with a commit flag, and make the commit phase a pure **copy**, so either phase can be repeated safely after a failure.
:::

**Open with.** "Scratch paper, a sign on the door, copy, remove the sign." Then: the store has 107 boxes of paper; Accounts orders 50. What if power fails between lowering stock and charging the budget?

**Board example.** Figure 4.3, then the paper order. Intent: 107 ≥ 50 → T-stock 57; 50 × 350 = Rs 17,500 ≤ 25,000 → T-budget Rs 7,500; 57 < 100 → T-reorder yes. Commit: flag, copy, print note, remove flag. Crash after the first copy: flag set, so copy again → stock **57, not 7**. Project **Two-phase update: crash it and recover**: crash at both points, then tick the faulty design.

**Ask the class.**

1. "Power fails after the flag and after stock is copied (57), before budget. What happens on restart?" → **Repeat the commit phase by copying the shadows again**. "Recompute stock − 50" sets stock to 7; "restore backup" loses today's work.
2. "Two clerks both read '1 seat left'. Which tool?" → **Concurrency control by locking**. "Two-phase update" confuses failure with concurrency.
3. "Every roll number in marks exists in students: which monitor?" → **State constraint**. "Range comparison" means they missed that it describes the whole database.

::: misconception
"Redo means recalculate." Pressing "Pay" twice in a mobile wallet: copying "balance := 7,500" twice is harmless; "balance − 17,500" twice is not.
:::

**Check before moving on.** "Why may the commit phase be repeated safely?" (it only copies stored shadow values)

**Assign.**

- **Easy:** Practice Q2; 4.2 check Q3.
- **Core:** "Your turn: the Library order". *Rubric (5): T-stock 17 (1), cost Rs 14,000 and T-budget Rs 2,000 (1), reorder set (1), recovery 17 / Rs 2,000 (1), recalculating gives −23 (1).*
- **Stretch:** Practice Q7, with both failure cases traced.

**Use.** Notes 4.2, Figure 4.3, paper-order example, transaction program · Interactive: Two-phase update: crash it and recover · Exam: Q2, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.3 Sensitive data and disclosure

*35 min · Session 3 · Medium*

::: keyidea
Data can be disclosed without being shown: **exact data, bounds, negative result, existence, probable value**. A DBMS must balance security against precision.
:::

**Open with.** Sweeney (2000): most people in the USA can be identified from ZIP code, gender and date of birth [verify]. None is secret; together they point at one person. Check the figure before quoting it as an exam fact.

**Board example.** Pfleeger's five reasons data is sensitive, then Figure 4.4 (available? acceptable? authentic?). Before running the binary-search program ask: "How many yes/no questions to find a salary under 1 lakh?" Output: **17 queries** give exactly 47,350.

**Ask the class.**

1. "A clerk asks for Bikash's fine. Reply: 'Access denied: Bikash's disciplinary record is secret.' Which disclosure?" → **Existence**. "Nothing, it was refused" is the core misconception; this is why polyinstantiation exists (4.5).
2. "Nine out of ten women in Everest hall receive a scholarship." → **Probable value**. "Bounds" means they think any statistic is a bound.
3. "Deepa is not on the list of students with no scholarship." → **Negative result**: her scholarship is not zero.

::: misconception
"If the exact value is never shown, nothing is disclosed." Use the binary search: 17 harmless yes/no bounds rebuild the exact salary.
:::

**Check before moving on.** "Why is perfect security with full precision usually impossible?" (allowed data can be combined to infer sensitive data)

**Assign.**

- **Easy:** Practice Q4; 4.3 check Q1.
- **Core:** "Classifying disclosures in the scholarship office", answers covered; give one new hostel example of each type. *Rubric (10): type right (1 each), own example fits (1 each).*
- **Stretch:** Change the binary-search program to a range of 0 to 1,000,000 and predict the number of queries before running it.

**Use.** Notes 4.3, Figure 4.4, binary-search program, scholarship-office example · Exam: Q4, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4a Inference: direct and indirect attacks

*25 min · Session 3 · Medium*

::: keyidea
Inference derives sensitive values from allowed statistics: **ask for allowed numbers, then do arithmetic**.
:::

**Open with.** Return to the session 1 question: "Can the statistics office learn Januka's fine?" Answer: yes, with ordinary SQL.

**Board example.** Run the hostel table (N = 10) live. Direct attack: `SUM(fine)` for women in Kanchenjunga → **200** (only Januka). Count attack: count of fined women there → **1**. Summary table by hall and gender: every cell with count 1 prints one student's aid. Mean attack with n = 2: Everest 2,250 × 4 = 9,000; Everest men 1,666.67 × 3 = 5,000; difference **4,000** = Deepa's aid.

**Ask the class.**

1. "In the mean attack, both groups had 3 or more students. How did it leak?" → **Mean × count gives a sum; two groups differing by one person give that person's value**. "It didn't pass the rule" means they missed that both sets passed n = 2.
2. "The summary table has a cell ('Everest', 'F', 1, 4000). What does it reveal?" → **Deepa's scholarship, Rs 4,000** (sum attack).
3. "Two groups' medians are equal and they share one record. Conclusion?" → **That record holds the median value**.

::: misconception
"Only queries about one person are dangerous." The mean attack used groups of 4 and 3. Write both query sizes on the board next to the answer.
:::

**Check before moving on.** "How did the mean attack find Deepa's aid when both groups had 3 or more students?" (9,000 − 5,000)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** With the hostel table, write a direct, a count and a mean attack on Bikash's fine (only man fined), giving each query, its size and answer. *Rubric (6): each attack correct (1), sizes shown (1 each).*
- **Stretch:** Practice Q11, attacks part only (direct, sum, count, mean, median, linear system).

**Use.** Notes 4.4 (sample database, direct and indirect attacks) · Exam: Q3, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.4b Trackers and inference controls

*60 min · Session 4 · Hard*

::: keyidea
Query-set-size restriction (answer only if n ≤ k ≤ N − n) is beaten by a **tracker**: q(C) = q(C1) − q(T), with T = C1 AND NOT C2. Suppression refuses, concealment blurs; both cost precision.
:::

**Open with.** "Refuse any query about fewer than 2 people. Is the fine safe now?" Let them vote, then show it is not.

**Board example.** Figure 4.5 as two circles: all women (4, fine 600) and women outside Kanchenjunga (3, fine 400). Shade the difference: 600 − 400 = **200**, Januka. Project **Inference lab: statistics that leak**: n = 2, predict, run the three queries, switch on rounding: 500 − 500 = **0**. Trackers can almost always be found [verify].

**Ask the class.**

1. "N = 10, n = 2. Which is true: no query about one student is answered · a 9-record query is answered · two allowed queries can be subtracted · only COUNT leaks?" → **Two allowed queries can be subtracted**. The 9-record choice forgets N − n = 8; "only COUNT" forgets the mean attack used AVG.
2. "Hari: why does C1 = hall = 'Kanchenjunga' fail?" → **T (women in Kanchenjunga) has size 1, refused**. Rule of thumb: take the *larger* condition as C1.
3. "Name one suppression and one concealment method." → **e.g. limited response suppression; rounding**.

::: misconception
"The tracker asks the forbidden question." It never does. The DBMS checks each query alone and never sees the difference.
:::

**In-class activity (8 min, think-pair-share).** General tracker for Januka's fine, T = hall = 'Annapurna'. (*C OR T: 5 records, 500; C OR NOT T: 6, 700; q(T) 300; q(NOT T) 700; q(C) = 200. Rounded: all 500, so 0.*)

**Check before moving on.** "Why is the upper limit N − n needed?" (total minus N − 1 records gives the missing one)

**Assign.**

- **Easy:** Practice Q6; 4.4 check Q1.
- **Core:** Inference audit of your own table: 10–15 records, `stat()` with justified n, refused direct attack, working tracker, one concealment control. *Rubric (15): table and `stat()` (3), tracker (4), control (3), discussion (3), code runs (2).*
- **Stretch:** Practice Q8 (Deepa's fine), with both an individual and a general tracker.

**Use.** Notes 4.4 (Trackers, controls table), Figure 4.5 · Interactive: Inference lab: statistics that leak · Exam: Q6, Q8, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.5 Multilevel database and polyinstantiation

*25 min · Session 5 · Hard*

::: keyidea
A multilevel database labels **each element**, hides data above a user's clearance, and uses **polyinstantiation** so that refusing a write does not reveal a hidden value.
:::

**Open with.** One exam-paper row: code and date public (U), centre confidential (C), printing press secret (S). "How can one database show each person only what they are cleared for?"

**Board example.** Run `view()` and have the class predict the U line first: `('MCA154', None, None, '2027-01-10')`. U does not even learn MCA152 exists. Then the C clerk writes "Kathmandu Press": stored as a second, C-level version. S now sees two MCA154 records; trust the higher-level value, Bhaktapur Press. Show Figure 4.6.

**Ask the class.**

1. "U user asks 'How many papers?' Answer?" → **1**, though 2 exist. "2" reveals a C record (existence disclosure).
2. "What if the DBMS refuses the C clerk's write?" → **The clerk learns a secret value exists**. Links back to existence in 4.3.
3. "A secret user knows a confidential value is wrong. Why can't she fix it?" → **The *-property (no write down): the write could carry secret information down**. Confidentiality costs integrity here.

::: misconception
"Polyinstantiation is a bug." It is a chosen trade-off: a duplicate key is the price of not leaking existence. Sometimes it is used on purpose as a cover story.
:::

**Check before moving on.** "What is polyinstantiation, and why is it needed?" (one key, one version per level; refusing would disclose existence)

**Assign.**

- **Easy:** Practice Q5; 4.5 check Q1.
- **Core:** "Reading a multilevel table", then answer as U, C and S for MCA152's press and date. *Rubric (6): each user's answer right (1 each), reason given (1 each).*
- **Stretch:** Practice Q10 (element labels and the *-property).

**Use.** Notes 4.5, Figure 4.6, `view()` and polyinstantiation programs · Exam: Q5, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 4.6 Proposals for multilevel security

*35 min · Session 5 · Medium*

::: keyidea
Keep the trusted part small: **separate** the data (partitioning, encryption), make tampering **visible** (integrity lock), or **screen** every query through a trusted front end, commutative filter, distributed front end or view.
:::

**Open with.** "Ordinary DBMSs do not enforce element labels, and a fully trusted DBMS is costly. Can untrusted parts plus a small trusted part do it?"

**Board example.** Build the seven-row comparison table row by row (trusted part, strength, weakness). Draw Figures 4.7 and 4.8. Run the integrity lock program; ask "Which lines are rejected?" first → **label set to U** and **moved to MCA152**; unchanged is accepted.

**Ask the class.**

1. "An administrator changes Bhaktapur Press's label from S to U; the lock is untouched. What happens on a U query?" → **The filter recomputes the lock, finds a mismatch, rejects the element**. "He could recompute the lock" misses that it is a *keyed* hash.
2. "Why is a trusted front end less efficient than a commutative filter?" → **It fetches all levels, then discards; the filter rewrites the query**.
3. "DBMS files might be stolen: which design?" → **Encryption** (keys per level, position included). "Integrity lock" means they think it hides data.

::: misconception
"An integrity lock keeps the data secret." It is a seal on the envelope, not the envelope: anyone can read the value; only tampering is detected.
:::

**Check before moving on.** "One strength and one weakness of a trusted front end?" (works with any DBMS; fetches then discards)

**Assign.**

- **Easy:** 4.6 check Q2 (why the lock covers record and field).
- **Core:** Practice Q9. *Rubric (5): three-part element (1), keyed checksum by trusted filter (1), unforgeable/unique/concealed (2), keyed-hash link and limitation (1).*
- **Stretch:** Practice Q12 (health office case) as revision, choosing a design with reasons.

**Use.** Notes 4.6, Figures 4.7, 4.8, comparison table, "Choosing a design for the exam cell" · Exam: Q9, Q12.

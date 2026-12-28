# Unit 4: Database Security — Teacher Guide

## At a glance
**Hours:** 5 theory hours, taught as five 60-minute sessions. **Labs:** none of the ten course labs belongs to this unit. Labs 1-3 go with Unit 2, Labs 4-5 with Unit 3, and Labs 6-10 with Unit 5. If a practical slot falls in this unit's week, have students run the unit's `sqlite3` code (4.1, 4.2, 4.4) and the two interactive pages as an ungraded practice session. Everything uses the Python standard library only.

**Learning objectives**
1. List the database security requirements and give an example of each.
2. Trace a two-phase update through a failure. Explain redundancy, recovery, concurrency control and monitors.
3. Classify a disclosure as exact, bounds, negative result, existence or probable value.
4. Carry out direct, sum, count, mean and tracker attacks, and evaluate suppression and concealment.
5. Explain element-level labels and polyinstantiation.
6. Compare the seven proposals for multilevel security.

**Hardest ideas**
- A tracker uses only *allowed* queries. Students think a refused query means the secret is safe (4.4, Figure 4.5).
- The commit phase must *copy* shadow values. If it recalculates them, a repeated commit subtracts the order twice (4.2).
- Polyinstantiation: the DBMS keeps a *second* version of the record because refusing the write would itself leak something (4.5).

## Session plan

### Session 1 (60 min): The big picture and security requirements (4.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (ACID on restart, Bell-LaPadula, SUM by department) | Before you start |
| 5-10 | Hook: the college database in "The big picture". Ask: "The statistics office sees only totals. Can it learn one student's fine?" Leave the question open until session 3 | The big picture, Figure 4.1 |
| 10-25 | Mini-lecture: the seven requirements grouped by goal. Explain the pass-through problem with "average fine" | 4.1, Figure 4.2 |
| 25-35 | Run the `CHECK` and trigger program live. Ask the class to predict each output line first (score 95 is rejected, the audit table has one row) | 4.1 code |
| 35-45 | Pairs: "Matching problems to requirements" with the answers covered, then compare | 4.1 example |
| 45-52 | The "OS protects the files" misconception. Ask: "What can the OS not express?" | 4.1 misconception |
| 52-55 | Pairs: 4.1 check Q2 | 4.1 check |
| 55-60 | Exit ticket | |

### Session 2 (60 min): Reliability and integrity (4.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.1 check Q1 and Q3, and "name the requirement a fire breaks" | 4.1 check |
| 5-18 | Mini-lecture: the intent phase, commit flag and commit phase. Use the analogy "scratch paper, a sign on the door, copy, remove the sign" | 4.2, Figure 4.3 |
| 18-28 | Board: the paper order, steps 1-9, then the two failure cases | 4.2 example |
| 28-38 | Project `two-phase-update.html`. Load the Accounts order. Before each **Cut the power** at the two points in the notes' box, the class predicts stock and budget after **Recover**. Then tick the faulty-design option and repeat: stock goes wrong | interactive box |
| 38-45 | ConcepTest 1 | |
| 45-52 | Redundancy, recovery, locking and monitors. Run the transaction program and ask "Is the Library's shipment row still there?" before showing the output | 4.2 list and code |
| 52-55 | Students do "Your turn: the Library order" alone (answers below) | 4.2 try box |
| 55-60 | Exit ticket | |

Library order answers: T-stock = 17, cost Rs 14,000, T-budget Rs 2,000, reorder set (17 < 100). After recovery, stock is 17 and the budget is Rs 2,000. If the commit phase recalculated, stock would be 17 − 40 = −23.

### Session 3 (60 min): Sensitive data and the first inference attacks (4.3, 4.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.2 check Q1-Q3 | 4.2 check |
| 5-15 | Hook: the Sweeney ZIP, gender and birth date result (marked [verify] in the notes). The five reasons data is sensitive, and the three-way decision | 4.3, Figure 4.4 |
| 15-25 | The five kinds of disclosure. Run the binary search program. Before running it, ask "How many yes/no questions to find a salary under 1 lakh?" | 4.3 code |
| 25-32 | Pairs: "Classifying disclosures in the scholarship office" with the answers covered | 4.3 example |
| 32-40 | ConcepTest 2 | |
| 40-55 | Mini-lecture with live code: the hostel table, the direct attack, the count attack, the summary table, then the mean attack. Return to the session 1 question: "Yes, with ordinary SQL" | 4.4 sample database, direct and indirect attacks |
| 55-60 | Exit ticket | |

### Session 4 (60 min): Trackers and controls against inference (4.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.3 check Q1 and Q2, and "what did the mean attack reveal?" | 4.3 check, 4.4 |
| 5-17 | Mini-lecture: query-set-size restriction and why N − n matters. The individual tracker, q(C) = q(C1) − q(T) | 4.4 Trackers, Figure 4.5 |
| 17-27 | Project `inference-lab.html` and follow the notes' box: set n = 2, predict, run the three queries, then switch on rounding and predict again | interactive box |
| 27-35 | Board in pairs: "Finding a tracker for Hari's scholarship". Stop after step 2 and ask why that split fails | 4.4 example |
| 35-43 | In-class activity (below) | |
| 43-50 | Suppression vs concealment, the control table, and the rounding output (the tracker now gives 0) | 4.4 controls |
| 50-55 | ConcepTest 3 | |
| 55-60 | Exit ticket | |

### Session 5 (60 min): Multilevel databases and the proposals (4.5, 4.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 4.4 check Q1-Q3 | 4.4 check |
| 5-15 | The exam-paper row with U, C and S values. Run `view()` and have the class predict the U line first | 4.5, code |
| 15-23 | Polyinstantiation: what happens if the DBMS refuses the C clerk? Run the second program. Show the cover story idea | 4.5 Polyinstantiation, Figure 4.6 |
| 23-28 | Quick-fire: "Reading a multilevel table" | 4.5 example |
| 28-40 | Mini-lecture: the seven proposals. Build the comparison table on the board row by row. Run the integrity lock program and ask "Which lines are rejected?" before showing the output | 4.6, Figures 4.7, 4.8 |
| 40-47 | ConcepTest 4 | |
| 47-55 | Small groups: "Choosing a design for the exam cell". Cover the decision and let groups argue first | 4.6 example |
| 55-60 | Exit ticket. Read the Connections bridge aloud: firewalls and IDS come in Unit 5. Set Q12 (health office case) as revision | Connections, Practice questions |

## ConcepTests

**1. (4.2)** In the paper order, power fails after the commit flag is written and stock has been copied (57), but before the budget is copied. What does the DBMS do on restart?
- A. Discard the shadow values and repeat the intent phase
- B. **Repeat the commit phase by copying the shadow values again** (correct)
- C. Recompute stock − 50 and budget − 17,500, then write them
- D. Restore last night's backup

A: students do not see that the flag means the shadows are complete. C: they think "redo" means "recalculate", which sets stock to 7. D: "a backup alone protects integrity", which loses today's changes.

**2. (4.3)** A clerk asks for Bikash's fine. The DBMS answers: "Access denied: Bikash's disciplinary record is secret." What type of disclosure is this?
- A. Exact data
- B. Bounds
- C. **Existence** (correct)
- D. Nothing is disclosed, because the request was refused

A: confuses any fact about Bikash with the value itself. B: no limits on the fine are given. D: "if no value is shown, nothing is disclosed". The refusal message tells the clerk that Bikash *has* a disciplinary record. This is why polyinstantiation exists (4.5).

**3. (4.4)** N = 10 and the administrator sets n = 2. Which statement is true?
- A. Statistics are now safe, because no query about one student is answered
- B. A query whose set has 9 records is answered
- C. **Two allowed queries can be subtracted to give one student's value** (correct)
- D. Only COUNT queries can still leak; SUM and AVG are safe

A: the core misconception that trackers defeat. B: forgets the upper limit N − n = 8; total minus 9 records gives the tenth. D: the mean attack used AVG and the tracker used SUM.

**4. (4.6)** A database administrator changes the stored label of Bhaktapur Press from S to U. The integrity lock was not touched. What happens when a U user's query reaches this element?
- A. The U user sees the press, because the label now says U
- B. **The trusted filter recomputes the lock, finds a mismatch and rejects the element** (correct)
- C. The administrator could avoid this by recomputing the SHA-256 lock himself
- D. Nothing leaks, because the integrity lock encrypts the value

A: forgets that the label is inside the checksum. C: misses that the lock is a *keyed* hash and only the filter has the key. D: "an integrity lock keeps data secret". It only detects change.

## In-class activity
**Break it with a general tracker (pairs, 8 minutes, session 4).** Students use the hostel table and the notes' "Your turn: a general tracker for Januka's fine" (n = 2, T = hall = 'Annapurna').

1. **Think (2 min):** list the records in C OR T and C OR NOT T, and check both sizes are allowed (2 to 8).
2. **Pair (4 min):** find the four sums and compute q(C).
3. **Share (2 min):** one pair writes the working on the board. Then ask: "Would rounding to the nearest 500 stop this?"

**Expected output:** C OR T has 5 records, sum 500. C OR NOT T is the same set as NOT T (Januka is already in it): 6 records, sum 700. q(T) = 300 and q(NOT T) = 700. So q(C) = 500 + 700 − 300 − 700 = 200, which is Januka's fine. With rounding, the four answers become 500, 500, 500 and 500, so q(C) = 0, and the attack fails on this data.

## Exit ticket
- **Session 1:** Give one example each of physical, logical and element integrity. Why does a DBMS need its own authentication?
- **Session 2:** Why may the commit phase be repeated safely? Which tool stops two clerks selling the last seat?
- **Session 3:** Classify "9 out of 10 women in Everest hall get aid". How did the mean attack find Deepa's aid when both groups had 3 or more students?
- **Session 4:** Write the individual tracker formula and say why N − n is needed. Name one suppression and one concealment method.
- **Session 5:** What is polyinstantiation, and why is it needed? Give one strength and one weakness of a trusted front end.

## Common sticking points
- **"The tracker asks the forbidden question."** It never does. Draw Figure 4.5 as two circles: all women (4) and women outside Kanchenjunga (3). Shade the difference. The DBMS checks each query alone and never sees the difference.
- **Choosing C1.** Students pick a C1 that makes T too small, as in step 2 of the Hari example. Rule of thumb: choose as C1 the *larger* of the two conditions.
- **Copy vs recalculate.** Ask the class to imagine pressing "Pay" twice in a mobile wallet. Copying "balance := 7,500" twice is harmless. Doing "balance − 17,500" twice is not. The faulty-design option on the interactive page shows this.
- **Polyinstantiation feels like a bug.** It is a chosen trade-off: a duplicate key is the price of not leaking existence. Remind students that existence is one of the five disclosures in 4.3.
- **Write-down and integrity.** "The secret user knows the truth, so why can't she fix it?" Because a write from S to C could carry secret information down (Unit 3's *-property). The rule protects confidentiality and costs integrity.
- **Integrity lock vs encryption.** The lock is a seal on an envelope, not the envelope. Anyone can read the value; only tampering is detected.
- **Flag placement.** The notes point out that Pfleeger puts the flag at the end of the intent phase in one place and at the start of the commit phase in his example. Accept either in exams if the student calls it the point of no return.
- **[verify] marks.** The Sweeney figure and "trackers can almost always be found" are marked [verify]. Check them before you quote them as exam facts.

## Assignment idea
**Inference audit of your own table** (individual, 2 pages plus code; Python `sqlite3` only).
1. Build a table of 10-15 made-up records with two public columns and one sensitive number column (for example, club members with year, branch and a fine).
2. Write a `stat()` function with query-set-size restriction, as in 4.4. Choose n and justify it.
3. Show a direct attack being refused, then an individual tracker that still finds one person's value. Print every query, its query set size and its answer.
4. Add one concealment control (rounding or random perturbation) and show what the tracker gives now.
5. In half a page, state what precision was lost, and which control you would recommend for a public website.

| Criterion | Marks |
|---|---|
| Table and `stat()` correct; n justified, with the upper limit | 3 |
| Tracker attack correct, with sizes and answers shown | 4 |
| Control implemented and its effect shown | 3 |
| Security vs precision discussion uses the 4.4 control table | 3 |
| Code runs as submitted; output pasted from a real run | 2 |
| **Total** | **15** |

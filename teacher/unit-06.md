# Unit 6: Administered Security — Teacher Guide

## At a glance
**Hours:** 5 theory hours, taught as five 60-minute sessions. **Labs:** none of the ten course labs belongs to this unit. Use that week's practical hours to finish an earlier lab.

**Learning objectives**
1. List the contents of a security plan and explain the BCP and the incident response plan.
2. Calculate SLE, ALE and risk leverage, and decide whether a control is worth its cost.
3. Describe the purpose, audiences, contents and qualities of a security policy.
4. Choose physical controls for disasters, power, theft and interception.
5. Compare copyright, patents and trade secrets for programs and data.
6. Explain why information is hard to treat as property, and who owns an employee's software.
7. Evaluate a software failure in terms of warranty, liability and responsible disclosure.
8. Explain why computer crime needs its own laws and why it is hard to prosecute.

**Hardest ideas**
- ALE is a long-run average used to compare options. It does not predict this year's loss (6.2 misconception).
- Copyright protects expression, a patent protects the invention, and a trade secret ends once the secret is out. Students mix these three up (6.5 table).
- The author of a program is not always its owner (work for hire, 6.7).

## Session plan

### Session 1 (60 min): Security planning (6.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (vulnerability/threat/control, the five defenses, IDS vs firewall) | Before you start |
| 5-25 | Hook (the college that bought controls one at a time: what is missing?), then mini-lecture: the plan's seven parts and the review loop | 6.1, Figure 6.1, Figure 6.2 |
| 25-35 | ConcepTest 1: vote, discuss in pairs, vote again | |
| 35-45 | BCP vs incident response: go through the comparison table, then the BCP steps and the incident response stages | 6.1 "Two special plans" |
| 45-55 | Pairs: rework the "Turning one requirement into plan lines" example for a new requirement: "exam results must not leak before publication" | 6.1 example |
| 55-60 | Exit ticket | |

### Session 2 (60 min): Risk analysis (6.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.1 check questions 1-3 | 6.1 |
| 5-20 | Mini-lecture: the six steps, then the formulas. Write AV, EF, SLE, ARO and ALE on the board with their units | 6.2, Figure 6.3 |
| 20-30 | Work the cooperative example on the board, then show the Python output. Students check one row by hand | 6.2 example and code |
| 30-42 | **Interactive page `risk-ale-calculator.html`.** Project it. (a) Turn on Offline backup only. The class predicts the net benefit before you reveal it (Rs 295,000). (b) Add Laptop encryption: predict, then reveal. (c) Laptop off, Monitoring on: up or down? Down, to −Rs 67,500: backup already cut ransomware ALE to 50,000, so monitoring saves only 37,500 more for 400,000. | 6.2 interactive box |
| 42-50 | ConcepTest 2 | |
| 50-55 | "Your turn" (monitoring with no backup) done alone, answers compared with a neighbor | 6.2 try box |
| 55-60 | Exit ticket | |

### Session 3 (60 min): Policies and physical security (6.3, 6.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.2 check Q1 (SLE 200,000, once in four years) and two quick ALE sums | 6.2 |
| 5-18 | Mini-lecture: definition, the three audiences, the contents, the four qualities, the three levels | 6.3, Figure 6.4 |
| 18-28 | In-class activity part A (see below): fix the bad policy lines | 6.3 example |
| 28-43 | Mini-lecture: the 2015 Gorkha earthquake story, the four threat groups, backup types, hot and cold sites | 6.4, Figure 6.5 |
| 43-53 | Pairs: rework the Pokhara office example for a basement computer lab in Kathmandu | 6.4 example |
| 53-60 | Exit ticket | |

### Session 4 (60 min): Programs, data and the law (6.5, 6.6, 6.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.4 check questions 1-3 | 6.4 |
| 5-20 | Mini-lecture: copyright, patent and trade secret, built up row by row in the comparison table | 6.5 |
| 20-30 | ConcepTest 3 | |
| 30-40 | Information as an object (five properties). Criminal vs civil vs tort, using the "One leak, two kinds of case" example | 6.6 |
| 40-52 | Ownership: walk the three ownership cases through Figure 6.6, with the class voting on each branch | 6.7, Figure 6.6 |
| 52-60 | Exit ticket | |

### Session 5 (60 min): Software failures and computer crime (6.8, 6.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 6.7 check questions 1-3 | 6.7 |
| 5-18 | Mini-lecture: warranties, disclaimers, remedies, Therac-25; responsible disclosure | 6.8, Figure 6.7 |
| 18-28 | Small groups analyze the CrowdStrike example. Each group answers: "If you were the hospital's IT head, what would you put in the next contract?" | 6.8 example |
| 28-40 | Mini-lecture: why computer crime needs its own laws, why it is hard to prosecute, example laws, the theft vs computer crime table | 6.9 |
| 40-48 | ConcepTest 4 | |
| 48-55 | Board: the steps for preserving evidence. Link them to the incident response plan (6.1) and to hashes (Unit 2) | 6.9 example |
| 55-60 | Exit ticket. Set Q12 (hospital case study) as revision | Practice questions |

## ConcepTests

**1. (6.1)** The cooperative has had a nightly backup for two years. Nobody has ever restored from it. Which part of the security plan is weakest?
- A. Policy
- B. Recommended controls
- C. **Continuing attention** (correct)
- D. Timetable

A: students think any failure is a policy failure. B: they think the control itself is missing, but the backup exists. D: they confuse "when it is installed" with "how it is checked".

**2. (6.2)** A control costs Rs 50,000 a year and lowers ALE from Rs 120,000 to Rs 90,000. What is its risk leverage, and should the manager buy it on cost alone?
- A. 2.4, buy
- B. **0.6, do not buy** (correct)
- C. 1.8, buy
- D. −20,000, buy

A: divides ALE-before by cost. C: divides ALE-after by cost. D: computes the net benefit (−20,000) correctly but then reads a negative number as a saving.

**3. (6.5)** A rival studies your app (reverse engineering), learns its matching method, and writes completely new code that uses it. Which protection, if you held it, would let you stop them?
- A. Copyright
- B. Trade secret
- C. **Patent** (correct)
- D. Trademark

A: "copyright protects my idea". The rival copied no expression. B: reverse engineering is legal, and the secret is now gone. D: a trademark covers names and logos, not methods.

**4. (6.9)** Why is a chain of custody kept for a forensic disk image?
- A. To speed up recovery of the server
- B. To stop the attacker from returning
- C. **To show the court that the evidence was not changed after it was collected** (correct)
- D. Because the law forbids switching off a hacked server

A and B mix evidence handling with incident recovery. D turns the advice "do not switch off" into a legal rule.

## In-class activity
**Fix the policy (think-pair-share, 10 minutes, session 3).** Put these four draft lines on the board:
1. "Staff must use Chrome version 120 only."
2. "Passwords must be changed every day and be 30 characters long."
3. "Users must protect data appropriately."
4. "The firewall must block inbound port 3389."

**Think (2 min):** For each line, name the quality it fails (coverage, durability, realism or usefulness), or name its level (EISP, ISSP or SysSP).
**Pair (4 min):** Rewrite the line at the right level.
**Share (4 min):** Cold-call three pairs.

**Expected output:**
1. Fails durability. Rewrite as an ISSP line about "an approved, up-to-date browser".
2. Fails realism. People will write the passwords down.
3. Fails usefulness. It is too vague to follow: which data, and protected how?
4. Is acceptable as a SysSP line. It does not belong in the enterprise policy.

## Exit ticket
- **Session 1:** Name the seven parts of a security plan. Which plan tells staff how to keep working after a flood?
- **Session 2:** AV Rs 1,000,000, EF 0.5, ARO 0.1. Give the SLE and the ALE. Is a Rs 60,000 control that halves the ALE worth buying?
- **Session 3:** Why gas suppression and not water in a server room? Classify "USB drives are not allowed on office PCs" as EISP, ISSP or SysSP.
- **Session 4:** One difference between copyright and a patent. Who owns an app a salaried developer writes during office hours?
- **Session 5:** What is responsible disclosure? Give two reasons computer crime is hard to prosecute.

## Common sticking points
- **ARO below 1.** Students write "once in five years" as ARO 5. Ask: "How many times per year?" Then draw five years on a timeline with one incident, which gives 1/5 = 0.2.
- **ALE as a forecast.** Roll a die in class: "On a 6 we lose Rs 6,000." The average loss per roll is Rs 1,000, but no single roll loses Rs 1,000. ALE works the same way.
- **Policy vs procedure.** A policy says what and why; a procedure says how. Test: if the line names a product, a port or a menu, it is a procedure or a SysSP line, not an enterprise policy.
- **Idea vs expression.** Two students write a bubble sort without seeing each other's code. Both own their copyright, and neither copied the other. Only a patent could block the second one, and bubble sort, being an algorithm, is not patentable.
- **"I wrote it, so I own it."** A reporter's name is on the article, but the newspaper owns it.
- **[verify] marks.** The notes flag Nepal statute dates and terms, the UCITA states and the Delta lawsuit as [verify]. Check them before you quote them as exam facts.

## Assignment idea
**A mini security plan for a real small organization** (a cyber café, a clinic or a cooperative near the student's home; 2-3 pages; groups of two).
1. List three assets and three threats, with estimated AV, EF and ARO, and the ALE for each.
2. Propose two controls, with yearly cost, ALE after, net benefit and risk leverage. The ALE code from 6.2 or the calculator page may be used to check the numbers.
3. Write three policy lines, one at each level (EISP, ISSP, SysSP).
4. Give two physical controls and the backup arrangement.
5. Name who is accountable for each control, give a timetable, and set a review date.

| Criterion | Marks |
|---|---|
| Risk figures correct and assumptions stated | 4 |
| Control choice justified with net benefit and leverage | 3 |
| Policy lines at the right level and with the four qualities | 3 |
| Physical controls and backup fit the site | 2 |
| Accountability, timetable and review present | 2 |
| Clear, plain writing | 1 |
| **Total** | **15** |

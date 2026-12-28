# Unit 7: Legal and Ethical Issues — Teacher Guide

## At a glance
**Hours:** 4 theory hours, taught as 4 sessions of 60 minutes. Use the weekly tutorial hour for practice questions (see the end of the session plan).

**Learning objectives** (from the notes):
1. State the data-protection rules in Nepal's ETA 2063 and Privacy Act 2075, and the GDPR principles.
2. Explain why data-protection law exists and how it limits collecting, using and keeping data.
3. Calculate a GDPR maximum fine and a 72-hour notification deadline.
4. Tell law apart from ethics, and define the ten syllabus issues with an example of each.
5. Analyze a case with consequence-based and rule-based reasoning.
6. Evaluate an IT decision and recommend an action that is both legal and ethical.

**Hardest ideas for students:**
- "Whichever is higher" in the GDPR fine. Students take 4% and stop, so small companies seem to get small fines.
- GDPR follows the *people* whose data is used, not where the server sits.
- Legal is not the same as ethical. The consequence scores are opinions, so a small change can flip the answer.

## Session plan

### Session 1 (60 min): Why data needs its own law; the Constitution and the ETA
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 3 "Before you start" check questions (C-I-A, sensitive data, trade secret) | Before you start |
| 5-10 | Hook: read the photo-app story and the Foodmandu case aloud. Ask: "Legal? Right?" Collect a few answers and leave them unresolved | The big picture, 7.1 opening |
| 10-25 | Mini-lecture: personal data, data subject, data controller; why copyright and computer-crime law leave a gap; the layers of law | 7.1 definitions, "Why data needs its own law", Figures 7.1 and 7.2 |
| 25-35 | ConcepTest 3 (GDPR and the Nepali server) as a preview of the "the law follows the people" idea: vote, pair, re-vote | |
| 35-50 | Mini-lecture: Constitution Articles 27 and 28 (privacy and information pull in opposite directions); the ETA's two jobs; walk through the offences table | 7.1 "Constitution", "Electronic Transactions Act" |
| 50-55 | Pairs: match three short scenarios to an ETA section (copying a former employer's source code: s. 44; logging in with a colleague's password: s. 45; a bank clerk who leaks statements: s. 48) | ETA offences table |
| 55-60 | Exit ticket (Q1 below) | |

### Session 2 (60 min): Privacy Act 2075, GDPR, data minimization, fines and deadlines
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the ETA's two jobs; what does s. 48 cover; which article gives the right to privacy? | 7.1 |
| 5-20 | Mini-lecture: Privacy Act duties (consent, purpose, security, no disclosure, surveillance, remedies); GDPR's seven principles using the college-example table | 7.1 "Privacy Act", "GDPR" |
| 20-28 | Project Figure 7.3. Point to each stage and have the class name the principle that guards it before you reveal it | Figure 7.3 |
| 28-36 | Run the data-minimization program. Before each `print`, ask the class to predict the output, then ask: "Why is religion collected at all?" | "Data minimization in code" |
| 36-46 | Work the SajiloPay example on the board: the deadline first, then the €2 million vs €20 million trap, then the "giant" case | Example "A Nepali company under GDPR" |
| 46-55 | ConcepTests 1 and 2 (fine, deadline) | |
| 55-60 | Students start "Your turn: the lower tier" and finish it as homework. Check answer: €18 million; Saturday 25 April 2026, 09:00 | |

### Session 3 (60 min): Law versus ethics; the ten ethical issues
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the 7.1 "Check yourself" questions | 7.1 check |
| 5-10 | Hook: the keylogger dilemma that opens 7.2. Quick hands-up vote: install it or not? Keep the result for Session 4 | 7.2 opening |
| 10-22 | Mini-lecture: what ethics is and what a code of ethics is; Figure 7.4; the law-vs-ethics table | 7.2 "Law and ethics are not the same", Figure 7.4 |
| 22-30 | Think-pair-share: each pair invents one "legal but unethical" IT example from Nepal. Share three | |
| 30-45 | Mini-lecture: the ten issues in four groups. Spend time only on privacy, access rights, access costs, liability and data gathering. For patents, copyright and trade secrets, point back to Unit 6 (6.5) and ask only the ethical question | "The ten ethical issues", four-group table, Figure 7.1 |
| 45-55 | Board sort: read 8 one-line scenarios (take some from the 7.2 check, Q3) and have students call out the issue and group | 7.2 check Q3 |
| 55-60 | Exit ticket (Q2 below) | |

### Session 4 (60 min): Ethical reasoning and case analysis
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the four groups; is piracy only a legal problem? (7.2 check Q2) | 7.2 |
| 5-17 | Mini-lecture: consequence-based and rule-based reasoning; Pfleeger's 2x2 table; strengths and weaknesses | "Two ways to reason" |
| 17-27 | Figure 7.5, then the keystroke-logging case. Compare the Session 3 vote with the analysis | Figure 7.5, keystroke example |
| 27-37 | **Interactive page `ethics-scorecard.html`.** Project it with the **Lab monitoring** case and ask the class to predict the winner. Then open **Quiet fix**. Ask the class to predict which option the consequence total picks (D, +2) and whether the rule check agrees (no, it picks E). Change the customers' score for D from -2 to -5 and predict again (D falls to -1, so both now pick E) | Interactive box after the keystroke example; "Your turn: the quiet fix" |
| 37-45 | ConcepTest 4 (the curious student), then show the worked case | "A qualitative case" |
| 45-55 | In-class activity (below), or set it as the tutorial task if time is short | |
| 55-60 | ACM Code in one slide; exit ticket | "Codes of ethics" |

**Labs and tutorial.** None of the ten course labs belongs to this unit. Labs 1 to 10 cover ciphers, RSA, authentication, flaw-finding tools, Nmap, Wireshark, firewalls, PHP e-mail and IDS, all from earlier units. Use this unit as a short legal briefing (about 10 minutes) before **Lab 6 (Nmap)** and **Lab 7 (Wireshark)**. Scanning or sniffing a network you do not own or have no permission for can be unauthorized access under ETA s. 45. Capturing classmates' traffic raises personal privacy and data gathering. Labs scan only the lab subnet or `scanme.nmap.org`, and any flaw found is reported the way responsible disclosure requires. Use the tutorial hour for practice Q5, Q7 and Q12.

## ConcepTests

**1. A company with €400 million worldwide turnover commits a serious GDPR breach. What is the maximum fine?**
- A. €16 million. *Misconception: takes 4% and ignores "whichever is higher".*
- B. **€20 million (correct).** 4% = €16 million, which is less than €20 million.
- C. €8 million. *Uses the lower tier (2%) for a serious breach.*
- D. €36 million. *Adds the two amounts instead of taking the higher one.*

**2. An attack happened on Thursday at 10:00. The security team became aware of it on Friday at 16:30. By when must the controller notify the authority?**
- A. Sunday 10:00. *Counts from when the breach happened, not from awareness.*
- B. **Monday 16:30 (correct).** 72 hours from awareness; weekends count.
- C. Wednesday 16:30. *Counts only working days.*
- D. Monday 10:00. *Mixes the awareness day with the attack time.*

**3. A Kathmandu company keeps all its servers in Nepal. It sells a language-learning app to people living in Germany. Does GDPR apply?**
- A. No, because the data is stored in Nepal. *Thinks law follows the server.*
- B. Only if the company opens an office in the EU. *Thinks the law only binds firms based in the EU.*
- C. **Yes, because it offers services to people in the EU (correct).**
- D. Only for users who are EU citizens. *Confuses being in the EU with citizenship. GDPR protects people in the EU.*

**4. Bikash changed `?roll=17` to `?roll=18`, downloaded all 400 results "to prove the bug", then reported it. Which statement is best?**
- A. Ethical, because he reported it to the college. *Good intent excuses the method.*
- B. Unethical only because it is illegal under the ETA. *Treats ethics as the same thing as law.*
- C. Acceptable, because the page needed no password. *Being able to reach data is not the same as having the right to it.*
- D. **Unethical, because he took far more access than he needed to show the flaw (correct).**

## In-class activity
**Case analysis in threes: attendance by face recognition** (20 minutes, using Figure 7.5).

The college plans to put cameras with face recognition in every classroom to take attendance automatically. A vendor offers it free if it may keep the face images "to improve its product".

1. Form groups of three. Each student takes one role: college, students, or vendor.
2. Together, fill in the six steps of Figure 7.5. Score each option from -5 to +5 for each stakeholder, and use rules R1 to R4 from the keystroke example.
3. Use at least three options. For example: accept the offer; buy the system with no vendor access and a deletion period; keep manual attendance.
4. Answer: Do the two methods agree? Which law or principle from 7.1 applies? Faces are personal data; think about consent, purpose limitation and storage limitation.

**Expected output:** a table like the one under the keystroke example, with options, three stakeholder scores, a total and the rules broken, plus a two-sentence decision. Strong groups see that the vendor reusing faces breaks purpose limitation and consent. They usually choose the paid system with a short retention period, or manual attendance. Ask one group whose methods disagreed to defend its choice.

## Exit ticket
1. A college form for library cards asks for religion. Name the principle this breaks and say what the college should do. *(Data minimization or purpose limitation; remove the field and delete the values it already holds.)*
2. Give one example of an action that is legal but unethical, and say which of the ten issues it raises.

## Common sticking points
- **The fine as a cap.** Students treat €20 million as a fixed fine. Draw it as a floor under the cap: the cap is the bigger of two numbers, and a court may still fine much less. Ask: "For which turnover are the two numbers equal?" (€500 million.)
- **Server location.** Compare it with a Nepali shop selling by post to Germany: German consumer law still protects the buyer.
- **"I agreed, so anything goes."** Consent is for one stated purpose. Use the photo-app hook: agreeing to share contacts for "finding friends" is not agreeing to sell them.
- **Ethics as opinion only.** Students say "everyone has their own ethics, so any answer is fine". Mark the method, not the verdict: stakeholders named, both methods used, and the choice justified where they disagree. This is how Q12 is marked.
- **Numbers seem objective.** Repeat the -2 to -5 change in the scorecard. The scores only make assumptions visible.
- **Repeating Unit 6.** Patents, copyright and trade secrets were taught in 6.5. Here, ask only the fairness question, or the hour runs out.
- **Exact Nepali penalties.** Many rupee figures and section numbers are marked [verify] in the notes. Check them against the current Acts before you set exam questions on exact amounts. Mark students on the concepts, not on memorized figures.

## Assignment idea
**Privacy audit of one app** (individual, about 2 pages). Each student picks one app popular in Nepal: a wallet, ride-hailing or food-delivery app. Using its privacy policy and the permissions it asks for, answer:
1. What personal data does it gather? Is any of it sensitive?
2. Check the app against the seven GDPR principles and the Privacy Act's consent, purpose and no-disclosure duties. Name one place where it gathers more than it needs.
3. Analyze one ethical issue the app raises with Figure 7.5, using both methods, and recommend one change.

| Criterion | Marks |
|---|---|
| Accurate list of data and permissions, with sensitive data identified | 3 |
| Principles and Nepali duties applied correctly, with one clear over-collection | 3 |
| Case analysis: stakeholders, options, both methods, justified decision | 3 |
| Clear writing in the student's own words | 1 |
| **Total** | **10** |

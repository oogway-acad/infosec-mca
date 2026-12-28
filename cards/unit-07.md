# Unit 7: Legal and Ethical Issues — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 7.1a Data law in Nepal: Constitution and ETA | 60 min | Medium | why copyright and crime law leave a gap | Match scenarios to ETA sections |
| 7.1b Privacy Act and GDPR principles | 30 min | Medium | "I agreed, so anything goes" | Privacy audit of one app |
| 7.1c GDPR fines and the 72-hour deadline | 30 min | Medium | "whichever is higher"; server location | Lower-tier fine and deadline |
| 7.2a Law vs ethics | 25 min | Easy | "if it is legal, it is ethical" | Legal-but-unethical examples |
| 7.2b The ten ethical issues | 35 min | Medium | repeating Unit 6 instead of the fairness question | Sort scenarios into issues and groups |
| 7.2c Ethical reasoning and case analysis | 40 min | Hard | trusting the scores because they are numbers | Face-recognition case with Figure 7.5 |
| 7.2d Responsible disclosure and codes of ethics | 20 min | Medium | good intent excuses the method | Rewrite Bikash's choice as option (a) |

**Needs from before:** Unit 1 (C-I-A), Unit 3 (access control), Unit 4 (4.3 sensitive data, 4.4 inference), Unit 6 (6.5 to 6.9: copyright, patents, trade secrets, employee rights, software failures, computer crime). **Sets up:** nothing later; this unit closes the course. Use it as a legal briefing before Labs 6 and 7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1a Data law in Nepal: Constitution and ETA

*60 min · Session 1 · Medium*

::: keyidea
Personal data is about *you*, even on someone else's server. Copyright and computer-crime law do not protect it from the company that holds it, so data needs its own law.
:::

**Open with.** Read the photo-app story (contacts taken, then loan-offer calls) and the Foodmandu case: user data reported stolen and offered for sale in 2020 [verify]. Ask: "Legal? Right?" Leave the answers open.

**Board example.** Draw Figure 7.2: Constitution → ETA 2063, Privacy Act 2075, Right to Information Act 2064 → regulations → duties. Article 28 makes privacy a fundamental right [verify]; Article 27 gives the right to public information. They pull in opposite directions. Then the ETA's two jobs: (1) legal value for e-records and digital signatures, Controller of Certification; (2) offences, roughly ss. 44 to 59 [verify]. List s. 44 source code, s. 45 unauthorized access, s. 46 damage, s. 47 illegal material, s. 48 confidentiality, s. 52 fraud.

**Ask the class.**

1. "A hacker steals a shop's customer list. The shop kept it unencrypted for ten years. Which law punishes the *shop*?" → **Not crime law: data-protection law**. Crime law punishes only the attacker.
2. "Which ETA section comes closest to data protection?" → **s. 48, breach of confidentiality**: it binds people who handle records. "s. 45" means they mix outsiders with record handlers.
3. "Does copyright protect your phone number?" → **No**: it protects expression, not facts.

::: misconception
"Data law is just computer-crime law." Ask *who* each law binds: crime law binds the attacker; data law binds the organization that collected, kept or sold the data.
:::

**In-class activity (5 min, pairs).** Match: copying a former employer's source code; logging in with a colleague's password; a bank clerk leaking statements. (*s. 44, s. 45, s. 48*)

**Check before moving on.** "Name the ETA's two jobs." (Trust in e-records and signatures; punishing computer offences.)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Practice Q7 (ETA provisions). *Rubric (5): purpose (1), Controller of Certification (1), three offences explained (2), s. 48 and the gap the Privacy Act fills (1).*
- **Stretch:** First part of Q11: explain why data-protection law is needed, in your own words.

**Use.** Notes 7.1, Figures 7.1 and 7.2, ETA offences table · Lab: 10-minute ETA s. 45 briefing before Lab 6 (Nmap) and Lab 7 (Wireshark) · Exam: Q1, Q7, Q11. Penalty figures are [verify]: mark concepts, not amounts.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1b Privacy Act and GDPR principles

*30 min · Session 2 · Medium*

::: keyidea
Collect with consent, for a stated purpose, only what is needed; protect it; keep it only as long as needed; be able to prove it. The Privacy Act 2075 and GDPR's seven principles say the same thing.
:::

**Open with.** Retrieval: "Name the ETA's two jobs. What does s. 48 cover? Which article gives the right to privacy?" Then: the ETA has no rule on consent or on how long data may be kept. That gap is what the Privacy Act partly fills.

**Board example.** Privacy Act duties in five words: consent and purpose, security, no disclosure, surveillance (CCTV notice), remedies (up to 3 years, Rs 30,000 or both [verify]). Then project Figure 7.3 (collect → use → store → share → delete); the class names the principle guarding each stage before you reveal it. Run the data-minimization program live. Before each `print`, ask for the output: `{'roll': 'MCA-17', 'marks': 54}`, then `{'name': 'Sita Rai', 'roll': 'MCA-17'}`, `980*****17`, and `Refused` for `sell_to_advertiser`. Ask: "Why is religion collected at all?"

**Ask the class.**

1. "A college library-card form asks for religion. Which principle?" → **Data minimization (and purpose limitation)**; remove the field and delete stored values. Naming only "consent" means they think consent fixes over-collection.
2. "Exam phone numbers given to a coaching centre?" → **Purpose limitation**.
3. "Users clicked 'I agree' for finding friends. May we sell their contacts?" → **No**: consent covers one stated purpose.

::: misconception
"I agreed, so anything goes." Use the photo-app hook: sharing contacts for "finding friends" is not agreeing to their sale. Write *consent = one purpose* on the board.
:::

**Check before moving on.** "Which stage of Figure 7.3 does storage limitation guard?" (Delete.)

**Assign.**

- **Easy:** Practice Q2 (four GDPR principles).
- **Core:** *Privacy audit of one app* (wallet, ride-hailing or food delivery): data and permissions, check against the seven principles and the Privacy Act duties, one over-collection, one ethical issue analyzed with Figure 7.5. *Rubric (10): data and sensitive items (3), principles applied with one over-collection (3), case analysis (3), own words (1).*
- **Stretch:** Practice Q11 (Privacy Act vs GDPR, evaluate Nepal's laws).

**Use.** Notes 7.1 Privacy Act and GDPR, Figure 7.3, college-example table, data-minimization program · Exam: Q2, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.1c GDPR fines and the 72-hour deadline

*30 min · Session 2 · Medium*

::: keyidea
GDPR follows the *people*, not the server. Report a breach within **72 hours of becoming aware**, weekends included. The cap is **€20 million or 4% of worldwide turnover, whichever is higher** (lower tier: €10 million or 2%).
:::

**Open with.** "A Kathmandu company keeps all its servers in Nepal and sells an app to people in Germany. Does GDPR apply?" Vote, pair, re-vote (ConcepTest 3: **yes**, it serves people in the EU).

**Board example.** SajiloPay, turnover €50 million, aware Friday 6 March 2026, 16:30. Deadline first: + 72 hours = **Monday 9 March, 16:30**. Then the trap: 4% = €2 million, but "whichever is higher" makes the cap **€20 million**. Then the giant: €3,000 million turnover → 4% = €120 million, so the cap is €120 million. Show the `timedelta(hours=72)` check printing Monday 09 March 2026 16:30.

**Ask the class.**

1. "Turnover €400 million, serious breach. Maximum fine?" → **€20 million**. €16 million = took 4% and stopped; €8 million = used the lower tier; €36 million = added both.
2. "Attack Thursday 10:00; team aware Friday 16:30. Deadline?" → **Monday 16:30**. Sunday 10:00 = counted from the attack; Wednesday = counted working days only.
3. "Only for EU citizens?" → **No: people in the EU**. They confuse location with citizenship.

::: misconception
"The fine is €20 million." It is a cap, the bigger of two numbers, and a court may fine much less. Ask: "At which turnover are the two numbers equal?" (€500 million.)
:::

**Check before moving on.** "Turnover €1,000 million, serious breach?" (4% = €40 million, higher than €20 million, so €40 million.)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** *Your turn: the lower tier*: BPO, €900 million turnover, lesser breach, aware Wednesday 22 April 2026, 09:00. Give the fine and the deadline with the day. (*€18 million; Saturday 25 April 2026, 09:00*) *Rubric (4): percentage right (1), "whichever is higher" applied (1), deadline time (1), day named (1).*
- **Stretch:** Explain why a Nepali payroll firm working for a German client must follow GDPR in practice, using the word *processor*.

**Use.** Notes 7.1 GDPR, SajiloPay example, "Your turn: the lower tier", comparison table · Exam: Q5, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2a Law vs ethics

*25 min · Session 3 · Easy*

::: keyidea
Law tells you what you **must** do or face punishment; ethics tells you what you **should** do. Something can be legal but unethical, or illegal but defended as ethical.
:::

**Open with.** The keylogger dilemma: you are the lab administrator and could record every key typed on lab PCs. No Nepali law clearly forbids it on college machines [verify]. Hands-up vote: install it or not? Write the result in a corner of the board; you need it in 7.2c.

**Board example.** Draw Figure 7.4 as three boxes: legal and ethical (announced lab logging); legal, not ethical (selling contacts via fine print); illegal, defended as ethical (whistle-blower leak). Under it, the law-vs-ethics table: source, who interprets, applies to, enforced by, speed of change, same everywhere. Define ethics, ethical issue and code of ethics (ACM Code, 2018).

**Ask the class.**

1. "Who enforces ethics?" → **Conscience, reputation, professional bodies**. "The police" means they still merge the two.
2. "Which changes faster with new technology, law or ethics?" → **Ethics**; law is slow and lags behind technology.
3. "An app sells contact lists; consent was hidden in long terms. Legal? Ethical?" → **Possibly legal, not ethical**.

::: misconception
"If it is legal, it is ethical." Law is slow and differs by country; many harmful data practices were legal when they began. Ask for one practice that is legal today but that they would not want done to their own family.
:::

**In-class activity (8 min, think-pair-share).** Each pair invents one "legal but unethical" IT example from Nepal. Share three.

**Check before moving on.** "Give one example of an action that is legal but unethical, and say which of the ten issues it raises." (Exit ticket; checked after 7.2b.)

**Assign.**

- **Easy:** Practice Q3 (law vs ethics in two points).
- **Core:** 7.2 check question 1: one legal-but-unethical action and one illegal action some defend as ethical, each with a reason. *Rubric (4): each example fits its category (1 each), reason given (1 each).*
- **Stretch:** Using the table, explain why a code of ethics matters even though it is not law (employers and courts may look to it when judging care).

**Use.** Notes 7.2 opening, Figure 7.4, law-vs-ethics table, Codes of ethics · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2b The ten ethical issues

*35 min · Session 3 · Medium*

::: keyidea
Ten issues, four groups: **people's data** (privacy, data gathering), **access** (access rights, access costs), **harm** (harmful actions, liability), **property** (patents, copyright, trade secrets, piracy). One question for all: *who could be harmed, and what is fair to them?*
:::

**Open with.** Point to the "Ethical issues" branch of Figure 7.1. Say: patents, copyright and trade secrets were taught in 6.5; today we ask only the fairness question.

**Board example.** The four-group table, one example each from the notes: warden posts a medical certificate in WhatsApp (privacy); torch app asks for contacts and location (data gathering); bank officer looks up a celebrity's balance (access rights); scholarship form only in an app (access costs); untested code on a hospital system (harmful action); billing bug double-charges loans (liability); one licence on 30 lab PCs (piracy). Spend the time on privacy, access rights, access costs, liability and data gathering.

**Ask the class.**

1. "A government exam form available only online?" → **Access costs (digital divide)**.
2. "A fitness app sells users' location history?" → **Data gathering and personal privacy**. Only "privacy" is fine; push for data gathering, since combined data reveals more (Unit 4 inference).
3. "The licence says *no warranty*. Is the vendor off the hook?" → **Legally perhaps limited; morally no**. "Yes" means they think legal and moral liability are one.

::: misconception
"Piracy is only a legal problem." It breaks copyright and the Copyright Act 2059, but it also takes developers' work without paying (Nepali developers too), and cracked software often carries malware.
:::

**In-class activity (10 min, board sort).** Read 8 one-line scenarios (some from 7.2 check question 3); students call out the issue and the group.

**Check before moving on.** "A payroll bug underpays staff: which issue?" (Liability; a harmful action too if the bug is ignored.)

**Assign.**

- **Easy:** Practice Q4 (piracy, two forms).
- **Core:** Practice Q10 (access rights, access costs, liability, one Nepali example each). *Rubric (5): about 1.5 per issue (definition, ethical question, example), 0.5 expression.*
- **Stretch:** Practice Q9: privacy and data gathering, and why combining data makes it worse.

**Use.** Notes 7.2 "The ten ethical issues", Figure 7.1, four-group table · Exam: Q4, Q9, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2c Ethical reasoning and case analysis

*40 min · Session 4 · Hard*

::: keyidea
**Consequence-based** reasoning asks *what will happen?*; **rule-based** asks *what is my duty?* Use both. If they agree, decide; if they disagree, justify which you trust here. The scores are opinions that make assumptions visible.
:::

**Open with.** Recall the Session 3 keylogger vote. "Today we analyze it properly, and see whether your vote survives."

**Board example.** Pfleeger's 2×2: egoism, utilitarianism, individual rules, universal rules (Kant). Then Figure 7.5's six steps on the keylogger case. Scores (college, students, IT staff): A secret keylogger +4 −5 −2 = **−3**, breaks R1, R2, R3; B announced web logging +3 −1 +1 = **+3**, breaks none; C do nothing −3 +1 0 = **−2**, breaks R4. Both methods choose **B**: websites only, 30 days, two viewers.

**Ask the class.**

1. (Scorecard, **Quiet fix**) "D: +3, −2, +1. E: −2, +3, −1. Which does the consequence total pick?" → **D (+2 vs 0)**. "Does the rule check agree?" → **No, it picks E** (D breaks R2 and R4).
2. "Change customers' score for D from −2 to −5." → **D falls to −1, so both pick E**. Surprise here shows they trusted the numbers.
3. "Which weakness belongs to consequence-based reasoning?" → **Outcomes are hard to predict and can sacrifice a minority**. "Rules conflict" is the rule-based weakness.

::: misconception
"The numbers make it objective." Repeat the −2 to −5 change live; one score flips the answer. Mark the method, not the verdict: stakeholders named, both methods used, choice justified.
:::

**In-class activity (20 min, case analysis in threes; tutorial hour if short of time).** Face-recognition attendance, free if the vendor keeps the faces. Roles: college, students, vendor. Fill Figure 7.5 with three options and R1 to R4. Strong groups see that vendor reuse breaks purpose limitation and consent.

**Check before moving on.** "When the two methods disagree, what must you do?" (Explain which you trust more in this case, and why.)

**Assign.**

- **Easy:** *Your turn: the quiet fix*, parts 1 to 3.
- **Core:** Practice Q12 (hospital records for Rs 5 lakh). *Rubric (10): issues (2), stakeholders and three options (1), consequences (2), rules (2), law and re-identification (2), recommendation (1).*
- **Stretch:** Practice Q8 (compare both methods with Pfleeger's four cells).

**Use.** Notes 7.2 "Two ways to reason", Figure 7.5, keystroke example and table · Interactive: Ethics scorecard: consequences and rules · Exam: Q8, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 7.2d Responsible disclosure and codes of ethics

*20 min · Session 4 · Medium*

::: keyidea
**Responsible disclosure**: report a flaw privately to its owner, with the **least access needed** to show it, and give them time to fix it. Good intent does not excuse taking more.
:::

**Open with.** Bikash changes `?roll=17` to `?roll=18` and sees another student's marks. He downloads all 400 results "to prove the bug", then emails the college. "Hero or offender?"

**Board example.** The qualitative case, no numbers. Issues: access rights, privacy (400 students' marks), harmful actions. Options: (a) report after one test; (b) download all, then report; (c) say nothing; (d) share the trick. Consequences: (b) leaves 400 records on his laptop; (c) leaves the flaw open; (d) wide harm. Rules forbid (b) and (d); (c) fails the duty to report. Unauthorized access is an offence under ETA s. 45 [verify], whatever the motive. Decide **(a)**. Close with the ACM Code (2018): avoid harm, be honest, be fair, respect privacy, honor confidentiality.

**Ask the class.**

1. (ConcepTest 4) "Which is best? A: ethical, he reported it. B: unethical only because illegal. C: fine, no password needed. D: unethical, he took far more access than needed." → **D**. A = intent excuses method; B = ethics equals law; C = reaching data equals a right to it.
2. "Is a code of ethics law?" → **No**, but employers and courts may use it to judge whether you acted with care.

::: misconception
"The page had no password, so it was open to me." Being able to reach data is not the same as having the right to it. Ask: "Would one test have proved the bug?" Yes, so the other 399 were extra.
:::

**Check before moving on.** "What three things make disclosure responsible?" (Privately to the owner; least access needed; time to fix before telling others.)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Rewrite Bikash's email as option (a): what he tested, what he did not download, and what he asks the college to do. *Rubric (4): one test only (1), private to the owner (1), no data kept (1), time to fix offered (1).*
- **Stretch:** Lab-ethics note: why Labs 6 and 7 may scan or sniff only the lab subnet or `scanme.nmap.org`, naming the issue and the ETA section involved.

**Use.** Notes 7.2 "A qualitative case", "Codes of ethics" · Lab: briefing before Lab 6 (Nmap) and Lab 7 (Wireshark) · Exam: Q6, Q12.

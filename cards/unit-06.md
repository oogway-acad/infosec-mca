# Unit 6: Administered Security — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 6.1 Security planning | 60 min | Easy | thinking the plan is the list of products bought | Plan lines for one requirement |
| 6.2 Risk analysis | 60 min | Hard | ARO below 1; reading ALE as this year's loss | Compare two controls with ALE and leverage |
| 6.3 Security policies | 25 min | Medium | policy vs procedure; naming products | Fix four bad policy lines |
| 6.4 Physical security | 35 min | Easy | "deleting erases the data" | Physical controls for a basement lab |
| 6.5 Copyright, patents, trade secrets | 30 min | Medium | "copyright protects my idea" | Choose a protection for each part of an app |
| 6.6–6.7 Information, law and ownership | 30 min | Medium | "I wrote it, so I own it" | Walk three ownership cases |
| 6.8 Software failures | 25 min | Medium | "the vendor must pay for everything" | Contract terms after the CrowdStrike outage |
| 6.9 Computer crime | 35 min | Medium | evidence handling vs recovery | Evidence steps after a break-in |

**Needs from before:** Unit 1 (assets, vulnerabilities, threats, controls, the five methods of defense), Unit 3 (security policy in a trusted OS), Unit 5 (firewalls and IDS), Unit 2 (hashes, digital signatures). **Sets up:** Unit 7 (data-protection laws and ethics), which points back here for copyright, patents and trade secrets.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.1 Security planning

*60 min · Session 1 · Easy*

::: keyidea
A security plan states **policy, current state, requirements, recommended controls, accountability, timetable and continuing attention**. A cycle; it needs management's commitment.
:::

**Open with.** A college buys a firewall, antivirus, CCTV, each after a scare. Two years on, nobody knows who owns what, what is unprotected, or what to do about ransomware. "What is missing?"

**Board example.** Figure 6.2 with the dotted review arrow back to "Current state". Requirement "restore member records within one working day": now one server, backup on its second disk; control a weekly offline backup at the branch and a monthly restore test; IT officer runs it, manager signs the test report; in place in 30 days; reviewed every six months.

**Ask the class.**

1. "A nightly backup has run two years; nobody ever restored from it. Weakest part?" → **continuing attention**. "Policy" blames policy for everything; "controls" missed that the backup exists; "timetable" confuses *when installed* with *how checked*.
2. "Why state requirements apart from controls?" → **needs, not products; apart, controls can be picked, replaced, checked**.
3. "Fire destroys a bank branch. Which plan keeps customers served?" → **business continuity plan**. "Incident response" mixes them; show the table.

::: misconception
"The plan is the list of products we bought." Products fill one of seven boxes. Who notices when the product stops working? Without accountability and review, nobody.
:::

**Check before moving on.** "Seven parts of a plan? Which plan keeps staff working after a flood?" (policy, current state, requirements, recommended controls, accountability, timetable, continuing attention; the BCP)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** Pairs rework the plan-lines example for "exam results must not leak before publication". *Rubric: requirement as a need (1), control meeting it (1), named owner (1), timetable and review date (1).*
- **Stretch:** Three BCP steps and three incident-response stages for the college, a line each.

**Use.** Notes 6.1, Figure 6.2, BCP vs incident response table · Exam: Q1, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.2 Risk analysis

*60 min · Session 2 · Hard (the only calculation in the unit)*

::: keyidea
**SLE = AV × EF, ALE = SLE × ARO** puts each risk in rupees per year. Buy a control when its ALE reduction is larger than its cost: **risk leverage above 1**.
:::

**Open with.** The cooperative's manager has Rs 100,000 for security. A vendor sells monitoring for Rs 400,000. "Security is important" is not an answer. The manager needs a number to compare with cost.

**Board example.** Write AV, EF, SLE, ARO, ALE with their units. Cooperative: ransomware SLE = 2,500,000 × 0.6 = 1,500,000, ALE = 300,000; disk failure ALE 150,000; laptop theft ALE 75,000; total 525,000. Offline backup (Rs 80,000) cuts 375,000: net benefit 295,000, leverage 4.69. Run the Python and let students check one row by hand.

**Ask the class.**

1. "A control costs Rs 50,000 a year and lowers ALE from 120,000 to 90,000. Leverage, and buy?" → **0.6, do not buy**. 2.4 divides ALE-before by cost; 1.8 divides ALE-after by cost; "−20,000, buy" reads a negative net benefit as a saving.
2. "Once every four years: what ARO?" → **0.25**. "4" means they wrote years per incident; ask "how many times per year?"
3. "Why might a manager buy a control with leverage below 1?" → **a law requires it, reputation or lives are at risk, or the estimates are uncertain**.

::: misconception
"ALE is what we will lose this year." Roll a die: "On a 6 we lose Rs 6,000." The average per roll is Rs 1,000, but no roll loses Rs 1,000. With ARO 0.2, most years lose nothing and one year loses 1,500,000.
:::

**Check before moving on.** "AV Rs 1,000,000, EF 0.5, ARO 0.1. SLE and ALE? Is a Rs 60,000 control that halves the ALE worth it?" (500,000; 50,000; no, it saves 25,000)

**Assign.**

- **Easy:** Practice Q2; the "Your turn" monitoring box.
- **Core:** Practice Q12 (Biratnagar hospital): both options, net benefit, leverage, recommendation. *Rubric: ALE before (2), both options computed (3), recommendation with numbers and non-money factors (2).*
- **Stretch:** Practice Q7, including two arguments for and two against risk analysis.

**Use.** Notes 6.2, Figure 6.3, ALE code · Interactive: Risk analysis: is the control worth its cost? · Exam: Q2, Q7, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.3 Security policies

*25 min · Session 3 · Medium*

::: keyidea
A security policy is management's written statement of **what** to protect and **why**, for users, owners and beneficiaries. Procedures say **how**. A good policy has coverage, durability, realism and usefulness.
:::

**Open with.** May new staff install software, use personal USB drives, share passwords with a colleague on leave? If answers live in the manager's head, everyone guesses.

**Board example.** Figure 6.4 (EISP → ISSP → SysSP → procedures). "All staff must use Kaspersky version 21 on Windows 10 PCs" fails durability (product, version) and coverage (laptops, phones, Linux). Rewrite: "All computers that handle member data must run up-to-date anti-malware software approved by the IT officer." The product goes in a system-specific standard.

**Ask the class.**

1. "'Firewall must block inbound port 3389': EISP, ISSP or SysSP?" → **SysSP**, one system. "EISP" puts all rules at the top.
2. "Three audiences, and their needs?" → **users (what they may do), owners (what to protect), beneficiaries such as customers (what protection to expect)**.
3. "'USB drives are not allowed on office PCs': which level?" → **ISSP**, one topic.

::: misconception
"A longer, stricter policy is better." Test: a line naming a product, port or menu is procedure or SysSP, not enterprise policy. Short rules followed beat long ones ignored.
:::

**In-class activity (10 min, think-pair-share).** Four lines: "Staff must use Chrome version 120 only" · "Passwords changed every day, 30 characters" · "Users must protect data appropriately" · "The firewall must block inbound port 3389." Name the failure or level; rewrite. (*durability; realism, people write them down; usefulness, too vague; acceptable SysSP line, not enterprise policy*)

**Check before moving on.** "Why no product names in enterprise policy?" (products change: no durability)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Three cooperative policy lines, a level each. *Rubric: right level (1 each), passes the four qualities (1 each line).*
- **Stretch:** Policy statements for Practice Q12's hospital.

**Use.** Notes 6.3, Figure 6.4, levels table · Exam: Q3, Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.4 Physical security

*35 min · Session 3 · Easy*

::: keyidea
Physical security protects against **disasters, power problems, theft and leaking media**. Keep a tested backup somewhere the same disaster cannot reach.
:::

**Open with.** April 2015, the Gorkha earthquake. An office whose server and its only backup sat in the same room lost both. No password or firewall helps when the building fails.

**Board example.** Draw Figure 6.5 (building → room → equipment → data → offsite backup). Then the Pokhara office, ground floor near a river: server to the first floor and raise the network cabinet; UPS for 15 minutes with automatic shutdown plus a surge suppressor; lock the server room, cable-lock and encrypt laptops; shred loan forms and overwrite old disks; weekly offline backup at the branch. Add the backup words: complete, revolving, selective; hot site (hours) vs cold site (days or weeks).

**Ask the class.**

1. "Why gas suppression, not water, in a server room?" → **water damages the equipment and data and can short-circuit it**. A "water is cheaper" answer shows they are not thinking about what is being protected.
2. "Hot site or cold site: which is cheaper, which is faster?" → **cold is cheaper; hot resumes within hours**. Mixing them up means they missed that a cold site has no installed equipment.
3. "A college sells old PCs to a scrap dealer. What first?" → **overwrite, degauss or destroy the disks**. "Format them" leads straight to the misconception.

::: misconception
"Deleting files or formatting a disk erases the data." Deleting usually removes only the index entry; free tools can recover the rest. Ask: "Would you sell your phone after only deleting your photos?" Then: overwrite or destroy.
:::

**Check before moving on.** "Name one control each for flood, power and theft." (e.g. server off the ground floor; UPS; locked room or cable lock)

**Assign.**

- **Easy:** Practice Q8 (data center in Kathmandu).
- **Core:** In pairs, rework the Pokhara example for a basement computer lab in Kathmandu. *Rubric: flood and earthquake (1), power (1), theft (1), interception (1), offsite backup (1).*
- **Stretch:** Explain emanations and TEMPEST, and say why most offices do not need TEMPEST.

**Use.** Notes 6.4, Figure 6.5 · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.5 Copyright, patents and trade secrets

*30 min · Session 4 · Medium*

::: keyidea
**Copyright** protects expression. A **patent** protects an invention for about 20 years in return for disclosure. A **trade secret** lasts only while it stays secret.
:::

**Open with.** A student team in Kathmandu writes a tuition-booking app. A company copies it screen by screen. Another firm reads its code and reuses its matching method. What can the team stop?

**Board example.** Build the comparison table row by row: protects, made public, registration, duration, stops independent creation, typical software use. Then the booking app: source code → copyright, stops the copycat; matching method → trade secret if server-side with NDAs, patent only if new, non-obvious and affordable; name and logo → trademark. The firm that read the code saw the method, so it was not secret; without a patent the idea can be reused.

**Ask the class.**

1. "A rival reverse-engineers your app, learns its method, writes completely new code. Which protection would let you stop them?" → **patent**. "Copyright" means they think it protects ideas; "trade secret" forgets that reverse engineering is legal; "trademark" covers names and logos only.
2. "Why can you not hold a patent and a trade secret on the same invention?" → **a patent requires public disclosure**.
3. "A game's graphics?" → **copyright**: creative expression, automatic, long. Patents do not cover artistic works.

::: misconception
"Copyright protects my idea." Two students write bubble sort without seeing each other's code. Both own their copyright; neither copied. Only a patent could block the second, and an algorithm like bubble sort is not patentable.
:::

**Check before moving on.** "How long does each protection last?" (life + 50 or 70 years; about 20 years; as long as it stays secret)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** Practice Q11: compare the three and choose for a server-side recommendation algorithm. *Rubric: each protection explained (2 each), comparison on three criteria (2), justified choice (2).*
- **Stretch:** For an app you use, name one part each that copyright, a trade secret and a trademark would protect.

**Use.** Notes 6.5, comparison table (Nepal Copyright Act and patent law dates are [verify]) · Exam: Q4, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.6–6.7 Information, law and ownership

*30 min · Session 4 · Medium*

::: keyidea
Information is not used up, copies cost almost nothing and move invisibly, so ordinary theft law fits badly. **Work done as part of a job usually belongs to the employer**; contracts decide the rest.
:::

**Open with.** "Someone steals your bicycle: you no longer have it. Someone copies your customer database: you still have it. What did you lose?"

**Board example.** List the five properties: not depletable, replicable, minimal marginal cost, time-dependent value, transferred intangibly. Then "one leak, two kinds of case": an employee sells the member list. Criminal (government prosecutes, computer offense); civil contract (broken confidentiality clause); civil tort (a harmed member sues for negligence). Then walk Figure 6.6 with three cases, the class voting on each branch: salaried developer writes the bank's app in office hours → bank owns it; freelancer, contract silent → freelancer probably keeps copyright, college has an implied license; clerk writes a chess game at home on her own laptop → she owns it, unless her contract claims all inventions.

**Ask the class.**

1. "Who owns an app a salaried developer writes during office hours?" → **the employer (work for hire)**. "The developer" is the author-equals-owner mistake.
2. "Criminal or civil: who brings the case, and why?" → **criminal: the government, to punish and deter; civil: the injured party, for compensation**.
3. "Explain minimal marginal cost with an e-book." → **writing costs a lot; one more copy costs almost nothing**. If they talk about cheap e-books, they missed *marginal*.

::: misconception
"I wrote it, so I own it." A reporter's name is on the article, but the newspaper owns it. Author and owner are different words.
:::

**Check before moving on.** "Owning a program vs holding a license: the difference?" (the owner can copy, change, sell and license it; a licensee only uses it as the license allows)

**Assign.**

- **Easy:** Practice Q5.
- **Core:** Practice Q9: the five properties, each with why it makes legal protection hard. *Rubric: one mark per property with explanation.*
- **Stretch:** List three work-for-hire factors, and write the ownership clause a college should add to a freelancer's website contract.

**Use.** Notes 6.6 and 6.7, Figure 6.6, criminal vs civil table (email monitoring and non-compete limits are [verify]) · Exam: Q5, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.8 Software failures

*25 min · Session 5 · Medium*

::: keyidea
Software usually comes with **disclaimed warranties and capped liability**, so buyers protect themselves through contracts. Flaws are best handled by **responsible disclosure**.
:::

**Open with.** 19 July 2024: a faulty CrowdStrike update crashed about 8.5 million Windows computers, grounding flights, closing hospital systems. "Who pays?"

**Board example.** Define warranty, merchantability, fitness for purpose, liability, disclaimer. Remedies: refund, repair or replacement, damages; then contract or tort (negligence, product liability). Therac-25: 1980s radiation machine whose software errors gave massive overdoses. Figure 6.7: finder → vendor (private), vendor → users (patch), finder → users (details). Project Zero gives 90 days.

**Ask the class.**

1. "Why do researchers wait before publishing a flaw? Why not forever?" → **a patch exists before attackers learn details; without a deadline the vendor may never fix**. Half an answer sees one side only.
2. "Why is negligence stronger for Therac-25 than a word processor losing a document?" → **injury and a dangerous machine make duty of care and harm clear; a lost document is economic harm, usually disclaimed**.
3. "What usually limits what a customer recovers?" → **the license: 'as is', liability capped at the fee**.

::: misconception
"If software fails, the vendor pays for all damage." Find the warranty section of any license they clicked "I agree" on. Without a negotiated contract, the customer may get only the fee back.
:::

**In-class activity (10 min, small groups).** "As the hospital's IT head, what goes in the next contract?" (*read the license; service levels; staged roll-out of updates*)

**Check before moving on.** "Responsible disclosure?" (tell the vendor privately, fixed time to patch, then publish)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** CrowdStrike outage in four points: failure, warranty, liability, lessons for buyers. *Rubric: one mark each, plus one for the unit's terms used correctly.*
- **Stretch:** Merchantability and fitness for a particular purpose, a software example each.

**Use.** Notes 6.8, Figure 6.7 (UCITA states and the Delta lawsuit are [verify]) · Exam: Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 6.9 Computer crime

*35 min · Session 5 · Medium*

::: keyidea
Computer crime needs its own laws because data is **intangible, copyable and crosses borders**. Convictions depend on carefully preserved digital evidence.
:::

**Open with.** A hacker in one country breaks into a bank in a second through servers in a third. "Which country's police act? Which law was broken?"

**Board example.** Five reasons for separate laws: property, evidence, integrity and confidentiality, value of data, computer terminology. Then the theft vs computer crime table (object, evidence, location, when the victim notices). Then the college with altered marks: do not switch off or clean the server; take a forensic image and record its hash (Unit 2); record the chain of custody; report to police and follow the incident response plan (6.1).

**Ask the class.**

1. "Why keep a chain of custody for a disk image?" → **to show the court the evidence was not changed after collection**. "To speed recovery" or "to stop the attacker" mixes evidence with incident recovery; "the law forbids switching off" turns advice into a rule.
2. "Two reasons computer crime is hard to prosecute?" → **e.g. courts may not understand it; logs can be faked; data is hard to value; victims stay quiet; attacks cross borders**.
3. "What does the Convention on Cybercrime add that one country's law cannot?" → **shared offenses and police cooperation across borders**.

::: misconception
"Just looking at data without changing it is not a crime." Unauthorized access alone is an offense under laws such as the US Computer Fraud and Abuse Act. Ask: "Is walking into a locked office without taking anything allowed?"
:::

**Check before moving on.** "Give two reasons computer crime is hard to prosecute." (any two from the board list)

**Assign.**

- **Easy:** Write the four evidence steps for a break-in, one reason each.
- **Core:** Practice Q10. *Rubric: reasons for separate laws (3), reasons prosecution is hard (2).*
- **Stretch:** Map each evidence step to a stage of the incident response plan (6.1). Practice Q12 as unit revision.

**Use.** Notes 6.9, theft vs computer crime table (Nepal Electronic Transactions Act 2063 offenses are [verify]) · Exam: Q10.

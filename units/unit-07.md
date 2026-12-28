# Unit 7: Legal and Ethical Issues

## Learning objectives
By the end of this unit you will be able to:

1. State the main data-protection provisions of Nepal's Electronic Transactions Act 2063 and Privacy Act 2075, and the principles of the EU's GDPR. *(Remember)*
2. Explain why data-protection law exists and how it limits what an organization may collect, use and keep. *(Understand)*
3. Calculate a GDPR maximum fine and a 72-hour breach-notification deadline for a given case. *(Apply)*
4. Distinguish law from ethics, and define the ten ethical issues in the syllabus with an example of each. *(Understand)*
5. Analyze an ethical case step by step with consequence-based and rule-based reasoning, and say where they agree or disagree. *(Analyze)*
6. Evaluate a realistic IT decision and recommend a course of action that is legal and ethical. *(Evaluate)*

## Before you start
This unit builds on earlier units:

- **Unit 1**: confidentiality, integrity and availability (the C-I-A triad), and the idea of an asset.
- **Unit 4 (4.3)**: sensitive data, and why some database fields need more protection than others.
- **Unit 6 (6.5 to 6.9)**: copyright, patents and trade secrets; the rights of employees and employers; software failures; and computer crime.

::: check
1. Which goal of the C-I-A triad does a leaked customer phone list break?
2. Name two kinds of data that Unit 4 would call sensitive in a hospital database.
3. From Unit 6, which form of protection (copyright, patent or trade secret) keeps a recipe or algorithm secret instead of publishing it?
:::

## The big picture
You install a free photo-editing app. It asks for your contacts, your location and your camera. A month later, strangers call you with loan offers. Who gave them your number? Was that legal? Even if it was legal, was it right?

Unit 6 covered the general law on programs and computer crime. This unit asks two narrower questions. First, what does the law say about **personal data**: who may collect it, why, and for how long? Second, when the law is silent or unclear, how does an IT professional decide what is **right**? Figure 7.1 shows how the two parts fit.

```mermaid
%% caption: Figure 7.1 — Concept map of Unit 7
mindmap
  root((Legal and ethical issues))
    Data protection law
      Constitution Article 28
      Electronic Transactions Act 2063
      Privacy Act 2075
      GDPR as a model
    Ethical issues
      People's data
        Personal privacy
        Data gathering
      Access
        Access rights
        Access costs
      Harm
        Harmful actions
        Liability
      Property
        Patents, copyright
        Trade secrets, piracy
    Ethical reasoning
      Consequence-based
      Rule-based
      Case analysis
```

## 7.1 Protection of data and information laws
A Kathmandu food-delivery app stores the names, phone numbers and home addresses of thousands of users. In 2020 such data from the Nepali app Foodmandu was reported stolen and offered for sale online [verify]. Can the users complain? Can the company be punished? The answer depends on data-protection law.

::: definition
**Personal data** (personal information) is any information about an identified or identifiable living person: name, phone number, citizenship number, photo, location, marks. **Data protection** is the set of legal rules and controls that decide how personal data may be collected, used, stored, shared and deleted. A **data subject** is the person the data is about; a **data controller** is the organization that decides why and how the data is processed.
:::

In plain words: your data is about *you*, even when it sits on someone else's server. Data-protection law gives you rights over it and gives the organization duties.

### Why data needs its own law
Unit 6 showed that copyright protects the *expression* of a work, and trade secret law protects a company's *own* secrets. Neither protects *your* phone number held by a company. Computer-crime law (6.9) punishes the hacker who steals the data, but not the company that collected too much, kept it carelessly or sold it. Data-protection law fills that gap.

Figure 7.2 shows the layers of Nepali law that apply. The Constitution gives the right; Acts of Parliament give the details and the penalties; regulations and policies explain how to apply them.

```mermaid
%% caption: Figure 7.2 — Layers of data-protection law in Nepal
flowchart TB
  C[Constitution of Nepal 2015] --> A1[Electronic Transactions Act 2063]
  C --> A2[Privacy Act 2075]
  C --> A3[Right to Information Act 2064]
  A1 --> R[Regulations and policies]
  A2 --> R
  R --> O[Duties of every organization]
```

### The Constitution of Nepal (2015)
Article 28 of the Constitution makes privacy a fundamental right: a person's privacy and their residence, property, documents, data, correspondence and character are inviolable except as the law provides [verify]. Article 27 gives citizens the right to information held by public bodies, which the Right to Information Act 2064 (2007) puts into practice. These two rights pull in different directions: one hides personal data, the other opens public data. Laws must balance them.

### The Electronic Transactions Act 2063 (2008)
::: definition
The **Electronic Transactions Act (ETA) 2063** is Nepal's main "cyber law": it gives electronic records and digital signatures legal force and defines computer offences.
:::

It has two jobs.

1. **Trust in electronic records.** It gives electronic records and digital signatures (Unit 2) the same legal value as paper and ink signatures, and sets up a **Controller of Certification**, which licenses the certifying authorities that issue digital certificates.
2. **Computer offences.** Its chapter on offences (around sections 44 to 59 [verify]) punishes misuse of computers.

| Offence in the ETA | What it covers | Maximum penalty |
|---|---|---|
| Piracy or alteration of source code (s. 44) | Copying, destroying or changing a program's source code without permission | 3 years, Rs 200,000 or both [verify] |
| Unauthorized access (s. 45) | Entering a computer system or data without permission | 3 years, Rs 200,000 or both [verify] |
| Damage to a computer or information system (s. 46) | Deleting, changing or harming data or systems to cause loss | 3 years, Rs 200,000 or both [verify] |
| Publishing illegal material (s. 47) | Publishing material online that is banned by law or harms public morality or a person's reputation | 5 years, Rs 100,000 or both [verify] |
| Breach of confidentiality (s. 48) | A person with lawful access to records disclosing them without permission | 2 years, Rs 10,000 or both [verify] |
| Computer fraud (s. 52) | Using a computer to cheat for gain | 2 years, Rs 100,000 or both [verify] |

Cases under the ETA are heard by an Information Technology Tribunal [verify]. In practice, the Cyber Bureau of Nepal Police investigates most complaints [verify].

Section 48 is the closest the ETA comes to data protection: it binds *people who handle records*. Section 47 is the most debated: it has been used against people for social-media posts, and critics say its wording is too broad and limits free speech [verify].

### The Privacy Act 2075 (2018)
::: definition
The **Individual Privacy Act 2075 (2018)** [verify the exact title and date] is Nepal's first law written mainly about privacy, including the privacy of personal information.
:::

It covers privacy of the body, family, residence, property, documents, communication, character and **personal information**, including data held in electronic form.

::: definition
**Consent** is a person's free and informed agreement to a specific use of their data. **Sensitive personal information** is data whose misuse can cause serious harm or discrimination; the Privacy Act's list includes caste, ethnicity, religion, political belief, health and sexual orientation [verify].
:::

Its main duties for anyone who collects personal information are:

- **Consent and purpose.** Collect personal information only with the person's consent or where a law allows it, and use it only for the purpose for which it was collected [verify].
- **Security.** Keep it protected from loss, misuse and unauthorized access, which is the C-I-A triad applied to personal data.
- **No disclosure.** Do not give or sell it to others without consent [verify].
- **Surveillance.** CCTV in public places needs a clear notice, and listening to or recording a private conversation needs consent [verify].
- **Remedies.** A person whose privacy is breached may complain and claim compensation; the maximum penalty is up to 3 years' imprisonment, a fine of up to Rs 30,000, or both [verify].

### GDPR: an international model
::: definition
The **General Data Protection Regulation (GDPR)**, Regulation (EU) 2016/679, is the European Union's data-protection law, applied since 25 May 2018. **Data minimization** is its principle that an organization collects and shares only the personal data its purpose needs.
:::

Many countries copy its ideas, and it reaches Nepal directly: it applies to any organization, anywhere, that offers goods or services to people in the EU or monitors their behavior. A Kathmandu software company that runs a payroll system for a German client must in practice follow it, because the German client's contract requires GDPR-level protection. A **processor** is a firm that processes data for a controller, as this company does.

Its seven principles (Article 5) are the clearest checklist of good data handling:

| Principle | Meaning | Example in a college |
|---|---|---|
| Lawfulness, fairness, transparency | Have a legal reason, and tell people what you do | The admission form says how data is used |
| Purpose limitation | Use data only for the stated purpose | Phone numbers taken for exam notices are not given to a coaching centre |
| Data minimization | Collect only what the purpose needs | The library card needs name and roll number, not religion |
| Accuracy | Keep data correct and up to date | Students can correct a wrong address |
| Storage limitation | Keep data no longer than needed | Entrance-exam answer sheets are destroyed after a set period |
| Integrity and confidentiality | Protect it with security controls | The marks database uses access control and encryption |
| Accountability | Be able to prove you follow the rules | The college keeps records of consent and of who accessed data |

GDPR also gives data subjects rights: to **access** their data, to have it **corrected**, to have it **erased** ("the right to be forgotten") and to **object** to some uses. Two rules are famous for their numbers. A data controller must report a personal-data breach to the supervisory authority (the national data-protection regulator) within **72 hours** of becoming aware of it, where feasible. And the maximum fine for serious breaches is **€20 million or 4% of the company's total worldwide annual turnover (total sales income in a year) of the previous year, whichever is higher**; a lower tier for lesser breaches is €10 million or 2%.

Figure 7.3 follows personal data through its life and shows which principle guards each stage.

```mermaid
%% caption: Figure 7.3 — The data life cycle and the principles that guard it
flowchart LR
  A[Collect] --> B[Use] --> C[Store] --> D[Share] --> E[Delete]
  A -.- P1[Consent, minimization]
  B -.- P2[Purpose limitation]
  C -.- P3[Security, accuracy]
  D -.- P4[Consent, no sale]
  E -.- P5[Storage limitation]
```

| Criterion | ETA 2063 (Nepal) | Privacy Act 2075 (Nepal) | GDPR (EU) |
|---|---|---|---|
| Main aim | Trust in e-records; punish computer offences | Protect individual privacy, including data | Protect personal data in detail |
| Who it binds | Anyone misusing computers; record handlers | Public bodies and private persons [verify] | Controllers and processors handling data of people in the EU |
| Consent rule | Not central | Required for collection and use [verify] | One of six lawful bases |
| Breach notification | No general duty [verify] | No fixed deadline [verify] | 72 hours to the authority |
| Maximum penalty | Up to 5 years or Rs 100,000 (s. 47) [verify] | Up to 3 years or Rs 30,000 [verify] | €20 million or 4% of turnover |

Each EU country has an independent supervisory authority that enforces GDPR; Nepal has no separate data-protection authority of this kind [verify].

### Data minimization in code
Law says "collect and share only what the purpose needs". A program can enforce this: each purpose gets a list of allowed fields, and any other purpose is refused.

```python
# Data minimization: each purpose may see only the fields it needs
record = {"name": "Sita Rai", "roll": "MCA-17", "phone": "9800000017",
          "religion": "Buddhist", "marks": 54}

NEEDED = {
    "publish_results": ["roll", "marks"],
    "library_card":    ["name", "roll"],
    "sms_notice":      ["phone"],
}

def minimise(rec, purpose):
    if purpose not in NEEDED:                      # purpose limitation
        raise ValueError(f"no lawful purpose recorded for '{purpose}'")
    return {k: rec[k] for k in NEEDED[purpose]}

print(minimise(record, "publish_results"))
print(minimise(record, "library_card"))
print("Masked phone:", record["phone"][:3] + "*****" + record["phone"][-2:])
try:
    minimise(record, "sell_to_advertiser")
except ValueError as e:
    print("Refused:", e)
```

```text
{'roll': 'MCA-17', 'marks': 54}
{'name': 'Sita Rai', 'roll': 'MCA-17'}
Masked phone: 980*****17
Refused: no lawful purpose recorded for 'sell_to_advertiser'
```

The religion field is never released: no purpose needs it. A better design would not collect it at all.

::: {.example title="A Nepali company under GDPR: fine and deadline"}
SajiloPay, a Lalitpur company, runs a payment app used by Nepali workers in Europe, so GDPR applies. Its worldwide turnover last year was €50 million. On Friday 6 March 2026 at 16:30 its security team becomes aware that an attacker copied 8,000 users' passport numbers.

1. **Is this a personal-data breach?** Yes: passport numbers identify living people, and confidentiality was lost.
2. **Notification deadline.** 72 hours from awareness: Friday 16:30 + 72 hours = Monday 9 March 2026 at 16:30. Weekends count.
3. **Maximum fine (upper tier).** 4% of €50 million = €2 million. The rule says "whichever is higher", so the cap is €20 million, not €2 million.
4. **For a giant.** For a company with €3,000 million turnover, 4% = €120 million, which is higher than €20 million, so the cap is €120 million.
5. **Conclude.** The fixed €20 million floor of the cap means small companies cannot assume a small fine. These are maximums: actual fines depend on the harm, the company's care and its cooperation.
:::

The deadline in step 2 can be checked with Python's standard library:

```python
from datetime import datetime, timedelta

aware = datetime(2026, 3, 6, 16, 30)          # when the team became aware
deadline = aware + timedelta(hours=72)
print(aware.strftime("%A %d %B %Y %H:%M"))
print(deadline.strftime("%A %d %B %Y %H:%M"))
```

```text
Friday 06 March 2026 16:30
Monday 09 March 2026 16:30
```

::: {.try title="Your turn: the lower tier"}
A Nepali BPO (business process outsourcing) firm with a turnover of €900 million breaks a lesser GDPR rule (lower tier: €10 million or 2%, whichever is higher). It becomes aware of a breach on Wednesday 22 April 2026 at 09:00.

1. 2% of €900 million = €18 million. Compare with €10 million and give the maximum fine.
2. Give the 72-hour notification deadline, with the day of the week.
:::

::: misconception
**"Our data is on a server in Nepal, so foreign law does not apply."** GDPR follows the *people* whose data is processed, not the server. A Nepali firm serving people in the EU must follow it. A second mistake: **"If users clicked 'I agree', we can do anything."** Consent must be for a specific, stated purpose; it does not cover selling the data later.
:::

::: keyidea
Data-protection law gives people rights over their personal data and gives organizations duties: collect with consent for a stated purpose, collect only what is needed, protect it, keep it only as long as needed, and answer for breaches.
:::

::: check
1. Explain why copyright law and computer-crime law are not enough to protect a customer's personal data.
2. A college collects students' religion on its library-card form. Which GDPR principle does this break, and what should it do?
3. A company with €400 million turnover commits a serious GDPR breach. What is the maximum fine, and why?
:::

## 7.2 Types of ethical issues: personal privacy, access right, harmful actions, patents, copyright, trade secrets, liability, piracy, access costs, data gathering
You are the lab administrator. You could install software that records every key typed on the lab computers. No Nepali law clearly forbids it on college-owned machines [verify]. It would catch students who attack the college network. Should you do it? The law does not settle this. Ethics must.

::: definition
**Ethics** is a set of moral principles that guides a person in deciding what is right and wrong. An **ethical issue** is a situation where a choice affects other people and reasonable people may disagree on what is right. A **code of ethics** is a written set of such principles adopted by a profession, such as the ACM Code of Ethics and Professional Conduct (2018).
:::

In plain words: law tells you what you *must* do or face punishment; ethics tells you what you *should* do.

### Law and ethics are not the same
Pfleeger contrasts the two (Figure 7.4 and the table). Something can be legal but unethical (selling app users' contacts with fine-print consent) or illegal but defended as ethical (a whistle-blower, an insider who exposes wrongdoing, leaking proof of fraud).

```mermaid
%% caption: Figure 7.4 — Legal and ethical are different tests
flowchart LR
  subgraph B[Legal and ethical]
    B1[Announced lab logging]
  end
  subgraph L[Legal, not ethical]
    L1[Selling contacts via fine print]
  end
  subgraph E[Illegal, defended as ethical]
    E1[Whistle-blower leak]
  end
  B ~~~ L ~~~ E
```

| Criterion | Law | Ethics |
|---|---|---|
| Source | Written by a parliament or court | Personal, religious, professional values |
| Who interprets it | Courts | Each individual (and professional bodies) |
| Applies to | Everyone in the country | Each person's own choices |
| Enforced by | Police, courts, penalties | Conscience, reputation, professional bodies |
| Speed of change | Slow; lags behind technology | Can respond to new technology at once |
| Same everywhere? | No, differs by country | No, differs by person and culture |

### The ten ethical issues
The syllabus names ten issues. They fall into four groups (Figure 7.1). For each, ask the same question: *who could be harmed, and what is fair to them?* Four of them need a precise definition first.

::: definition
**Privacy** is a person's right to control information about themselves and to be left alone. **Liability** is legal or moral responsibility for harm caused by a product or service. **Software piracy** is copying, installing, distributing or selling software without the owner's licence. **Access cost** is the price, in money, equipment or skill, of using information and IT services; the **digital divide** is the gap between people who can pay that cost and people who cannot.
:::

**1. Personal privacy.** Ethical question: even where collecting data is legal, is it fair to the person? Example: a hostel warden posts a student's medical certificate in a WhatsApp group to "explain" an absence.

**2. Access rights.** An **access right** is a permission to read, change or use a resource (Unit 3's access control). Ethical questions: who *should* have access, and is using access you happen to have always right? Example: a bank IT officer has database rights for maintenance, but looks up a celebrity's balance out of curiosity. Access rights also have a positive side: citizens' right to information from public bodies.

**3. Harmful actions.** A **harmful action** is any act that causes damage, loss or injury to people or systems, whether meant or careless: releasing malware, a denial-of-service attack, deleting data, or deploying untested code to a live hospital system. The ACM Code's principle "Avoid harm" asks professionals to avoid unintended harm too, and to undo or reduce harm they cause.

**4, 5, 6. Patents, copyright and trade secrets.** Unit 6 (6.5) explained these three legal protections for programs and data: what each protects, how long and how strongly. Here only the *ethical* question is new: **is it fair to use someone else's work without permission or credit, even when you are unlikely to be caught?** Copying a classmate's project code, re-using a former employer's customer list in your new job (6.7) and cloning a patented feature all raise it. **Intellectual property (IP)** is the general name for such creations of the mind that the law treats as property.

**7. Liability.** Unit 6 (6.8) covered software failures. The ethical question: when buggy software causes loss, who is responsible: the programmer, the company, the tester, or the buyer who skipped updates? Example: a billing bug in a cooperative's software double-charges members' loans. "The licence says *no warranty*" may limit legal liability, but not moral responsibility.

**8. Piracy.** Piracy is a breach of copyright (6.5) and, in Nepal, of the Copyright Act 2059 (2002), and possibly of section 44 of the ETA, which covers source code [verify]. Common forms: cracked Windows or Office, one licence installed on 30 lab PCs, "full version free" downloads. The ethical point is separate from the legal one: piracy takes the work of developers, including Nepali developers, without paying, and cracked software often carries malware (Unit 3).

**9. Access costs.** When costs are high, poor, rural, older or disabled people are left out. Ethical questions: is it fair to put a government service *only* online, or to put publicly funded research behind a costly paywall? Example: a scholarship form available only through a mobile app excludes students in areas with weak internet.

**10. Data gathering.** **Data gathering** is collecting data about people, often automatically: cookies, app permissions, loyalty cards, CCTV, location tracking. Gathered data can be combined to reveal far more than any single piece, as Unit 4's inference problem showed. Ethical questions: do people know, did they agree, and is the amount gathered proportionate to the need? Example: a torch app that asks for contacts and location.

| Group | Issues | Main question | Earlier unit |
|---|---|---|---|
| People's data | Personal privacy, data gathering | Is it fair to collect and use this data about a person? | 4.3, 4.4 |
| Access | Access rights, access costs | Who should be able to use this, and at what price? | 3.6 to 3.9 |
| Harm | Harmful actions, liability | Who is hurt, and who answers for it? | 6.8, 6.9 |
| Property | Patents, copyright, trade secrets, piracy | Is it fair to use another's work this way? | 6.5 |

### Two ways to reason about right and wrong
When people disagree on an ethical issue, they usually reason in one of two ways.

::: definition
**Consequence-based reasoning** (teleological) judges an action by its results: the right action is the one with the best overall consequences. Its main form, **utilitarianism**, adds up the benefits and harms to *everyone* affected and picks the option with the greatest net good. **Rule-based reasoning** (deontological) judges an action by whether it follows moral rules or duties, such as "do not lie" or "respect privacy", whatever the results.
:::

Pfleeger crosses these two approaches with *whose* consequences or rules count:

| | Individual | Universal |
|---|---|---|
| **Consequence-based** | Egoism: what is best for *me*? | Utilitarianism: what is best for *everyone affected*? |
| **Rule-based** | Rules a person has learned from religion, family or experience | Rules that every rational person would accept for everyone (Kant's idea of a universal law) |

| Criterion | Consequence-based | Rule-based |
|---|---|---|
| Asks | What will happen? | What is my duty? |
| Strength | Practical; weighs real costs and benefits | Protects rights even when breaking them is useful |
| Weakness | Outcomes are hard to predict and to score; can sacrifice a minority | Rules can conflict; can ignore terrible outcomes |
| Typical phrase | "The greatest good for the greatest number" | "Do not treat people merely as a means" |

Neither is always right. A good analysis uses **both**: if they agree, you can be confident; if they disagree, you must explain which you trust more in this case and why.

### Analyzing a case step by step
Figure 7.5 is the method used in every case study below.

```mermaid
%% caption: Figure 7.5 — Steps of an ethical case analysis
flowchart TB
  S1[1. Facts and issue] --> S2[2. Stakeholders]
  S2 --> S3[3. Options]
  S3 --> S4[4. Score consequences]
  S3 --> S5[5. Check rules]
  S4 --> S6{6. Agree?}
  S5 --> S6
  S6 -- yes --> D[Decide]
  S6 -- no --> J[Weigh and justify]
  J --> D
```

A **stakeholder** is anyone affected by the decision. In step 4, give each option a score from −5 (great harm) to +5 (great benefit) for each stakeholder, and add the scores. The numbers are judgments, not measurements; their value is that they make your assumptions visible so others can challenge them.

::: {.example title="Case study: keystroke logging in the college lab"}
**Facts.** Someone has been launching attacks on the college network from the lab. The administrator considers three options. **A**: secretly install a keylogger that records every key and screen. **B**: announce that lab PCs log websites visited, keep logs 30 days, and let only two staff view them after a complaint; students accept this lab-use policy at login. **C**: do nothing.

1. **Issue.** Personal privacy and data gathering, against the college's duty to protect its network.
2. **Stakeholders.** The college, the students, and the IT staff.
3. **Options.** A, B and C as above.
4. **Consequences.** Score each option for (college, students, IT staff) and add: A = +4 - 5 - 2 = -3; B = +3 - 1 + 1 = +3; C = -3 + 1 + 0 = -2. A catches attackers (+4) but captures students' bank and email passwords (-5) and makes IT staff guard dangerous logs (-2). The highest total is B (+3).
5. **Rules.** R1 *respect privacy: collect personal data only with notice and consent*; R2 *be honest: no secret or deceptive action*; R3 *avoid harm*; R4 *duty of care: protect the systems and people you are responsible for*. A breaks R1, R2 and R3. B breaks none. C breaks R4. B is the only option that keeps every rule.
6. **Decide.** Both methods choose **B**, so the decision is strong. It also matches the Privacy Act's notice-and-consent idea and GDPR's data minimization: websites only, 30 days, two viewers.
:::

Table: the step 4 and step 5 results of the lab case side by side.

| Option | College | Students | IT staff | Total | Rules broken |
|---|---|---|---|---|---|
| A. Secret keylogger | +4 | -5 | -2 | -3 | R1, R2, R3 |
| B. Announced web logging | +3 | -1 | +1 | +3 | none |
| C. Do nothing | -3 | +1 | 0 | -2 | R4 |

::: {.interactive file="ethics-scorecard.html"}
Open the **Quiet fix** case. Predict which option the consequence total prefers and whether the rule check agrees. Then change the customers' score for option D from -2 to -5 (scam calls, lost trust) and predict again before you look.
:::

::: {.try title="Your turn: the quiet fix"}
**Facts.** A developer at a Pokhara online shop finds that a misconfigured server exposed 2,000 customers' phone numbers and addresses for a week. **D**: fix it quietly and tell no one. **E**: fix it and notify the customers. Stakeholders: the company, the customers, the staff. Use rules R1 to R4 from the example.

Scores for (company, customers, staff): D = +3, -2, +1; E = -2, +3, -1.

1. The total for D is done: 3 - 2 + 1 = +2. Find the total for E. Which option does consequence-based reasoning choose?
2. Which rules does D break? Which does E break? Which option does rule-based reasoning choose?
3. Do the two methods agree? If not, which would you follow, and why?
:::

### A qualitative case: the curious student
Not every case needs numbers. Pfleeger's case studies often ask only for the principles at stake.

::: {.example title="Case study: probing the results portal"}
**Facts.** Bikash, an MCA student, notices that changing the number in the results page address (`?roll=17` to `?roll=18`) shows another student's marks. He downloads all 400 results "to prove the bug", then emails the college.

1. **Issue.** Access rights (he used access he was never given), personal privacy (400 students' marks) and harmful actions.
2. **Stakeholders.** Bikash, the 400 students, the college, its software vendor.
3. **Options.** (a) Report after one test, without downloading; (b) download everything, then report (what he did); (c) say nothing; (d) share the trick with friends.
4. **Consequences.** (a) The flaw is fixed and no data spreads. (b) The flaw is fixed, but a copy of 400 records now exists on his laptop and could leak. (c) The flaw stays open for a real attacker. (d) Wide privacy harm.
5. **Rules.** Respect privacy and avoid harm forbid (b) and (d). Reporting a flaw you discover is a duty, so (c) fails too. Unauthorized access is also an offence under ETA section 45 [verify], whatever the motive.
6. **Decide.** Option (a): **responsible disclosure**, meaning reporting a flaw privately to its owner, with the least access needed to show it, and giving them time to fix it. Good intent did not make (b) ethical: he took more than he needed.
:::

### Codes of ethics
Professional bodies turn these principles into codes. The ACM Code of Ethics (2018) asks computing professionals to contribute to society, avoid harm, be honest, be fair, respect the work needed to produce new ideas, respect privacy and honor confidentiality. A code is not law, but it shows what your profession expects, and employers and courts may look to it when judging whether you acted with care.

::: misconception
**"If it is legal, it is ethical."** Law is slow and differs by country; many harmful data practices were legal when they began. A second mistake: **"Consequence-based reasoning gives the right answer because it uses numbers."** The scores are opinions. In the quiet-fix case, a small change in one score changes the answer, so always test your assumptions and check the rules too.
:::

::: keyidea
Law sets the minimum; ethics asks what is right for everyone affected. Analyze a case by listing stakeholders and options, then judge them both by consequences and by rules, and justify your choice when the two disagree.
:::

::: check
1. Give one example of an action that is legal but unethical, and one that is illegal but that some people defend as ethical.
2. Explain why installing one licensed copy of a program on 30 lab PCs is both a legal and an ethical problem.
3. Which of the ten issues does each raise: (a) a government exam form available only online; (b) a fitness app selling users' location history; (c) a payroll bug that underpays staff?
:::

## Connections
This unit closes the course. Unit 1's C-I-A triad reappears as the security duty in every data-protection law. Unit 2's digital signatures gain legal force through the ETA. Unit 4's sensitive data and inference explain why data gathering is an ethical issue. Unit 6 supplied the general law (copyright, patents, trade secrets, liability, computer crime); this unit added personal-data law and a method for deciding what is right.

In practice, Nepali IT firms serving European or Indian clients meet GDPR or India's Digital Personal Data Protection Act 2023 in contracts, and auditors check accountability records. A security professional who can analyze a case with both consequences and rules will be trusted with the hard decisions: monitoring staff, disclosing breaches and handling found flaws.

## Summary
- Personal data is information about an identifiable living person; data-protection law gives that person rights and gives organizations duties.
- Nepal's Constitution (Article 28) makes privacy a fundamental right; the Electronic Transactions Act 2063 gives e-records legal force and punishes computer offences; the Privacy Act 2075 requires consent, purpose limitation and security for personal information.
- GDPR's seven principles are lawfulness, fairness and transparency; purpose limitation; data minimization; accuracy; storage limitation; integrity and confidentiality; and accountability.
- GDPR applies to Nepali firms that serve people in the EU; breaches must be reported within 72 hours, and the maximum fine is €20 million or 4% of worldwide turnover, whichever is higher.
- Law is written and enforced by the state; ethics is a personal and professional guide; something can be legal but unethical.
- The ten ethical issues fall into four groups: people's data, access, harm, and property.
- Consequence-based reasoning judges actions by their results; rule-based reasoning judges them by duties; a sound case analysis uses both and justifies the choice when they disagree.
- Responsible disclosure means reporting a flaw privately with the least access needed to show it.

## Key terms
| Term | Meaning |
|---|---|
| Personal data | Information about an identified or identifiable living person |
| Data protection | Legal rules and controls on collecting, using, storing, sharing and deleting personal data |
| Data subject | The person the data is about |
| Data controller | The organization that decides why and how data is processed |
| Electronic Transactions Act 2063 | Nepal's cyber law: legal force for e-records and digital signatures; computer offences |
| Privacy Act 2075 | Nepal's law protecting individual privacy, including personal information |
| GDPR | EU data-protection regulation that applies since 25 May 2018 |
| Consent | Free and informed agreement to a specific use of one's data |
| Sensitive personal information | Data whose misuse can cause serious harm or discrimination |
| Data minimization | Collect and share only what the purpose needs |
| Ethics | Moral principles for deciding right and wrong |
| Code of ethics | A profession's written ethical principles |
| Privacy | The right to control information about oneself |
| Liability | Responsibility for harm caused by a product or service |
| Software piracy | Copying or using software without the owner's licence |
| Digital divide | The gap between people who can and cannot afford or reach IT services |
| Consequence-based reasoning | Judging an action by its results for those affected |
| Rule-based reasoning | Judging an action by whether it follows moral duties |

## Practice questions

### Short answer
**Q1.** Define personal data and give two examples. *[2 marks · Remember]*

**Q2.** State any four principles of the GDPR. *[2 marks · Remember]*

**Q3.** Differentiate between law and ethics in two points. *[2 marks · Understand]*

**Q4.** What is software piracy? Give two common forms. *[2 marks · Remember]*

**Q5.** A company has a worldwide turnover of €1,000 million and commits a serious GDPR breach. Calculate its maximum fine. *[2 marks · Apply]*

**Q6.** What is responsible disclosure? *[2 marks · Understand]*

### Medium answer
**Q7.** Explain the main provisions of Nepal's Electronic Transactions Act 2063 that relate to computer offences and data. *[5 marks · Understand]* *(links Unit 6)*

**Q8.** Compare consequence-based and rule-based ethical reasoning, using Pfleeger's individual/universal classification. *[5 marks · Analyze]*

**Q9.** Explain the ethical issues of data gathering and personal privacy. Why does combining data make the problem worse? *[5 marks · Understand]* *(links Unit 4)*

**Q10.** Explain access rights, access costs and liability as ethical issues, with one Nepali example of each. *[5 marks · Apply]*

### Long answer
**Q11.** Explain the need for data-protection law. Describe the Privacy Act 2075 of Nepal and compare it with the GDPR. Evaluate whether Nepal's present laws are enough for a growing digital economy. *[10 marks · Evaluate]*

**Q12.** *Case study.* A Biratnagar hospital's IT head is offered Rs 5 lakh by a pharmaceutical company for anonymized patient records "for research". The records include age, ward, diagnosis and medicines, but no names. Analyze the case step by step: identify the issues, stakeholders and options; apply consequence-based and rule-based reasoning; consider the law and the risk of re-identification; and recommend a decision. *[10 marks · Evaluate]* *(links Unit 4)*

## Answers

### Before you start
1. Confidentiality: the phone numbers were seen by people who were not authorized.
2. Any two of: diagnosis or health condition, HIV status, mental-health records, medicines prescribed, the patient's citizenship number.
3. A trade secret: the owner keeps it secret instead of publishing it, as a patent would require.

### 7.1 Protection of data and information laws
1. Copyright protects the creative expression of a work, not facts such as a phone number, and trade secret law protects the company's own secrets, not the customer's. Computer-crime law punishes the attacker who breaks in, but not the company that collected too much data, kept it carelessly or shared it. Data-protection law gives the customer rights over the data and gives the company duties.
2. Data minimization (and purpose limitation): a library card does not need religion. The college should remove the field from the form and delete the religion values it already holds.
3. 4% of €400 million = €16 million, which is lower than €20 million. The rule is "whichever is higher", so the maximum fine is €20 million.

**Your turn:** (1) 2% of €900 million = €18 million, which is higher than €10 million, so the maximum fine is €18 million. (2) Wednesday 22 April 2026 09:00 + 72 hours = Saturday 25 April 2026 at 09:00. The deadline falls on a weekend, which still counts.

### 7.2 Types of ethical issues: personal privacy, access right, harmful actions, patents, copyright, trade secrets, liability, piracy, access costs, data gathering
1. Legal but unethical: an app that sells users' contact lists after hiding "consent" in long terms of use. Illegal but defended by some as ethical: an employee who leaks internal documents to a journalist to expose fraud (whistle-blowing).
2. Legal: the licence allows one installation, so 29 copies breach copyright (piracy) under the Copyright Act 2059. Ethical: the college takes developers' work without paying for it, and teaches students by example that piracy is acceptable.
3. (a) Access costs (the digital divide). (b) Data gathering and personal privacy. (c) Liability (harm from a software failure), and a harmful action if the bug is ignored.

**Your turn:** (1) E: -2 + 3 - 1 = 0. D (+2) is higher than E (0), so consequence-based reasoning chooses D, fix quietly. (2) D breaks R2 (it hides the truth from the customers) and R4 (the company fails its duty of care to customers, who cannot protect themselves from scam calls); arguably R1 too, since customers' data was exposed without their knowledge. E breaks no rule. Rule-based reasoning chooses E. (3) They disagree. I would follow E. The consequence scores are weak: they count the company's short-term reputation but underrate the customers' harm. If the customers' score for D is -5 instead of -2 (scam calls, lost trust when the leak is found later), D's total becomes 3 - 5 + 1 = -1, lower than E's 0, and both methods choose E.

### Practice questions
**Q1.** Personal data is any information about an identified or identifiable living person. Examples: a student's name with roll number; a mobile phone number; a citizenship number; a photo; location history.

**Q2.** Any four of: lawfulness, fairness and transparency; purpose limitation; data minimization; accuracy; storage limitation; integrity and confidentiality; accountability.

**Q3.** (1) Law is written by the state and applies to everyone in the country; ethics is a personal or professional guide to one's own choices. (2) Law is enforced by courts and penalties; ethics is enforced by conscience, reputation and professional bodies. (Also: law changes slowly, ethics can respond at once.)

**Q4.** Software piracy is copying, installing, distributing or selling software without the owner's licence. Forms: using cracked software (for example a cracked Office); installing one licence on many computers; selling copies; downloading "full version free" copies.

**Q5.** 4% of €1,000 million = €40 million. This is higher than €20 million, so the maximum fine is €40 million.

**Q6.** Responsible disclosure means reporting a security flaw privately to the system's owner, using only the least access needed to show that the flaw exists, and giving the owner time to fix it before telling anyone else.

**Q7.** Marking points:

- Purpose of the ETA: legal recognition of electronic records and digital signatures (1 mark)
- Controller of Certification and certifying authorities (1 mark)
- At least three offences with what they cover: source-code piracy, unauthorized access, damage to systems, publishing illegal material, breach of confidentiality, computer fraud (2 marks)
- Link to data protection: section 48 binds record handlers; the ETA does not give a full data-protection regime, and the Privacy Act fills part of the gap (1 mark)

Model answer: The Electronic Transactions Act 2063 (2008) is Nepal's main cyber law. Its first job is to build trust in electronic transactions. It gives electronic records and digital signatures the same legal value as paper documents and handwritten signatures. It sets up a Controller of Certification, which licenses the certifying authorities that issue digital certificates. Its second job is to punish computer offences. It makes it an offence to copy, destroy or change source code without permission (piracy of source code), to enter a computer system without authority, and to damage a computer or information system or its data. It also punishes publishing illegal material in electronic form, which has been used against social-media posts, and computer fraud. Penalties include up to 3 years, Rs 200,000 or both for unauthorized access, and up to 5 years, Rs 100,000 or both for publishing illegal material. The ETA is linked to Unit 6's computer crime: it is the Nepali law that applies to those crimes. For data protection, its most direct rule is the duty of confidentiality: a person who has lawful access to electronic records must not disclose them without permission. But the ETA does not set rules on consent, purpose or how long data may be kept. That gap is partly filled by the Privacy Act 2075.

**Q8.** Marking points:

- Consequence-based reasoning defined, with utilitarianism (1 mark)
- Rule-based reasoning defined (1 mark)
- Pfleeger's four cells: egoism, utilitarianism, individual rules, universal rules (2 marks)
- Strengths and weaknesses compared, and the advice to use both (1 mark)

Model answer: Consequence-based reasoning judges an action by its results. The right action is the one that produces the best overall consequences. Rule-based reasoning judges an action by whether it follows moral rules or duties, such as "do not lie" and "respect privacy", whatever its results. Pfleeger divides each approach by whose interests or rules count. Consequence-based and individual is egoism: choose what is best for me. Consequence-based and universal is utilitarianism: add up the benefits and harms to everyone affected and choose the greatest net good. Rule-based and individual uses rules a person has learned from religion, family or experience. Rule-based and universal uses rules that every rational person would accept for everyone, as in Kant's universal law. Consequence-based reasoning is practical because it weighs real costs and benefits, but outcomes are hard to predict and score, and it can sacrifice a minority for the majority. Rule-based reasoning protects rights even when breaking them would be useful, but rules can conflict and can ignore terrible outcomes. So a good analysis uses both. When they agree, the decision is strong; when they disagree, the analyst must justify which to follow.

**Q9.** Marking points:

- Personal privacy defined, with an example (1.5 marks)
- Data gathering defined, with ways data is gathered (1.5 marks)
- Ethical questions: knowledge, consent, proportion (1 mark)
- Combining data: inference reveals more than each piece (1 mark)

Model answer: Personal privacy is a person's right to control information about themselves and to be left alone. An ethical issue arises when information is used in a way the person did not expect or would not accept, even where the law allows it, for example when a warden shares a student's medical certificate in a group chat. Data gathering is the collection of data about people, often automatically: website cookies, mobile-app permissions, loyalty cards, CCTV and location tracking. The ethical questions are whether people know their data is gathered, whether they agreed, and whether the amount gathered is in proportion to the need: a torch app has no need for contacts or location. Combining data makes the problem worse. Each piece may seem harmless, but together they can reveal much more. Unit 4 called this inference: from data that is not sensitive one can work out data that is. A person's location at night and in the day reveals their home and workplace; adding purchases may reveal health or religion. So data that was gathered for one harmless purpose can, when combined, cause serious harm.

**Q10.** Marking points: about 1.5 marks for each issue (definition, ethical question, Nepali example), plus 0.5 mark for clear expression.

Model answer: **Access rights** are permissions to read, change or use a resource. The ethical question is who should have access, and whether using access you happen to have is always right. Example: a telecom employee in Kathmandu with database rights for maintenance looks up a politician's call records out of curiosity. He had the access, but using it for a personal purpose is wrong. **Access costs** are the price, in money, equipment or skill, of using information and IT services. When costs are high, poor, rural, older or disabled people are excluded, which is called the digital divide. Example: a government scholarship form available only through a mobile app excludes students in remote districts with weak internet. **Liability** is legal or moral responsibility for harm caused by a product or service. Example: a bug in a cooperative's software double-charges members' loan interest. The vendor may point to a "no warranty" licence, but morally the developers and the company that sold the system without enough testing share responsibility.

**Q11.** Marking points:

- Need: personal data held by others; copyright, trade secret and crime law do not protect it; power imbalance between people and organizations (2 marks)
- Privacy Act 2075: scope, consent and purpose, security, disclosure, surveillance, remedies and penalties (3 marks)
- GDPR: seven principles, rights, 72-hour notice, fines, reach beyond the EU (2 marks)
- Comparison (1 mark)
- Evaluation with a justified conclusion (2 marks)

Model answer: Every day, organizations collect our names, phone numbers, locations and health records. This personal data is about us but is held by others. Copyright does not protect facts, trade secret law protects only the company's own secrets, and computer-crime law punishes only the attacker who steals data, not the organization that collected too much or kept it carelessly. People also have little power to bargain with large organizations. Data-protection law fills this gap by giving people rights and organizations duties.

Nepal's Constitution (2015) makes privacy a fundamental right in Article 28. The Privacy Act 2075 (2018) puts this right into detail. It covers the privacy of the body, family, residence, property, documents, communication, character and personal information, including electronic data. Personal information may be collected only with consent or where a law allows, and used only for the purpose for which it was collected. It must be protected and must not be given or sold to others without consent. Sensitive information such as caste, religion, political belief and health gets special protection. CCTV in public places needs notice. A person whose privacy is breached may complain and claim compensation, and offenders face up to three years in prison, a fine, or both.

The EU's GDPR, which applies since 25 May 2018, is more detailed. It has seven principles: lawfulness, fairness and transparency; purpose limitation; data minimization; accuracy; storage limitation; integrity and confidentiality; and accountability. It gives people the rights of access, correction, erasure and objection. It requires breaches to be reported to the authority within 72 hours, and allows fines up to €20 million or 4% of worldwide turnover, whichever is higher. It applies to any organization in the world that serves people in the EU, including Nepali firms.

Both laws rest on consent, purpose and security. GDPR adds explicit principles such as minimization and storage limitation, a fixed breach deadline, an independent supervisory authority and very large fines; the Privacy Act's penalties are small.

In my evaluation, Nepal's laws are a good start but not enough for a growing digital economy. The rights exist, but there is no single, independent data-protection authority to receive complaints and audit organizations, no general duty to report breaches within a fixed time, and fines are too low to change the behavior of large companies. The ETA's offences are aimed at attackers, not at careless data controllers. Nepal should add a breach-notification duty, a dedicated regulator, and penalties linked to turnover, following the GDPR model, so that Nepali firms can also win clients who demand GDPR-level protection.

**Q12.** Marking points:

- Facts and issues: personal privacy, data gathering, sensitive health data, the IT head's access rights (2 marks)
- Stakeholders and at least three options (1 mark)
- Consequence-based analysis with stakeholders' benefits and harms (2 marks)
- Rule-based analysis: consent, purpose limitation, honesty, avoid harm, duty of confidentiality (2 marks)
- Law and re-identification (inference) risk (2 marks)
- Justified recommendation (1 mark)

Model answer: **Facts and issues.** The IT head controls patient records and is offered Rs 5 lakh for records without names. The issues are personal privacy and data gathering, because health data is sensitive personal information; access rights, because his access was given for running hospital systems, not for selling data; and possibly harmful actions.

**Stakeholders.** Patients, the hospital, the IT head, the pharmaceutical company, and society, which may benefit from research.

**Options.** (a) Sell the records as offered. (b) Refuse. (c) Refer the request to the hospital management and ethics committee, which may share properly de-identified data under a research agreement with patient consent or approval, and with no personal payment.

**Consequences.** (a) The IT head and the company gain, and research may benefit society, but patients face serious harm if they are re-identified, and the hospital loses trust and may face legal action. (b) No harm to patients, but the research benefit is lost. (c) Research benefit is kept, patients are protected by controls, and the hospital keeps trust. Scoring benefits and harms for all stakeholders gives (c) the highest total.

**Rules.** Selling the data breaks the rule of respecting privacy (no consent for this new purpose), honesty (the patients and hospital are not told), avoiding harm, and the duty of confidentiality of a person who handles records. Taking personal payment for an employer's data is also a breach of the employee's duty (Unit 6). Option (c) keeps the rules if consent or proper approval is obtained.

**Law and re-identification.** The Privacy Act requires consent and purpose limitation for personal information, and health data is sensitive; the ETA's confidentiality duty applies to people who handle records. Removing names is not enough: as Unit 4 showed with inference, age, ward, diagnosis and dates can identify a patient in a small city, especially when combined with other data. So the "anonymized" records are still personal data.

**Recommendation.** The IT head should refuse the personal payment and refer the request to the hospital's management and ethics committee (option c). Consequence-based and rule-based reasoning agree on this. Any data shared must be minimized, properly de-identified and covered by a written agreement.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit, on the law and computer security, and on ethical issues, ethical reasoning and case studies.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): legal, ethical and professional issues in information security, including codes of ethics.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a more formal treatment of security policy, which links rules to the legal duties in this unit.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): background on the cryptography and digital signatures that the ETA gives legal force.

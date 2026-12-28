# Unit 6: Administered Security

## Learning objectives
By the end of this unit you will be able to:

1. List the contents of a security plan and explain the role of business continuity and incident response plans. *(Remember)*
2. Calculate single loss expectancy, annualized loss expectancy and risk leverage, and use them to decide whether a control is worth its cost. *(Apply)*
3. Describe the purpose, audience, contents and qualities of an organizational security policy. *(Understand)*
4. Choose physical controls for natural disasters, power problems, theft and interception of information. *(Apply)*
5. Compare copyright, patents and trade secrets as ways to protect programs and data. *(Analyze)*
6. Explain why information is hard to treat as property, and who owns software written by an employee. *(Understand)*
7. Evaluate a software failure in terms of warranty, liability and responsible disclosure. *(Evaluate)*
8. Explain why computer crime needs its own laws and why it is hard to prosecute. *(Understand)*

## Before you start
This unit uses ideas from earlier units:

- **Assets, vulnerabilities, threats and controls**, and the methods of defense (prevent, deter, deflect, detect, recover), from Unit 1.
- **Security policy** as the rules a trusted operating system enforces, from Unit 3.
- **Firewalls and intrusion detection systems (IDS)**, from Unit 5.

::: check
1. Define vulnerability, threat and control, and give one example of each for a college library system.
2. Name the five methods of defense from Unit 1.
3. What does an intrusion detection system do that a firewall does not?
:::

## The big picture
Units 2 to 5 gave you strong tools: encryption, secure programs, database controls and firewalls. Yet the manager of a savings cooperative still asks plain questions. How much should we spend on security? Who is responsible? What happens if the office floods? Can we sue the vendor if its software fails? Is copying our database a crime? Technology does not answer these questions. **Administration** and **law** do.

The first half of this unit (6.1 to 6.4) is *administering security*: planning, measuring risk in money, writing policy, and protecting the building. The second half (6.5 to 6.9) is the *general law* around computing: who owns programs and data, and what happens when software fails or a crime is committed. Figure 6.1 shows how the topics fit together.

```mermaid
%% caption: Figure 6.1 — Concept map of Unit 6
mindmap
  root((Administered security))
    Administering security
      Security plan
      Risk analysis and ALE
      Security policy
      Physical security
    Law
      Copyright, patents, trade secrets
      Information as property
      Employee and employer rights
      Software failures
      Computer crime
```

## 6.1 Security planning
A college buys a firewall, then antivirus, then CCTV, each after a scare. Two years later nobody knows who owns which control, what is still unprotected, or what to do when ransomware arrives. Security bought piece by piece, without a plan, leaves gaps.

::: definition
A **security plan** is a document that describes how an organization will meet its security needs: what it has now, what it requires, which controls it will use, who is responsible, and when each step will happen. It is reviewed and updated regularly.
:::

In plain words: a security plan is the organization's map from "where we are" to "where we must be", with names and dates.

### What a plan contains
Pfleeger lists seven parts (Figure 6.2):

1. **Policy**: the goals of security and the organization's commitment (6.3).
2. **Current state**: what assets exist, what is already protected, and the risks found by a risk analysis (6.2).
3. **Requirements**: what security the organization needs, stated as needs, not as products.
4. **Recommended controls**: the controls that meet each requirement.
5. **Accountability**: who is responsible for each control and each asset.
6. **Timetable**: when each control will be in place, in order of priority.
7. **Continuing attention**: how and when the plan will be reviewed.

```mermaid
%% caption: Figure 6.2 — The seven parts of a security plan
flowchart LR
  P[Policy] --> C[Current state] --> R[Requirements] --> RC[Recommended controls]
  RC --> A[Accountability] --> T[Timetable] --> CA[Continuing attention]
  CA -. review .-> C
```

The dotted arrow is the most forgotten part: a plan is a cycle, not a file kept in a drawer. A **security planning team** writes it, with members from management, IT, users, and building staff. Its most important task is **commitment**: senior management must accept the plan, fund it and enforce it.

### Two special plans
::: definition
A **business continuity plan (BCP)** describes how the organization keeps its critical work going during a long, serious disruption, such as a fire or flood. An **incident response plan** describes what to do during a security incident: who is called, how the damage is contained, how evidence is kept, and how the system is restored.
:::

| Criterion | Business continuity plan | Incident response plan |
|---|---|---|
| Event | Long, catastrophic disruption | A security incident (break-in, malware, leak) |
| Main question | How do we keep working? | How do we stop, investigate and recover? |
| Example | Moving the cooperative's work to a branch after a flood | Disconnecting an infected PC and restoring from backup |

Steps in writing a BCP:

1. **Business impact assessment**: list the critical activities and what each hour of outage costs.
2. **Strategy**: choose how each activity continues, such as a backup site or manual work.
3. **Plan**: write who does what, test it, and keep it up to date.

Stages of incident response:

1. **Response team**: named people with authority to act are called at once.
2. **Containment**: limit the damage, for example by disconnecting the affected machine, while keeping evidence.
3. **Review after the incident**: find the cause and update the controls and the plan.

::: {.example title="Turning one requirement into plan lines"}
The cooperative from Unit 1, Q12, must "restore member records within one working day after any loss".

1. **Current state**: one server, backup on a second disk in the same server.
2. **Requirement**: records restorable within one working day.
3. **Control**: a weekly offline backup kept at the branch office, and a monthly restore test.
4. **Accountability**: the IT officer runs it; the manager signs the test report.
5. **Timetable**: in place within 30 days. **Continuing attention**: reviewed every six months.
:::

::: misconception
**"The security plan is the list of products we bought."** Products are only the controls. A plan also states requirements, responsibility, a timetable and review. Without those, nobody notices when a control stops working.
:::

::: keyidea
A security plan states policy, current state, requirements, controls, accountability, timetable and continuing review, and it works only with management's commitment.
:::

::: check
1. Why does a security plan state requirements separately from controls?
2. Which part of a plan is missing if a backup has existed for two years but no one has ever tested a restore?
3. A fire destroys a bank branch. Which plan tells staff how to keep serving customers?
:::

## 6.2 Risk analysis
The cooperative's manager has Rs 100,000 for security this year. One vendor sells monitoring for Rs 400,000. Is it worth it? "Security is important" is not an answer. A manager needs a number that can be compared with cost.

::: definition
**Risk** is the possibility of loss: a threat exploiting a vulnerability to harm an asset. **Risk analysis** is the process of identifying assets, their vulnerabilities and threats, estimating how likely and how costly each loss is, and comparing that with the cost of controls.
:::

In plain words: risk analysis puts a price on "what could go wrong", so you spend on the risks that matter most.

### The steps
Pfleeger gives six steps (Figure 6.3):

1. Identify the assets.
2. Determine the vulnerabilities.
3. Estimate the likelihood of exploitation.
4. Compute the expected annual loss.
5. Survey applicable controls and their costs.
6. Project the annual savings of each control.

```mermaid
%% caption: Figure 6.3 — Steps of risk analysis
flowchart LR
  A[Identify assets] --> V[Find vulnerabilities] --> L[Estimate likelihood]
  L --> E[Expected annual loss] --> C[Controls and costs] --> S[Annual savings]
```

### The formulas
Pfleeger calls impact times likelihood the **risk exposure**. The widely used quantitative form (Whitman and Mattord) breaks it into two steps:

$$SLE = AV \times EF \qquad ALE = SLE \times ARO$$

Here **AV** (asset value) is the money value of the asset, in rupees. **EF** (exposure factor) is the fraction of that value lost in one incident, from 0 to 1. **SLE** (single loss expectancy) is the loss from one incident, in rupees. **ARO** (annualized rate of occurrence) is how many times the incident is expected per year; once in five years is 0.2. **ALE** (annualized loss expectancy) is the expected loss per year, in rupees.

A control is worth buying when it saves more than it costs:

$$\text{net benefit} = ALE_{before} - ALE_{after} - \text{cost} \qquad \text{risk leverage} = \frac{ALE_{before} - ALE_{after}}{\text{cost}}$$

$ALE_{before}$ and $ALE_{after}$ are the ALE without and with the control; **cost** is the control's yearly cost, in rupees. **Risk leverage** has no unit: above 1, the control saves more than it costs.

::: {.example title="Risk analysis for a savings cooperative"}
1. **Assets.** The member database server and its records, valued at Rs 2,500,000 (rebuilding records, lost business, fines). An office laptop with member files, Rs 150,000.
2. **Vulnerabilities and threats.** Staff open email attachments (ransomware); one disk holds everything (disk failure); laptops leave the office (theft).
3. **Likelihood and exposure.** Ransomware: EF 0.6, ARO 0.2. Disk failure: EF 0.3, ARO 0.2. Laptop theft: EF 1.0, ARO 0.5. These are the manager's estimates, not measurements.
4. **Expected annual loss.** The code below computes it: ransomware SLE = 2,500,000 × 0.6 = 1,500,000, ALE = 1,500,000 × 0.2 = 300,000. The total ALE is Rs 525,000.
5. **Controls.** An offline backup, tested monthly, costs Rs 80,000 a year; it lowers EF for ransomware from 0.6 to 0.1 and for disk failure from 0.3 to 0.05. Laptop disk encryption with a cable lock costs Rs 30,000 a year; it lowers the theft EF from 1.0 to 0.4 (only the hardware is lost).
6. **Savings.** Backup: ransomware ALE falls from 300,000 to 50,000 and disk failure from 150,000 to 25,000, a reduction of 375,000. Net benefit = 375,000 − 80,000 = 295,000; risk leverage = 375,000 / 80,000 = 4.69. Laptop control: ALE falls from 75,000 to 30,000, a reduction of 45,000; net benefit = 45,000 − 30,000 = 15,000; risk leverage = 45,000 / 30,000 = 1.5. Both are worth buying; the backup comes first.
:::

```python
# Annualized loss expectancy for the cooperative (amounts in rupees)
threats = [
    # name, asset value AV, exposure factor EF, annual rate ARO
    ("Ransomware",   2_500_000, 0.6, 0.2),
    ("Disk failure", 2_500_000, 0.3, 0.2),
    ("Laptop theft",   150_000, 1.0, 0.5),
]
total = 0
for name, av, ef, aro in threats:
    sle = round(av * ef)            # loss from one incident
    ale = round(sle * aro)          # expected loss per year
    total += ale
    print(f"{name:<13} SLE {sle:>9,}  ALE {ale:>7,}")
print(f"{'Total':<27}  ALE {total:>7,}")
```

```text
Ransomware    SLE 1,500,000  ALE 300,000
Disk failure  SLE   750,000  ALE 150,000
Laptop theft  SLE   150,000  ALE  75,000
Total                        ALE 525,000
```

::: {.try title="Your turn: the Rs 400,000 monitoring service"}
A monitoring service costs Rs 400,000 a year and lowers the ransomware ARO from 0.2 to 0.05. Assume no backup yet. The first step is done: the new ransomware ALE is 1,500,000 × 0.05 = 75,000.

1. Find the ALE reduction, the net benefit and the risk leverage.
2. Should the manager buy it? Explain.
:::

::: {.interactive file="risk-ale-calculator.html"}
Switch on **Offline backup** only and predict the net benefit before you look (the example gives it). Then also switch on **Monitoring service**. Predict: does the net benefit go up or down, and why? Check on the page.
:::

### For and against risk analysis
| Criterion | For | Against |
|---|---|---|
| Decisions | Gives a basis for spending and justifies it to management | Numbers look precise but are guesses (false precision) |
| Awareness | Makes staff think about assets and threats | Hard and slow to do well |
| Over time | Links security to business goals | Often filed and forgotten; threats change |

When numbers are too uncertain, organizations use **qualitative** analysis: likelihood and impact rated low, medium or high, and the high-high risks treated first.

::: misconception
**"ALE is the amount we will lose this year."** ALE is an average over many years. With ARO 0.2, most years have no ransomware loss and one year may lose Rs 1,500,000. ALE is for comparing risks and controls, not for predicting a single year.
:::

::: keyidea
ALE = AV × EF × ARO puts each risk in rupees per year; buy a control when its ALE reduction is larger than its cost (risk leverage above 1).
:::

::: check
1. A risk has SLE Rs 200,000 and happens once every four years. What is its ARO and its ALE?
2. Why might a manager still buy a control whose risk leverage is below 1?
3. Explain one reason why the result of a risk analysis can be misleading.
:::

## 6.3 Organizational security policies
New staff join the cooperative. May they install software? Use personal USB drives? Share passwords with a colleague on leave? If the answers live only in the manager's head, each person guesses differently.

::: definition
An **organizational security policy** is a high-level written statement, approved by management, of the organization's security goals, the responsibilities of people, and the rules for protecting its resources. It says *what* must be protected and *why*; procedures and standards say *how*.
:::

In Unit 3 a security policy was rules that an operating system enforces. Here it is rules that *people* follow.

### Purpose, audience and contents
Pfleeger says a policy has three **audiences**: **users** (what they may do), **owners** of data and systems (what they must protect), and **beneficiaries** such as customers (what protection they can expect). It contains:

- **Purpose**: why the organization needs security.
- **Protected resources**: which assets the policy covers.
- **Nature of the protection**: who may access what, how, and under what conditions.

A good policy has four qualities: **coverage** (it applies to all relevant situations), **durability** (it is written in general terms, so it survives new technology), **realism** (it can be carried out with today's resources), and **usefulness** (it is clear and short enough to be read and followed).

### Levels of policy
Whitman and Mattord describe three levels (Figure 6.4).

```mermaid
%% caption: Figure 6.4 — Three levels of security policy
flowchart TB
  E[Enterprise policy EISP] --> I[Issue-specific policy ISSP]
  I --> S[System-specific policy SysSP]
  S --> P[Procedures and standards]
```

| Level | Scope | Example |
|---|---|---|
| Enterprise (EISP) | Whole organization, set by management | "Member data is confidential and protected by all staff." |
| Issue-specific (ISSP) | One topic | Acceptable use of email and internet; USB drives |
| System-specific (SysSP) | One system | Firewall rules; who may read the loan table |

An **acceptable use policy** is a common issue-specific policy: it tells users what they may and may not do with the organization's computers and network.

::: {.example title="Checking a draft policy line"}
Draft: "All staff must use Kaspersky version 21 on Windows 10 PCs."

1. **Durability**: names a product and versions, so it breaks at the next upgrade.
2. **Coverage**: says nothing about laptops, phones or Linux servers.
3. **Rewrite** at the right level: EISP or ISSP says "All computers that handle member data must run up-to-date anti-malware software approved by the IT officer." The product name goes into a system-specific standard.
:::

::: misconception
**"A longer, stricter policy is a better policy."** People do not read or follow long, unrealistic rules. A short, realistic policy that staff actually follow protects more.
:::

::: keyidea
A security policy is management's written statement of what to protect and why, written for users, owners and beneficiaries, with coverage, durability, realism and usefulness.
:::

::: check
1. Name the three audiences of a security policy and what each needs from it.
2. Why should an enterprise policy avoid naming products?
3. Classify "Firewall must block inbound port 3389" as EISP, ISSP or SysSP.
:::

## 6.4 Physical security
In April 2015 the Gorkha earthquake damaged buildings across Nepal. An office whose server and its only backup sat in the same room lost both. No password or firewall helps when the building itself fails.

::: definition
**Physical security** is the protection of buildings, equipment, media and people from physical threats: natural disasters, power problems, human intruders and theft, and the interception of information through physical means.
:::

### The threats and their controls
**Natural disasters.** Floods, fire, earthquakes and landslides. Controls: keep servers off ground floors and basements in flood areas; use smoke detectors and gas-based fire suppression (water damages equipment); keep backup media in a fire-resistant safe; fix racks to walls; keep a backup in another town.

**Power.** Outages, **spikes** (brief high voltage) and **surges**. A **UPS** (uninterruptible power supply) gives battery power long enough for a clean shutdown; a generator runs longer; a **surge suppressor** blocks spikes. In Nepal, load-shedding (scheduled power cuts) made UPS units standard in offices.

**Human vandals and theft.** Guards, locks, card readers and CCTV control entry and record who came in. Cable locks and asset tags make laptops harder to carry away. Disk encryption makes a stolen laptop useless for its data.

**Interception of sensitive information.** Discarded paper and old disks leak data. Shred paper. **Overwrite** disks with random data before reuse; **degauss** (erase with a strong magnetic field) or physically destroy magnetic media that leave the organization. Screens and cables also leak **emanations** (radio signals that can be picked up nearby); **TEMPEST** is the name for standards that limit them, used mainly by governments.

### Backup and recovery sites
A **complete backup** copies everything; a **revolving backup** keeps several older copies in turn; a **selective backup** copies only files changed since the last backup. Keep at least one copy **offsite**. A **cold site** is a prepared room with power and network, where equipment must still be installed, so recovery takes days or weeks; a **hot site** has running equipment and recent data, ready within hours. Figure 6.5 shows the controls as layers around the server.

```mermaid
%% caption: Figure 6.5 — Physical controls in layers
flowchart LR
  B[Building: site choice, fire, flood] --> R[Room: locks, cards, CCTV]
  R --> E[Equipment: UPS, cable locks]
  E --> D[Data: encryption, shredding]
  D --> O[Offsite backup]
```

::: {.example title="Physical controls for the cooperative's office"}
The office is on the ground floor near a river in Pokhara.

1. **Flood**: move the server to the first floor; raise the network cabinet.
2. **Power**: a UPS sized for 15 minutes, with automatic shutdown software; a surge suppressor.
3. **Theft**: lock the server room; cable-lock and encrypt laptops.
4. **Interception**: shred loan forms; overwrite old disks before disposal.
5. **Recovery**: weekly offline backup kept at the branch office (6.1), so one disaster cannot destroy both copies.
:::

::: misconception
**"Deleting files or formatting a disk erases the data."** Deleting usually removes only the index entry; the data stays on the disk until overwritten and can often be recovered with free tools. Overwrite or destroy the disk.
:::

::: keyidea
Physical security protects against disasters, power problems, theft and leaking media; keep a tested backup somewhere that the same disaster cannot reach.
:::

::: check
1. Why is a water sprinkler a poor choice of fire control for a server room?
2. Compare a hot site and a cold site in cost and recovery time.
3. A college sells old PCs to a scrap dealer. What must it do first, and why?
:::

## 6.5 Protecting programs and data
A student team in Kathmandu writes a popular tuition-booking app. A company copies it screen by screen and sells it. Another firm reads its code and reuses its clever matching method. What, if anything, can the team stop? The answer depends on which legal protection applies.

::: definition
**Intellectual property** is a creation of the mind that the law lets its owner control. **Copyright** protects the original *expression* of an idea (code, text, music) from copying. A **patent** protects an *invention* (a new, useful and non-obvious device or process), including the way it works, not just one written form of it. A **trade secret** is business information that has value because it is kept secret, and the law protects it only while the owner keeps it secret.
:::

### Copyright
Copyright exists from the moment an original work is fixed in some form; registration helps in court but is not required in most countries. It protects the *expression*, not the idea: another programmer may write a new program that does the same thing. **Fair use** allows limited copying for teaching, criticism or research. Source and object code are both protected. In the USA copyright usually lasts for the author's life plus 70 years. Nepal's Copyright Act 2059 (2002) gives the author's life plus 50 years [verify].

### Patents
A patent must be applied for, examined and granted; the inventor must disclose the invention publicly. In return the owner can stop *anyone* from making or using it, even someone who invented it independently. Patents usually last 20 years from filing. Pure algorithms and mathematical formulas are generally not patentable; a process that uses one may be. In Nepal patents are registered under the Patent, Design and Trademark Act 2022 BS (1965) [verify].

### Trade secrets
A trade secret needs no registration, but the owner must take real steps to keep it secret: access control, staff agreements and **non-disclosure agreements (NDAs)**, contracts in which a person promises not to reveal secret information. Protection ends if the secret leaks or is found by **reverse engineering** (working out how a product works by studying it), which is legal. A search engine's ranking code is a typical trade secret.

| Criterion | Copyright | Patent | Trade secret |
|---|---|---|---|
| Protects | Expression of an idea | The invention (idea and how it works) | Secret information |
| Made public? | Not required (often published; secret code is still covered) | Yes, the design is disclosed | No |
| Registration | Not required (helps) | Required, slow and costly | None |
| Duration | Long (life + 50 or 70 years) | About 20 years | As long as it stays secret |
| Stops independent creation? | No | Yes | No |
| Typical software use | Code and manuals | A novel technical process | Algorithms in server-side code |

::: {.example title="Which protection for each part of the booking app?"}
1. **The source code**: copyright, automatic; it stops the copycat company, which copied the expression.
2. **The matching method**: a trade secret if it runs only on the team's server and staff sign NDAs; a patent only if it is a new, non-obvious technical process and the team can afford to file.
3. **The app's name and logo**: neither; this is a **trademark** (a registered name or symbol identifying a business).
4. **Conclusion**: the firm that reused the *method* after reading the code had access to the code, so the method was not secret; without a patent, the team cannot stop the idea being reused.
:::

::: misconception
**"Copyright protects my idea."** It protects only your expression. Anyone may write their own code for the same idea. Only a patent protects the working method of an invention, and only after it is granted; pure ideas and algorithms cannot be patented.
:::

::: keyidea
Copyright protects expression, a patent protects an invention for about 20 years in return for disclosure, and a trade secret lasts only while it stays secret.
:::

::: check
1. Why can a company not hold both a patent and a trade secret on the same invention?
2. A competitor reverse-engineers your app and copies its algorithm in new code. Which protection did you lose, and which never covered this?
3. Which protection would you choose for a game's graphics, and why?
:::

## 6.6 Information and the law
If someone steals your bicycle, you no longer have it. If someone copies your customer database, you still have it, yet you have lost something. Laws built for physical property struggle with this.

::: definition
**Information as an object** has five properties that make it unlike physical property (Pfleeger): it is **not depletable** (using it does not use it up); it **can be replicated** (copying leaves the original); it has **minimal marginal cost** (one more copy costs almost nothing); its **value is often time-dependent** (a stock tip is worthless tomorrow); and it is **often transferred intangibly** (over a network, with no physical object moving).
:::

### Legal issues for information
These properties create problems in several areas:

- **Information commerce**: how to sell software or data that buyers can copy for free. Answers: licenses, copy protection, online services.
- **Electronic publishing**: how authors get paid once their work is on the web.
- **Protecting data in a database**: a collection of facts may not be copyrightable when the facts themselves are public.
- **Electronic commerce**: proving a contract was made, and who made it, without paper and ink (digital signatures, Unit 2).

### Three kinds of law
::: definition
**Criminal law** deals with wrongs against society; the government prosecutes, and the penalty is a fine or prison. **Civil law** deals with disputes between people or organizations; the injured party sues and receives compensation. **Tort law** is the part of civil law for harm without a contract, such as **negligence** (failing to take the care a reasonable person would) or fraud; **contract law** is the part for broken agreements.
:::

| Criterion | Criminal law | Civil law (tort, contract) |
|---|---|---|
| Who brings the case | The government | The injured person or company |
| Purpose | Punish and deter | Compensate the victim |
| Result | Fine, prison | Payment of damages, order to stop |
| Example | Breaking into a bank server | Suing a vendor for a breach of contract |

::: {.example title="One leak, two kinds of case"}
An employee copies the cooperative's member list to a USB drive and sells it to a loan shark.

1. **Criminal**: unauthorized copying of data may be a computer offense; the police and government prosecute (6.9).
2. **Civil, contract**: the employee broke a signed confidentiality clause; the cooperative can sue for damages.
3. **Civil, tort**: a member harmed by the leak may sue the cooperative for negligence in protecting data.
4. **Why "theft" is awkward**: the cooperative still has the list (not depletable, replicated), so the law of theft for physical goods fits badly.
:::

::: misconception
**"If I don't take anything physical, it isn't stealing, so it isn't illegal."** Copying data can break copyright, contract, trade-secret and computer-crime laws at once.
:::

::: keyidea
Information can be copied without loss, at almost no cost, and moved invisibly, so laws use licenses, contracts and special computer-crime statutes, not ordinary theft law.
:::

::: check
1. Explain "minimal marginal cost" using an e-book.
2. Who brings the case, and what is the aim, in criminal law and in civil law?
3. Give one example of a tort related to computers.
:::

## 6.7 Rights of employees and employers
An MCA graduate writes a stock-control program at work, then leaves and sells it to other shops. The employer says the program is theirs. Who is right? Usually the employer, but the answer depends on the contract.

::: definition
**Work for hire** is a work created by an employee as part of their job, or by a contractor under an agreement saying so; the employer, not the creator, owns its copyright. An **employment contract** is the written agreement between employer and employee, which can state who owns inventions, what must be kept confidential, and limits after leaving.
:::

### Who owns what
Pfleeger lists the factors courts consider for work for hire: the employer supervises the work; the employer can dismiss the worker; the work is done on the employer's premises, with its equipment, during working hours; the worker is paid a salary; and the work is part of the job. The more of these apply, the stronger the employer's claim (Figure 6.6).

```mermaid
%% caption: Figure 6.6 — Deciding who owns a program
flowchart TB
  Q1{Contract states ownership?} -- yes --> C[Follow the contract]
  Q1 -- no --> Q2{Part of the job, with employer's time and tools?}
  Q2 -- yes --> E[Employer owns it]
  Q2 -- no --> Q4{Own time, own tools, unrelated to job?}
  Q4 -- yes --> O[Creator owns it: check the contract]
  Q4 -- no --> Q3{Contractor without agreement?}
  Q3 -- yes --> W[Creator usually owns it]
  Q3 -- no --> X[Unclear: get legal advice]
```

**Patents** belong to the inventor unless a contract assigns them, so employment contracts usually require employees to assign inventions made on the job. A **license** lets someone use a work while the owner keeps ownership: a contractor may keep copyright and license the program to the client.

Contracts also protect the employer's **trade secrets**: a confidentiality clause continues after the person leaves, and a **non-compete clause** stops them working for a competitor for a period. Courts in many countries limit non-compete clauses to reasonable times and places [verify].

Employees have rights too: to their own work done off duty with their own equipment and unrelated to the job; to privacy within limits set by the policy (6.3). In many countries, and as good practice in every policy (6.3), employees should be told in advance if their email is monitored; in some countries, such as the USA, employers may usually monitor company email without notice [verify].

::: {.example title="Three ownership cases"}
1. A salaried developer writes the bank's mobile app during office hours: **work for hire**, the bank owns it.
2. A freelancer builds a college website; the contract says nothing about ownership. The freelancer probably keeps copyright and the college has an **implied license** (permission understood from the deal, not written) to use it. The college should have written ownership into the contract.
3. A clerk, at home on weekends with her own laptop, writes a chess game unrelated to her job: she owns it, unless her contract claims all her inventions.
:::

::: misconception
**"I wrote the code, so it is mine."** For work done as part of your job, the employer is usually the legal owner, even though you are the author.
:::

::: keyidea
Work done as part of a job usually belongs to the employer; contracts decide the rest, so ownership, confidentiality and inventions should be written down before work starts.
:::

::: check
1. List three factors that suggest a program is a work for hire.
2. Why should a company that hires a freelancer put ownership in the contract?
3. What is the difference between owning a program and holding a license to use it?
:::

## 6.8 Software failures
On 19 July 2024 a faulty content update from the security vendor CrowdStrike crashed about 8.5 million Windows computers, grounding flights and closing hospital systems worldwide. Who pays? The answer lies in warranties, liability and the license the customers accepted.

::: definition
A **warranty** is a promise by the seller about the product's quality. Under **implied warranties** a product is **merchantable** (fit for ordinary use) and **fit for a particular purpose**: the buyer made a special use known to the seller and relied on the seller's skill to choose a suitable product. **Liability** is legal responsibility to pay for harm caused. A **disclaimer** in a license limits the seller's warranty and liability.
:::

### Selling correct software
Physical goods carry implied warranties in most countries. Software is usually *licensed*, not sold, and licenses almost always disclaim warranties ("provided as is") and limit liability to the price paid. Courts have often accepted these limits, especially for businesses. In the USA, the **Uniform Computer Information Transactions Act (UCITA)** proposed rules for software licenses that favored vendors; only Maryland and Virginia adopted it [verify].

A buyer of faulty software first asks for a **remedy**: a refund, a repair or replacement (the vendor fixes the software), or damages (money for the harm). If the vendor refuses, the customer has these routes:

- **Contract**: the vendor did not supply what the contract promised.
- **Tort (negligence or product liability)**: **product liability** is the maker's responsibility for harm from a dangerous product. The vendor failed to take reasonable care, or the product was dangerous. This is strongest when people are injured, as with the **Therac-25** radiation machine, whose software errors gave massive overdoses to patients in the 1980s.

### Reporting software flaws
Who should be told about a flaw, and when? The vendor wants time to fix it quietly; users want to know quickly so they can protect themselves. **Responsible disclosure** (also called coordinated disclosure) balances the two: the finder tells the vendor privately, the vendor gets a fixed time to release a patch, and then the details are published (Figure 6.7). Google's Project Zero, for example, gives vendors 90 days.

```mermaid
%% caption: Figure 6.7 — Responsible disclosure of a software flaw
sequenceDiagram
  participant F as Finder
  participant V as Vendor
  participant U as Users
  F->>V: Private report
  V-->>F: Acknowledge
  V->>U: Patch released
  F->>U: Details published
```

::: {.example title="Analyzing the CrowdStrike outage"}
1. **The failure**: a configuration update for the Falcon sensor had an error that crashed Windows at start-up; it was pushed to all customers at once.
2. **Warranty**: the license limited warranties; customers had accepted it.
3. **Liability**: contracts capped liability, usually at the fees paid. Some large customers (for example Delta Air Lines) sued anyway, arguing gross negligence, which such caps may not cover [verify].
4. **Lesson for buyers**: read the license; negotiate **service levels** (contract promises about uptime and support); insist on staged roll-out of updates (a few machines first).
:::

::: misconception
**"If software fails, the vendor must pay for all the damage."** Most licenses disclaim warranties and cap liability. Without a negotiated contract, a customer may recover only the license fee, or nothing.
:::

::: keyidea
Software usually comes with disclaimed warranties and capped liability, so buyers protect themselves through contracts, and flaws are best handled by responsible disclosure.
:::

::: check
1. Explain merchantability and fitness for a particular purpose.
2. Why do security researchers wait before publishing details of a flaw? Why not wait forever?
3. Why is a negligence case stronger for Therac-25 than for a word processor that loses a document?
:::

## 6.9 Computer crime
A hacker in one country breaks into a bank in a second country through servers in a third. Which country's police act? Which law was broken? Computer crime raises questions that older criminal law never asked.

::: definition
**Computer crime** is a crime in which a computer is the target (breaking in, damaging data) or the main tool (fraud, forgery, distributing illegal material). **Cybercrime** is often used for the same idea when the internet is involved.
:::

### Why computer crime needs its own laws
Pfleeger gives these reasons:

- **Rules of property**: theft laws assume a physical object; copied data is not "taken".
- **Rules of evidence**: courts prefer original documents; computer records are easy to change, so a **chain of custody** (a record of who handled the evidence and when) is needed.
- **Threats to integrity and confidentiality**: reading or changing data may harm no physical thing, so older laws did not cover it.
- **Value of data**: how to price a stolen database or a lost hour of service.
- **Acceptance of computer terminology**: laws written before computers do not say whether a program, a file or an electronic signature counts as property or a document. For example, simply entering a computer without permission (hacking) was not a crime until laws named it.

### Why it is hard to prosecute
Courts, police and juries may not understand the technology. There are no fingerprints, only logs that may be faked or erased. Assets are intangible and hard to value. Computer crime has little political impact, so it gets low priority. The case is complex: many systems, logs and steps to explain. Victims often stay quiet to protect their reputation. Attacks cross borders, and the attacker may be a juvenile.

### Example laws
The US **Computer Fraud and Abuse Act** (first passed in 1984, expanded as the Computer Fraud and Abuse Act in 1986, amended since) makes unauthorized access to protected computers a crime. The **Council of Europe Convention on Cybercrime** (Budapest, 2001) is the main international treaty; its members agree on common offenses and cooperate across borders. In Nepal, the Electronic Transactions Act 2063 (2008) lists computer offenses, such as unauthorized access and damaging a computer system [verify]; Unit 7 covers it with the privacy laws.

| Criterion | Ordinary theft | Computer crime |
|---|---|---|
| Object | Physical, unique | Data, copyable |
| Evidence | Fingerprints, witnesses | Logs, disk images |
| Location | One place | Often several countries |
| Victim notices? | At once | Maybe months later |

::: {.example title="Preserving evidence after a break-in"}
The college finds altered marks.

1. **Do not switch off or "clean" the server**: memory contents and timestamps are evidence.
2. **Copy** the disk to a **forensic image** (an exact bit-for-bit copy of a disk) and record its hash (Unit 2), so later changes can be detected.
3. **Record the chain of custody**: who copied it, when, where it is stored.
4. **Report** to the police and follow the incident response plan (6.1).
:::

::: misconception
**"Just looking at data without changing it is not a crime."** Unauthorized access alone is an offense under laws such as the US Computer Fraud and Abuse Act.
:::

::: keyidea
Computer crime needs its own laws because data is intangible, copyable and moves across borders, and convicting criminals depends on carefully preserved digital evidence.
:::

::: check
1. Give two reasons why computer crime is harder to prosecute than ordinary theft.
2. Why is a chain of custody needed for digital evidence?
3. What does the Convention on Cybercrime add that one country's law cannot?
:::

## Connections
This unit is the administrative layer over everything before it. The controls of Units 2 to 5 (encryption, secure code, database access control, firewalls and IDS) become the "recommended controls" of a security plan, chosen by risk analysis and required by policy. Unit 1's assets, threats and methods of defense are the raw material of a risk analysis.

Unit 7 continues the legal story: data-protection laws, with Nepal's Electronic Transactions Act 2063 and Individual Privacy Act 2075, and ethical issues such as privacy, access rights, piracy and liability. It refers back here for copyright, patents and trade secrets. In industry, risk analysis and policy writing are core work for security officers, auditors and standards such as **ISO/IEC 27001** (an international standard for managing information security).

## Summary
- A security plan states policy, current state, requirements, recommended controls, accountability, timetable and continuing attention, and needs management's commitment.
- Risk analysis identifies assets, vulnerabilities and likelihood, then computes SLE = AV × EF and ALE = SLE × ARO; a control is worth buying when its ALE reduction exceeds its cost.
- A security policy is written for users, owners and beneficiaries, and should have coverage, durability, realism and usefulness.
- Physical security covers natural disasters, power, theft and leaking media; an offsite, tested backup is the last line of defense.
- Copyright protects expression, patents protect inventions in return for disclosure, and trade secrets last only while secret.
- Information is not depletable, copyable at almost no cost and moved intangibly, which makes ordinary property law fit badly.
- Work done as part of a job usually belongs to the employer; contracts should settle ownership and confidentiality.
- Software licenses usually disclaim warranties and cap liability; flaws are best reported by responsible disclosure.
- Computer crime needs its own laws and careful evidence handling, and often crosses national borders.

## Key terms
| Term | Meaning |
|---|---|
| Security plan | Document of policy, current state, requirements, controls, responsibilities, timetable and review |
| Business continuity plan | How critical work continues during a long, serious disruption |
| Incident response plan | What to do during a security incident |
| Risk analysis | Pricing threats to assets and comparing them with control costs |
| SLE | Single loss expectancy: AV × EF, the loss from one incident |
| ALE | Annualized loss expectancy: SLE × ARO, expected loss per year |
| ARO | Annualized rate of occurrence: expected incidents per year |
| Risk leverage | ALE reduction divided by the control's cost |
| Security policy | Management's written statement of what to protect, why, and who is responsible |
| Physical security | Protecting buildings, equipment, media and people from physical threats |
| Copyright | Protection of the expression of an idea |
| Patent | Protection of a new, useful, non-obvious invention, for about 20 years |
| Trade secret | Valuable information protected while it is kept secret |
| Work for hire | Work made as part of a job, owned by the employer |
| Warranty | A seller's promise about a product's quality |
| Liability | Legal responsibility to pay for harm caused |
| Responsible disclosure | Telling the vendor privately and publishing after a fixed time |
| Computer crime | A crime with a computer as the target or main tool |

## Practice questions

### Short answer
**Q1.** List the seven parts of a security plan. *[2 marks · Remember]*

**Q2.** An asset worth Rs 800,000 loses a quarter of its value in each incident, which happens twice a year. Compute its SLE and ALE. *[2 marks · Apply]*

**Q3.** State the four qualities of a good security policy. *[2 marks · Remember]*

**Q4.** Differentiate copyright and patent in two points. *[2 marks · Understand]*

**Q5.** What is work for hire? *[2 marks · Remember]*

**Q6.** What is responsible disclosure? *[2 marks · Understand]*

### Medium answer
**Q7.** Explain the steps of risk analysis. Give two arguments for and two against it. *[5 marks · Understand]*

**Q8.** Explain the physical threats to a data center in Kathmandu and suggest a control for each. *[5 marks · Apply]* *(links Unit 1)*

**Q9.** Explain the characteristics of information that make it hard to protect by law. *[5 marks · Understand]*

**Q10.** Why is a separate category of law needed for computer crime? Why are computer criminals hard to prosecute? *[5 marks · Analyze]* *(links Unit 5)*

### Long answer
**Q11.** Compare copyright, patents and trade secrets for protecting software. For a company that runs a recommendation algorithm on its own servers, evaluate which protection fits best. *[10 marks · Evaluate]*

**Q12.** *Case study.* A hospital in Biratnagar keeps patient records on one server, valued at Rs 4,000,000. The IT head estimates that ransomware would destroy half the value each time and strikes once every four years. Option A, an offline backup system, costs Rs 150,000 a year and lowers the exposure factor to 0.05. Option B, a managed firewall and IDS service, costs Rs 450,000 a year and lowers the rate to once every ten years. Compute the ALE before and after each option, the net benefit and risk leverage, recommend one, and outline the security plan entries and policy statements that would support your choice. *[10 marks · Evaluate]* *(links Unit 5)*

## Answers

### Before you start
1. Vulnerability: a weakness that could be used to cause harm, e.g. the library's admin account still uses its default password. Threat: circumstances that could cause harm, e.g. a student who wants to erase overdue fines. Control: an action or device that reduces a vulnerability, e.g. changing the default password and enabling lockout.
2. Prevent, deter, deflect, detect and recover.
3. A firewall filters traffic by rules, allowing or blocking it. An IDS watches traffic or system activity for signs of an attack and raises an alert, so it detects attacks that the firewall let through or that come from inside.

### 6.1 Security planning
1. Requirements state what security is needed, independent of any product. Controls are one way to meet them. Keeping them separate lets the team choose the best control, replace it later, and check whether each requirement is actually met.
2. Continuing attention (review and testing), and arguably accountability: no one was responsible for checking that the backup can be restored.
3. The business continuity plan.

### 6.2 Risk analysis
1. ARO = 1/4 = 0.25. ALE = 200,000 × 0.25 = Rs 50,000 a year.
2. Because of things the ALE does not capture: a law may require the control; one incident could ruin the organization's reputation or put lives at risk; or the ALE estimates are uncertain and the manager prefers to be cautious.
3. The figures (asset values, EF, ARO) are estimates, but the result looks precise, giving false confidence. Also, threats change, so an old analysis may no longer be true.

**Your turn:** The ALE reduction is 300,000 − 75,000 = 225,000. The net benefit is 225,000 − 400,000 = −175,000. The risk leverage is 225,000 / 400,000 = 0.56. The manager should not buy it: it costs more each year than the loss it prevents. The offline backup reduces the ransomware ALE more (by 250,000) for far less money.

### 6.3 Organizational security policies
1. Users: what they may and may not do. Owners: what they must protect and how. Beneficiaries (such as customers): what protection they can expect.
2. Products and versions change often. A policy that names them must be rewritten at every upgrade, so it loses durability. Product names belong in system-specific standards.
3. System-specific policy (SysSP): it is a rule for one system, the firewall.

### 6.4 Physical security
1. Water damages electrical equipment and the data on it, and can cause short circuits. Gas-based suppression puts out the fire without destroying the equipment.
2. A hot site has running equipment and recent data, so work resumes within hours, but it is expensive. A cold site has only space, power and network; it is cheap but needs days or weeks to install equipment and restore data.
3. It must overwrite the disks with random data, degauss them, or remove and destroy them. Deleting or formatting leaves the data recoverable, so student and staff records could leak.

### 6.5 Protecting programs and data
1. A patent requires the invention to be disclosed publicly, so it can no longer be secret.
2. You lost trade-secret protection, because reverse engineering is legal and the secret is now known. Copyright never covered this, because the competitor wrote new code: they copied the idea, not your expression.
3. Copyright: the graphics are original creative expression, protected automatically, for a long time, without the cost of registration; a patent does not apply to artistic works.

### 6.6 Information and the law
1. Writing the book costs a lot, but once it exists, one more copy of the e-book costs the publisher almost nothing. So price cannot be based on the cost of each copy, and unauthorized copies are cheap to make.
2. Criminal law: the government brings the case, to punish and deter. Civil law: the injured person or organization brings the case, to get compensation.
3. Negligence: a company fails to patch a known flaw, and customer data is stolen, harming the customers. (Fraud by a fake website is another.)

### 6.7 Rights of employees and employers
1. Any three: the employer supervises the work; the employer can dismiss the worker; the work is done on the employer's premises, with its equipment, in working hours; the worker is paid a salary; the work is part of the job.
2. Without a written agreement a freelancer is not an employee, so the freelancer usually keeps the copyright. The contract makes the company the owner, or gives it a clear license.
3. The owner holds the copyright and can copy, change, sell and license the program. A licensee may only use it in the ways the license allows.

### 6.8 Software failures
1. Merchantability: the product is fit for the ordinary use of such products. Fitness for a particular purpose: the product is suitable for a specific use that the buyer made known to the seller, who knew the buyer relied on the seller's skill.
2. They wait so that the vendor can release a patch before attackers learn the details, protecting users. They do not wait forever because without a deadline a vendor may never fix the flaw, and users stay exposed without knowing it.
3. Therac-25 caused physical injury and death, and its software controlled a dangerous machine, so a duty of care and serious harm are clear. A lost document is economic harm, usually covered by the license's disclaimer.

### 6.9 Computer crime
1. Any two: courts and police may not understand the technology; there is little physical evidence and logs can be altered; data is hard to value; victims hide incidents; attackers are often in other countries.
2. Digital evidence is easy to change. A record of who handled it and when, with hashes, shows the court that it was not altered after it was collected.
3. Agreement between countries on what is an offense, and cooperation between their police across borders, which one country's law cannot force.

### Practice questions
**Q1.** Policy; current state (risk analysis); requirements; recommended controls; accountability; timetable; continuing attention.

**Q2.** EF = 0.25, so SLE = 800,000 × 0.25 = Rs 200,000. ARO = 2, so ALE = 200,000 × 2 = Rs 400,000 a year.

**Q3.** Coverage (applies to all relevant situations), durability (stays valid as technology changes), realism (can be carried out with available resources) and usefulness (clear and short enough to be followed).

**Q4.** (1) Copyright protects the expression of an idea; a patent protects the invention itself, including the way it works, not just one written form of it. (2) Copyright is automatic and lasts for the author's life plus 50 or 70 years; a patent must be applied for and granted, and lasts about 20 years. (Also: a patent stops independent invention; copyright does not.)

**Q5.** Work created by an employee as part of their job (or by a contractor under an agreement that says so). The employer, not the person who created it, owns the copyright.

**Q6.** A way of reporting a software flaw: the finder tells the vendor privately, the vendor gets a fixed time (for example 90 days) to release a patch, and then the details are published.

**Q7.** Marking points:

- Six steps named and briefly explained (3 marks)
- Two arguments for (1 mark)
- Two arguments against (1 mark)

Model answer: Risk analysis puts a value on possible losses so that security spending can be planned. First, **identify the assets**: hardware, software, data, people and the services the organization depends on, with their value. Second, **determine the vulnerabilities**: for each asset, what weaknesses could a threat use, such as staff who open attachments or a single disk. Third, **estimate the likelihood of exploitation**: how often each threat is expected to succeed, for example once in five years (ARO 0.2). Fourth, **compute the expected annual loss**: SLE = AV × EF is the loss from one incident, and ALE = SLE × ARO is the expected loss per year. Fifth, **survey the applicable controls and their costs**, such as backups, training and encryption. Sixth, **project the annual savings of each control**: the ALE reduction minus the control's yearly cost; a control with risk leverage above 1 saves more than it costs.

For: it gives management a clear basis for decisions and justifies spending in money terms; it makes people think about assets and threats, improving awareness. Against: the figures are estimates, but they look precise, giving false confidence; and it is hard work, so the result is often filed and never updated while threats change.

**Q8.** Marking points: one mark per threat with a suitable control, up to five.

Model answer: **Earthquake**: Kathmandu lies in a seismic zone, as the 2015 Gorkha earthquake showed. Fix racks to the walls and floor, use a structurally sound building, and keep a backup copy in another city. **Fire**: use smoke detectors and gas-based suppression instead of water sprinklers, and fire-resistant safes for backup media. **Flood and water**: avoid basements; keep equipment off the floor and away from water pipes. **Power**: outages and spikes are common, so use a UPS for clean shutdown, a generator for long outages, and surge suppressors. **Theft and unauthorized entry**: guards, card readers and CCTV at the room entrance, cable locks, and disk encryption so stolen equipment does not reveal data. **Interception**: shred printouts; overwrite or degauss disks before disposal. In Unit 1 terms, disasters, power loss and theft are **interruption** threats (availability), and leaking media are **interception** threats (confidentiality).

**Q9.** Marking points: one mark per characteristic with explanation.

Model answer: Pfleeger lists five ways information differs from physical property. It is **not depletable**: using information does not use it up, so many people can use it at once. It **can be replicated**: a copy leaves the original in place, so the owner may not notice that it has been "stolen", and theft law, which assumes the owner lost the object, fits badly. It has **minimal marginal cost**: one more copy costs almost nothing, so unauthorized copies are cheap and pricing by copy is hard. Its **value is often time-dependent**: exam questions or a company's quarterly results are valuable before release and nearly worthless after, so protection must match that time. It is **often transferred intangibly**: it moves over networks with no physical object, so it is hard to see, trace or prove that a transfer happened. For these reasons the law protects information with copyright, patents, trade secrets, contracts and special computer-crime laws.

**Q10.** Marking points:

- Reasons a separate law is needed: property, evidence, integrity and confidentiality, value of data, acceptance of computer terminology (3 marks)
- Reasons prosecution is hard: lack of understanding, no physical evidence, intangible assets, little political impact, complex cases, juvenile attackers (2 marks)

Model answer: Older criminal law was written for physical objects. **Rules of property**: theft means taking an object away, but copying data leaves the owner with the original. **Rules of evidence**: courts want original documents; computer records can be changed without trace, so special rules and a chain of custody are needed. **Integrity and confidentiality**: reading or changing data may not damage any physical thing, so older laws did not cover it. **Value of data**: the value of a stolen database or lost service time is hard to set. **Acceptance of computer terminology**: old laws do not say whether a program, a file or an electronic signature counts as property or a document; for example, simply entering a computer without permission was not an offense until laws such as the US Computer Fraud and Abuse Act named it. Prosecution is hard because police, lawyers and judges may not understand the technology; there are no fingerprints, and logs can be faked or erased; assets are intangible; computer crime has little political impact, so it gets low priority; the cases are complex and hard to explain in court; victims often stay silent to protect their reputation; and attacks cross borders. As Unit 5 showed, attackers can hide behind spoofed addresses and chains of compromised hosts, so tracing them to one country and one person is difficult.

**Q11.** Marking points:

- Copyright explained: expression, automatic, long duration, does not stop independent creation (2 marks)
- Patent explained: novel, useful, non-obvious, disclosure, about 20 years, stops independent invention (2 marks)
- Trade secret explained: secrecy, NDAs, no registration, lost by leak or reverse engineering (2 marks)
- Comparison of the three on at least three criteria (2 marks)
- Evaluation for the server-side algorithm, with reasons (2 marks)

Model answer: **Copyright** protects the original expression of an idea. For software it covers source code, object code and manuals. It arises automatically when the work is written, lasts a long time (the author's life plus 50 or 70 years, depending on the country), and allows fair use for teaching and research. It does not protect the idea: anyone may write new code that does the same thing.

A **patent** protects an invention that is new, useful and non-obvious. The owner must apply, pay fees, and disclose the invention publicly. In return the owner can stop anyone from making or using it for about 20 years, even someone who invented it independently. Pure algorithms are generally not patentable, though a technical process using one may be. Patents are slow and costly to obtain and to defend.

A **trade secret** is information that is valuable because it is secret. It needs no registration and can last forever, but only while the owner takes real steps to keep it secret: access control, and non-disclosure agreements with staff. It is lost if the secret leaks or is found by legal reverse engineering, and it does not stop independent discovery.

In comparison, a patent requires the invention to be disclosed; copyright does not require publication, so code can be copyrighted and kept as a trade secret at the same time; a trade secret must stay hidden; registration is needed only for patents; duration is long for copyright, about 20 years for patents, and unlimited for trade secrets.

For a **recommendation algorithm that runs only on the company's servers**, a trade secret fits best. Customers never receive the code, so reverse engineering is difficult; protection lasts as long as the secret is kept; and nothing is disclosed to competitors. Copyright still protects the code automatically against direct copying, but not against a rival who writes their own version of the same method. A patent would require publishing the method, may not be granted for an algorithm, and lasts only about 20 years, which is long in a fast-moving field. The company should therefore keep the algorithm secret, restrict access to it, and require NDAs and confidentiality clauses in employment contracts (6.7).

**Q12.** Marking points:

- ALE before computed correctly (2 marks)
- ALE, reduction, net benefit and risk leverage for both options (3 marks)
- Recommendation justified with the numbers and non-numeric factors (2 marks)
- Plan entries: requirement, control, accountability, timetable, review (2 marks)
- Policy statements (1 mark)

Model answer: **Before**: AV = Rs 4,000,000, EF = 0.5, so SLE = Rs 2,000,000. ARO = 1/4 = 0.25, so ALE = 2,000,000 × 0.25 = Rs 500,000 a year.

**Option A (offline backup)**: EF falls to 0.05, so SLE = 4,000,000 × 0.05 = Rs 200,000 and ALE = 200,000 × 0.25 = Rs 50,000. Reduction = 500,000 − 50,000 = Rs 450,000. Net benefit = 450,000 − 150,000 = Rs 300,000. Risk leverage = 450,000 / 150,000 = 3.

**Option B (managed firewall and IDS)**: ARO falls to 1/10 = 0.1, so ALE = 2,000,000 × 0.1 = Rs 200,000. Reduction = 500,000 − 200,000 = Rs 300,000. Net benefit = 300,000 − 450,000 = −Rs 150,000. Risk leverage = 300,000 / 450,000 = 0.67.

**Recommendation**: choose Option A. It has a positive net benefit and a risk leverage of 3, while Option B costs more than it saves. Option A also helps against other threats, such as disk failure, fire and human error, which the ALE for ransomware alone does not count. Option B reduces how often attacks succeed, and for a hospital patient safety and confidentiality matter beyond money, so B could be reconsidered later if the budget grows or if a cheaper detection service is found; Unit 5's firewall and IDS remain useful, but here the backup gives far more protection per rupee.

**Security plan entries**: *Current state*: one server, no offline backup, ransomware ALE Rs 500,000. *Requirement*: patient records must be restorable within one day after any loss. *Control*: daily offline backup, with a copy stored at another site, and a monthly restore test. *Accountability*: the IT head runs backups; the hospital director reviews the test reports. *Timetable*: installed within one month. *Continuing attention*: risk analysis and plan reviewed every six months and after any incident. An incident response plan should say how to isolate infected machines and restore from backup.

**Policy statements**: "Patient records are confidential and critical; all staff share responsibility for protecting them." "Backups of critical systems are made daily, kept offline and offsite, and tested monthly." An acceptable use policy should forbid opening unexpected attachments and installing unapproved software.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit, covering security planning, risk analysis, organizational security policies, physical security, and the legal topics of 6.5 to 6.9.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): quantitative risk assessment with SLE, ARO and ALE, the levels of security policy, and contingency planning.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): security policies, and the legal and human issues around security administration.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): background on the technical controls that a security plan selects.

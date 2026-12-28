# Unit 1: Introduction

## Learning objectives
By the end of this unit you will be able to:

1. Define vulnerability, threat, attack and control, and state the principle of easiest penetration. *(Remember)*
2. Explain confidentiality, integrity and availability, and the elements security must protect. *(Understand)*
3. Classify computer criminals and analyze an attacker using method, opportunity and motive (MOM). *(Analyze)*
4. Choose controls for a small system and match each to a method of defense. *(Apply)*
5. Classify a real incident as interception, interruption, modification or fabrication, and name the security goal it breaks. *(Apply)*
6. Distinguish information security from network security with examples. *(Analyze)*

## Before you start
This unit uses ideas from earlier courses:

- **Operating systems**: users and file permissions, from your OS course.
- **Computer networks**: the TCP/IP model, packets, HTTP and HTTPS, and VPNs (encrypted connections into a remote network), from your networks course.
- **DBMS**: user privileges and backups, from your DBMS course.

::: check
1. On Linux, a file has permissions `rw-r-----`. Who can read it, and who can change it?
2. A student logs in to a website over HTTP on the hostel Wi-Fi. Why can another user on the same Wi-Fi possibly read the password, while with HTTPS they cannot?
3. Why does a bank take a backup of its database every day, even when nothing has gone wrong?
:::

## The big picture
Much of what we value now lives in computers: eSewa or Khalti wallets, exam marks, land records. Criminals go where the value is. In May 2017 the WannaCry ransomware (harmful software that locks data and demands payment) locked files in hospitals and offices worldwide within days. In 2020 attackers hid malicious code in a SolarWinds update that thousands of organizations installed.

This unit gives the vocabulary for the whole course (Figure 1.1); later units are *controls* for these threats.

```mermaid
%% caption: Figure 1.1 — Concept map of Unit 1
mindmap
  root((Computer security))
    Meaning
      Vulnerability, threat, attack, control
      C-I-A goals
      Easiest penetration
    Criminals
      Kinds of attacker
      Method, opportunity, motive
    Defense
      Prevent, deter, deflect, detect, recover
      Five kinds of control
    Elements
      Hardware, software, data
      People, procedures, networks
    Threats
      Four classes
      Ransomware, phishing, supply chain
    Scope
      Information vs network security
```

## 1.1 The meaning of computer security
Your college puts exam results online. One night someone changes a few marks. Was the cause a weak password, a careless staff member, or an unpatched server? To answer, you need precise words.

::: definition
**Computer security** is the protection of the assets of a computing system so that they keep their confidentiality, integrity and availability. An **asset** is anything in the system that has value to its owner: hardware, software and data (Pfleeger's main three), and the people, procedures and networks around them (1.4).
:::

### Vulnerability, threat, attack and control
Pfleeger uses a picture. A person stands behind a wall that holds back rising water. A crack in the wall is a weakness. If the water comes through, the person is harmed, unless they put a finger in the crack.

::: definition
A **vulnerability** is a weakness in a system that could be used to cause harm (the crack). A **threat** is a set of circumstances that has the potential to cause loss or harm (the water). An **attack** is a threat carried out by exploiting a vulnerability. A **control** (or countermeasure) is an action, device, procedure or technique that removes or reduces a vulnerability (the finger).
:::

Figure 1.2 links the four words. A threat is only a possibility; it becomes an attack when someone uses a vulnerability. In the results portal, an admin password `admin123` is a vulnerability, a student wanting better marks is a threat, guessing the password and editing marks is the attack, and a strong-password rule is a control.

```mermaid
%% caption: Figure 1.2 — How threat, vulnerability, attack and control relate
flowchart LR
  T[Threat] -- exploits --> V[Vulnerability]
  V -- in --> A[Asset]
  T -. carried out .-> AT[Attack]
  AT -- harms --> A
  C[Control] -- blocks --> V
```

### The three goals: C-I-A
::: definition
**Confidentiality**: assets are accessed only by authorized parties (to read, view, print or even know that they exist). **Integrity**: assets are changed only by authorized parties and only in authorized ways. **Availability**: assets are accessible to authorized parties when they need them. Together these are the **C-I-A triad**.
:::

A leaked customer list breaks confidentiality; changed marks break integrity; a crashed results site breaks availability. Locking data away helps confidentiality but can hurt availability.

### The principle of easiest penetration
::: definition
The **principle of easiest penetration**: an intruder must be expected to use *any* available means of penetration. This is not necessarily the most obvious means, nor the one against which the strongest defense has been installed.
:::

A system is only as strong as its weakest point.

::: {.example title="Finding the easiest way into the results portal"}
A security officer estimates the hours of effort a typical attacker needs for each way in: guess a staff password, 2; sniff the hostel Wi-Fi (capture its traffic), 3; phish a staff member (fool them with a fake message), 4; exploit the unpatched web server, 6; walk into the server room, 8. (Teaching numbers, not measurements.)

1. **List every way in**, including people and the building.
2. **Find the smallest effort**: the minimum of 2, 3, 4, 6 and 8 is 2.
3. **Predict**: the attacker guesses a staff password, so spending first on the server room (8) does nothing for the real risk.
:::

::: misconception
**"If we buy the strongest firewall (a filter on network traffic) or encryption, the system is secure."** The attacker simply moves to a weak password, a tricked employee or an unlocked room. Security belongs to the whole system.
:::

::: keyidea
A threat becomes an attack by exploiting a vulnerability; controls reduce vulnerabilities, and attackers take the easiest way in.
:::

::: check
1. In "a cyber café computer saves your Facebook password", name the asset, the vulnerability and one control.
2. Explain why a hospital's patient database needs both integrity and availability. Give one harm for each if it is missing.
3. What goes wrong if a company protects only its website and ignores its employees' email?
:::

## 1.2 Computer criminals
People picture a "hacker" as a lone teenager in a hoodie. In reality many attacks come from organized gangs, governments and a company's own staff. If you misjudge the attacker, you build the wrong defenses.

::: definition
A **computer criminal** commits a crime with a computer as the target or the tool. An **insider** is a person with legitimate access to the system, such as an employee or contractor.
:::

Pfleeger names the first four kinds below; the last two are common today.

| Kind | Typical motive | Example |
|---|---|---|
| Amateur | Opportunity, small gain | A clerk who finds they can edit their own leave record |
| Cracker (malicious hacker) | Challenge, fame | Defacing a website to show it can be done |
| Career criminal | Money | Ransomware gangs, card-fraud rings |
| Terrorist or state actor | Politics, spying, disruption | Attacks on power grids; long-term spying |
| Hacktivist | A political or social cause | Taking a government site offline in protest |
| Malicious insider | Revenge, money | A dismissed employee deleting records |

::: definition
**MOM** names the three things an attacker must have: **method** (the skills, knowledge and tools), **opportunity** (the time and access) and **motive** (a reason to attack).
:::

Take away any one and the attack fails (Figure 1.3). Defenders cannot easily change an attacker's skill or reason, but they *can* remove opportunity.

```mermaid
%% caption: Figure 1.3 — An attack needs method, opportunity and motive
flowchart LR
  M[Method] --> X{All three?}
  O[Opportunity] --> X
  R[Motive] --> X
  X -- yes --> A[Attack possible]
  X -- no --> N[Attack fails]
```

::: {.example title="MOM analysis of the Colonial Pipeline ransomware attack"}
In May 2021 the US fuel company Colonial Pipeline shut its pipeline after a ransomware attack and paid a ransom. Its chief executive told the US Senate the attackers entered through an old VPN account protected only by a password.

1. **Method**: ransomware from an organized group (DarkSide) plus a stolen password.
2. **Opportunity**: an unused VPN account that still worked, without **two-factor login** (a second proof, such as a one-time code sent to a phone, in addition to the password).
3. **Motive**: money.
4. **Kind of criminal and what the defender can change**: career criminals. The defender can change only the opportunity: disabling old accounts and requiring two-factor login would have removed it.
:::

Nepal has seen the same pattern: in October 2017 attackers used NIC Asia Bank's SWIFT system (the network banks use for international payments) to send money abroad, and much of it was later recovered [verify].

::: misconception
**"Attackers are outsiders with rare genius skills."** Many attacks use rented tools and start with insiders or stolen passwords.
:::

::: keyidea
Every attack needs method, opportunity and motive; defenders can most easily remove the opportunity.
:::

::: check
1. A lab assistant who knows the admin password is dismissed and deletes student records the next day. Which kind of criminal is this, and what is the M, the O and the M?
2. Why is "remove the opportunity" usually more practical for a defender than "remove the motive"?
3. Compare an amateur and a career criminal in skill and motive.
:::

## 1.3 Methods of defense
No system is perfectly safe. So what can a defender do?

::: definition
The **methods of defense** are: **prevent** the attack, by blocking it or closing the vulnerability; **deter** it, by making it harder or riskier; **deflect** it, by making another target more attractive; **detect** it, as it happens or later; and **recover** from its effects.
:::

Figure 1.4 places the methods on an attack's time line.

```mermaid
%% caption: Figure 1.4 — The methods of defense along an attack's time line
flowchart LR
  B[Before: deter, deflect] --> E[At entry: prevent]
  E --> D[During and after: detect]
  D --> R[After: recover]
```

::: definition
Pfleeger groups **controls** into five kinds: **encryption** (scrambling data so only key holders can read it); **software controls** (program checks, OS access control, careful development); **hardware controls** (smart cards, tokens, firewall appliances); **policies and procedures** (rules people follow); and **physical controls** (locks, guards, CCTV, off-site backups).
:::

| Kind of control | Example in a college | Main method |
|---|---|---|
| Encryption | HTTPS on the login page | Prevent |
| Software | Lockout (account blocked after wrong guesses); blocking `.exe` email attachments; antivirus (finds known malware); login alerts and logs (records of who did what) | Prevent, deter; detect |
| Hardware | One-time-code token for two-factor login; firewall appliance | Prevent |
| Policies and procedures | Phishing training; separation of duties (no one approves their own change); daily backup routine | Prevent; recover |
| Physical | Card lock and CCTV on the server room | Deter, detect |

A **honeypot**, a fake system that attracts attackers, is an example of deflect.

### What makes controls effective
Pfleeger gives four conditions.

| Condition | Meaning | Example in the college |
|---|---|---|
| Awareness of the problem | People who understand why a control exists support it instead of avoiding it | Staff who know why lockout exists do not share passwords |
| Likelihood of use | A control works only if it is used, and used properly, so it must be efficient, easy to use and appropriate (Pfleeger's principle of effectiveness) | A rule demanding 30-character passwords makes staff write them on notes |
| Overlapping controls | Several controls protect the same asset, so if one fails another still holds (**defense in depth**) | Strong passwords and two-factor login both guard the password path |
| Periodic review | Threats, systems and people change, so controls must be checked regularly | Check the portal's controls every term |

::: {.example title="Choosing controls for the results portal"}
Start from the 1.1 efforts. HTTPS adds 57 to Wi-Fi; strong passwords add 38 to password; two-factor login adds 20 to password and 16 to phishing; phishing training adds 6 to phishing; monthly patching adds 44 to server; lock and CCTV add 22 to server room.

1. **HTTPS only.** Wi-Fi rises to 60, but the minimum is still 2 (password): no real gain yet.
2. **Add strong passwords.** Password rises to 40; the minimum is now 4 (phishing).
3. **All six controls.** Password 60, Wi-Fi 60, phishing 4 + 16 + 6 = 26, server 50, server room 30. The minimum is 26: phishing.
4. **Conclude.** The cost rose from 2 hours to 26, but people remain the weakest link.
:::

::: {.try title="Your turn: forgetting two-factor login"}
Turn on all controls **except** two-factor login. Password is now 2 + 38 = 40 hours.

1. Find the effort for phishing, Wi-Fi, server and server room.
2. Which way does the attacker take, at what cost? Compare with step 3 of the example.
:::

::: {.interactive file="weakest-link.html"}
Start with no controls. Predict which way the attacker takes after you switch on **HTTPS on login** alone. Then switch on **Strong passwords + lockout** too and predict again. Check both predictions on the page. (The page also has two controls that add no hours, alerts and backup: they act after an attack.)
:::

::: misconception
**"Prevention is enough."** The example still leaves a 26-hour path. Ransomware victims with offline backups recover; those without may lose everything.
:::

::: keyidea
Defend by preventing, deterring, deflecting, detecting and recovering, with overlapping controls of all five kinds, and fix the weakest point first.
:::

::: check
1. Name the method of defense for each: (a) a "CCTV in use" sign; (b) a daily backup; (c) a fake admin page that alerts staff when used.
2. Explain why a control that is hard to use may give less protection than a weaker but easy one.
3. A bank installed a firewall, antivirus and encryption in 2015, all protecting its network, and has not checked them since. Which condition for effective controls is it ignoring? Which principle from 1.1 does it forget by protecting only the network?
:::

## 1.4 Elements in computer security
Before locking a house, you list what is inside. Security also starts with a list: which parts of a system can be harmed, and what should each keep?

::: definition
The **elements of computer security** are (a) the **components** of an information system to protect: **hardware**, **software**, **data**, **people**, **procedures** and **networks**; and (b) the **security goals** they must keep: confidentiality, integrity and availability.
:::

Pfleeger's main three assets are hardware, software and data; Whitman and Mattord also list people, procedures and networks (Figure 1.5).

```mermaid
%% caption: Figure 1.5 — Components of an information system
flowchart TB
  IS((Information system)) --> H[Hardware]
  IS --> S[Software]
  IS --> D[Data]
  IS --> P[People]
  IS --> PR[Procedures]
  IS --> N[Networks]
```

Pfleeger's **principle of adequate protection**: an item needs protection only until it loses its value, and only to a degree that matches its value. A question paper needs strong secrecy only until the exam starts.

### Integrity in practice
How does a system notice that data was changed? A **hash function** turns any data into a short, fixed-length fingerprint; change one character and the fingerprint changes completely (Unit 2).

```python
import hashlib

stored  = b"Roll 17, Information Security: 54/60"
changed = b"Roll 17, Information Security: 59/60"   # one digit altered

# SHA-256 turns any data into a fixed 64-hex-digit fingerprint; show the first 16
print(hashlib.sha256(stored).hexdigest()[:16])
print(hashlib.sha256(changed).hexdigest()[:16])
print("unchanged" if hashlib.sha256(stored).digest() == hashlib.sha256(changed).digest()
      else "MODIFIED: integrity lost")
```

```text
87918190a6d59f63
56031be30cde2b06
MODIFIED: integrity lost
```

One digit differs, yet the fingerprints look completely different. A hash *detects* modification; it does not prevent it. This works only if the stored fingerprint is kept where the attacker cannot change it (for example printed, or on another server); otherwise the attacker simply computes a new one. Unit 2 shows keyed hashes and digital signatures that solve this.

::: misconception
**"Security is only about technology."** People and procedures are elements too. A perfect server is useless if staff give the password to a caller.
:::

::: keyidea
Security protects six components (hardware, software, data, people, procedures, networks) so that they keep confidentiality, integrity and availability.
:::

::: check
1. Give one harm to the *people* component and one to the *procedures* component in a bank branch.
2. Explain the principle of adequate protection using the example of an exam question paper.
3. In the Python example, does the hash stop an attacker from changing the marks? What does it do instead?
:::

## 1.5 Threats in information technology
Pfleeger sorts every threat into four classes by what happens to the asset.

::: definition
**Interception**: an unauthorized party gains access to an asset (copying files, wiretapping). **Interruption**: an asset becomes lost, unavailable or unusable (deleting a file, crashing a server). **Modification**: an unauthorized party changes an asset (altering marks or a program). **Fabrication**: an unauthorized party creates false objects (fake transactions, forged messages).
:::

Figure 1.6 shows each class as a change to the normal flow of information.

```mermaid
%% caption: Figure 1.6 — The four classes of threat
flowchart TB
  subgraph I[Interception]
    direction LR
    S1[Source] --> D1[Destination]
    S1 -. copy .-> X1[Intruder]
  end
  subgraph R[Interruption]
    direction LR
    S2[Source] -. cut .- D2[Destination]
  end
  subgraph M[Modification]
    direction LR
    S3[Source] --> X3[Intruder alters] --> D3[Destination]
  end
  subgraph F[Fabrication]
    direction LR
    X4[Intruder creates] --> D4[Destination]
  end
  I ~~~ R
  M ~~~ F
```

| Class | Goal broken | Example |
|---|---|---|
| Interception | Confidentiality | Sniffing passwords on open Wi-Fi |
| Interruption | Availability | Ransomware locking hospital files |
| Modification | Integrity | Changing marks in a results database |
| Fabrication | Integrity (authenticity: really from the claimed sender) | A fake "bank" SMS; a forged transaction |

::: definition
**Malware** is software written to cause harm (Unit 3). **Ransomware** is malware that encrypts or locks a victim's data and demands payment. **Phishing** is a fake message (email, SMS, social media) that tricks a person into revealing secrets or running malware. A **denial-of-service (DoS)** attack floods a service so real users cannot use it. A **supply-chain attack** compromises a trusted supplier, so the harm arrives through a normal update or download.
:::

Human error, hardware failure and natural disasters are threats too: in an earthquake like Gorkha 2015, a backup in the same building is lost with the original.

::: {.example title="Classifying three real incidents"}
1. **WannaCry (May 2017).** A ransomware worm (malware that spreads by itself across a network) used a Windows flaw patched two months earlier. Encrypting files is **interruption** (availability); the vulnerability was unpatched systems.
2. **SolarWinds Orion (2020).** Code inserted into a digitally signed update (marked by the supplier so computers trust it; Unit 2): **modification** (integrity), then copying data: **interception** (confidentiality). A **supply-chain attack**.
3. **xz utils backdoor (2024).** A contributor spent about two years winning a maintainer's trust, then hid a backdoor (a hidden way in that skips normal login) in this open-source compression library. An engineer noticed slightly slower SSH (secure remote login) logins and caught it before most Linux systems shipped it: **modification** via the supply chain, stopped by **detection**.
:::

::: {.try title="Your turn: classify two more"}
Give the class of threat and the goal broken. The first is started for you.

1. A fake eSewa login page collects users' passwords. *The attacker creates a false object (the page): fabrication. The passwords are then...*
2. A botnet (many infected computers controlled by one attacker) floods a government website with traffic on the day exam results are published.
:::

::: misconception
**"One incident belongs to exactly one class."** Real attacks chain them: phishing (fabrication) steals a password (interception), which is used to change a payee (modification). Classify each *step*.
:::

::: keyidea
Every threat is interception, interruption, modification or fabrication, and each breaks confidentiality, availability or integrity.
:::

::: check
1. Which class of threat is a power cut that shuts the college server for a day? Which goal is broken?
2. Explain why a supply-chain attack is hard to prevent with a firewall.
3. Why is phishing usually called a threat to *people* rather than to software?
:::

## 1.6 Difference between information security and network security
A company encrypts all its network traffic, yet its customer list leaks when an employee leaves a printout on a bus. That is an information-security failure, not a network-security one.

::: definition
**Information security** is the protection of information in any form (digital, printed, spoken) and any state (stored, processed, moving), with the systems, people and procedures that handle it, so that it keeps C-I-A. **Network security** is the protection of a network, its devices, links and traffic, so that data moving across it and its services keep those goals.
:::

Network security is one part of information security (Figure 1.7).

```mermaid
%% caption: Figure 1.7 — Network security is one part of information security
flowchart TB
  subgraph IS[Information security]
    NS[Network security]
    CS[Computer and OS security]
    PS[Physical security]
    PP[People, policy and law]
  end
```

| Criterion | Information security | Network security |
|---|---|---|
| Scope | All information, in every form | Networks and data in transit |
| Typical threats | Insider leaks, lost papers, phishing, disasters | Sniffing, spoofing (faking the sender's address), DoS, intrusion |
| Typical controls | Policies, training, access control, backups, encryption | Firewalls, intrusion detection systems (IDS: watch traffic for signs of attack; Unit 5), VPNs, TLS (the encryption behind HTTPS), segmentation (splitting a network into separate parts) |
| In this course | Units 1-4, 6, 7 | Unit 5 |

::: {.example title="Which kind of security does each control belong to?"}
1. **Firewall blocking port 3389 (Windows Remote Desktop) from the internet**: filters traffic, so **network security** (and therefore also information security).
2. **Shredding old printed salary sheets**: paper, no network: **information security** only.
3. **HTTPS on the college website**: data in transit: **network security** (and therefore also information security).
4. **Background checks before hiring a database administrator**: people: **information security** only.
:::

::: misconception
**"Network security and information security mean the same thing."** A secure network does not protect a laptop left in a taxi.
:::

::: keyidea
Information security protects information everywhere; network security protects the network and the data moving across it, and is one part of information security.
:::

::: check
1. Is encrypting the hard disk of a lost laptop network security, information security, or both? Explain.
2. Give one threat that network security cannot stop but information security must handle.
3. Which units of this course mainly cover network security?
:::

## Connections
OS file permissions and DBMS privileges are software controls; the TCP/IP model shows where interception happens in transit.

Unit 2 covers **encryption**; Units 3 to 5 cover programs, databases and networks; Units 6 and 7, planning, law and ethics.

## Summary
- Computer security protects a system's assets so that they keep confidentiality, integrity and availability (the C-I-A triad).
- A threat is possible harm, a vulnerability a weakness, an attack a threat carried out, and a control reduces a vulnerability.
- By the principle of easiest penetration, a system is only as strong as its weakest point.
- Criminals range from amateurs to state actors and insiders; every attack needs method, opportunity and motive.
- The methods of defense are prevent, deter, deflect, detect and recover; the kinds of control are encryption, software, hardware, policies and procedures, and physical; controls need awareness, likely use, overlap and periodic review.
- The elements to protect are hardware, software, data, people, procedures and networks; every threat to them is interception, interruption, modification or fabrication.
- Network security protects networks and data in transit; it is part of information security, which protects information in every form.

## Key terms
| Term | Meaning |
|---|---|
| Computer security | Protecting a system's assets so they keep C-I-A |
| Vulnerability | A weakness that could be used to cause harm |
| Threat | Circumstances with the potential to cause loss or harm |
| Attack | A threat carried out by exploiting a vulnerability |
| Control | An action, device, procedure or technique that reduces a vulnerability |
| C-I-A triad | Confidentiality, integrity and availability |
| Principle of easiest penetration | An intruder will use any available means of entry |
| MOM | Method, opportunity and motive, all needed for an attack |
| Methods of defense | Prevent, deter, deflect, detect, recover |
| Interception | Unauthorized access to an asset |
| Interruption | An asset becomes lost, unavailable or unusable |
| Modification | Unauthorized change to an asset |
| Fabrication | Unauthorized creation of false objects |
| Ransomware | Malware that locks or encrypts data and demands payment |
| Phishing | A fake message that tricks a person into giving secrets or running malware |
| Supply-chain attack | Harm delivered through a trusted supplier's product or update |
| Information security | Protection of information in every form and state |
| Network security | Protection of networks, their devices and data in transit |

## Practice questions

### Short answer
**Q1.** Define vulnerability, threat and control with one example each. *[2 marks · Remember]*

**Q2.** State the principle of easiest penetration. *[2 marks · Remember]*

**Q3.** What does MOM stand for in computer security? *[2 marks · Remember]*

**Q4.** A student changes their own marks in the college database. Name the class of threat and the security goal broken. *[2 marks · Apply]*

**Q5.** List Pfleeger's five methods of defense. *[2 marks · Remember]*

**Q6.** Give two differences between information security and network security. *[2 marks · Understand]* *(links prior course: Computer Networks)*

### Medium answer
**Q7.** Explain confidentiality, integrity and availability, with an example of each from online banking. *[5 marks · Understand]*

**Q8.** Describe the kinds of computer criminals and compare an amateur with a career criminal using method, opportunity and motive. *[5 marks · Analyze]*

**Q9.** Give the threat class, goal broken and one control for: (a) a stolen office laptop; (b) a fake bank SMS asking for a PIN; (c) a website flooded with requests; (d) an employee raising their own salary in the payroll table; (e) a password captured on public Wi-Fi. *[5 marks · Apply]* *(links prior course: DBMS)*

**Q10.** Explain the five kinds of control with one example of each. *[5 marks · Understand]*

### Long answer
**Q11.** Explain the methods of defense and the kinds of control used in computer security. Discuss the conditions that make controls effective, and evaluate which condition the results-portal example shows most clearly. *[10 marks · Evaluate]*

**Q12.** *Case study.* A cooperative in Pokhara keeps all member records on one server. A staff member runs the attachment of an email titled "Updated loan rules from the regulator". That night ransomware encrypts the server, including the only backup, a second disk in the same server. Analyze it with this unit's vocabulary and MOM, name the threat classes and goals broken, recommend controls for each method of defense, and say whether it was mainly a network- or information-security failure. *[10 marks · Evaluate]*

## Answers

### Before you start
1. `rw-r-----`: the owner can read and write (change) it; members of the file's group can only read it; all other users have no access.
2. HTTP sends data as plain text, so anyone on the same Wi-Fi who captures the packets can read the password. HTTPS encrypts the data between the browser and the server, so captured packets are unreadable without the key.
3. Because data can be lost at any time (a disk failure, a human mistake, an attack). A recent backup lets the bank restore its data, so the loss is at most one day of work.

### 1.1 The meaning of computer security
1. Asset: your Facebook account and password. Vulnerability: the browser on a shared computer saves the password. Control: do not save passwords on shared computers; log out; clear the browser after use (or the café's policy of resetting browsers after every customer).
2. Integrity: wrong data (a changed blood group or dose) can lead to the wrong treatment. Availability: if doctors cannot open the records in an emergency, treatment is delayed.
3. By the principle of easiest penetration, attackers move to the weakest point. A phishing email to an employee can steal a password or install malware, bypassing the well-protected website.

### 1.2 Computer criminals
1. A malicious insider (an amateur in skill, but with insider access). Method: knowledge of the admin password and how to delete records. Opportunity: the password still worked after dismissal. Motive: revenge for being dismissed.
2. Motive lies in the attacker's mind (money, anger, politics) and is outside the defender's control. Opportunity depends on the defender's own system: access rights, unused accounts, monitoring. The defender can change those directly.
3. An amateur has low skill and acts on an opportunity they stumble upon, for small gain or curiosity. A career criminal is highly skilled and organized, uses purchased tools and stolen data, and is driven by money.

### 1.3 Methods of defense
1. (a) Deter. (b) Recover. (c) Detect (and also deflect, since it draws the attacker to a fake target).
2. People avoid or switch off controls that slow their work, or use them incorrectly (for example writing a complex password on a note). A control that is not used gives no protection, so a weaker control that is always used can protect more (likelihood of use).
3. Periodic review: the controls have not been checked since 2015, although threats have changed. The bank does have overlapping controls on the network, but it forgets the principle of easiest penetration: an attacker will move to people, physical access or backups, which no control covers.

**Your turn:** Phishing = 4 + 6 = 10 hours (no two-factor bonus of 16). Wi-Fi = 3 + 57 = 60; server = 6 + 44 = 50; server room = 8 + 22 = 30. The minimum is 10 hours, so the attacker phishes a staff member. Without two-factor login, the easiest path costs 10 hours instead of 26: one control that protects two entry points made a large difference.

### 1.4 Elements in computer security
1. People: a cashier is tricked by a phone caller into revealing a customer's balance. Procedures: the rule that two officers approve large transfers is quietly skipped.
2. The question paper must be kept strictly confidential only until the exam starts. After that it is public and needs no protection. So it deserves strong protection (sealed packets, limited access) for a short time, and spending on it after the exam would be waste.
3. No. The hash does not stop the change. It detects it: when the stored fingerprint no longer matches the record, the college knows the record's integrity has been lost. This works only if the stored fingerprint is kept where the attacker cannot change it; otherwise the attacker computes a new fingerprint too.

### 1.5 Threats in information technology
1. Interruption; availability is broken.
2. The malicious code arrives inside a trusted, often digitally signed, update that the organization itself downloads and installs. A firewall allows this traffic because it comes from a legitimate supplier.
3. Phishing works by tricking a person into a harmful action (typing a password, opening an attachment). The software may work exactly as designed; the vulnerability exploited is human trust.

**Your turn:** (1) Fabrication (the fake page); the passwords are then intercepted, breaking confidentiality. (2) Interruption (denial of service); availability is broken.

### 1.6 Difference between information security and network security
1. Information security. The laptop's data is at rest and is not moving over a network; disk encryption keeps it confidential if the laptop is lost.
2. Examples: an employee printing the customer list and losing it; a staff member reading a password aloud to a caller; a fire destroying the only backup.
3. Mainly Unit 5 (threats in networks, firewalls, IDS, secure e-mail, PGP, S/MIME, SSL/TLS, IPSec).

### Practice questions
**Q1.** A vulnerability is a weakness that could be used to cause harm, for example an admin password `admin123`. A threat is a set of circumstances that could cause loss or harm, for example a student who wants to change marks. A control is an action, device or procedure that removes or reduces a vulnerability, for example a strong password policy with account lockout.

**Q2.** An intruder must be expected to use any available means of penetration. This is not necessarily the most obvious means, nor the one against which the strongest defense has been installed. So a system is only as strong as its weakest point.

**Q3.** Method, opportunity and motive. Method is the skill, knowledge and tools; opportunity is the time and access; motive is the reason. An attacker needs all three.

**Q4.** Modification (an unauthorized change to an asset). It breaks integrity.

**Q5.** Prevent, deter, deflect, detect and recover.

**Q6.** (1) Scope: information security protects information in every form (digital, printed, spoken) and state; network security protects networks and data in transit. (2) Controls: information security uses policies, training, backups and access control as well as technology; network security uses firewalls, IDS, VPNs and TLS. Network security is one part of information security.

**Q7.** Marking points:

- Confidentiality defined (only authorized parties can access) with a banking example (1.5 marks)
- Integrity defined (changed only by authorized parties in authorized ways) with a banking example (1.5 marks)
- Availability defined (accessible to authorized parties when needed) with a banking example (1.5 marks)
- Note on the balance or conflict between the goals (0.5 mark)

Model answer: Computer security aims at three goals, called the C-I-A triad. **Confidentiality** means that assets are accessed only by authorized parties. In online banking, only the customer and authorized bank staff should see the account balance and statement. If an attacker sniffs a customer's login on public Wi-Fi and reads the statement, confidentiality is broken. HTTPS and strong login controls protect it. **Integrity** means that assets are changed only by authorized parties and only in authorized ways. A transfer of Rs 5,000 must reach the right account as Rs 5,000. If malware changes the amount or the payee account number, integrity is broken. Hash fingerprints, kept where an attacker cannot change them, help detect such changes. **Availability** means that authorized parties can use the assets when they need them. A customer must be able to log in and pay a bill at any time. If the bank's servers are flooded by a denial-of-service attack, or ransomware locks them, availability is broken. Backups and spare capacity protect it. The goals must be balanced: making access very strict improves confidentiality but can reduce availability, for example when customers are locked out too easily.

**Q8.** Marking points:

- At least four kinds of criminal described: amateur, cracker, career criminal, terrorist/state actor (insider, hacktivist acceptable) (2 marks)
- MOM explained (1 mark)
- Amateur analyzed by MOM (1 mark)
- Career criminal analyzed by MOM, with the comparison (1 mark)

Model answer: Pfleeger describes four kinds of computer criminal. **Amateurs** are ordinary people, often employees, who discover they can misuse a system and do so for small gain. **Crackers** (malicious hackers) break into systems for the challenge, curiosity or fame. **Career criminals** use computers to make money; today they are often organized gangs that run ransomware or card fraud like a business. **Terrorists** and state actors attack to spread fear, spy or disrupt services, and have large resources. Hacktivists, who attack for a cause, and malicious insiders, who act from revenge or greed, are also common. An attack needs method, opportunity and motive (MOM): the skills and tools, the time and access, and a reason. An **amateur** has a weak method (little skill), an opportunity that comes from normal access at work, such as a clerk who can edit records, and a small or personal motive. Removing the opportunity, for example by separating duties, usually stops the attack. A **career criminal** has a strong method (skilled people and bought tools), creates opportunities by phishing or buying stolen passwords, and has a strong, steady motive: money. Such criminals are patient and move to the easiest target. So defenses against career criminals must cover every entry point and include detection and recovery.

**Q9.** Marking points: one mark per incident, for the correct class, goal and a reasonable control.

Model answer: (a) Stolen office laptop: **interruption** of the hardware (availability), and the data on it may be **intercepted** (confidentiality). Control: disk encryption and a physical lock or policy for laptops. (b) Fake bank SMS asking for a PIN: **fabrication** of a false message, aimed at **interception** of the PIN; breaks integrity (authenticity) and then confidentiality. Control: customer awareness training; the bank's policy that it never asks for a PIN. (c) Website flooded with requests: **interruption** (denial of service); breaks **availability**. Control: a firewall that filters the flood traffic, and spare server capacity. (d) Employee raising their own salary in the payroll table: **modification**; breaks **integrity**. Control: database privileges so that no one can approve their own change, and logs to detect it. (e) Password captured on public Wi-Fi: **interception**; breaks **confidentiality**. Control: encryption (HTTPS or a VPN).

**Q10.** Marking points: one mark per kind of control, for a correct description and example.

Model answer: Pfleeger groups controls into five kinds. **Encryption** scrambles data so that only those who hold the key can read it. It protects confidentiality, and with related techniques it helps detect modification. Example: HTTPS on a login page. **Software controls** are protections built into programs and operating systems, and careful development practices. Examples: operating-system file permissions, account lockout after repeated wrong passwords, code review and testing. **Hardware controls** are physical devices that enforce security. Examples: a hardware token or smart card for login, a firewall appliance. **Policies and procedures** are rules that people follow. Examples: a password policy, phishing-awareness training, a daily backup routine. They cost little but work only if people follow them. **Physical controls** protect the equipment and the building. Examples: locks on the server room, guards, CCTV, and backup copies kept at another site. A good system uses several kinds together, so that one failure does not expose the asset.

**Q11.** Marking points:

- Five methods of defense, each explained with an example (3 marks)
- Five kinds of control, each explained with an example (3 marks)
- Four conditions for effective controls: awareness, likelihood of use, overlapping controls, periodic review (2 marks)
- Evaluation: which condition the results-portal example shows, with the numbers, and why a combination is needed (2 marks)

Model answer: Harm to a computing system can be handled in five ways. **Prevent** it by blocking the attack or closing the vulnerability, for example by patching a server. **Deter** it by making the attack harder or riskier, for example with account lockout or a visible CCTV camera. **Deflect** it by making another target more attractive, for example with a honeypot that draws attackers away from real systems. **Detect** it as it happens or afterwards, for example with login alerts, logs or an intrusion detection system. **Recover** from it, for example by restoring data from an offline backup.

These methods are carried out with five kinds of control. **Encryption** scrambles data so only key holders can read it, such as HTTPS. **Software controls** include program checks, operating-system access control and good development practice, such as file permissions. **Hardware controls** are devices such as smart cards, login tokens and firewall appliances. **Policies and procedures** are rules for people, such as password rules, training and backup routines. **Physical controls** are locks, guards, CCTV and off-site backup copies.

Controls are effective only under four conditions. First, **awareness of the problem**: users who understand why a control exists will support it instead of working around it. Second, **likelihood of use**: a control must be used, and used properly; a control that is slow or confusing will be switched off, so it must be efficient, easy to use and appropriate. Third, **overlapping controls**: several layers protect the same asset (defense in depth), so if one fails, another still holds. Fourth, **periodic review**: threats, systems and people change, so controls must be checked regularly and updated.

In my evaluation, the results-portal example shows **overlapping controls** most clearly. Two-factor login adds effort to both the password and phishing paths, on top of strong passwords and phishing training. With all six controls the easiest path costs 26 hours; without two-factor login it falls to 10 hours, because phishing then has only one control. The example also shows why no single control is enough: adding HTTPS alone left the 2-hour password path open, because by the principle of easiest penetration an attacker goes around a strong control to the weakest point. Prevention must therefore be combined with detection and recovery, and controls must cover people and procedures as well as technology.

**Q12.** Marking points:

- Asset, vulnerability(ies), threat and attack identified correctly (2 marks)
- MOM analysis and kind of criminal (2 marks)
- Classes of threat and goals broken (2 marks)
- Controls for each method of defense, with kinds of control (3 marks)
- Judgment: mainly an information-security failure, with reason (1 mark)

Model answer: **Asset**: the member records (data) on the office server, and the server itself. **Vulnerabilities**: a staff member who was not trained to recognize phishing; the ability to run email attachments freely; and a backup kept inside the same server, so it was reachable by the same attack. **Threat**: criminals who want money by locking data. **Attack**: the phishing email led the staff member to run the attachment, and the ransomware encrypted both the records and the backup.

**MOM**: the method was a phishing email plus ransomware, probably rented from a criminal group; the opportunity was an untrained user who could run attachments, and a reachable backup; the motive was money, the ransom. These are career criminals.

**Classes of threat and goals**: the email is **fabrication** (a false message pretending to come from the regulator), which breaks integrity in the sense of authenticity. The encryption of the records is **interruption**, breaking **availability**: members cannot be served.

**Recommended controls**: *Prevent*: phishing-awareness training (policy); blocking `.exe` email attachments and limiting users' rights to install software (software controls); keeping the system patched. *Deter*: a clear policy that staff report suspicious emails, and account lockout. *Deflect*: little is practical for a small cooperative, but not advertising its systems helps. *Detect*: antivirus; login alerts and logs reviewed regularly. *Recover*: the most important lesson. Keep backups offline or in another building (physical control), and test restoring them regularly (procedure). With an offline backup, the cooperative could restore its data without paying.

**Judgment**: this was mainly an **information-security** failure. The network itself was not broken into from outside; the attack used a person, a weak procedure (backup in the same server) and a missing policy. Network controls such as a firewall would not have stopped an email the staff member chose to open.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit — the meaning of computer security, vulnerabilities, threats, attacks and controls, computer criminals, and methods of defense.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): the components of an information system and the categories of threats.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): a readable introduction to confidentiality, integrity and availability, and a bridge to Unit 2.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a more formal treatment of threats, policies and mechanisms.

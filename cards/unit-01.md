# Unit 1: Introduction — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 1.1 Meaning of computer security | 30 min | Medium | threat vs vulnerability vs attack | Map the four words onto a real system |
| 1.2 Computer criminals | 25 min | Easy | picturing a lone genius outsider | MOM analysis of a real attack |
| 1.3 Methods of defense | 45 min | Hard | deter vs deflect; "prevention is enough" | Controls for each method, with effect on minimum effort |
| 1.4 Elements of security | 20 min | Easy | "security is only technology"; hash "protects" | Harms to each of the six components |
| 1.5 Four classes of threat | 25 min | Medium | fabrication vs modification; one class per incident | Classify real incidents step by step |
| 1.6 Information vs network security | 35 min | Medium | answering "both" every time | Pokhara cooperative case (Q12) |

**Needs from before:** OS file permissions, the TCP/IP model, HTTP vs HTTPS, VPNs, DBMS privileges and backups. **Sets up:** every later unit; Unit 2 (encryption, hashes, signatures), Units 3-5 (program, database and network controls), Units 6-7 (planning, law, ethics).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.1 Meaning of computer security

*30 min · Session 1 · Medium*

::: keyidea
A threat becomes an attack only by exploiting a vulnerability; a control reduces the vulnerability. Attackers take the **easiest** way in, not the most obvious one.
:::

**Open with.** WannaCry (2017) and SolarWinds (2020), then: "Someone changed marks on our results portal last night. Was it a weak password, a careless staff member, or an unpatched server?" Show Figure 1.1 as the unit map.

**Board example.** Pfleeger's wall: the crack is the vulnerability, the water the threat, the finger the control. Map onto the portal: `admin123` (vulnerability), a student wanting better marks (threat), guessing it and editing marks (attack), a strong-password rule (control). Then list the five ways in with efforts: password 2, Wi-Fi 3, phishing 4, server 6, server room 8 hours (teaching numbers). Class predicts the attacker's choice before you take the minimum: **password, 2**.

**Ask the class.**

1. "The web server has not been patched for six months; no one has broken in. The unpatched server is: threat, attack, vulnerability or asset?" → **a vulnerability**. "Threat" mixes the crack with the water; "attack" forgets someone must exploit it; "asset" names the object, not its weak state.
2. "Locking all data away: which goal improves, which may suffer?" → **confidentiality up, availability down**. A blank means they see C-I-A as a list, not a balance.

::: misconception
"Buy the strongest firewall and we are secure." Point at the effort list: the server room was the most visible target and never the cheapest. The attacker simply walks around a strong control.
:::

**Check before moving on.** "In 'a strong-password rule on the portal', is the rule a threat, a vulnerability or a control?" (A control.)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** Practice Q7 (C-I-A with online-banking examples). *Rubric: each goal defined with an example (1.5 each), the balance between goals (0.5).*
- **Stretch:** For a cyber café PC that saves your Facebook password, name the asset, vulnerability, threat, attack and one control, and the easiest way in.

**Use.** Notes 1.1, Figures 1.1-1.2, easiest-penetration example · Exam: Q1, Q2, Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.2 Computer criminals

*25 min · Session 1 · Easy*

::: keyidea
Every attack needs **method, opportunity and motive** (MOM). Remove any one and it fails; the defender can most easily remove the **opportunity**.
:::

**Open with.** "Picture a hacker." Most draw a lone teenager in a hoodie. In reality: organized gangs, governments and a company's own staff. Misjudge the attacker and you build the wrong defenses.

**Board example.** The six-kind table: amateur, cracker, career criminal, terrorist or state actor (Pfleeger's four), hacktivist, malicious insider, with motives. Then Colonial Pipeline (May 2021): give the facts, pairs fill in M, O, M before you reveal. Method: DarkSide ransomware plus a stolen password. Opportunity: an old VPN account with only a password, no two-factor login. Motive: money. Career criminals. Nepal parallel: NIC Asia Bank SWIFT, October 2017 [verify].

**Ask the class.**

1. "At Colonial Pipeline, which change most directly removes the opportunity: tougher laws, disabling unused VPN accounts with two-factor login, paying faster, a stronger firewall?" → **disabling unused VPN accounts and requiring two-factor login**. Laws aim at motive; paying is recovery; the firewall ignores that a valid VPN login gets through.
2. "Why is removing opportunity more practical than removing motive?" → **motive is in the attacker's mind; opportunity is in the defender's own system**. Wrong answers show they think the defender can change the attacker.

::: misconception
"Attackers are outsiders with rare genius skills." Many use rented tools and start with an insider or a stolen password. Ask: "Who already has a password to our portal?"
:::

**Check before moving on.** "Give the M, the O and the M for a dismissed employee who deletes records." (Knowledge of the admin password; the password still worked after dismissal; revenge.)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** Practice Q8 (kinds of criminal; amateur vs career criminal by MOM). *Rubric: four kinds described (2), MOM explained (1), amateur by MOM (1), career criminal by MOM with comparison (1).*
- **Stretch:** Pick WannaCry or the dismissed lab assistant case and say which one MOM element the defender could have removed, and how.

**Use.** Notes 1.2, Figure 1.3, criminals table, Colonial Pipeline example · Exam: Q3, Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.3 Methods of defense

*45 min · Session 2 · Hard*

::: keyidea
Defend by **prevent, deter, deflect, detect, recover**, with overlapping controls of five kinds (encryption, software, hardware, policies and procedures, physical). Fix the weakest point first.
:::

**Open with.** "No system is perfectly safe. So what can a defender do?" Draw the attack time line (Figure 1.4): deter and deflect before, prevent at entry, detect during and after, recover after.

**Board example.** Results portal with controls added to the 1.1 efforts. HTTPS alone: Wi-Fi 60, minimum still **2** (password). Add strong passwords: password 40, minimum **4** (phishing). All six controls: password 60, Wi-Fi 60, phishing 4 + 16 + 6 = 26, server 50, server room 30, minimum **26** (phishing). People remain the weakest link. Run it on the interactive page (15 min): pairs predict each step, then switch off two-factor login and predict again (10 hours, phishing).

**Ask the class.**

1. "With all six controls, the minimum is phishing at 26. One more control: second firewall, `.exe` attachment blocking, second server-room lock, offline backup?" → **blocking `.exe` attachments**. Firewall or lock strengthens 50- and 30-hour paths; the backup is *recover* and adds no effort before the attack.
2. "A 'CCTV in use' sign; a daily backup; a fake admin page that alerts staff?" → **deter; recover; detect (and deflect)**. Mixing deter and deflect: deter makes *this* target harder, deflect makes *another* more attractive.

::: misconception
"Alerts and backups do nothing: the page shows 0 hours." The page measures effort *before* the attack. Detect and recover work during and after, and ransomware victims with offline backups recover.
:::

**Check before moving on.** "Why did switching off two-factor login drop the cost from 26 to 10?" (It guarded two paths; phishing then had only training.)

**Assign.**

- **Easy:** Practice Q5, Q10.
- **Core:** Practice Q11. *Rubric: five methods with examples (3), five kinds with examples (3), four conditions (2), evaluation with portal numbers (2).*
- **Stretch:** Explain why a 30-character password rule may protect less than a shorter one (likelihood of use).

**Use.** Notes 1.3, Figure 1.4, controls and conditions tables · Interactive: The weakest link: controls and the easiest way in · Exam: Q5, Q10, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.4 Elements of security

*20 min · Session 2 · Easy*

::: keyidea
Security protects six components (**hardware, software, data, people, procedures, networks**) so that each keeps confidentiality, integrity and availability.
:::

**Open with.** "Before you lock a house, you list what is inside." Security starts with the same list. Draw Figure 1.5: Pfleeger's main three (hardware, software, data) plus Whitman and Mattord's people, procedures and networks.

**Board example.** Principle of adequate protection: a question paper needs strong secrecy only until the exam starts; after that, protecting it is waste. Then run the hash program live. Before running, ask: "One digit changes, 54/60 to 59/60. Will the fingerprint change a little or completely?" Output: `87918190a6d59f63` vs `56031be30cde2b06`, then `MODIFIED: integrity lost`.

**Ask the class.**

1. "Does the hash stop an attacker changing the marks?" → **No, it detects the change**, and only if the stored fingerprint is kept where the attacker cannot change it. "Yes" means they confuse detect with prevent.
2. "One harm to the *people* component in a bank branch?" → **a cashier tricked by a caller into revealing a balance**. If they give only hardware or software harms, they still see security as technology.

::: misconception
"Security is only about technology." A perfect server is useless if staff read the password to a caller. Ask for one harm to *procedures*: two-officer approval of large transfers quietly skipped.
:::

**Check before moving on.** "Explain adequate protection with the question paper in one sentence." (Strong protection only until the exam starts, matched to its value.)

**Assign.**

- **Easy:** Name the six components and give one asset of your college for each.
- **Core:** For a bank branch, give one harm to each of the six components and the C-I-A goal it breaks. *Rubric: right component (1 each), harm fits (1 each), goal named (1 each).*
- **Stretch:** Explain why an attacker who can edit the stored fingerprint defeats the hash check (Unit 2 fixes this with keyed hashes and signatures).

**Use.** Notes 1.4, Figure 1.5, SHA-256 program · Lab: first-week practical setup, each student runs the 1.4 SHA-256 program and changes one digit.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.5 Four classes of threat

*25 min · Session 3 · Medium*

::: keyidea
Every threat is **interception** (breaks confidentiality), **interruption** (availability), **modification** (integrity) or **fabrication** (integrity, in the sense of authenticity). Real attacks chain them.
:::

**Open with.** Draw Figure 1.6: normal flow source → destination, then each class as a change to it (copy, cut, alter, create). Define malware, ransomware, phishing, DoS and supply-chain attack. Add Gorkha 2015: a backup in the same building is lost with the original.

**Board example.** Classify three incidents. WannaCry (2017): encrypting files is **interruption**; the vulnerability was unpatched Windows. SolarWinds (2020): code in a signed update is **modification**, then copying data is **interception**; a supply-chain attack. xz utils (2024): a backdoor hidden after two years of trust, **modification** via the supply chain, stopped by **detection** (slightly slower SSH logins).

**Ask the class.**

1. "An attacker changes the account number inside a payment request on its way to the bank." → **Modification**. "Interception" is triggered by "in transit", but reading alone would be interception; "fabrication" confuses changing with creating.
2. "A power cut shuts the college server for a day?" → **interruption, availability**. If they say "not a threat", remind them disasters and failures are threats too.

::: misconception
"One incident, one class." Phishing (fabrication) steals a password (interception), used to change a payee (modification). Ask "Did this object exist before the attacker?" Yes and changed: modification. Made up: fabrication.
:::

**Check before moving on.** "A fake bank SMS asking for a PIN: class and goal?" (Fabrication, integrity/authenticity; then interception of the PIN, confidentiality.)

**Assign.**

- **Easy:** Practice Q4; the try box (fake eSewa page, botnet on results day).
- **Core:** Practice Q9 (five incidents: class, goal, one control). *Rubric: per incident, class, goal and a reasonable control (1 each incident).*
- **Stretch:** Explain why a firewall does not stop a supply-chain attack.

**Use.** Notes 1.5, Figure 1.6, class-goal table, three-incidents example · Exam: Q4, Q9.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 1.6 Information vs network security

*35 min · Session 3 · Medium*

::: keyidea
Information security protects information in **every form and state**; network security protects the network and data **in transit**, and is **one part** of information security.
:::

**Open with.** A company encrypts all its network traffic, yet its customer list leaks when an employee leaves a printout on a bus. Network security worked; information security failed.

**Board example.** Draw Figure 1.7 (network security inside information security) and the comparison table. Show the four controls one at a time; the class votes "network" or "information only": firewall blocking port 3389 (**network**), shredding salary sheets (**information only**), HTTPS on the college site (**network**), background checks for a DBA (**information only**).

**Ask the class.**

1. "Encrypting the hard disk of a lost laptop?" → **information security**: the data is at rest, not moving over a network. "Network" means they link encryption only to traffic.
2. "Shredding old salary printouts: network or information security?" → **information security**: paper, no network. Students who answer "both" to everything forget the real question: is a network involved at all?

::: misconception
"Both" for every question. Every network control is also information security (Figure 1.7), so "both" is never wrong for those. Make them answer: "Is a network involved?"
:::

**In-class activity (17 min, case analysis in threes).** Pokhara cooperative (Q12). Five-row grid: vocabulary; MOM and kind of criminal; threat classes and goals; a control for each method of defense, with its kind; network or information security. Groups fill it (8 min), three groups report one row each, then read the model judgment: mainly information security, because a person and a procedure failed.

**Check before moving on.** "One threat network security cannot stop?" (A lost printout; a password read aloud to a caller; a fire destroying the only backup.)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** Practice Q12 written up. *Rubric: vocabulary (2), MOM and criminal (2), classes and goals (2), controls per method (3), judgment with reason (1).*
- **Stretch:** Easiest-penetration audit of a system you use (portal, cyber café, eSewa/Khalti): five ways in, MOM, four controls, network-or-information judgment. *Rubric: 15 marks as in the teacher guide.*

**Use.** Notes 1.6, Figure 1.7, comparison table · Exam: Q6, Q12.

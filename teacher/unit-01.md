# Unit 1: Introduction — Teacher Guide

## At a glance
**Hours:** 3 theory hours, taught as three 60-minute sessions (week 1 of the course). **Tutorial:** use the week's tutorial hour for practice questions Q7-Q10. **Labs:** none of the ten course labs belongs to this unit. Lab 1 (block cipher), Lab 2 (RSA) and Lab 3 (conventional cryptography) are in Unit 2; Lab 4 (authentication) and Lab 5 (flaw-finding tools) are in Unit 3; Labs 6-10 (Nmap, Wireshark, firewall, PHP e-mail, IDS) are in Unit 5. Use the first week's practical hours for setup. Install Python 3.8+ and `pip install cryptography` (needed for the Unit 2 labs), and install Wireshark and Nmap now. Then have each student run the SHA-256 program in 1.4, change one digit, and see the fingerprint change.

**Learning objectives**
1. Define vulnerability, threat, attack and control, and state the principle of easiest penetration.
2. Explain C-I-A and the six components security must protect.
3. Classify computer criminals and analyze an attacker with method, opportunity and motive (MOM).
4. Choose controls for a small system and match each to a method of defense.
5. Classify an incident as interception, interruption, modification or fabrication, and name the goal it breaks.
6. Distinguish information security from network security.

**Hardest ideas**
- Threat, vulnerability and attack sound alike. A threat is only a possibility, and it becomes an attack only when someone exploits a vulnerability (1.1, Figure 1.2).
- Easiest penetration means the attacker picks the cheapest path. Strengthening a point that is already strong changes nothing (1.1 example, 1.3 example).
- One incident is often a chain of several threat classes, and fabrication breaks integrity in the sense of *authenticity* (1.5 table and misconception).

## Session plan

### Session 1 (60 min): Meaning of computer security, computer criminals (1.1, 1.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (`rw-r-----`, HTTP on hostel Wi-Fi, daily bank backup) | Before you start |
| 5-10 | Hook: WannaCry and SolarWinds, then "someone changed marks on our results portal last night". Show Figure 1.1 as the map of the unit | The big picture, Figure 1.1 |
| 10-22 | Mini-lecture: Pfleeger's wall and crack picture, the four words (Figure 1.2) mapped onto the portal (`admin123`). Then C-I-A, and the trade-off between confidentiality and availability | 1.1, Figure 1.2 |
| 22-30 | Board: "Finding the easiest way into the results portal". List the five paths and efforts (2, 3, 4, 6, 8). The class predicts the attacker's choice before you take the minimum. Then the "strongest firewall" misconception | 1.1 example, misconception |
| 30-37 | ConcepTest 1 | |
| 37-50 | Mini-lecture: the six kinds of criminal (table), insider, MOM (Figure 1.3). Then Colonial Pipeline: give the facts and let pairs fill in M, O and M before you show steps 1-4 | 1.2, Figure 1.3, 1.2 example |
| 50-55 | ConcepTest 2 | |
| 55-60 | Exit ticket | |

### Session 2 (60 min): Methods of defense, elements of security (1.3, 1.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.1 check Q1 (cyber café password), 1.2 check Q1 (dismissed lab assistant), 1.2 check Q2 | 1.1, 1.2 check |
| 5-17 | Mini-lecture: prevent, deter, deflect, detect, recover on the attack time line (Figure 1.4). The five kinds of control (table), and the honeypot as deflect | 1.3, Figure 1.4 |
| 17-32 | **Interactive page `weakest-link.html`.** Start with no controls. The class predicts the attacker's path after **HTTPS on login** alone (still the password, 2 hours). Add **Strong passwords + lockout** and predict again (phishing, 4 hours). Switch on all six effort controls: 26 hours, phishing. Then the "Your turn" box: switch off **Two-factor login** and have pairs predict the cost (10 hours, phishing). Finish with **Login alerts and logs** and **Offline backup**: why do they add no hours? (They detect and recover, after the attack.) | 1.3 example, try box, interactive box |
| 32-38 | The four conditions for effective controls (table). Ask: which condition did the page just show? (Overlapping controls: two-factor login guards two paths) | 1.3 What makes controls effective |
| 38-45 | ConcepTest 3 | |
| 45-55 | 1.4: the six components (Figure 1.5), adequate protection with the question paper. Run the hash program live. Before you run it, ask: "One digit changes. Will the fingerprint change a little or completely?" Stress that it *detects* but does not prevent | 1.4, Figure 1.5, code |
| 55-60 | Exit ticket | |

### Session 3 (60 min): Threats, information vs network security (1.5, 1.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 1.3 check Q1 (CCTV sign, backup, fake admin page), 1.4 check Q3 (does the hash stop the change?) | 1.3, 1.4 check |
| 5-15 | Mini-lecture: the four classes as changes to the normal flow (Figure 1.6), the class-goal table, then malware, ransomware, phishing, DoS, supply chain. Add the Gorkha 2015 backup point | 1.5, Figure 1.6 |
| 15-22 | "Classifying three real incidents" (WannaCry, SolarWinds, xz utils). Then pairs do the try box (fake eSewa page, botnet on results day) | 1.5 example, try box |
| 22-27 | ConcepTest 4 (part 1: 1.5). The "one incident, one class" misconception | 1.5 misconception |
| 27-38 | Mini-lecture: the two definitions, Figure 1.7 (network security is inside information security), comparison table. Show the four controls in the 1.6 example one at a time and have the class vote "network" or "information only" | 1.6, Figure 1.7, 1.6 example |
| 38-55 | In-class activity (below): the Pokhara cooperative case, Q12 | Q12 |
| 55-60 | Exit ticket | |

## ConcepTests

**1. (1.1)** The college has not patched its web server for six months. No one has broken in yet. In Pfleeger's terms, the unpatched server is:
- A. A threat
- B. An attack
- C. **A vulnerability** (correct)
- D. An asset

A: mixes up the weakness (the crack) with the danger (the water). B: thinks exposure already counts as an attack. An attack needs someone to exploit the weakness. D: names the object rather than its weak state. The server is an asset, but "unpatched" is the vulnerability.

**2. (1.2)** At Colonial Pipeline, which single change would most directly have removed the attackers' *opportunity*?
- A. Tougher laws against ransomware gangs
- B. **Disabling unused VPN accounts and requiring two-factor login** (correct)
- C. Paying the ransom faster
- D. A stronger firewall around the pipeline control network

A: aims at motive (deterrence), which the defender cannot control. C: recovery after the attack, not opportunity. D: ignores easiest penetration. The attackers came in through a valid VPN login, which a firewall lets through.

**3. (1.3)** With all six effort controls on, the easiest path into the results portal is phishing at 26 hours. The college can afford one more control. Which one raises the attacker's minimum cost?
- A. A second firewall in front of the web server
- B. **Stronger protection against phishing, such as blocking `.exe` attachments** (correct)
- C. A second lock on the server room
- D. An offline backup

A and C: strengthen paths that already cost 50 and 30 hours, so the minimum stays 26 (easiest penetration). D: a backup is valuable, but it is *recover*. It adds no effort before the attack (the page shows 0 hours).

**4. (1.5)** On its way to the bank, an attacker changes the account number inside a payment request, and the bank processes it. Class of threat?
- A. Interception
- B. **Modification** (correct)
- C. Fabrication
- D. Interruption

A: "in transit" makes students think of interception. Reading alone would be interception, but here the data is changed. C: confuses changing an existing object with creating a new false one. D: the payment did go through, so nothing was made unavailable.

## In-class activity
**Case analysis in threes: the Pokhara cooperative (practice question Q12), 17 minutes.**
1. (2 min) Read the case aloud. Each group copies a five-row grid: *Vocabulary* (asset, vulnerabilities, threat, attack), *MOM and kind of criminal*, *Threat classes and goals*, *Controls by method of defense*, *Network or information security?*
2. (8 min) Groups fill the grid. Each group must name at least one control for each of the five methods and label its kind (encryption, software, hardware, policy, physical).
3. (5 min) Three groups each report one row. Others add only what is missing.
4. (2 min) You read the judgment line from the Q12 model answer.

**Expected output:** vulnerabilities = an untrained user, attachments run freely, the backup in the same server. Career criminals, motive money. Fabrication (the fake regulator email, authenticity) then interruption (availability). Controls: training and attachment blocking (prevent), a reporting policy (deter), antivirus and alerts (detect), an offline or off-site backup (recover). Mainly an information-security failure, because a person and a procedure failed, not the network.

## Exit ticket
- **Session 1:** (1) In "a strong-password rule on the portal", is the rule a threat, a vulnerability or a control? (2) Give the M, the O and the M for a dismissed employee who deletes records.
- **Session 2:** (1) Name the method of defense for a daily offline backup. (2) In one sentence, why did switching off two-factor login drop the attacker's cost from 26 to 10 hours?
- **Session 3:** (1) Class and goal broken: a fake bank SMS asking for a PIN. (2) Is shredding old salary printouts network security or information security? Why?

## Common sticking points
- **Threat vs vulnerability vs attack.** Use a house. An unlocked back door is the vulnerability. A burglar in the area is the threat. The burglar walking in through that door is the attack. A lock is the control. Then map the same four words onto the portal again.
- **Easiest penetration as "most likely".** Students hear it as "the most obvious attack". Point at the 1.3 example: the server room was the most visible target and was never the easiest path.
- **Fabrication vs modification.** Ask: "Did this object exist before the attacker?" If yes and it was changed, it is modification. If the attacker made it up, it is fabrication. Fabrication breaks integrity in the sense of authenticity, not confidentiality.
- **Detect and recover controls "do nothing" on the page.** The page measures effort before the attack. Alerts and backups work during and after it (Figure 1.4), and they matter just as much. Ransomware victims with offline backups recover.
- **Deter vs deflect.** Deter makes *this* target harder or riskier. Deflect makes *another* target more attractive. A CCTV sign deters, and a honeypot deflects.
- **"Both" for every 1.6 question.** Network security sits inside information security (Figure 1.7), so every network control is also information security. The real question is whether a network is involved at all.
- **The hash "protects" the marks.** It only detects the change, and only if the stored fingerprint is kept where the attacker cannot change it (1.4).
- **[verify] mark.** The notes mark the NIC Asia Bank SWIFT incident (October 2017) as [verify]. Check the details before you quote them as an exam fact.

## Assignment idea
**An easiest-penetration audit of a system the student uses** (the college portal, a cyber café, a family shop's billing PC, or an eSewa/Khalti account; 2 pages; individual).
1. Name the assets, using the six components, and say which C-I-A goal matters most for each.
2. List at least five ways in, people and physical paths included, with estimated attacker effort in hours (teaching numbers, as in 1.1). Identify the easiest path.
3. For each way in, name the threat class and the goal it breaks.
4. Do a MOM analysis of the most likely attacker, and name the kind of criminal.
5. Propose four controls, covering at least three methods of defense and three kinds of control, and say how each changes the minimum effort. The `weakest-link.html` page may be used as a model.
6. State whether the main risk is a network-security or an information-security problem.

| Criterion | Marks |
|---|---|
| Assets and goals correctly identified | 2 |
| Ways in complete (people and physical included); easiest path found | 3 |
| Threat classes and goals correct | 2 |
| MOM analysis and kind of criminal | 2 |
| Controls cover the methods and kinds, with effect on minimum effort | 4 |
| Network vs information security judgment | 1 |
| Clear, plain writing | 1 |
| **Total** | **15** |

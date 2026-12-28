# Unit 5: Security in Networks — Teacher Guide

## At a glance
**Hours:** 8 theory hours, taught as eight 60-minute sessions. **Labs:** five of the ten course labs belong to this unit and are written up in the notes. Lab 6 (Nmap) and Lab 7 (Wireshark) come after session 2. Lab 8 (firewall with ufw) comes after session 4. Lab 10 (Snort IDS) comes after session 5. Lab 9 (e-mail with PHP) comes after session 6. Run every lab on a host-only network of lab VMs. Never scan or sniff the college network.

**Learning objectives**
1. Classify eavesdropping, spoofing, MITM, DoS/DDoS and port scanning by the C-I-A goal each one breaks.
2. Compare link and end-to-end encryption, and explain VPNs and segmentation.
3. Apply a firewall rule table top-down, and fix a badly ordered table.
4. Distinguish signature from anomaly IDS and NIDS from HIDS, and read a Snort rule.
5. Place security protocols on the OSI and TCP/IP layers, and recall the common port numbers.
6. Explain PGP and S/MIME, and trace a TLS 1.3 handshake.
7. Calculate ESP packet size in transport and tunnel mode, and choose the right mode.
8. Recommend network controls for a small organization and justify each one.

**Hardest ideas**
- First match is not best match. A broad allow above a narrow deny shadows the deny (5.3, packet B).
- With link encryption, data is in clear text *inside* every node. "Encrypted on the wire" is not the same as "encrypted end to end" (5.2, 5.5).
- ESP padding: the 2-byte trailer is added *before* rounding up to 16 bytes, and tunnel mode encrypts the original IP header too (5.9).

## Session plan

### Session 1 (60 min): Why networks are hard; eavesdropping, spoofing, MITM (5.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (RSA keys, interception, symmetric vs public key) | Before you start |
| 5-10 | Hook: the Mirai/Dyn story, then Figure 5.1 as the map of the unit | The big picture, Figure 5.1 |
| 10-25 | Mini-lecture: the "Cafe_Free" hook, Pfleeger's six reasons networks are harder to protect, eavesdropping, the four kinds of spoofing | 5.1 |
| 25-35 | Board: walk through Figure 5.2 one arrow at a time. Students say which threat class each arrow is | Figure 5.2 |
| 35-45 | ConcepTest 1 | |
| 45-55 | Pairs: 5.1 check Q1 (MITM on hostel Wi-Fi, goal broken at each step) | 5.1 check |
| 55-60 | Exit ticket | |

### Session 2 (60 min): DoS, amplification, port scanning (5.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the threat class and goal for sniffing, ARP spoofing and MITM | 5.1 |
| 5-18 | Mini-lecture: the DoS table. Draw the SYN flood on a three-way handshake | 5.1 DoS table |
| 18-28 | Board: the DNS amplification example, step by step ($k = R/Q$) | 5.1 example |
| 28-35 | "Your turn: a smaller amplifier" done alone, then compared (k = 35, 280 Mbit/s, link full) | 5.1 try box |
| 35-50 | Port states (open, closed, filtered). Run the `connect_scan` program live, and ask the class to predict each line first | 5.1 port scanning code |
| 50-55 | The "scanning is harmless" misconception; brief for Labs 6 and 7 | 5.1 misconception, Labs 6-7 |
| 55-60 | Exit ticket | |

### Session 3 (60 min): Network security controls (5.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one Lab 7 finding (what Telnet showed vs SSH), plus 5.1 check Q2 and Q3 | 5.1 check |
| 5-20 | Mini-lecture: link vs end-to-end encryption, built row by row in the comparison table | 5.2, Figure 5.3 |
| 20-30 | VPNs: site-to-site vs remote access, and the Colonial Pipeline link to Unit 1 | Figure 5.4 |
| 30-40 | Segmentation, router ACLs, redundancy, honeypots | 5.2 |
| 40-50 | Small groups: cover the answers in "Matching controls to the threats of 5.1", have groups predict each control, then compare | 5.2 example |
| 50-55 | The "we use a VPN" misconception | |
| 55-60 | Exit ticket | |

### Session 4 (60 min): Firewalls (5.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.2 check questions 1-3 | 5.2 |
| 5-18 | Mini-lecture: reference monitor, the three firewall types and their table, DMZ | 5.3, Figure 5.5 |
| 18-28 | First match (Figure 5.6). Decide packets A, C and D together on the board | 5.3 example |
| 28-40 | **Interactive page `firewall-rules.html`.** Project it with **First draft**. (a) Load packet B. The class predicts the deciding rule, then press **Step** down the table (rule 1 allow). (b) Click **Fixed table**, predict, **Run** (rule 1 deny). (c) Delete the last line and send packet E. The class predicts (no rule matches; the default deny decides) | 5.3 interactive box |
| 40-48 | ConcepTest 2 | |
| 48-55 | "Your turn: three more packets" (F: rule 6 deny; G: rule 1 deny; H: rule 4 allow) | 5.3 try box |
| 55-60 | Exit ticket; brief for Lab 8 (same shadowing fault in ufw) | Lab 8 |

### Session 5 (60 min): Intrusion detection (5.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.3 check Q1 and Q3, and one packet against the draft table | 5.3 |
| 5-18 | Mini-lecture: IDS vs IPS, signature vs anomaly table, false positive and false negative | 5.4 |
| 18-25 | NIDS vs HIDS on Figure 5.7; stealth mode | Figure 5.7 |
| 25-33 | Read the Snort rule field by field; show the `UNION/**/SELECT` false negative | 5.4 Snort signature |
| 33-43 | Run the threshold program. The class predicts whether 6, 9 and 48 raise an alert before you show the output. Discuss window 9 as a false positive | 5.4 code, example |
| 43-50 | "Your turn: a new baseline" (σ = 1.41, T = 15.24; 14 normal, 16 alert) | 5.4 try box |
| 50-55 | ConcepTest 3 | |
| 55-60 | Exit ticket; brief for Lab 10 | Lab 10 |

### Session 6 (60 min): Secure e-mail and protocol layers (5.5, 5.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.4 check questions 1-3 | 5.4 |
| 5-18 | Mini-lecture: the e-mail path (Figure 5.8), the threat table, transport TLS vs end-to-end, SPF/DKIM/DMARC | 5.5 |
| 18-25 | Pairs: "Choosing protection for the marks e-mail". Cover step 4 and let pairs decide | 5.5 example |
| 25-40 | Layers: Figure 5.9 and the layer table; the rule of thumb (higher layer knows users, lower layer covers more traffic) | 5.6, Figure 5.9 |
| 40-50 | Port-number drill: call out a service and the class shouts the port. Then read the Lab 6 Nmap result with the port table | 5.6 port table, example |
| 50-55 | 5.6 check Q2 (WPA3 vs TLS in the café) | |
| 55-60 | Exit ticket; brief for Lab 9 | Lab 9 |

### Session 7 (60 min): PGP, S/MIME and TLS (5.7, 5.8)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: ports of SSH, SMTP, HTTPS, IMAPS; which layer IPSec sits at | 5.6 |
| 5-18 | Mini-lecture: PGP's four steps (Figure 5.10), hybrid encryption, PGP vs S/MIME trust table | 5.7 |
| 18-25 | Run the toy PGP program. Students check `pow(2790, 2753, 3233)` = 65 themselves | 5.7 example |
| 25-40 | TLS 1.3 handshake on Figure 5.11, then the toy Diffie-Hellman program and forward secrecy | 5.8, Figure 5.11 |
| 40-48 | ConcepTest 4 | |
| 48-55 | The padlock misconception: show `esewa-login-help.com` and ask what the padlock does and does not prove | 5.8 misconception |
| 55-60 | Exit ticket | |

### Session 8 (60 min): IPSec and unit review (5.9)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 5.8 check questions 1-3 | 5.8 |
| 5-18 | Mini-lecture: AH, ESP, SA and SPI, IKE, anti-replay, NAT; transport vs tunnel (Figure 5.12) and the two tables | 5.9 |
| 18-30 | Board: ESP overhead for 1400 bytes (tunnel 1468, transport 1452) | 5.9 example |
| 30-38 | "Your turn: a 500-byte packet" (tunnel 572, transport 556) | 5.9 try box |
| 38-55 | In-class activity (below) | Q13 |
| 55-60 | Exit ticket; set Q12 as revision | Practice questions |

## ConcepTests

**1. (5.1)** An attacker on the hostel Wi-Fi sends false ARP replies so that all traffic to the gateway passes through their laptop. Which threat class is *this step*, and which goal does it break?
- A. Interception, confidentiality
- B. **Fabrication, integrity (authenticity)** (correct)
- C. Interruption, availability
- D. Modification, confidentiality

A: students name the attacker's goal (reading traffic) rather than the step (faking an identity). C: they think rerouting traffic means it is blocked. D: they mix up the threat class with the goal.

**2. (5.3)** The draft table of 5.3 receives tcp from 203.0.113.9 to 192.168.10.10 port 80. What happens?
- A. Rule 3 denies it, because it is from the attacker network
- B. **Rule 2 allows it** (correct)
- C. Rule 6 denies it
- D. Rule 1 allows it

A: "the firewall finds the most specific rule". C: students think a denied source falls through to the default deny. D: they match on destination only and ignore the port (443 vs 80).

**3. (5.4)** A college's IDS raises 200 alerts a day, almost all of them on students mistyping passwords. Which statement is right?
- A. It is a signature IDS with an old database
- B. These are false negatives
- C. **It is likely an anomaly IDS with too low a threshold; raising it cuts false positives but may hide slow attacks** (correct)
- D. Switching to a HIDS would remove them

A: signature IDS give *few* false positives. B: students mix up the two error types. D: the sensor's location does not change what counts as unusual.

**4. (5.8)** A man in the middle runs a separate Diffie-Hellman exchange with the browser and with the bank. What makes the browser reject it?
- A. The ClientHello random number
- B. Diffie-Hellman itself, because the shares are secret
- C. **The CertificateVerify signature, which needs the bank's private key** (correct)
- D. The record protocol's encryption

A: the random numbers are public. B: Diffie-Hellman stops eavesdroppers, not a man in the middle (see 5.1: "encryption alone does not stop it"). D: the attacker holds both session keys, so it can encrypt too.

## In-class activity
**Butwal cooperative network design (groups of three, 17 minutes, session 8).** Use practice question Q13: 20 PCs, a public website, a MySQL members database, a branch in Bhairahawa, and staff who work from home.

**Think (3 min):** On their own, each student lists the three threats from 5.1 that they fear most.
**Group (9 min):** The group draws the network on one page, with a DMZ, segments, a VPN and an IDS sensor, and writes four firewall rules in first-match order ending in deny.
**Share (5 min):** Two groups present. The class tries to find one packet that passes a rule it should not.

**Expected output:** web server in the DMZ; MySQL inside, 3306 reachable only from the web server and never from the Internet; a site-to-site IPSec tunnel-mode VPN to Bhairahawa; a remote-access VPN with two-factor login for home workers; HTTPS on the website; a NIDS on the DMZ and a HIDS on the database server; a rule table with specific denies above broad allows and a default deny. Each control is justified by a goal and by easiest penetration (the home-worker VPN password is the weakest point).

## Exit ticket
- **Session 1:** Name the threat class of eavesdropping and of spoofing. What stops a man in the middle?
- **Session 2:** 100-byte request, 4,000-byte reply, 5 Mbit/s of requests: find k and the traffic at the victim. What does "filtered" mean?
- **Session 3:** Where is the data in clear text with link encryption? Give one risk a VPN does not remove.
- **Session 4:** Why does rule order matter? What should the last rule be?
- **Session 5:** Define a false positive. Why can a NIDS not see an attack inside HTTPS?
- **Session 6:** Why is STARTTLS on every hop not end-to-end? Give the ports of SMTP, DNS and RDP.
- **Session 7:** Why does PGP use a session key? What is forward secrecy?
- **Session 8:** Why does a site-to-site VPN use tunnel mode? Why does AH fail through NAT?

## Common sticking points
- **"Most specific rule wins."** Hand out the rule table on paper strips. Students must read the strips aloud in order and stop at the first one that fits. Nobody may look ahead.
- **Link vs end-to-end.** Use a sealed letter versus a guard on each bus. With link encryption, the guard opens your letter at every bus station to read the address. With end-to-end encryption, only the address is on the outside.
- **Open, closed, filtered.** Knock on three doors. One person says "come in" (open). One says "nobody lives here" (closed, RST). One door is silent (filtered).
- **ESP arithmetic.** Students pad the data before adding the 2-byte trailer, or forget the IV. Write the five parts in a fixed order on the board each time: header 8, IV 16, encrypted (data + 2, rounded up to 16), ICV 16, plus 20 for an IP header.
- **TLS "replaces TCP".** Draw TLS as a pipe *inside* the TCP pipe.
- **Labs.** The notes mark Nmap, Wireshark, ufw, Snort, PHPMailer and openssl output as [verify]. Run each lab on the lab VMs once before class, because Snort 2 and Snort 3 configurations differ.

## Assignment idea
**Firewall and IDS report for a lab VM** (pairs, 2-3 pages plus screenshots). Build on Labs 6, 8 and 10.
1. Run Nmap on the lab VM. List each open port, its service, and whether it should be open, using the 5.6 port table.
2. Write a ufw rule table that closes the unsafe ports, allows SSH only from the lab subnet, and ends in default deny. Show `ufw status numbered` and an Nmap scan from a second VM afterwards.
3. Write one Snort rule of your own, trigger it, and show the alert. Give one way an attacker could evade it.
4. In one paragraph: which threat from 5.1 is still not covered, and which control from 5.2 would cover it?

| Criterion | Marks |
|---|---|
| Scan read correctly against the port table | 3 |
| Rule table correct in order, with default deny, and verified by a second scan | 4 |
| Snort rule works, alert shown, evasion explained | 4 |
| Remaining threat and control justified | 2 |
| Clear writing and screenshots | 2 |
| **Total** | **15** |

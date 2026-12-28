# Unit 5: Security in Networks — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 5.1a Eavesdropping, spoofing, MITM | 60 min | Medium | step's threat class vs attacker's aim | Wi-Fi MITM, goal per step |
| 5.1b DoS, amplification, port scanning | 60 min | Medium | amplification needs spoofing; port states | Amplification sums, scan read |
| 5.2 Network security controls | 60 min | Medium | "on the wire" = "end to end" | Link vs end-to-end encryption |
| 5.3 Firewalls | 60 min | Hard | "the most specific rule wins" | Decide packets, fix the table |
| 5.4 Intrusion detection systems | 60 min | Medium | false positives vs false negatives | Threshold sums, Snort rule |
| 5.5 Secure e-mail | 30 min | Medium | STARTTLS every hop = end-to-end | Protect a marks e-mail |
| 5.6 Protocols on OSI and TCP/IP | 30 min | Easy | "TLS replaces TCP"; port numbers | Port table, Nmap result |
| 5.7 PGP and S/MIME | 30 min | Medium | "PGP encrypts with the public key" | Explain PGP's four steps |
| 5.8 SSL and TLS | 30 min | Hard | what stops a man in the middle | Trace the TLS 1.3 handshake |
| 5.9 IPSec | 60 min | Hard | ESP padding order; tunnel vs transport | ESP size in both modes |

**Needs from before:** Computer Networks; Units 1–3. **Sets up:** Unit 6 (security plan, risk), Unit 7 (scanning law).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1a Eavesdropping, spoofing and MITM

*60 min · Session 1 · Medium*

::: keyidea
Eavesdropping reads traffic (interception, confidentiality). Spoofing fakes an identity (fabrication, integrity). A man in the middle reads and changes; only **authenticating the other end** stops it.
:::

**Open with.** Mirai: home cameras and routers flooding Dyn, October 2016; Figure 5.1 maps the unit. Hook: you join "Cafe_Free" in a Thamel café. Who sees your traffic? Is it even the café's access point?

**Board example.** Pfleeger's six reasons networks are harder to protect (sharing, complexity, unknown perimeter, many points of attack, anonymity, unknown paths). Figure 5.2 arrow by arrow: false ARP reply to the student, to the gateway, login copied, reply maybe changed. Students name each arrow's threat class.

**Ask the class.**

1. "False ARP replies route gateway traffic through the attacker. Threat class and goal of *this step*?" → **Fabrication, integrity (authenticity)**. "Interception" names the attacker's aim, not the step; "interruption" = thinks rerouting blocks traffic.
2. "Telnet or SSH: which leaks the password to a sniffer?" → **Telnet** (clear text, like FTP, HTTP, old POP3).
3. "Does encryption alone stop a MITM?" → **No**, not if the attacker does the key exchange with each side. A certificate (5.8) does.

::: misconception
"Eavesdropping and spoofing are the same." Eavesdropping is passive: it sends nothing, the victim notices nothing. Spoofing must send something false. Ask "does the attacker transmit?"
:::

**Check before moving on.** "Threat class of eavesdropping, of spoofing? What stops a MITM?" (interception; fabrication; a server certificate)

**Assign.**

- **Easy:** Practice Q1.
- **Core:** 5.1 check Q1: how an attacker on hostel Wi-Fi becomes a man in the middle, goal at each step. *Rubric (5): joins Wi-Fi or evil twin (1), ARP spoofing as fabrication (2), interception and modification with goals (2).*
- **Stretch:** For IP, ARP, evil twin and DNS spoofing: what is faked, what is gained?

**Use.** Notes 5.1, Figures 5.1-5.2 · Lab 7: Wireshark/tcpdump on Telnet vs SSH (output [verify]) · Exam: Q1.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.1b DoS, amplification and port scanning

*60 min · Session 2 · Medium*

::: keyidea
DoS is interruption and breaks availability. Amplification multiplies the attacker's bandwidth by $k = R/Q$ and **needs a spoofed source**. A port scan is reconnaissance: open, closed or filtered.
:::

**Open with.** Starter: threat class and goal for sniffing, ARP spoofing and MITM. Then draw the three-way handshake and show the SYN flood: the server waits for ACKs that never come until its half-open table is full.

**Board example.** DNS amplification on a college link: 60-byte queries, 3,000-byte replies, 20 Mbit/s of queries, 100 Mbit/s link. $k = 3000/60 = 50$; $50 \times 20 = 1000$ Mbit/s; 10 times the link, so availability is lost. Replies go to the spoofed source, so the DNS servers look like the attackers. Then run `connect_scan` live: the class predicts each line first (50021 closed, 50022 open, 50023 closed, 50080 open).

**Ask the class.**

1. "Requests 50 bytes, replies 1,750, 8 Mbit/s at a 200 Mbit/s link?" → **k = 35, 280 Mbit/s, link full**. A wrong k means they divided the wrong way.
2. "Why must the amplifier spoof, but an eavesdropper need not?" → **replies go to the source address; an eavesdropper sends nothing**.
3. "A firewall silently drops the SYN to port 50023. What does Nmap say?" → **filtered**. "Closed" means they missed that closed needs a RST.

::: misconception
"A port scan is harmless, so I can scan any site." Without written permission it can break the law (Unit 7). Knock on three doors: "come in" (open), "nobody lives here" (closed, RST), silence (filtered). Scan only lab VMs or `scanme.nmap.org`.
:::

**Check before moving on.** "100-byte request, 4,000-byte reply, 5 Mbit/s of requests: k and traffic at the victim?" (k = 40; 200 Mbit/s)

**Assign.**

- **Easy:** Practice Q6.
- **Core:** "Your turn: a smaller amplifier", plus 5.1 check Q2 and Q3. *Rubric (5): k correct (1), victim traffic (1), link verdict (1), spoofing reason (1), filtered explained (1).*
- **Stretch:** Match each row of the DoS table (ping flood, smurf, SYN flood, ping of death, amplification) to its main defense and say why it works.

**Use.** Notes 5.1, DoS table, port-scan code · Lab 6: Nmap SYN scan of a lab VM (output [verify]) · Exam: Q6.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.2 Network security controls

*60 min · Session 3 · Medium*

::: keyidea
Link encryption protects one hop and leaves data in clear text **inside every node**. End-to-end encryption protects the data all the way. A VPN tunnels networks across the Internet; segmentation limits how far an attacker spreads.
:::

**Open with.** Starter: one Lab 7 finding (Telnet showed the password, SSH did not). Then: "A college cannot put a guard on every cable. Which controls work when the attacker can see the network?" Three aims: make traffic useless, keep the attacker out, notice the attacker.

**Board example.** Figure 5.3: two routers. Link: each router decrypts, reads headers, re-encrypts. End-to-end: routers forward bytes they cannot read. Build the comparison table row by row (data in nodes, who applies it, hardware vs software, headers, keys, WPA3 vs HTTPS). Then Figure 5.4: Pokhara branch to Kathmandu head office through two VPN gateways.

**Ask the class.**

1. "Bank data crosses five ISP routers. Which encryption protects it from a dishonest ISP employee?" → **end-to-end**. "Link" means they think encrypted on the wire is enough.
2. "Why does WPA3 not hide your password from the café owner?" → **the café's access point decrypts it**; TLS does.
3. "Malware in the student lab must not reach accounts. Which control?" → **segmentation**: separate segments with a firewall between.

::: misconception
"We use a VPN, so we are secure." Use the letter and bus guard: link encryption is a guard who opens your letter at each station. A VPN guards only the road between offices; inside each office the letter is open, a laptop can carry malware in, and a stolen VPN password works like an employee's (Colonial Pipeline, Unit 1).
:::

**In-class activity (10 min, small groups).** Cover the answers in "Matching controls to the threats of 5.1"; groups predict a control for each of the five threats, then compare.

**Check before moving on.** "Where is data in clear text with link encryption? One risk a VPN does not remove?" (inside every intermediate node; malware on the remote laptop, or a stolen VPN password)

**Assign.**

- **Easy:** 5.2 check Q2.
- **Core:** Practice Q7 (link vs end-to-end, five criteria). *Rubric (5): one mark per correct criterion.*
- **Stretch:** 5.2 check Q3, adding which traffic the accounts firewall should allow.

**Use.** Notes 5.2, Figures 5.3-5.4, comparison table · Exam: Q7.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.3 Firewalls

*60 min · Session 4 · Hard (first match is not best match)*

::: keyidea
A firewall reads its rule table top-down and **the first matching rule decides**. Rule order is part of the policy: specific denies above broad allows, and a default deny at the end.
:::

**Open with.** "Every packet reaches the college through one link. What if a program there dropped packets that break our rules?" A firewall must be a reference monitor: always invoked, tamperproof, small enough to check. A staff member's 4G hotspot bypasses it.

**Board example.** Packet filter vs stateful vs proxy table; the DMZ of Figure 5.5 (web .10, mail .25, inside 10.0.0.0/24). Then the six-rule draft table and Figure 5.6. Decide A (rule 1 allow), C (rule 3 deny), D (rule 5 allow) together. Run the Python `first_match` program to confirm.

**Ask the class.**

1. "tcp from 203.0.113.9 to 192.168.10.10 port 80. What happens?" → **Rule 2 allows it**. "Rule 3 denies" = most-specific-wins thinking; "rule 1" = matching on destination only, ignoring the port.
2. "Last rule is `allow any any any any`. Problem?" → **anything not denied is open**; end with deny.
3. "Block `.exe` attachments: which firewall type?" → **application proxy**; the others see only headers.

::: misconception
"The firewall finds the best rule." Hand out the rules on paper strips. Students read them aloud in order and stop at the first that fits; nobody may look ahead.
:::

**In-class activity (12 min, predict then reveal).** Interactive page with **First draft**: load packet B, predict, **Step** (rule 1 allow). **Fixed table**, predict, **Run** (rule 1 deny). Delete the last line, send packet E (no rule matches; the default deny decides).

**Check before moving on.** "Why does rule order matter? What should the last rule be?" (first match decides, so a broad allow shadows a later deny; default deny)

**Assign.**

- **Easy:** Practice Q2; "Your turn: three more packets" (F rule 6 deny, G rule 1 deny, H rule 4 allow).
- **Core:** Practice Q9. *Rubric (5): (a), (b), (c) one each; shadowing explained (1); fix (1).*
- **Stretch:** Practice Q11, with a recommendation for the Internet link and for e-mail.

**Use.** Notes 5.3, Figures 5.5-5.6, firewall types table · Interactive: Firewall rule table: first match wins · Lab 8: ufw, same shadowing fault (output [verify]) · Exam: Q2, Q9, Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.4 Intrusion detection systems

*60 min · Session 5 · Medium*

::: keyidea
A firewall prevents; an IDS **detects and alerts**. Signature IDS catch known attacks with few false alarms; anomaly IDS can catch new attacks but raise more false alarms. NIDS see many hosts; HIDS see inside one.
:::

**Open with.** The gate must stay open on 443, and an attack can walk through it inside a normal request. Banks have locks *and* CCTV.

**Board example.** Signature vs anomaly table; false positive and false negative. Figure 5.7: NIDS on the DMZ mirror port, HIDS on the marks DB server; stealth mode. Read the Snort rule field by field, then show `UNION/**/SELECT` slipping past it. Run the threshold program: baseline mean 5.00, sd 1.10, $T = \mu + 3\sigma$ printed 8.29. Class predicts 6, 9, 48 first (normal, ALERT, ALERT). Window 9 may be one student with a new password: a false positive. Multiplier 4 gives about 9.38 but lets slow attacks hide.

**Ask the class.**

1. "200 alerts a day, almost all mistyped student passwords. Which is right?" → **Likely an anomaly IDS with too low a threshold; raising it cuts false positives but may hide slow attacks**. "False negatives" = error types mixed up; "switch to HIDS" = thinks location changes what is unusual.
2. "A worm uses a never-seen flaw. Which IDS might catch it?" → **anomaly**; no signature exists yet.
3. "Why can the NIDS not read an attack inside HTTPS?" → **TLS encrypts the payload**; a HIDS sees it after decryption.

::: misconception
"An IDS stops attacks." A plain IDS only alerts; someone must read and act. Only an IPS in the traffic path blocks. An unwatched IDS is a camera with no guard.
:::

**Check before moving on.** "Define a false positive." (an alert on harmless activity)

**Assign.**

- **Easy:** Practice Q4.
- **Core:** "Your turn: a new baseline" (σ = 1.41, T = 15.24; 14 normal, 16 alert) plus 5.4 check Q3. *Rubric (5): σ (1), T (1), both windows (1), new header (1), "443 is encrypted, so no match" (1).*
- **Stretch:** Write your own Snort rule for the lab VM and one way to evade it (guide assignment, step 3).

**Use.** Notes 5.4, Figure 5.7, Snort rule, threshold code · Lab 10: Snort alert (output [verify]; Snort 2 vs 3 configs differ) · Exam: Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.5 Secure e-mail

*30 min · Session 6 · Medium*

::: keyidea
Plain e-mail has no confidentiality, integrity or sender authenticity. TLS protects each hop; SPF, DKIM and DMARC protect the sending **domain**; only PGP or S/MIME protects the **message** end to end.
:::

**Open with.** Marks e-mailed through two or three servers: who reads them? Can someone fake the principal's mail? SMTP (1982) was built for a small trusted network: "From:" is whatever the sender types.

**Board example.** Figure 5.8: MUA → MTA (587) → MTA (25) → MUA (IMAP 993 / POP3 995). Threat table: interception, blocking, content modification, forgery, replay, repudiation, phishing, each with its goal. Then transport TLS vs end-to-end, as in 5.2.

**Ask the class.**

1. "Every server uses STARTTLS. End-to-end?" → **No**: each server decrypts and stores clear text. "Yes" confuses the wire with the servers.
2. "What does DKIM address, and leave open?" → **sending-domain forgery and changes in transit; interception stays open**, and it does not prove which person sent it.
3. "Why does the PHP lab read the password from an environment variable?" → **anyone reading the file would learn it**.

::: misconception
"Gmail uses HTTPS, so my mail is end-to-end encrypted." HTTPS covers only browser to Gmail. Students name where mail sits readable: Google's servers, the receiver's provider, any hop without TLS.
:::

**In-class activity (7 min, pairs).** "Choosing protection for the marks e-mail": cover step 4; pairs decide. (Sign and encrypt with S/MIME or PGP.)

**Check before moving on.** "Why is STARTTLS on every hop not end-to-end?" (each server decrypts and stores clear text)

**Assign.**

- **Easy:** 5.5 check Q1 and Q2.
- **Core:** Table for the marks e-mail: what transport TLS, SPF/DKIM/DMARC and S/MIME each protect and miss. *Rubric (6): two marks per mechanism, one per column.*
- **Stretch:** Match each threat-table row to the mechanism that answers it, or none.

**Use.** Notes 5.5, Figure 5.8, e-mail threat table · Lab 9: PHPMailer over STARTTLS ([verify] header check) · Exam: Q13 (e-mail part).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.6 Security protocols on OSI and TCP/IP

*30 min · Session 6 · Easy*

::: keyidea
Each layer has its own security protocol: PGP/S/MIME/SSH (application), TLS (transport), IPSec (network), WPA3 (link). **Higher layers know users and messages; lower layers cover more traffic without changing programs.**
:::

**Open with.** "Why so many security protocols: TLS, IPSec, WPA3, PGP?" Each protects a different layer, and what it can protect depends on where it sits.

**Board example.** Figure 5.9 (OSI 7 layers beside TCP/IP 4, with a protocol at each) and the layer table. Then a port drill: call out a service, the class shouts the port (SSH 22, Telnet 23, SMTP 25, DNS 53, HTTP 80, HTTPS 443, MySQL 3306, RDP 3389). Read the Lab 6 result: close 21 and 23, keep 22 from the inside only, 25 only on a mail server, 80 redirects to 443.

**Ask the class.**

1. "Protect every program between a branch and head office without changing any program?" → **network layer, IPSec** (tunnel mode). "TLS" means they missed that each program must add it.
2. "Nmap shows 3306/tcp open on a web server." → **MySQL; never open to the Internet**, block it and allow only the web server.
3. "Does TLS replace TCP?" → **No, it runs on top of TCP**.

::: misconception
"TLS is a transport-layer protocol, so it replaces TCP." Draw TLS as a pipe *inside* the TCP pipe. Books place it at transport or session; all agree it sits between TCP and the application.
:::

**Check before moving on.** "Ports of SMTP, DNS and RDP?" (25, 53, 3389)

**Assign.**

- **Easy:** Practice Q3.
- **Core:** 5.6 check Q2 (WPA3 vs TLS in the café) and Q3. *Rubric (4): WPA3 is link, decrypted by the access point (1); TLS end-to-end (1); 3306 is MySQL (1); action (1).*
- **Stretch:** For each row of the layer table, give one thing that protocol can protect that the one below cannot, and one that it cannot.

**Use.** Notes 5.6, Figure 5.9, layer and port tables · Lab 6 result read with the port table · Exam: Q3.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.7 PGP and S/MIME

*30 min · Session 7 · Medium*

::: keyidea
PGP and S/MIME both **sign with the sender's private key** and **encrypt a one-time session key with the receiver's public key** (hybrid encryption). They differ in trust: web of trust for PGP, CAs for S/MIME.
:::

**Open with.** Starter: ports of SSH, SMTP, HTTPS, IMAPS; which layer IPSec sits at. Then: secure e-mail (5.5) needs end-to-end protection of the message itself, built from Unit 2's tools.

**Board example.** Figure 5.10, in order: **sign** (hash, encrypt with sender's private key), **compress** (ZIP), **encrypt** (random session key, AES; session key under receiver's public key), **encode** (radix-64). Run the toy PGP program: hash 2523, signature 1700, wrapped key 2790, session key 65, signature valid. Students check `pow(2790, 2753, 3233)` = 65 themselves.

**Ask the class.**

1. "Why compress *before* encrypting?" → **shorter, fewer patterns; encrypted data looks random and does not compress**.
2. "Which number does an eavesdropper see, and why can't they get 65?" → **2790; they need Bob's private key 2753, which needs the factors of 3233** (infeasible at 2048 bits).
3. "A university wants keys it can revoke when staff leave. PGP or S/MIME?" → **S/MIME**: its own CA can revoke centrally. "PGP" means they missed that a web of trust has no central authority.

::: misconception
"PGP encrypts the whole message with the receiver's public key." Ask "how long is the message, and how long is the session key?" Public-key is slow, so only the short key is wrapped; AES does the bulk.
:::

**Check before moving on.** "Why does PGP use a session key?" (public-key encryption is too slow for long messages; a fast symmetric key does the bulk and only it is wrapped)

**Assign.**

- **Easy:** 5.7 check Q1 and Q3.
- **Core:** Practice Q8. *Rubric (5): sign (1), compress and why (1), session key (1), wrap key and radix-64 (1), why hybrid (1).*
- **Stretch:** Walk Bob's side of the toy example: which key does each step use, and what does each check prove?

**Use.** Notes 5.7, Figure 5.10, toy PGP code, PGP vs S/MIME table · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.8 SSL and TLS

*30 min · Session 7 · Hard*

::: keyidea
TLS agrees a fresh key by **Diffie-Hellman**, proves the server's identity with a **certificate and CertificateVerify**, and encrypts every byte with the record protocol. Fresh secrets per session give **forward secrecy**.
:::

**Open with.** The padlock for Khalti: two computers that never met agree a secret key over a network an attacker can watch. How?

**Board example.** Figure 5.11: ClientHello (versions, cipher suites, random, key share A); ServerHello (choice, random, key share B); both compute the secret; Certificate, CertificateVerify, Finished; client Finished. Then run toy Diffie-Hellman: p = 23, g = 5, secrets 6 and 15, A = 8, B = 19, both keys 2. The eavesdropper sees 23, 5, 8, 19, never 6 or 15. Finish with the TLS 1.2 vs 1.3 table (1 round trip, (EC)DHE only, AEAD only).

**Ask the class.**

1. "A MITM runs separate Diffie-Hellman with the browser and the bank. What makes the browser reject it?" → **The CertificateVerify signature, which needs the bank's private key**. "Diffie-Hellman" means they think it stops a MITM (it stops only eavesdroppers); "record encryption" misses that the attacker holds both session keys.
2. "Server key stolen next year. Can recorded sessions be read?" → **No**: 6 and 15 were thrown away.
3. "Why disable TLS 1.0 and 1.1 in 2026?" → **deprecated in 2021; old hashes (MD5, SHA-1); downgrade risk**.

::: misconception
"The padlock means the site is safe." Show `esewa-login-help.com`: it can hold a valid certificate for its own name. The padlock proves encryption and name ownership only. Read the address.
:::

**Check before moving on.** "What is forward secrecy?" (a later-stolen server private key cannot decrypt recorded sessions, because each session's secrets were discarded)

**Assign.**

- **Easy:** 5.8 check Q2 and Q3.
- **Core:** Practice Q10. *Rubric (5): ClientHello (1), ServerHello and shared secret (1), Certificate and CertificateVerify (1), Finished (1), how MITM fails (1).*
- **Stretch:** Run `openssl s_client -connect example.com:443 -tls1_3` and name each part of the output that matches Figure 5.11 (output [verify]).

**Use.** Notes 5.8, Figure 5.11, toy Diffie-Hellman code, TLS 1.2 vs 1.3 table · Exam: Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 5.9 IPSec

*60 min · Session 8 · Hard*

::: keyidea
IPSec protects every IP packet without changing programs. **ESP encrypts and authenticates; AH only authenticates.** Transport mode protects the payload between hosts; tunnel mode wraps the whole packet between gateways.
:::

**Open with.** The bank of Figure 5.4 runs a dozen programs between Pokhara and Kathmandu. Adding TLS to each takes months. Can one control protect every packet?

**Board example.** AH vs ESP, SA and SPI (one-way, so two per connection), IKE on UDP 500, anti-replay, NAT. Figure 5.12 and the two tables. Then ESP for 1400 bytes, always in the fixed order header 8, IV 16, encrypted (data + 2, rounded up to 16), ICV 16, plus 20 for an IP header. Tunnel: 1402 → 1408, total **1468**. Transport: 1380 + 2 = 1382 → 1392, total **1452**.

**Ask the class.**

1. "Why does a site-to-site VPN use tunnel mode?" → **it protects the whole packet, hides inside addresses, and the gateways cover every host behind them**.
2. "Why does AH fail through NAT?" → **NAT changes the authenticated source address**; ESP skips the outer header and uses UDP 4500.
3. "500-byte packet, tunnel total?" → **572** (transport 556). Another total usually means they padded before adding the 2-byte trailer, or forgot the IV.

::: misconception
"AH is the secure one because it authenticates more." AH encrypts nothing, so an eavesdropper reads everything, and it fails through NAT. Ask "what does the eavesdropper see?" for each.
:::

**In-class activity (17 min, think-pair-share).** Butwal cooperative (Q13): alone, three feared threats from 5.1 (3 min); groups draw DMZ, segments, VPNs, IDS sensor and four first-match rules ending in deny (9 min); two groups present and the class hunts for a packet that wrongly passes (5 min).

**Check before moving on.** "How many SAs for two-way ESP between two gateways?" (two; an SA is one-way)

**Assign.**

- **Easy:** Practice Q5; "Your turn: a 500-byte packet".
- **Core:** Practice Q12 (1000 bytes: tunnel 1068, transport 1052). *Rubric (10): AH (2), ESP (2), modes (2), tunnel sum (2), transport sum (2).*
- **Stretch:** Practice Q13 as a full written answer (revision for the unit).

**Use.** Notes 5.9, Figure 5.12, mode and AH/ESP tables · Exam: Q5, Q12, Q13.

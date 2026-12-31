# Unit 5: Security in Networks

## Session 1: Why networks are hard; eavesdropping, spoofing, MITM (5.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Pfleeger's reasons networks are harder to protect: sharing, complexity, unknown {{perimeter}}, many points of attack, {{anonymity}} of the attacker, and unknown {{paths}}.

**2.** Eavesdropping (sniffing) reads traffic without changing it. Its threat class is {{interception}}, and it breaks {{confidentiality}}. Telnet, FTP and HTTP leak passwords because they send them in {{clear text}}.

**3.** Spoofing is faking an identity. Its threat class is {{fabrication}}, and it breaks integrity (authenticity). False ARP replies saying "the gateway's IP is at my {{MAC}}" route the victim's traffic through the attacker. A fake access point with a real Wi-Fi name is an {{evil twin}}.

**4.** Classify the arrows of Figure 5.2 (MITM after ARP spoofing).

| Arrow | Threat class | Goal broken |
|---|---|---|
| 1. Gateway IP is at my MAC | Fabrication | Integrity (authenticity) |
| 3. Login reaches attacker | {{Interception}} | {{Confidentiality}} |
| 4. Same login (copied) | {{Fabrication}} (masquerade) | Integrity (authenticity) |
| 6. Reply page (maybe changed) | {{Modification}} | {{Integrity}} |

**5.** Encryption alone does not stop a man in the middle. What stops it is {{authentication}} of the other end: the server proves who it is with a {{certificate}}.

**6.** A hostel network uses an open Wi-Fi. Explain how an attacker could become a man in the middle, and which goal each step breaks.

::: answer 4
The attacker joins the open Wi-Fi (or sets up an evil twin with the same name). They send false ARP replies saying the gateway's IP is at their MAC: spoofing, a fabrication that breaks integrity (authenticity). The student's traffic now flows through the attacker, who reads it (interception, confidentiality) and may change the replies (modification, integrity).
:::

## Session 2: DoS, amplification, port scanning (5.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A DoS attack is {{interruption}}, so it breaks {{availability}}. A DDoS comes from many machines at once, usually a {{botnet}}.

**2.** A SYN flood sends many SYN packets with spoofed sources. The server keeps each {{half-open}} connection, waiting for an {{ACK}} that never comes, until its table is full. Defense: SYN {{cookies}}.

**3.** The amplification factor is k = {{R / Q}}. Complete the DNS example (60-byte queries, 3,000-byte replies, 20 Mbit/s of queries, 100 Mbit/s link).

| Step | Working | Result |
|---|---|---|
| Factor | k = 3000 / 60 | k = 50 |
| Traffic at victim | {{50 × 20}} | {{1000}} Mbit/s |
| Compare with link | {{1000 / 100}} | {{10}} × the link |

**4.** The attacker must spoof the source address because the servers reply to the {{source}} address in each request.

**5.** A port is {{open}} if a program accepts connections, {{closed}} if the host answers with a RST, and {{filtered}} if no answer comes. In the connect scan, `connect_ex` returns {{0}} when the three-way handshake completes. Ports 50022 and 50080 were open.

**6.** Your turn: requests of 50 bytes, replies of 1,750 bytes, 8 Mbit/s of requests, 200 Mbit/s link. Find k and the traffic at the victim. Is the link full?

::: answer 3
k = 1750 / 50 = 35. The victim receives 35 × 8 = 280 Mbit/s. That is 1.4 times the 200 Mbit/s link, so the link is full and real users are crowded out.
:::

## Session 3: Network security controls (5.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Link encryption decrypts data at the end of every link, so data is in {{clear text}} inside every intermediate node. End-to-end encryption decrypts only at the final {{receiver}}.

**2.** Complete the comparison.

| Criterion | Link | End-to-end |
|---|---|---|
| Inside intermediate nodes | Clear text | {{Encrypted}} |
| What is encrypted | Everything, incl. {{headers}} | Data only |
| Keys | One per {{link}} | One per pair of users or sessions |
| Example | Wi-Fi {{WPA3}} | {{HTTPS}}, PGP |

**3.** A VPN is an encrypted {{tunnel}} across a public network. A {{site-to-site}} VPN joins two networks; a {{remote-access}} VPN joins one laptop to the office.

**4.** Segmentation divides a network into parts, such as {{VLANs}} or subnets, with traffic between them controlled by a {{firewall}}. A decoy system is a {{honeypot}}.

**5.** Match a control to each threat.

| Threat | Control |
|---|---|
| Students sniff the hostel Wi-Fi | WPA3 and {{HTTPS}} |
| Staff log in from home | Remote-access VPN with {{two-factor}} login |
| DDoS on results day | ISP flood filtering and {{redundancy}} (second link) |

**6.** "We use a VPN, so we are secure." Give two reasons this is wrong.

::: answer 3
A VPN only encrypts the path between its two ends: traffic is in clear text inside each office. The remote laptop can carry malware into the office, and a stolen VPN password gives an attacker the same access as an employee.
:::

## Session 4: Firewalls (5.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A firewall must be a reference monitor: always {{invoked}}, {{tamperproof}}, and small enough to check.

**2.** A {{packet filter}} checks headers of one packet; a {{stateful}} firewall also keeps a table of connections; an application {{proxy}} reads the full content.

**3.** A firewall checks its rules top-down and the {{first}} matching rule decides. If nothing matches, the default policy applies; the safe default is {{deny}}.

**4.** Use the first-draft table: 1 allow tcp any → 192.168.10.10:443; 2 allow tcp any → 192.168.10.10:80; 3 deny any 203.0.113.0/24 → any; 4 allow tcp any → 192.168.10.25:25; 5 allow tcp 10.0.0.0/24 → any:22; 6 deny all.

| Packet | Rule | Action |
|---|---|---|
| A: tcp 198.51.100.7 → 192.168.10.10:443 | 1 | allow |
| B: tcp 203.0.113.9 → 192.168.10.10:443 | {{1}} | {{allow}} |
| C: tcp 203.0.113.9 → 192.168.10.25:25 | {{3}} | {{deny}} |
| D: tcp 10.0.0.15 → 192.168.10.25:22 | {{5}} | {{allow}} |
| E: udp 198.51.100.7 → 192.168.10.10:53 | {{6}} | {{deny}} |

**5.** Packet B shows that rule 3 is {{shadowed}} by rules 1 and 2. Fix: move rule 3 to the {{top}}.

**6.** Why does rule order matter, and what should the last rule be?

::: answer 3
The first matching rule decides, so a broad allow above a narrow deny shadows the deny. Specific deny rules go above broad allow rules, and the last rule should be a default deny (deny any any any any).
:::

## Session 5: Intrusion detection (5.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** An IDS detects and raises an {{alert}}. An {{IPS}} sits in the traffic path and can also block.

**2.** A {{signature}}-based IDS matches known attack patterns and gives few false alarms. An {{anomaly}}-based IDS alerts on departure from normal behavior and can catch new attacks.

**3.** A false {{positive}} is an alert on harmless activity. A false {{negative}} is an attack the IDS misses.

**4.** A {{NIDS}} reads copies of all packets on a segment but cannot read TLS traffic. A {{HIDS}} runs on one computer and sees what happens after decryption.

**5.** In the Snort rule, `content:"UNION SELECT"; nocase;` means the payload contains the text in any letter {{case}}. Writing `UNION/**/SELECT` slips past it: a false {{negative}}.

**6.** Threshold T = μ + 3σ. Baseline mean 5.00, σ 1.10.

| Window | T | Output | Meaning |
|---|---|---|---|
| 6 | {{8.29}} | normal | below T |
| 48 | 8.29 | {{ALERT}} | password guessing: true positive |
| 9 | 8.29 | {{ALERT}} | maybe a forgetful student: false {{positive}} |

**7.** Your turn: baseline 10, 12, 11, 9, 13 (mean 11.00). Find σ and T, and decide windows of 14 and 16.

::: answer 3
Squared deviations 1, 1, 0, 4, 4 sum to 10, so σ = √(10/5) = 1.41. T = 11.00 + 3 × 1.41 = 15.24. A window of 14 is normal; 16 raises an alert.
:::

## Session 6: Secure e-mail and protocol layers (5.5, 5.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Secure e-mail gives confidentiality, integrity, sender authenticity and {{non-repudiation}}. A fake "From: principal" mail is forgery of {{origin}} and breaks authenticity.

**2.** STARTTLS encrypts each {{hop}}, but mail is clear text on every {{server}}. Only {{PGP}} or S/MIME protects the message end to end.

**3.** SPF, DKIM and DMARC prove which {{domain}} sent a mail, not which person, and they do not {{encrypt}}.

**4.** Complete the layer table.

| OSI layers | TCP/IP layer | Security protocol |
|---|---|---|
| 5-7 | Application | PGP, S/MIME, SSH |
| 4 | Transport | {{SSL/TLS}} |
| 3 | {{Internet}} | IPSec |
| 1-2 | Link | {{WPA2/WPA3}}, 802.1X |

**5.** The higher the layer, the more it knows about {{users}}; the lower the layer, the more {{traffic}} it covers.

**6.** Ports: SSH {{22}}, Telnet {{23}}, SMTP {{25}}, DNS {{53}}, HTTPS {{443}}, IMAPS {{993}}, MySQL {{3306}}, RDP {{3389}}.

**7.** Why can WPA3 not protect your password from the owner of the café's network, while TLS can?

::: answer 3
WPA3 is link encryption between the laptop and the access point, and the café's access point decrypts it. TLS is end-to-end between the browser and the server, so the café cannot read it.
:::

## Session 7: PGP, S/MIME and TLS (5.7, 5.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** PGP's four steps in order: {{sign}}, {{compress}}, {{encrypt}}, {{encode}} (radix-64).

**2.** PGP encrypts the message with a random one-time {{session}} key, and encrypts only that key with the receiver's {{public}} key. This is {{hybrid}} encryption.

**3.** PGP trusts keys by a web of {{trust}}; S/MIME uses X.509 certificates signed by a {{certificate authority}} (CA).

**4.** Toy PGP: Bob's public key is (17, 3233), private key 2753. Session key 65 is wrapped as {{2790}}; `pow(2790, 2753, 3233)` = {{65}}.

**5.** Complete the toy Diffie-Hellman (p = 23, g = 5).

| Value | Who knows it | Number |
|---|---|---|
| a (client secret) | client only | 6 |
| A = g^a^ mod p | everyone | {{8}} |
| B = g^b^ mod p, b = 15 | everyone | {{19}} |
| Shared key | client and server | {{2}} |

**6.** In TLS 1.3, the {{CertificateVerify}} message, a signature made with the server's private key, stops a man in the middle.

**7.** What is forward secrecy, and why does the padlock not prove a site is safe?

::: answer 3
New Diffie-Hellman secrets are chosen for every session and thrown away, so a server private key stolen later cannot decrypt recorded sessions. The padlock only shows an encrypted connection to a server that owns a certificate for that name; a phishing site can have one for its own name.
:::

## Session 8: IPSec and unit review (5.9)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{AH}} gives integrity and authentication but no encryption. {{ESP}} gives encryption, usually with integrity.

**2.** A security association is a {{one-way}} agreement, named by an {{SPI}}. Two-way traffic needs {{two}} SAs. They are set up by {{IKE}} on UDP port 500.

**3.** {{Transport}} mode protects the payload between two hosts; {{tunnel}} mode protects the whole original packet and adds a new IP header.

**4.** ESP overhead for a 1400-byte IPv4 packet (20-byte header, 1380-byte TCP segment). Parts: IP header 20, ESP header 8, IV 16, encrypted (data + 2, rounded up to 16), ICV 16.

| Mode | Data + trailer | Encrypted part | Padding | Total |
|---|---|---|---|---|
| Tunnel | 1402 | 1408 | 6 | 1468 |
| Transport | {{1382}} | {{1392}} | {{10}} | {{1452}} |
| Tunnel, 500 bytes | 502 | {{512}} | {{10}} | {{572}} |
| Transport, 500 bytes | {{482}} | {{496}} | {{14}} | {{556}} |

**5.** AH fails through NAT because NAT changes the source {{address}}, which AH authenticates.

**6.** Why does a site-to-site VPN use tunnel mode and not transport mode?

::: answer 3
Tunnel mode protects the whole original packet and hides the inside addresses, and the gateways can protect every host behind them. Transport mode works only between the two end hosts, so every host would need IPSec.
:::

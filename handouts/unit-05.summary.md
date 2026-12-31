# Unit 5: Security in Networks — Summary

## Big ideas

- Network attacks **read** (eavesdropping: interception, confidentiality), **fake** (spoofing: fabrication, integrity), **sit in the middle** (MITM), **block** (DoS, DDoS: interruption, availability) or **map** (port scanning) traffic. Authentication of the other end, not encryption alone, stops a MITM.
- **Link** encryption leaves data clear inside each node; **end-to-end** protects it all the way. A **VPN** tunnels traffic; **segmentation** limits spread.
- A **firewall** checks its rule table top-down and the **first match** decides, so a broad allow above a narrow deny shadows it. End with a default deny.
- An **IDS** detects and alerts (an IPS also blocks). Signature IDS: known attacks, few false positives. Anomaly IDS: new attacks too, more false positives.
- Each layer has its own security protocol: **PGP, S/MIME** (application), **TLS** (transport), **IPSec** (network), **WPA3** (link). Higher layers know users; lower layers cover more traffic.

## Key terms

| Term | Meaning |
|----------------------|----------------------------------------------------------|
| Eavesdropping / spoofing | reading traffic without changing it / faking an IP, MAC, e-mail sender or Wi-Fi name |
| Man-in-the-middle | attacker relays and can change messages between two parties who think they talk directly |
| DoS / DDoS | stopping authorized use of a service / the same from many machines (a botnet) |
| Port open / closed / filtered | a program accepts / host answers RST / no answer (a firewall drops it) |
| VPN | encrypted tunnel across a public network; site-to-site or remote access |
| DMZ | separate segment for servers that outsiders must reach |
| False positive / negative | alert on harmless activity / attack the IDS misses |
| NIDS / HIDS | sensor reading a segment's packets / agent watching one host's logs and files |
| PGP / S/MIME | sign + encrypt mail with a web of trust / with CA-issued X.509 certificates |
| TLS | authenticated, encrypted channel between two programs over TCP |
| AH / ESP / SA | IPSec authentication only / encryption + integrity / one-way agreement named by an SPI |

## Algorithms and code at a glance

- **Amplification:** k = R / Q; victim gets k × r. DNS: k = 3000 / 60 = 50; 50 × 20 = 1000 Mbit/s = 10 × a 100 Mbit/s link. Try box: k = 35, 280 Mbit/s.
- **First match:** for each rule top-down, if protocol, source, destination and port all match, take its action and stop; no match → default deny. Draft table: A rule 1 allow, B rule 1 allow (rule 3 shadowed), C rule 3 deny, D rule 5 allow, E rule 6 deny. Fix: move the deny to the top.
- **Anomaly threshold:** T = μ + 3σ (population σ). Baseline mean 5.00, σ 1.10 → T = 8.29: 6 normal, 9 ALERT (false positive?), 48 ALERT.
- **PGP:** sign (hash, sender's private key) → compress (ZIP) → encrypt (one-time session key, AES; key under receiver's public key) → encode (radix-64). Toy: 65 → 2790 under (17, 3233); `pow(2790, 2753, 3233)` = 65.
- **TLS 1.3:** ClientHello (key share A) → ServerHello (key share B) → Certificate, CertificateVerify, Finished → Finished. Toy DH p = 23, g = 5, secrets 6 and 15: A = 8, B = 19, key 2.
- **Ports:** FTP 21, SSH 22, Telnet 23, SMTP 25 (submission 587), DNS 53, HTTP 80, HTTPS 443, IKE 500/4500 (UDP), IMAPS 993, POP3S 995, MySQL 3306, RDP 3389.
- **ESP size:** IP header 20 + ESP header 8 + IV 16 + encrypted (data + 2, rounded up to 16) + ICV 16. 1400 bytes: tunnel 1468, transport 1452. 500 bytes: tunnel 572, transport 556.

## Mistakes to avoid

- "A port scan is harmless." Scan only with the owner's written permission (lab VMs, `scanme.nmap.org`).
- "We use a VPN, so we are secure." Traffic is clear inside each office, and a stolen VPN password gives an employee's access.
- "The firewall finds the best rule." The first matching rule decides; put specific denies above broad allows.
- "An IDS stops attacks." Only an IPS blocks; someone must read IDS alerts.
- "The padlock means the site is safe." It proves an encrypted link to whoever owns that name. "AH is the secure one." It encrypts nothing and fails through NAT.

## Exam checklist

- I can distinguish eavesdropping and spoofing, define a DMZ, a false positive and an SA, give common ports, and calculate an amplification factor. *(2 marks)*
- I can compare link and end-to-end encryption, explain PGP, decide packets with a rule table and fix shadowing, and describe the TLS 1.3 handshake. *(5 marks)*
- I can compare the three firewall types and recommend them, calculate ESP sizes in both modes, and design and justify network controls for a small organization. *(10 marks)*

# Unit 5: Security in Networks

## Learning objectives
By the end of this unit you will be able to:

1. Classify network attacks (eavesdropping, spoofing, man-in-the-middle, DoS and DDoS, port scanning) by the security goal each one breaks. *(Analyze)*
2. Compare link and end-to-end encryption, and explain how VPNs and network segmentation reduce risk. *(Understand)*
3. Apply a firewall rule table top-down to decide what happens to a packet, and correct a badly ordered table. *(Apply)*
4. Distinguish signature and anomaly detection, and network and host IDS, and explain what a Snort rule does. *(Analyze)*
5. Place security protocols on the OSI and TCP/IP layers and recall the port numbers of common services. *(Remember)*
6. Explain how PGP and S/MIME protect e-mail, and trace a TLS handshake. *(Understand)*
7. Calculate the size of an IPSec ESP packet in transport and tunnel mode, and choose the right mode for a given link. *(Apply)*
8. Recommend a set of network controls for a small organization and justify each choice. *(Evaluate)*

## Before you start
This unit uses ideas from earlier units and courses:

- **Computer networks** (prior course): IP addresses, TCP and UDP, ports, the three-way handshake (SYN, SYN-ACK, ACK) and routers.
- **Unit 1**: the C-I-A goals, the four classes of threat (interception, interruption, modification, fabrication) and the principle of easiest penetration.
- **Unit 2**: symmetric encryption (AES), public-key encryption (RSA), hash functions and digital signatures.
- **Unit 3**: user authentication and malicious code.

::: check
1. In RSA (Unit 2), which key does the sender use to encrypt a message for Bob, and which key does Bob use to decrypt it?
2. Name the class of threat (Unit 1) when an attacker copies a password from Wi-Fi traffic, and the goal it breaks.
3. Why is symmetric encryption normally used for bulk data and public-key encryption only for small values such as keys (Unit 2)?
:::

## The big picture
Almost every service you use is reached over a network: eSewa payments, the results portal, Gmail. Your packets pass through the hostel Wi-Fi, an ISP such as Worldlink or NTC, and many routers you will never see. Any of these points can read, change, block or fake your traffic. In October 2016 the Mirai botnet, built from hacked home cameras and routers, flooded the DNS company Dyn, and sites such as Twitter became hard to reach. Figure 5.1 shows the plan. First we study the **threats** (5.1). Then we study the **controls**: encryption, VPNs and segmentation (5.2), firewalls (5.3), intrusion detection (5.4) and secure e-mail (5.5). Finally we place the main **security protocols** on the network layers (5.6): PGP and S/MIME at the application layer (5.7), TLS at the transport layer (5.8) and IPSec at the network layer (5.9).

```mermaid
%% caption: Figure 5.1 — Concept map of Unit 5
mindmap
  root((Network security))
    Threats
      Eavesdropping
      Spoofing and MITM
      DoS and DDoS
      Port scanning
    Controls
      Link vs end-to-end encryption
      VPN and segmentation
      Firewalls
      Intrusion detection
    Protocols by layer
      Application: PGP, S/MIME
      Transport: TLS
      Network: IPSec
    Labs
      Nmap, Wireshark
      Firewall, PHP mail, Snort
```

## 5.1 Threats in network
You join the free Wi-Fi "Cafe_Free" in a Thamel café. Who else can see your traffic? Is "Cafe_Free" even the café's own access point?

::: definition
A **network threat** is any circumstance that can harm data while it moves between computers, or harm the network's own services. Pfleeger lists why networks are harder to protect than single computers: sharing among many users, the complexity of the system, an unknown perimeter (you cannot see where the network ends), many points of attack, anonymity of the attacker, and unknown paths (a packet can take any route).
:::

### Eavesdropping and wiretapping
::: definition
**Eavesdropping** (also **sniffing** or passive wiretapping) is reading network traffic without changing it. A **packet sniffer** is a program, such as Wireshark or tcpdump, that captures every packet a network card can see.
:::

Eavesdropping is **interception**, so it breaks confidentiality. It is *passive*: the victim notices nothing. Any protocol that sends data in clear text (unencrypted) leaks it: Telnet, FTP, HTTP and older POP3 send user names and passwords as readable text.

### Spoofing and masquerade
::: definition
**Spoofing** is faking an identity on the network: a false source IP address, a false MAC address (the hardware address of a network card), a false e-mail sender, or a false Wi-Fi name. **Masquerade** is one host pretending to be another.
:::

Spoofing is **fabrication**, so it breaks integrity (authenticity). Examples:

- **IP spoofing**: someone else's address in a packet's source field. Replies go to that address, so it is mostly used in floods.
- **ARP spoofing**: ARP (Address Resolution Protocol) maps IP to MAC addresses on a LAN. False ARP replies ("the gateway's IP is at *my* MAC") route victims' traffic through the attacker.
- **Evil twin**: a fake access point with a real Wi-Fi name.
- **DNS spoofing**: a false answer to a name lookup, so `esewa.com.np` leads to the attacker's server.

### Man-in-the-middle and session hijacking
::: definition
A **man-in-the-middle (MITM) attack** is one in which the attacker sits between two parties, relays their messages, and can read or change them, while each party believes it talks directly to the other. **Session hijacking** is taking over a session that is already authenticated, for example by stealing the session cookie (the token a website gives you after login).
:::

Figure 5.2 shows a MITM attack after ARP spoofing. The student and the gateway each think they talk to each other; every packet passes through the attacker.

```mermaid
%% caption: Figure 5.2 — Man-in-the-middle after ARP spoofing
sequenceDiagram
  participant S as Student laptop
  participant M as Attacker
  participant G as Wi-Fi gateway
  M->>S: Gateway IP is at my MAC
  M->>G: Student IP is at my MAC
  S->>M: Login: user, password
  M->>G: Same login (copied)
  G->>M: Reply page
  M->>S: Reply page (maybe changed)
```

MITM combines interception (reading) with modification (changing replies). Encryption alone does not stop it if the attacker can do the key exchange with each side. What stops it is **authentication of the other end**: the server proves who it is with a certificate (5.8).

### Denial of service and distributed denial of service
::: definition
A **denial-of-service (DoS) attack** stops authorized users from using a service, usually by flooding it or crashing it. A **distributed DoS (DDoS)** attack comes from many machines at once, usually a **botnet**: many infected computers or IoT devices (cameras, routers) controlled by one attacker.
:::

DoS is **interruption**, so it breaks availability. Pfleeger describes these classic kinds:

| Attack | How it works | Main defense |
|---|---|---|
| Ping flood | Many ICMP echo (ping) packets fill the victim's link | Rate limits at the ISP |
| Smurf | Ping to a broadcast address with the victim's address as source; every host replies to the victim | Routers drop directed broadcasts |
| SYN flood | Many SYN packets with spoofed sources; the server keeps each half-open connection and its table fills | SYN cookies; shorter time-outs |
| Ping of death, teardrop | Malformed or overlapping IP fragments crash a buggy system | Patched network software |
| Amplification | Small request with spoofed source to a server that sends a big reply to the victim | Close open resolvers; filter spoofed sources |

The SYN flood abuses the three-way handshake: the server waits for ACKs that never come, until its table of half-open connections is full.

An **amplification** attack multiplies the attacker's bandwidth. The **amplification factor** is

$$ k = \frac{R}{Q} $$

where $R$ is the size of the reply in bytes and $Q$ is the size of the request in bytes. If the attacker sends requests at a rate $r$ (in Mbit/s), the victim receives about $k \times r$ Mbit/s.

::: {.example title="A DNS amplification attack on a college link"}
An attacker controls a small botnet. The bots send DNS queries of 60 bytes, with the college's IP address as the source, to open DNS servers (servers that answer anyone). Each reply is 3,000 bytes. The bots send 20 Mbit/s of queries in total. The college's Internet link is 100 Mbit/s. (Teaching numbers.)

1. **Find the factor.** $k = 3000 / 60 = 50$. Each byte the attacker sends becomes 50 bytes at the victim.
2. **Find the traffic at the victim.** $50 \times 20 = 1000$ Mbit/s arrive at the college.
3. **Compare with the link.** 1000 / 100 = 10, so the flood is 10 times the link capacity. Real users get almost nothing through: availability is lost.
4. **Why spoofing matters.** The DNS servers reply to the *source* address in the query. Because it is spoofed, the replies go to the college, and the DNS servers, not the bots, appear to be attacking.
:::

::: {.try title="Your turn: a smaller amplifier"}
The bots now use a different protocol. Each request is 50 bytes and each reply is 1,750 bytes. They send 8 Mbit/s of requests at a company with a 200 Mbit/s link.

1. The factor is $k = 1750 / 50 = $ ...
2. Find the traffic at the victim and say whether the link is full.
:::

### Port scanning
::: definition
A **port scan** sends probes to many ports of a host to learn which services are listening. A port is **open** if a program accepts connections on it, **closed** if the host answers that nothing listens there, and **filtered** if no answer comes (usually a firewall drops the probe).
:::

Port scanning is **reconnaissance**: the attacker maps the target before attacking. Defenders scan their own networks to find services that should not be there.

The simplest scan is the **TCP connect scan**: try a full three-way handshake on each port. The program below scans four ports of *your own* computer. It first opens two listening "services", so the result is predictable.

```python
import socket

# Two "services" listening on this computer only (127.0.0.1), so we scan nobody else
servers = []
for port in (50022, 50080):
    s = socket.socket()
    s.bind(("127.0.0.1", port))
    s.listen()
    servers.append(s)

def connect_scan(host, ports):
    for port in ports:
        with socket.socket() as c:
            c.settimeout(0.5)
            code = c.connect_ex((host, port))   # 0 = three-way handshake completed
        print(port, "open" if code == 0 else "closed")

connect_scan("127.0.0.1", [50021, 50022, 50023, 50080])
for s in servers:
    s.close()
```

```text
50021 closed
50022 open
50023 closed
50080 open
```

A closed port answers the SYN with a RST (reset), so `connect_ex` returns an error code at once. Nmap's default scan as root is the **SYN scan** (`-sS`): it sends SYN, reads the answer, and never completes the handshake, so many applications do not log it.

::: misconception
**"A port scan is harmless, so I can scan any site."** Scanning systems without the owner's written permission can break the law (Unit 7) and the network's rules. Scan only lab machines or `scanme.nmap.org`, which the Nmap project allows.
:::

### Lab 6: analysis of a port scanner (Nmap)
Run these against a lab virtual machine (here `192.168.56.101`, a deliberately weak VM on a host-only network).

```bash
nmap -sn 192.168.56.0/24              # which hosts are up? (no port scan)
sudo nmap -sS -p 1-1024 192.168.56.101   # SYN scan of ports 1-1024
sudo nmap -sV -O 192.168.56.101       # guess service versions and the OS
```

Expected output of the SYN scan, in this shape [verify]:

```text
Nmap scan report for 192.168.56.101
Host is up (0.00031s latency).
Not shown: 1012 closed tcp ports (reset)
PORT    STATE SERVICE
21/tcp  open  ftp
22/tcp  open  ssh
23/tcp  open  telnet
25/tcp  open  smtp
80/tcp  open  http
...
```

Record each open port, its service, and whether it should be open.

### Lab 7: analysis of a packet sniffer (Wireshark)
The syllabus says "Ethernet"; it means **Ethereal**, the old name of **Wireshark**. In the lab, log in to the VM's Telnet service while Wireshark captures, then find your password.

```bash
sudo tcpdump -i eth0 -n -A 'tcp port 23'   # command-line capture, print payload as text
```

Useful Wireshark display filters:

```text
telnet                                   # Telnet packets only
http.request.method == "POST"            # web form submissions
tcp.flags.syn == 1 && tcp.flags.ack == 0 # connection attempts (and SYN scans)
ip.addr == 192.168.56.101                # traffic to or from one host
```

Right-click a Telnet packet and choose *Follow → TCP Stream*: the user name and password appear in clear text [verify]. Repeat with SSH (port 22): you see only encrypted bytes.

::: keyidea
Network attacks read (eavesdropping), fake (spoofing), sit in the middle (MITM), block (DoS) or map (port scanning) traffic; each breaks a different C-I-A goal.
:::

::: check
1. A hostel network uses an open Wi-Fi. Explain how an attacker could become a man in the middle, and which goal each step breaks.
2. Why does an amplification attacker *need* to spoof the source address, while an eavesdropper does not need to spoof anything?
3. In the scan output above, what would Nmap report for port 50023 if a firewall silently dropped the SYN instead of the host sending a RST?
:::

## 5.2 Network security controls
A college cannot put a guard on every cable. Which controls work even when the attacker can see or touch the network?

::: definition
A **network security control** is a technique, device or design choice that protects data in transit or protects network services. Pfleeger's main controls are: encryption (link and end-to-end), virtual private networks, public key infrastructure and certificates, strong authentication, access control on routers, firewalls, intrusion detection, segmentation and redundancy, and secure protocols such as SSH, TLS and IPSec.
:::

In plain words: make traffic useless to the attacker (encryption), keep the attacker out (firewalls, segmentation), or notice the attacker (intrusion detection, 5.4).

### Link encryption versus end-to-end encryption
::: definition
**Link encryption** encrypts data just before it goes onto a physical link and decrypts it at the other end of that link, so data is in clear text inside every intermediate node (switch, router, gateway). **End-to-end encryption** encrypts data at the sender's application or host and decrypts it only at the final receiver, so it stays encrypted through every intermediate node.
:::

Figure 5.3 shows both on a path with two routers. With link encryption, each router decrypts, reads the headers to route the packet, and encrypts again for the next link. With end-to-end encryption, the routers forward bytes they cannot read.

```mermaid
%% caption: Figure 5.3 — Where data is in clear text: link vs end-to-end
flowchart TB
  subgraph L[Link encryption]
    direction LR
    A1[Sender] -- enc --> R1[Router 1: clear] -- enc --> R2[Router 2: clear] -- enc --> B1[Receiver]
  end
  subgraph E[End-to-end encryption]
    direction LR
    A2[Sender: encrypts] -- enc --> R3[Router 1: forwards] -- enc --> R4[Router 2: forwards] -- enc --> B2[Receiver: decrypts]
  end
  L ~~~ E
```

| Criterion | Link encryption | End-to-end encryption |
|---|---|---|
| Data inside intermediate nodes | Clear text (exposed) | Encrypted |
| Who applies it | The host or network hardware, invisible to the user | The user's application or process |
| Implementation | Usually hardware, at the data-link or physical layer | Usually software, at the application or transport layer |
| What is encrypted | Everything on the link, including headers | Only the data (headers must stay readable for routing) |
| Keys | One key per link (pair of nodes) | One key per pair of users or sessions |
| Example | Wi-Fi WPA2/WPA3 between laptop and access point | HTTPS (TLS), PGP, Signal and WhatsApp messages |

Both are useful together: WPA3 hides even headers from someone on the street; TLS protects your password from the café owner.

### Virtual private networks (VPNs)
::: definition
A **virtual private network (VPN)** is an encrypted tunnel across a public network, such as the Internet, that joins a remote user or a branch office to a private network as if they were directly connected. A **tunnel** carries one packet inside another: the original packet is encrypted and becomes the data of a new packet.
:::

Figure 5.4 shows a cooperative bank whose Pokhara branch reaches the Kathmandu head office through a VPN. The two **VPN gateways** (firewalls or routers with VPN support) encrypt everything that leaves one office for the other. An eavesdropper at the ISP sees only gateway-to-gateway encrypted packets.

```mermaid
%% caption: Figure 5.4 — Site-to-site VPN between two offices
flowchart LR
  P[Pokhara branch LAN] --> GW1[VPN gateway]
  GW1 == encrypted tunnel over Internet ==> GW2[VPN gateway]
  GW2 --> K[Kathmandu head office LAN]
```

A **site-to-site VPN** joins two networks (Figure 5.4), usually with IPSec in tunnel mode (5.9). A **remote-access VPN** joins one laptop to the office, with IPSec, OpenVPN (TLS-based) or WireGuard. Once connected the laptop is "inside", so a VPN account needs strong authentication (the Colonial Pipeline attack of Unit 1 began with a VPN password).

### Segmentation, authentication and other controls
::: definition
**Segmentation** divides a network into separate parts, such as a VLAN (a logical network on shared switches) or a subnet for each department, with traffic between the parts controlled by a firewall or router rules. **Strong authentication** on a network proves identity with something stronger than a reusable password, such as one-time codes, challenge-response or Kerberos tickets (Unit 3).
:::

Segmentation limits damage: on one flat network, malware on a lab PC can reach the marks database; with separate segments it must first pass a firewall. Pfleeger adds **redundancy** (a second link or server), **traffic flow security** (padding so an eavesdropper cannot learn who talks to whom), **router ACLs** (for example, drop outside packets claiming an inside source address), **honeypots** (decoys, Unit 1's "deflect") and **secure protocols** (SSH, not Telnet).

::: {.example title="Matching controls to the threats of 5.1"}
A college asks which control answers each threat it fears.

1. **Students sniff the hostel Wi-Fi.** WPA3 on the Wi-Fi (link) *and* HTTPS on every college site (end-to-end), so passwords are safe even from someone who knows the Wi-Fi key.
2. **ARP spoofing in the lab.** TLS certificates, so a man in the middle cannot pose as the server.
3. **Staff log in to the marks system from home.** A remote-access VPN with two-factor login.
4. **Lab malware spreads to the exam cell.** A separate segment for the exam cell, behind a firewall.
5. **DDoS on results day.** Flood filtering by the ISP and a second link (redundancy).
:::

::: misconception
**"We use a VPN, so we are secure."** A VPN only encrypts the path between its two ends. Traffic is in clear text inside each office network, the remote laptop can carry malware into the office, and a stolen VPN password gives an attacker the same access as an employee.
:::

::: keyidea
Link encryption protects one hop and exposes data inside every node; end-to-end encryption protects the data all the way; VPNs tunnel whole networks across the Internet, and segmentation limits how far an attacker can spread.
:::

::: check
1. A bank's data passes through five routers owned by an ISP. Which kind of encryption protects it against a dishonest employee at the ISP, and why does the other kind not?
2. Explain why a VPN account without two-factor login is a serious risk, even though the VPN traffic is encrypted.
3. Which control in this topic would you choose to stop malware in a student lab from reaching the accounts office, and why?
:::

## 5.3 Firewalls
Every packet from outside reaches the college through one Internet link. What if a program on that link checked each packet and dropped those that break the college's rules?

::: definition
A **firewall** is a device or program that filters all traffic between a protected ("inside") network and a less trusted ("outside") network, and lets through only traffic allowed by a security policy. A **firewall policy** is written as a **rule table**: an ordered list of rules, each with match conditions (protocol, source, destination, port) and an action (allow or deny).
:::

Pfleeger's rule for any firewall is that it must be a **reference monitor**: always invoked (all traffic passes through it), tamperproof, and small and simple enough to be checked. A firewall that can be bypassed, for example by a staff member's 4G hotspot, protects nothing.

### Types of firewall
::: definition
A **packet-filtering gateway** (screening router) checks each packet on its own, using only header fields: source and destination IP address, protocol, and port. A **stateful inspection firewall** also keeps a **state table** of current connections, so it can allow a reply only if it belongs to a connection that an inside host opened. An **application proxy gateway** is a program that speaks the application protocol (HTTP, SMTP), receives the client's request itself, checks its content, and makes a separate request to the server on the client's behalf.
:::

| Criterion | Packet filter | Stateful inspection | Application proxy |
|---|---|---|---|
| Looks at | Headers of one packet | Headers plus connection state | Full application content |
| Layer (OSI) | Network and transport (3-4) | Network and transport (3-4) | Application (7) |
| Speed | Fastest | Fast | Slowest |
| Can stop a fake "reply" packet | No | Yes | Yes |
| Can block a bad URL or attachment | No | No | Yes |
| Example | Router ACL | Linux iptables with conntrack; ufw | Squid web proxy; mail gateway |

Pfleeger also describes a **guard** (a strict proxy with complex content rules) and a **personal firewall** (on one computer, such as Windows Defender Firewall).

### Where the firewall sits: the DMZ
::: definition
A **demilitarized zone (DMZ)** is a separate network segment for servers that outsiders must reach (web, mail, DNS). The firewall allows the Internet to reach the DMZ only on the needed ports, and allows the DMZ only limited access to the inside network.
:::

Figure 5.5 shows the college design used in the rest of this topic. The web server `192.168.10.10` and the mail server `192.168.10.25` are in the DMZ. Staff and students are inside on `10.0.0.0/24`. (`/24` means the first 24 bits are the network part, so `10.0.0.0/24` is the 256 addresses from `10.0.0.0` to `10.0.0.255`.)

```mermaid
%% caption: Figure 5.5 — College network with a DMZ
flowchart LR
  I((Internet)) --> FW{Firewall}
  FW --> DMZ[DMZ 192.168.10.0/24: web .10, mail .25]
  FW --> IN[Inside LAN 10.0.0.0/24]
  IN -. limited .-> DMZ
```

### How a rule table is evaluated
Almost every firewall uses **first match**: it compares the packet with rule 1, then rule 2, and so on, and the **first rule whose conditions all match decides**. Later rules are not checked. If nothing matches, the **default policy** applies; a safe default is **deny** ("everything not expressly permitted is forbidden"). Figure 5.6 shows the loop.

```mermaid
%% caption: Figure 5.6 — First-match evaluation of a rule table
flowchart TD
  P[Packet arrives] --> R{Next rule matches?}
  R -- yes --> A[Take that rule's action, stop]
  R -- no --> M{More rules?}
  M -- yes --> R
  M -- no --> D[Default policy: deny]
```

This is the college's first-draft rule table for traffic coming in from the Internet:

| Rule | Action | Protocol | Source | Destination | Dest. port |
|---|---|---|---|---|---|
| 1 | allow | tcp | any | 192.168.10.10 | 443 |
| 2 | allow | tcp | any | 192.168.10.10 | 80 |
| 3 | deny | any | 203.0.113.0/24 | any | any |
| 4 | allow | tcp | any | 192.168.10.25 | 25 |
| 5 | allow | tcp | 10.0.0.0/24 | any | 22 |
| 6 | deny | any | any | any | any |

Rules 1 and 2 let anyone reach the web server (HTTPS and HTTP). Rule 3 is meant to block `203.0.113.0/24`, a network that attacked the college last month. Rule 4 lets other mail servers deliver mail (SMTP). Rule 5 lets inside machines use SSH. Rule 6 is the default deny, written out.

::: {.example title="Deciding five packets with the rule table"}
Check each packet against rules 1 to 6, top-down, and stop at the first match.

1. **Packet A**: tcp from 198.51.100.7 to 192.168.10.10 port 443. Rule 1: protocol tcp matches, source any matches, destination matches, port 443 matches. **Rule 1 allow.**
2. **Packet B**: tcp from 203.0.113.9 to 192.168.10.10 port 443. Rule 1 matches again (source "any" includes the attacker). **Rule 1 allow.** Rule 3 is never reached.
3. **Packet C**: tcp from 203.0.113.9 to 192.168.10.25 port 25. Rules 1 and 2 fail on destination. Rule 3: source is inside `203.0.113.0/24`, and everything else is "any". **Rule 3 deny.**
4. **Packet D**: tcp from 10.0.0.15 to 192.168.10.25 port 22. Rules 1 to 3 fail; rule 4 fails on port (22, not 25); rule 5 matches. **Rule 5 allow.**
5. **Packet E**: udp from 198.51.100.7 to 192.168.10.10 port 53. Rules 1, 2, 4 and 5 need tcp; rule 3 fails on source. Only rule 6 matches. **Rule 6 deny.**
6. **Find the fault.** Packet B shows that the attacker network can still reach the web server: rule 3 is **shadowed** (hidden) by rules 1 and 2. **Fix:** move rule 3 to the top. Then packet B matches the new rule 1 and is denied.
:::

The same logic in Python, with the standard `ipaddress` module to test whether an address is inside a network:

```python
from ipaddress import ip_address, ip_network

# Rule table, checked top-down: (action, protocol, source, destination, destination port)
RULES = [
    ("allow", "tcp", "any",            "192.168.10.10", "443"),
    ("allow", "tcp", "any",            "192.168.10.10", "80"),
    ("deny",  "any", "203.0.113.0/24", "any",           "any"),
    ("allow", "tcp", "any",            "192.168.10.25", "25"),
    ("allow", "tcp", "10.0.0.0/24",    "any",           "22"),
    ("deny",  "any", "any",            "any",           "any"),
]

def in_net(addr, pattern):
    # "any" matches everything; otherwise a single address or a network such as 10.0.0.0/24
    return pattern == "any" or ip_address(addr) in ip_network(pattern)

def first_match(rules, proto, src, dst, port):
    for number, (action, r_proto, r_src, r_dst, r_port) in enumerate(rules, start=1):
        if (r_proto in ("any", proto) and in_net(src, r_src) and in_net(dst, r_dst)
                and r_port in ("any", str(port))):
            return number, action          # stop at the first rule that matches
    return None, "deny"                    # no rule matched: default deny

packets = {
    "A": ("tcp", "198.51.100.7", "192.168.10.10", 443),
    "B": ("tcp", "203.0.113.9",  "192.168.10.10", 443),
    "C": ("tcp", "203.0.113.9",  "192.168.10.25", 25),
    "D": ("tcp", "10.0.0.15",    "192.168.10.25", 22),
    "E": ("udp", "198.51.100.7", "192.168.10.10", 53),
}
for name, pkt in packets.items():
    number, action = first_match(RULES, *pkt)
    print(name, "rule", number, action)

# Fix: move the deny rule for the attacker network to the top
fixed = [RULES[2]] + RULES[:2] + RULES[3:]
print("B after fix: rule", *first_match(fixed, *packets["B"]))
```

```text
A rule 1 allow
B rule 1 allow
C rule 3 deny
D rule 5 allow
E rule 6 deny
B after fix: rule 1 deny
```

::: {.try title="Your turn: three more packets"}
Use the **fixed** table (the deny rule for `203.0.113.0/24` is now rule 1, and the others move down by one).

1. Packet F: tcp from 10.0.0.15 to 192.168.10.10 port 23 (Telnet). Rule 1 fails on source; rule 2 (allow tcp any to the web server port 443) fails on port; ...
2. Packet G: tcp from 203.0.113.50 to 192.168.10.25 port 25.
3. Packet H: tcp from 172.16.5.5 to 192.168.10.25 port 25.

For each, give the rule number and the action.
:::

::: {.interactive file="firewall-rules.html"}
Load packet B and predict which rule decides it, then press **Step** to walk down the table one rule at a time. Next, move the `deny any 203.0.113.0/24` line to the top of the rule box, predict again, and run it. Finally, delete the last line (the explicit deny) and send packet E: what decides it now?
:::

### Lab 8: transport security using a firewall
On an Ubuntu lab VM, `ufw` (uncomplicated firewall) writes stateful iptables rules for you.

```bash
sudo ufw default deny incoming     # default policy: deny
sudo ufw default allow outgoing
sudo ufw allow 22/tcp              # SSH
sudo ufw allow 443/tcp             # HTTPS
sudo ufw deny from 203.0.113.0/24  # added last, so it is checked after the allow rules
sudo ufw enable
sudo ufw status numbered
```

Expected output, in this shape [verify]:

```text
Status: active

     To                         Action      From
     --                         ------      ----
[ 1] 22/tcp                     ALLOW IN    Anywhere
[ 2] 443/tcp                    ALLOW IN    Anywhere
[ 3] Anywhere                   DENY IN     203.0.113.0/24
```

The table has the same shadowing fault as the first draft above. Fix it with `sudo ufw insert 1 deny from 203.0.113.0/24` (after deleting rule 3). Then test from a second VM: `nmap -p 22,23,443 <server>` should show 22 and 443 open and 23 filtered (dropped by the default deny, not reset by the host) [verify].

::: misconception
**"The order of rules does not matter; the firewall finds the best rule."** A first-match firewall takes the *first* matching rule, not the most specific one. A broad allow above a narrow deny shadows the deny, as packet B showed. Put specific deny rules above broad allow rules, and end with a default deny.
:::

::: keyidea
A firewall checks its rule table top-down and the first matching rule decides, so the order of the rules is part of the policy, and everything not expressly allowed should be denied.
:::

::: check
1. Explain why a stateful firewall can drop a packet with the ACK flag set that arrives from outside, while a simple packet filter cannot tell whether to drop it.
2. Which type of firewall would you choose to block e-mail attachments ending in `.exe`, and why can the other two types not do it?
3. A firewall's last rule is `allow any any any any`. What goes wrong, and what should the last rule be?
:::

## 5.4 Intrusion detection systems
A firewall is a locked gate. But the gate must stay open for web traffic on port 443, and an attack can come through that open gate inside a normal-looking request. Who notices it? Banks have both locks and CCTV; networks need both too.

::: definition
An **intrusion detection system (IDS)** is a device or program that watches network traffic or host activity, detects signs of an attack or policy violation, and raises an alert. An **intrusion prevention system (IPS)** is an IDS placed in the path of the traffic that can also block what it detects.
:::

In plain words: the firewall *prevents*, the IDS *detects* (Unit 1), including what insiders do.

### Signature-based and anomaly-based detection
::: definition
A **signature-based** (misuse) IDS compares activity with a database of known attack patterns, called signatures, such as a byte string in a packet. An **anomaly-based** (heuristic) IDS first learns a profile of normal behavior and alerts when activity differs too much from it. A **false positive** is an alert on harmless activity; a **false negative** is an attack the IDS misses.
:::

| Criterion | Signature-based | Anomaly-based |
|---|---|---|
| Detects | Known attacks only | Known and new (zero-day) attacks, if they look unusual |
| False positives | Few | More: unusual is not always malicious |
| False negatives | New or slightly changed attacks | Slow attacks that look normal |
| Needs | Frequent signature updates | A clean training period; retraining when normal use changes |
| Explains its alert | Yes: names the matched signature | Often only "this is unusual" |
| Example | Snort, Suricata rules | Login-rate or traffic-volume profiles; Zeek scripts |

### Network-based and host-based IDS
::: definition
A **network-based IDS (NIDS)** is a sensor on a network segment that reads copies of all packets passing it (from a switch's mirror port or a network tap). A **host-based IDS (HIDS)** runs on one computer and watches that computer's logs, system calls and files, for example checking the hashes of system files.
:::

Figure 5.7 places both in the college network. The NIDS watches the DMZ link behind the firewall. A HIDS runs on the marks database server. A NIDS sees attacks on many hosts but cannot read encrypted (TLS) traffic. A HIDS sees what happens after decryption, and changes to files, but must be installed on every host and can be switched off by an attacker who takes over that host.

```mermaid
%% caption: Figure 5.7 — Placing a NIDS and a HIDS
flowchart LR
  I((Internet)) --> FW{Firewall} --> SW[DMZ switch] --> WEB[Web server]
  SW -. mirror port .-> N[NIDS sensor]
  FW --> DB[Marks DB server + HIDS]
  N --> C[Alert console]
  DB --> C
```

Pfleeger adds that a good IDS runs in **stealth mode**: the sensor has no IP address on the watched network, so attackers cannot find or attack it.

### A Snort signature
**Snort** is a widely used open-source NIDS. A Snort rule has a **header** (action, protocol, source, source port, direction, destination, destination port) and **options** in brackets.

```text
alert tcp $EXTERNAL_NET any -> $HOME_NET 80 (msg:"Possible SQL injection UNION SELECT"; flow:to_server,established; content:"UNION SELECT"; nocase; sid:1000001; rev:1;)
```

Read it field by field: raise an **alert** for **tcp** traffic from any outside address and port, **to** port **80** on the college network, when the connection is established and travelling to the server, and the payload **contains** "UNION SELECT" in any letter case (**nocase**). `msg` is the alert text, `sid` the signature's unique number (local rules use 1,000,000 and above), `rev` its revision. This signature looks for **SQL injection**: typing SQL code into a form field so that the database runs it (the database server of Unit 4 is the target). An attacker who writes `UNION/**/SELECT` slips past it: a false negative, and the reason signatures are never complete.

### Anomaly detection with a threshold
A simple anomaly detector learns the **mean** (average) and **standard deviation** (typical spread) of a measurement, and alerts when a new value is more than three standard deviations above the mean. The threshold is

$$ T = \mu + 3\sigma $$

where $\mu$ is the mean of the baseline values and $\sigma$ is their (population) standard deviation, both in the measurement's unit (here, failed logins per 10 minutes).

```python
import statistics

# Failed logins per 10 minutes on the college portal during a normal week (baseline)
baseline = [4, 6, 5, 3, 7, 5, 4, 6, 5, 5]
mean = statistics.mean(baseline)
sd = statistics.pstdev(baseline)          # population standard deviation
threshold = mean + 3 * sd                 # "far above normal" = more than 3 sd above the mean
print(f"mean {mean:.2f}, sd {sd:.2f}, threshold {threshold:.2f}")

for count in [6, 9, 48]:                  # three new 10-minute windows
    print(count, "ALERT" if count > threshold else "normal")
```

```text
mean 5.00, sd 1.10, threshold 8.29
6 normal
9 ALERT
48 ALERT
```

::: {.example title="Reading the anomaly detector's alerts"}
1. **Baseline.** The ten windows have mean 5.00 and standard deviation 1.10, so the threshold is 5.00 + 3 × 1.10, printed as 8.29 (the program keeps all decimal places).
2. **Window with 6.** Below 8.29: normal.
3. **Window with 48.** Far above: almost certainly a password-guessing attack. A true positive.
4. **Window with 9.** Also above 8.29, but it could be one student who forgot a new password and tried several times. If so, it is a **false positive**: the price of catching attacks you have never seen.
5. **Tuning.** Raising the multiplier from 3 to 4 removes this alert (threshold about 9.38) but lets slow attacks hide. Every IDS trades false positives against false negatives.
:::

::: {.try title="Your turn: a new baseline"}
A department server's baseline is 10, 12, 11, 9, 13 failed logins per 10 minutes. The mean is 11.00.

1. Find the population standard deviation (deviations from the mean are -1, 1, 0, -2, 2).
2. Find $T = \mu + 3\sigma$ to two decimal places, and say whether windows of 14 and 16 raise an alert.
:::

### Lab 10: implementation of an IDS (Snort)
On the lab VM, save the rule above in `/etc/snort/rules/local.rules`, then run Snort 2 on the lab interface and print alerts to the screen:

```bash
sudo snort -T -c /etc/snort/snort.conf                 # test the configuration first
sudo snort -A console -q -c /etc/snort/snort.conf -i eth0
# from another VM, trigger the rule:
curl "http://192.168.56.101/index.php?id=1%20UNION%20SELECT%201"
```

Expected alert line, in this shape [verify]:

```text
12/18-10:15:32.123456  [**] [1:1000001:1] Possible SQL injection UNION SELECT [**] [Priority: 0] {TCP} 192.168.56.102:51544 -> 192.168.56.101:80
```

Snort 3 uses `snort.lua` instead of `snort.conf`; check the lab's version.

::: misconception
**"An IDS stops attacks."** A plain IDS only raises alerts; someone must read them and act. Only an IPS, placed in the traffic path, blocks. An IDS that nobody watches is a camera with no guard.
:::

::: keyidea
A signature IDS catches known attacks with few false alarms; an anomaly IDS can catch new attacks but raises more false alarms; network sensors see many hosts, host sensors see inside one.
:::

::: check
1. A new worm uses a flaw nobody has seen before. Which kind of IDS might detect it, and why can the other kind not?
2. Why can a NIDS on the DMZ switch not read an attack sent inside HTTPS, while a HIDS on the web server can?
3. Rewrite the Snort rule's header so it watches port 443 on host `192.168.10.10` only. Would it then detect the SQL injection? Explain.
:::

## 5.5 Secure e-mail
A teacher e-mails exam marks to the exam cell through two or three mail servers. Who can read it on the way? Could someone send a mail that *looks* as if it came from the principal?

::: definition
**Secure e-mail** is e-mail that gives confidentiality (only the receiver can read it), integrity (any change is detected), sender authenticity (it really comes from the claimed sender) and, where needed, **non-repudiation** (the sender cannot later deny sending it).
:::

Ordinary e-mail gives none of these. SMTP (Simple Mail Transfer Protocol) was designed in 1982 for a small, trusted network: the "From:" line is whatever the sender types, and messages were sent in clear text.

### The path of an e-mail and its threats
Figure 5.8 shows the path. The sender's mail program (the mail user agent, MUA) submits the message to its mail server (mail transfer agent, MTA). MTAs pass it on with SMTP. The receiver reads it with IMAP or POP3.

```mermaid
%% caption: Figure 5.8 — The path of an e-mail
flowchart LR
  A[Sender MUA] -- SMTP submit 587 --> M1[Sender MTA]
  M1 -- SMTP 25 --> M2[Receiver MTA]
  M2 -- IMAP 993 / POP3 995 --> B[Receiver MUA]
```

Pfleeger lists the threats to e-mail:

| Threat | Goal broken | Example |
|---|---|---|
| Message interception | Confidentiality | Reading mail on a server or link |
| Interception of delivery (blocking) | Availability | A compromised server drops messages |
| Content modification | Integrity | Changing the bank account number in an invoice mail |
| Origin modification (forgery) | Authenticity | A fake "From: principal" asking for gift cards |
| Replay | Integrity | Resending an old "approve payment" mail |
| Repudiation | Non-repudiation | The sender later denies sending a mail |
| Spam and phishing | People and availability | Unit 1's fake eSewa page arrives by e-mail |

### Two levels of protection
::: definition
**Transport encryption** for e-mail (STARTTLS, or SMTPS/IMAPS) encrypts each hop between mail programs and servers with TLS, so mail is protected on the wire but is clear text on every server. **End-to-end e-mail security** (PGP or S/MIME, topic 5.7) encrypts and signs the message itself at the sender, so it stays protected on every server until the receiver opens it.
:::

This is the link versus end-to-end choice of 5.2 again. Against forged senders, **SPF** lists which servers may send for a domain, **DKIM** has the sending server sign each message (public key in DNS), and **DMARC** tells receivers what to do when these checks fail. They prove which *domain* sent a mail, not which *person*, and do not encrypt.

::: {.example title="Choosing protection for the marks e-mail"}
1. **Risk.** The marks are confidential, and a changed mark is serious harm (integrity).
2. **Transport TLS alone.** Protects each hop, but the file sits readable on every mail server, where an administrator or intruder could read or change it.
3. **SPF, DKIM, DMARC.** Stop outsiders forging "@college.edu.np", but neither hide the file nor prove *which* teacher sent it.
4. **Decision.** Sign and encrypt end-to-end with S/MIME (college-issued certificates) or PGP: the signature proves who sent it unchanged; the encryption keeps it secret on the servers.
:::

### Lab 9: application-level security, e-mail with PHP
PHP's built-in `mail()` function hands the message to the local mail program, usually with no encryption and no authentication. The lab uses the PHPMailer library to send through an SMTP server with TLS (STARTTLS on port 587) and a login.

```php
<?php
use PHPMailer\PHPMailer\PHPMailer;
require 'vendor/autoload.php';            // installed with: composer require phpmailer/phpmailer

$mail = new PHPMailer(true);              // true = throw exceptions on errors
$mail->isSMTP();
$mail->Host       = 'smtp.example.edu.np';
$mail->Port       = 587;
$mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;   // upgrade the connection to TLS
$mail->SMTPAuth   = true;
$mail->Username   = 'lab01@example.edu.np';
$mail->Password   = getenv('SMTP_PASS');  // never write a password into the code
$mail->setFrom('lab01@example.edu.np', 'Lab 01');
$mail->addAddress('student@example.edu.np');
$mail->Subject = 'Lab 9 test';
$mail->Body    = 'Sent over STARTTLS.';
$mail->send();
echo "sent\n";
```

Expected output: `sent`. In the received mail, *Show original* (Gmail) should show a `Received:` header containing `ESMTPS` or `TLS`, which proves the hop was encrypted [verify]. Capture the SMTP session in Wireshark: after the `STARTTLS` command, the rest is encrypted. Then try port 25 without `SMTPSecure` on the lab's own server and see the message text in clear.

::: misconception
**"Gmail uses HTTPS, so my mail is encrypted end-to-end."** HTTPS protects only the link between your browser and Gmail. The mail is stored readable on Google's servers and is sent on to the receiver's provider, perhaps without TLS. Only PGP or S/MIME protects the message itself.
:::

::: keyidea
Plain e-mail has no confidentiality, integrity or sender authenticity; TLS protects each hop, SPF, DKIM and DMARC protect the sending domain, and only PGP or S/MIME protects the message from end to end.
:::

::: check
1. Which e-mail threat does a DKIM signature address, and which threat does it leave open?
2. Explain why STARTTLS between every server still does not give end-to-end security.
3. Why should the PHP lab code read the password from an environment variable instead of writing it in the file?
:::

## 5.6 Security protocols: TCP/IP model and OSI model
Why are there so many security protocols (TLS, IPSec, WPA3, PGP)? Each protects a different **layer**, and what it can protect depends on where it sits.

::: definition
A **network model** divides communication into layers, each with its own job and protocols. The **OSI model** has seven layers: physical, data link, network, transport, session, presentation and application. The **TCP/IP model**, used by the Internet, has four: link (network access), internet, transport and application. A **security protocol** is a protocol that adds confidentiality, integrity or authentication at one of these layers.
:::

Figure 5.9 maps the two models onto each other and shows the security protocol at each layer.

```mermaid
%% caption: Figure 5.9 — OSI and TCP/IP layers with their security protocols
flowchart LR
  subgraph OSI[OSI model]
    direction TB
    O7[7 Application] --- O6[6 Presentation] --- O5[5 Session] --- O4[4 Transport] --- O3[3 Network] --- O2[2 Data link] --- O1[1 Physical]
  end
  subgraph TCP[TCP/IP model]
    direction TB
    T4[Application] --- T3[Transport] --- T2[Internet] --- T1[Link]
  end
  subgraph SEC[Security protocol]
    direction TB
    S4[PGP, S/MIME, SSH, HTTPS] --- S3[SSL/TLS] --- S2[IPSec] --- S1[WPA2/WPA3, 802.1X]
  end
  OSI ~~~ TCP ~~~ SEC
```

| OSI layers | TCP/IP layer | Unit of data | Security protocol | What it protects |
|---|---|---|---|---|
| 5-7 Session, presentation, application | Application | Message | PGP, S/MIME, SSH | One application's messages, end-to-end |
| 4 Transport | Transport | Segment | SSL/TLS (sits just above TCP) | One connection between two programs |
| 3 Network | Internet | Packet | IPSec | All IP traffic between two hosts or networks |
| 1-2 Physical, data link | Link | Frame | WPA2/WPA3, 802.1X (login before a port or Wi-Fi is opened) | One link (one hop) |

### The rule of thumb
The **higher** the layer, the more the protocol knows about users and messages (it can sign *this e-mail* from *this person*), but each application must add it. The **lower** the layer, the more traffic it protects without changing applications (IPSec covers every program on the host), but it knows nothing about users.

### Common port numbers
A **port number** (0 to 65535) tells the transport layer which program should receive a segment. Ports 0 to 1023 are the **well-known ports**, assigned by IANA (Internet Assigned Numbers Authority) to standard services. Firewall rules (5.3), Nmap results (Lab 6) and Snort rules (5.4) are all written with these numbers, so learn them.

| Port | Protocol | Service | Secure version |
|---|---|---|---|
| 20, 21 | TCP | FTP (file transfer, clear text) | SFTP over SSH (22), or FTPS (990) |
| 22 | TCP | SSH (secure remote login) | (already secure) |
| 23 | TCP | Telnet (remote login, clear text) | Replace with SSH (22) |
| 25 | TCP | SMTP (mail between servers) | STARTTLS on 25 |
| 53 | UDP, TCP | DNS (name lookup) | DNS over TLS (853) |
| 67, 68 | UDP | DHCP (address assignment) | - |
| 80 | TCP | HTTP (web) | HTTPS (443) |
| 110 | TCP | POP3 (mail download) | POP3S (995) |
| 143 | TCP | IMAP (mail access) | IMAPS (993) |
| 161 | UDP | SNMP (device management) | SNMPv3 security |
| 443 | TCP | HTTPS (HTTP over TLS) | - |
| 465 | TCP | SMTP submission over implicit TLS | - |
| 500, 4500 | UDP | IKE for IPSec (4500 when NAT is in the path: see 5.9) | - |
| 587 | TCP | Mail submission (STARTTLS) | - |
| 3306 | TCP | MySQL database | Should never be open to the Internet |
| 3389 | TCP | RDP (Windows remote desktop) | Only through a VPN |

::: {.example title="Reading an Nmap result with the port table"}
Lab 6 found ports 21, 22, 23, 25 and 80 open on the lab VM.

1. **21 FTP and 23 Telnet** send passwords in clear text (Lab 7 proved it for Telnet). Close them; use SFTP and SSH on 22.
2. **22 SSH** is encrypted. Keep it, but allow it only from the inside network, as rule 5 of the 5.3 table does.
3. **25 SMTP** is needed only on a mail server. On any other host, close it.
4. **80 HTTP** should only redirect to **443 HTTPS**.
:::

::: misconception
**"TLS is a transport-layer protocol, so it replaces TCP."** TLS runs *on top of* TCP and gives a secure channel to the application above it. Some books place it at the transport layer, others at the session layer; both agree it sits between TCP and the application.
:::

::: keyidea
Each layer has its own security protocol: the higher the layer, the more it knows about users and messages; the lower the layer, the more traffic it covers without changing applications.
:::

::: check
1. A company wants every program on its branch computers protected on the way to head office, without changing any program. Which layer and protocol fit, and why?
2. Why can WPA3 not protect your password from the owner of the café's network, while TLS can?
3. An Nmap scan of a web server shows 3306/tcp open. What is this, and what should the administrator do?
:::

## 5.7 Security at the application layer: PGP and S/MIME
Secure e-mail (5.5) needs end-to-end protection of the message itself. PGP and S/MIME both do it with the tools of Unit 2.

::: definition
**PGP (Pretty Good Privacy)** is a system, written by Phil Zimmermann in 1991 and now standardized as **OpenPGP**, that signs and encrypts e-mail and files, using a **web of trust** (users sign each other's public keys) instead of a central authority. **S/MIME (Secure/Multipurpose Internet Mail Extensions)** is a standard that signs and encrypts MIME e-mail messages, using **X.509 certificates** issued by a **certificate authority (CA)** (a trusted organization that signs public keys).
:::

### How PGP protects a message
PGP combines four services, in this order: **sign**, **compress**, **encrypt**, **encode**. Figure 5.10 shows the sender's side.

```mermaid
%% caption: Figure 5.10 — PGP at the sender
flowchart LR
  M[Message] --> H[Hash, sign with sender private key]
  H --> Z[Compress ZIP]
  Z --> E[Encrypt with random session key]
  K[Session key] --> W[Encrypt with receiver public key]
  E --> R[Radix-64 encode]
  W --> R
  R --> OUT[E-mail]
```

1. **Authentication (sign).** Hash the message (SHA-256 today) and encrypt the hash with the sender's private key. This is a digital signature (Unit 2).
2. **Compression.** Compress the message and signature with ZIP. Compressing *before* encrypting makes the message shorter and removes patterns that help cryptanalysis.
3. **Confidentiality (encrypt).** Generate a random **session key**, used for this one message only. Encrypt the compressed data with it, using a symmetric cipher such as AES. Encrypt the session key with the receiver's public key (RSA or an elliptic-curve method).
4. **E-mail compatibility.** Convert the binary result to printable characters with **radix-64** (base-64) encoding, because old mail systems carry only text.

This is **hybrid encryption**: fast symmetric encryption for the long message, slow public-key encryption only for the short session key.

::: {.example title="PGP in miniature with toy RSA keys"}
The program uses the tiny RSA keys of Unit 2's style (real keys are 2048 bits or more) to follow steps 1 and 3 with numbers.

```python
import hashlib

# Toy RSA keys (Unit 2). Real PGP keys are 2048 bits or more.
alice_n, alice_e, alice_d = 2773, 17, 157      # Alice: p = 47, q = 59
bob_n, bob_e, bob_d = 3233, 17, 2753           # Bob:   p = 61, q = 53

message = b"Exam marks sheet attached. - Alice"

# 1. Sign: hash the message, then apply Alice's PRIVATE key
h = int.from_bytes(hashlib.sha256(message).digest(), "big") % alice_n
signature = pow(h, alice_d, alice_n)

# 2. Encrypt: a fresh session key for this one message, sent under Bob's PUBLIC key
session_key = 65
wrapped_key = pow(session_key, bob_e, bob_n)
print("hash", h, "signature", signature, "wrapped key", wrapped_key)

# Bob: unwrap the session key with his PRIVATE key, check the signature with Alice's PUBLIC key
print("session key", pow(wrapped_key, bob_d, bob_n))
print("signature valid:", pow(signature, alice_e, alice_n) == h)
```

```text
hash 2523 signature 1700 wrapped key 2790
session key 65
signature valid: True
```

1. **Sign.** The hash, reduced to fit the toy key, is 2523. Alice's private key turns it into the signature 1700.
2. **Wrap the session key.** Session key 65 under Bob's public key (17, 3233) becomes 2790. Only Bob's private key 2753 turns 2790 back into 65.
3. **Receive.** Bob recovers 65, decrypts the message with it, hashes the message himself and compares with $1700^{17} \bmod 2773$. They match, so the message is from Alice and unchanged.
4. **Note.** Real PGP also pads the hash and the key securely before RSA; never use raw toy RSA for real data.
:::

### S/MIME and how the two differ
S/MIME uses the same hybrid idea. The signed or encrypted message is packed in a format called CMS (Cryptographic Message Syntax) and sent as a MIME part, such as `application/pkcs7-mime`. A *clear-signed* message (`multipart/signed`) keeps the text readable, with the signature attached, so a receiver without S/MIME can still read it. The big difference is **how you trust a public key**.

| Criterion | PGP / OpenPGP | S/MIME |
|---|---|---|
| Trust model | Web of trust: users sign each other's keys | Hierarchy: a CA signs X.509 certificates |
| Who issues keys | Each user makes their own | A CA (or the organization's own CA) |
| Typical users | Individuals, open-source projects, journalists | Companies, governments, universities |
| Message format | OpenPGP packets, radix-64 armor | CMS inside MIME |

::: misconception
**"PGP encrypts the whole message with the receiver's public key."** Public-key encryption is far too slow for long messages. PGP encrypts the message with a random symmetric session key, and encrypts only that short key with the receiver's public key.
:::

::: keyidea
PGP and S/MIME both sign with the sender's private key and encrypt with a one-time session key wrapped in the receiver's public key; they differ in trust: a web of trust for PGP, certificate authorities for S/MIME.
:::

::: check
1. Why does PGP compress the message *before* encrypting it and not after?
2. In the toy example, which number could an eavesdropper see, and why can they not find the session key from it?
3. A university wants every staff member to sign official mails, with keys it can revoke when staff leave. Would you choose PGP or S/MIME, and why?
:::

## 5.8 Security at the transport layer: SSL and TLS
When your browser shows a padlock for Khalti, two computers that have never met have agreed on a secret key over a network an attacker can watch. How?

::: definition
**SSL (Secure Sockets Layer)** and its successor **TLS (Transport Layer Security)** create a secure channel between two programs over TCP: the server (and optionally the client) is authenticated with a certificate, and all data is encrypted and integrity-protected. The **handshake protocol** authenticates and agrees on keys; the **record protocol** then encrypts and protects the data.
:::

SSL was created by Netscape in the mid-1990s. TLS 1.0 followed in 1999, TLS 1.2 in 2008 and TLS 1.3 in 2018 (RFC 8446). SSL 2.0, SSL 3.0, TLS 1.0 and TLS 1.1 rely on old hash functions such as MD5 and SHA-1 and are all deprecated (as of 2021, RFC 8996), so in 2026 only TLS 1.2 and 1.3 should be enabled. People still say "SSL" when they mean TLS.

### The TLS 1.3 handshake
Figure 5.11 shows a simplified TLS 1.3 handshake.

```mermaid
%% caption: Figure 5.11 — TLS 1.3 handshake (simplified)
sequenceDiagram
  participant C as Browser
  participant S as Server
  C->>S: ClientHello: versions, ciphers, random, key share A
  S->>C: ServerHello: chosen cipher, random, key share B
  Note over C,S: Both compute the same secret from A and B
  S->>C: Certificate, CertificateVerify, Finished (encrypted)
  C->>S: Finished (encrypted)
  C->>S: Application data (encrypted)
```

1. **ClientHello.** The client lists the TLS versions and **cipher suites** (combinations of algorithms) it supports, a random number, and its half of a Diffie-Hellman key exchange (its **key share**).
2. **ServerHello.** The server picks the version and cipher suite and sends its own random number and key share. Both sides now compute the same shared secret, and from it the session keys.
3. **Server authentication.** The server sends its **certificate** (its public key, signed by a CA) and a **CertificateVerify** message: a signature over the handshake with its private key. This proves the server owns the certificate, which stops the man in the middle of 5.1.
4. **Finished.** Each side sends a MAC (a keyed hash) over the whole handshake, so any change by an attacker is detected.

The idea behind the key share is Diffie-Hellman, shown here with toy numbers (TLS uses elliptic curves with very large values):

```python
# Toy Diffie-Hellman, the idea behind the key exchange in a TLS handshake
p, g = 23, 5             # public: a prime and a generator
a, b = 6, 15             # secret: client's and server's random numbers
A = pow(g, a, p)         # client sends A in ClientHello
B = pow(g, b, p)         # server sends B in ServerHello
print("A =", A, " B =", B)
print("client key:", pow(B, a, p), " server key:", pow(A, b, p))
```

```text
A = 8  B = 19
client key: 2  server key: 2
```

An eavesdropper sees 23, 5, 8 and 19, but not 6 or 15, so it cannot compute the key 2 (with real sizes). Because new secrets are chosen for every session and then thrown away, a stolen server private key later cannot decrypt recorded sessions. This property is **forward secrecy**.

| Criterion | TLS 1.2 | TLS 1.3 |
|---|---|---|
| Round trips before data | 2 | 1 |
| Key exchange | RSA key transport or (EC)DHE | (EC)DHE only, so forward secrecy always |
| Ciphers | Many, including weak ones such as RC4 | Only AEAD ciphers, which encrypt and authenticate in one step (AES-GCM, ChaCha20-Poly1305) |

To see a real handshake in the lab: `openssl s_client -connect example.com:443 -tls1_3` prints the certificate chain, `Protocol: TLSv1.3` and the cipher, such as `TLS_AES_256_GCM_SHA384` [verify].

::: misconception
**"The padlock means the website is safe."** It means only that your connection is encrypted and that the server owns a certificate for that name. A phishing site at `esewa-login-help.com` can have a valid certificate for its own name. Read the address.
:::

::: keyidea
TLS uses a Diffie-Hellman handshake to agree a fresh key, a certificate to prove the server's identity, and the record protocol to encrypt and protect every byte of the connection.
:::

::: check
1. Which handshake message stops a man in the middle from posing as the server, and how?
2. Explain forward secrecy using the toy Diffie-Hellman numbers.
3. Why should a server administrator in 2026 disable TLS 1.0 and 1.1?
:::

## 5.9 Security at the network layer: IPSec
The bank of Figure 5.4 runs a dozen programs between Pokhara and Kathmandu. Adding TLS to each would take months. Can one control protect *every* packet between the offices?

::: definition
**IPSec** is a set of protocols that secures IP packets at the network layer. **AH (Authentication Header)** gives integrity and authentication of the packet, including the fixed parts of the IP header, but no encryption. **ESP (Encapsulating Security Payload)** gives encryption, and usually integrity and authentication, of the packet's contents. A **security association (SA)** is a one-way agreement between two peers on the protocol, algorithms, keys and lifetime to use, identified by a **Security Parameter Index (SPI)**, the destination address and the protocol (AH or ESP).
:::

Because SAs are one-way, a two-way connection needs two of them. They are negotiated automatically by **IKE** (Internet Key Exchange, UDP port 500), which authenticates the peers and runs a Diffie-Hellman exchange like TLS. Each packet carries a sequence number, so a replayed packet is rejected (**anti-replay**).

**NAT** (network address translation) is what a home or office router does when it rewrites private addresses such as 192.168.1.5 into its one public address.

### Transport mode and tunnel mode
::: definition
In **transport mode**, IPSec protects the payload of the IP packet and keeps the original IP header; it is used between two hosts. In **tunnel mode**, IPSec protects the whole original packet, header included, and adds a new outer IP header; it is used between gateways, as in a site-to-site VPN.
:::

Figure 5.12 shows the ESP packet in each mode.

```mermaid
%% caption: Figure 5.12 — ESP packet layout in transport and tunnel mode
flowchart TB
  subgraph TR[Transport mode]
    direction LR
    a1[Original IP header] --- a2[ESP header] --- a3[TCP + data: encrypted] --- a4[ESP trailer] --- a5[ICV]
  end
  subgraph TU[Tunnel mode]
    direction LR
    b1[New IP header] --- b2[ESP header] --- b3[Original IP header + TCP + data: encrypted] --- b4[ESP trailer] --- b5[ICV]
  end
  TR ~~~ TU
```

| Criterion | Transport mode | Tunnel mode |
|---|---|---|
| Protects | Payload only | Whole original packet |
| IP header seen on the Internet | The real hosts' addresses | Only the gateways' addresses |
| Used between | Two hosts | Two gateways, or a host and a gateway (VPN) |
| Overhead | Smaller | One extra IP header (20 bytes for IPv4) |

| Criterion | AH | ESP |
|---|---|---|
| Encryption | No | Yes |
| Integrity and authentication | Payload and fixed IP header fields | ESP header, payload and trailer (not the outer IP header) |
| Works through NAT | No (NAT changes the authenticated address) | Yes, with NAT traversal on UDP 4500 |
| IP protocol number | 51 | 50 |

In practice, ESP with integrity is used almost everywhere; AH is rare.

### The cost of protection: ESP packet size
With AES-CBC, ESP adds an **ESP header** (SPI and sequence number, 8 bytes), an **IV** (initialization vector, 16 bytes), **padding** so that the encrypted part is a multiple of the 16-byte AES block, a **trailer** (pad length and next header, 2 bytes) and an **ICV** (integrity check value; 16 bytes for HMAC-SHA-256-128). The encrypted part is the protected data plus padding plus the 2-byte trailer.

::: {.example title="ESP overhead for a 1400-byte packet"}
The bank's gateways send an original IPv4 packet of 1400 bytes: a 20-byte IP header and 1380 bytes of TCP segment.

1. **Tunnel mode, protected data.** The whole packet: 1400 bytes. With the trailer: 1400 + 2 = 1402. The next multiple of 16 is 1408, so padding is 6 bytes.
2. **Tunnel mode, total.** New IP header 20 + ESP header 8 + IV 16 + encrypted 1408 + ICV 16 = 1468 bytes.
3. **Transport mode, protected data.** Only the 1380-byte TCP segment. With the trailer: 1380 + 2 = 1382. The next multiple of 16 is 1392, so padding is 10 bytes.
4. **Transport mode, total.** Original IP header 20 + ESP header 8 + IV 16 + encrypted 1392 + ICV 16 = 1452 bytes.
5. **Conclude.** Tunnel mode costs 16 bytes more here, the price of hiding the real addresses. A 1468-byte packet still fits a 1500-byte Ethernet link, but a full 1500-byte original would not, so VPN gateways lower the MTU (largest packet size) or fragment.
:::

::: {.try title="Your turn: a 500-byte packet"}
An original IPv4 packet is 500 bytes (20-byte header, 480-byte TCP segment).

1. Tunnel mode: 500 + 2 = 502; the next multiple of 16 is ...; padding ... bytes; total ... bytes.
2. Transport mode: find the padding and the total.
:::

::: misconception
**"AH is the secure one because it authenticates more."** AH authenticates the IP header too, but it encrypts nothing, so an eavesdropper reads everything, and it fails through NAT. ESP with integrity protects confidentiality and integrity together and is the normal choice.
:::

::: keyidea
IPSec protects every IP packet without changing applications: ESP encrypts and authenticates, AH only authenticates, transport mode protects the payload between hosts, and tunnel mode wraps the whole packet between gateways.
:::

::: check
1. Why does a site-to-site VPN use tunnel mode and not transport mode?
2. How many SAs do two gateways need for two-way ESP traffic, and why?
3. Why does AH fail when a home router performs NAT, while ESP with NAT traversal works?
:::

## Connections
Unit 1 gave the goals and the four classes of threat; this unit shows them on a network: eavesdropping is interception, spoofing is fabrication, DoS is interruption. Unit 2 supplied the tools: AES, RSA, hashes, signatures and Diffie-Hellman are exactly what PGP, TLS and IPSec put together. Unit 3's authentication returns as VPN logins and IKE, and Unit 4's database server sits behind the firewall and HIDS of this unit (the network topics listed at the end of Unit 4 in the syllabus are taught here).

Unit 6 turns to *administering* security: the firewall rule table and IDS tuning of this unit are only as good as the security plan, risk analysis and policy behind them.

## Summary
- Network threats read (eavesdropping), fake (spoofing), sit in the middle (MITM), block (DoS, DDoS) or map (port scanning) traffic; each breaks a C-I-A goal.
- An amplification attack multiplies the attacker's bandwidth by $k = R/Q$ and needs a spoofed source address.
- Link encryption protects one hop and leaves data clear inside each node; end-to-end encryption protects data all the way; a VPN tunnels traffic across the Internet.
- A firewall checks its rule table top-down; the first matching rule decides, so a broad allow above a narrow deny shadows it. End with a default deny.
- Packet filters read headers, stateful firewalls add a connection table, and application proxies read content.
- Signature IDS catch known attacks with few false positives; anomaly IDS can catch new attacks but raise more false positives.
- Each layer has its own security protocol: PGP and S/MIME (application), TLS (transport), IPSec (network), WPA3 (link).
- PGP and S/MIME sign with the sender's private key and encrypt a one-time session key with the receiver's public key; PGP trusts a web of users, S/MIME trusts CAs.
- TLS agrees a fresh key by Diffie-Hellman, proves the server's identity with a certificate, and gives forward secrecy.
- IPSec ESP encrypts and authenticates; tunnel mode wraps the whole packet between gateways at the cost of an extra header.

## Key terms
| Term | Meaning |
|---|---|
| Eavesdropping | Reading network traffic without changing it (sniffing) |
| Spoofing | Faking an identity: an IP or MAC address, e-mail sender or Wi-Fi name |
| Man-in-the-middle | Attacker relays and can change messages between two parties who think they talk directly |
| Denial of service (DoS, DDoS) | Stopping authorized use of a service; DDoS uses many machines, usually a botnet |
| Port scan | Probing many ports to find which services listen (open, closed, filtered) |
| Link encryption | Encryption on each link, decrypted inside each intermediate node |
| End-to-end encryption | Encryption from sender to final receiver, never decrypted in between |
| VPN | Encrypted tunnel across a public network joining users or sites to a private network |
| Segmentation | Dividing a network into parts with controlled traffic between them |
| Firewall | Device or program that filters traffic between networks according to an ordered rule table |
| Stateful inspection | Firewall filtering that also tracks open connections in a state table |
| DMZ | Separate segment for servers that outsiders must reach |
| IDS / IPS | System that detects attacks and alerts / that also blocks them |
| Signature vs anomaly detection | Matching known attack patterns vs alerting on departure from normal behavior |
| PGP | E-mail and file signing and encryption with a web of trust |
| S/MIME | Signing and encryption of MIME e-mail using CA-issued X.509 certificates |
| TLS | Protocol giving an authenticated, encrypted channel between two programs over TCP |
| IPSec, AH, ESP | Network-layer security: AH authenticates, ESP encrypts and authenticates IP packets |
| Security association | One-way IPSec agreement on protocol, algorithms and keys, named by an SPI |

## Practice questions

### Short answer
**Q1.** Distinguish eavesdropping from spoofing, and name the security goal each one breaks. *[2 marks · Understand]*

**Q2.** What is a DMZ? Why are web servers placed in it? *[2 marks · Remember]*

**Q3.** Give the well-known port numbers of SSH, SMTP, DNS and HTTPS. *[2 marks · Remember]*

**Q4.** Define false positive and false negative for an IDS. *[2 marks · Remember]*

**Q5.** What is a security association in IPSec? *[2 marks · Remember]*

**Q6.** An attacker sends 40-byte requests to a server that replies with 1,600 bytes to the spoofed source. Find the amplification factor. *[2 marks · Apply]*

### Medium answer
**Q7.** Compare link encryption and end-to-end encryption under at least five criteria. *[5 marks · Analyze]*

**Q8.** Explain how PGP sends a signed and encrypted e-mail, and why it uses both symmetric and public-key encryption. *[5 marks · Understand]* *(links Unit 2)*

**Q9.** Use the first-draft rule table of topic 5.3. Decide each packet, giving the rule number and action: (a) tcp from 192.0.2.4 to 192.168.10.10 port 80; (b) tcp from 203.0.113.77 to 192.168.10.10 port 80; (c) tcp from 10.0.0.9 to 192.168.10.10 port 3306. Then explain the fault that (b) shows and how to fix it. *[5 marks · Apply]*

**Q10.** Describe the TLS 1.3 handshake with a diagram, and explain how it defeats a man-in-the-middle attack. *[5 marks · Understand]*

### Long answer
**Q11.** Explain packet-filtering, stateful inspection and application proxy firewalls. Compare them in a table, and recommend which a college should use for (a) its Internet link and (b) its e-mail. *[10 marks · Evaluate]*

**Q12.** Explain AH and ESP, and transport and tunnel mode, in IPSec. Then calculate the size of an ESP packet (AES-CBC, 16-byte IV, 16-byte ICV) for a 1000-byte original IPv4 packet with a 20-byte header, in both modes. *[10 marks · Apply]*

**Q13.** A savings cooperative in Butwal has 20 office PCs, a public website, a MySQL database of members' accounts, a branch office in Bhairahawa, and staff who sometimes work from home. Recommend a set of network controls against the threats of 5.1 and justify each choice using the C-I-A goals and the principle of easiest penetration. *[10 marks · Evaluate]* *(links Unit 1)* *(links Unit 4)*

## Answers

### Before you start
1. The sender encrypts with Bob's **public** key; Bob decrypts with his own **private** key.
2. Interception; it breaks confidentiality.
3. Symmetric encryption is much faster. Public-key encryption is slow, so it is used only for short values such as a session key (hybrid encryption).

### 5.1 Threats in network
1. The attacker joins the same open Wi-Fi (or sets up an evil twin with the same name). They send false ARP replies saying the gateway's IP is at their MAC: this is spoofing, a fabrication that breaks integrity (authenticity). The student's traffic now flows through the attacker, who reads it (interception, confidentiality) and may change the replies (modification, integrity).
2. The amplifier's replies go to the source address of each request, so the source must be the victim's address. An eavesdropper only reads traffic that already passes by; it sends nothing, so it has no address to fake.
3. Nmap would report port 50023 as **filtered**: no answer came back, instead of a RST.

**Your turn:** $k = 1750 / 50 = 35$. The victim receives $35 \times 8 = 280$ Mbit/s. That is 280 / 200 = 1.4 times the 200 Mbit/s link, so the link is full and real users are crowded out.

### 5.2 Network security controls
1. End-to-end encryption. With link encryption, each router decrypts the data to forward it, so an ISP employee with access to a router sees clear text. With end-to-end encryption the routers forward bytes they cannot read.
2. Whoever has the password gets an encrypted tunnel *into* the private network, with an employee's access. The encryption protects the attacker's traffic as well. A stolen or guessed password is enough without two-factor login.
3. Segmentation: put the student lab and the accounts office in separate segments (VLANs or subnets) with a firewall between them, allowing only the traffic the accounts office needs. Malware in the lab then cannot reach the accounts PCs directly.

### 5.3 Firewalls
1. The stateful firewall keeps a table of connections opened from inside. An ACK packet from outside that belongs to no connection in the table is dropped. A packet filter looks at each packet alone; it cannot know whether a connection exists, and an attacker can set the ACK flag on any packet.
2. An application proxy (for example a mail gateway), because it reads the content of the mail, including attachment names. Packet filters and stateful firewalls see only headers, addresses and ports.
3. Every packet that no earlier rule denies is allowed, so any new or forgotten service is open to the Internet. The last rule should be `deny any any any any`: a default deny.

**Your turn:** In the fixed table, rule 1 is the deny for `203.0.113.0/24`, rules 2-5 are the old rules 1, 2, 4 and 5, and rule 6 is the default deny. Packet F: rule 1 fails on source; rules 2 and 3 fail on port (23 is not 443 or 80); rule 4 fails on destination; rule 5 fails on port (23 is not 22); so **rule 6 deny**. Packet G: the source is inside `203.0.113.0/24`, so **rule 1 deny**. Packet H: rules 1-3 fail (source, then destination); rule 4 matches tcp to the mail server on port 25, so **rule 4 allow**.

### 5.4 Intrusion detection systems
1. An anomaly-based IDS might, because the worm's scanning or traffic will look unusual compared with the normal profile. A signature-based IDS cannot: no signature exists for an attack nobody has seen.
2. HTTPS encrypts the payload with TLS, so the NIDS sees only encrypted bytes. The HIDS runs on the web server, where the request has been decrypted (for example in the web server's logs).
3. `alert tcp $EXTERNAL_NET any -> 192.168.10.10 443 (...)`. It would not detect the attack: traffic on port 443 is encrypted with TLS, so the text "UNION SELECT" never appears in the packets.

**Your turn:** The squared deviations are 1, 1, 0, 4, 4, which sum to 10, so $\sigma = \sqrt{10/5} = 1.41$. $T = 11.00 + 3 \times 1.41 = 15.24$ (with full precision). A window of 14 is normal; 16 raises an ALERT.

### 5.5 Secure e-mail
1. DKIM addresses forgery of the sending *domain* (origin modification) and change of the message in transit. It leaves interception open (no encryption), and it does not prove which person sent the mail.
2. Each hop is encrypted, but every mail server decrypts the message and stores it as clear text. Anyone who controls a server on the path, honestly or not, can read or change it.
3. Anyone who can read the file (another lab user, a shared folder, an uploaded copy) would learn the password. An environment variable keeps the secret out of the code.

### 5.6 Security protocols: TCP/IP model and OSI model
1. The network layer, with IPSec (tunnel mode between the branch and head-office gateways). It protects all IP traffic, so no program has to change.
2. WPA3 is link encryption between the laptop and the access point; the access point, owned by the café, decrypts it. TLS is end-to-end between the browser and the server, so the café cannot read it.
3. Port 3306 is MySQL, the database. It should never be open to the Internet: block it at the firewall, or make MySQL listen only on the inside address, and allow only the web server to connect.

### 5.7 Security at the application layer: PGP and S/MIME
1. Compression removes repeated patterns, so the message is shorter and gives a cryptanalyst less structure to work with. After encryption the data looks random and does not compress.
2. The eavesdropper sees the wrapped key 2790 (and the signature and the encrypted message). To get 65 from 2790 they need Bob's private key 2753, which needs the factors of 3233. That is easy for toy numbers but infeasible for 2048-bit keys.
3. S/MIME. The university can run its own CA, issue an X.509 certificate to each staff member, and revoke it centrally when someone leaves. PGP's web of trust has no central authority to do this.

### 5.8 Security at the transport layer: SSL and TLS
1. The Certificate with CertificateVerify. The server signs the handshake with the private key matching its CA-signed certificate. A man in the middle does not have that private key, so it cannot produce a valid signature for the server's name.
2. The client picks secret 6 and the server picks 15; they send 8 and 19 and both compute key 2. The secrets 6 and 15 are thrown away after the session. A thief who later steals the server's long-term private key still cannot recover 6 or 15, so recorded sessions stay secret.
3. They are deprecated (2021) and rely on old hash functions such as MD5 and SHA-1. Leaving them on lets an attacker push clients down to a weaker version.

### 5.9 Security at the network layer: IPSec
1. Tunnel mode protects the whole original packet and hides the inside addresses, and the gateways can protect every host behind them. Transport mode works only between the two end hosts, so every host would need IPSec.
2. Two: an SA is one-way, so one is needed for each direction.
3. AH authenticates the fixed fields of the IP header, including the addresses. NAT changes the source address, so the integrity check fails. ESP does not authenticate the outer IP header, and NAT traversal carries it inside UDP port 4500.

**Your turn:** Tunnel mode: 500 + 2 = 502; the next multiple of 16 is 512, so padding is 10 bytes; total 20 + 8 + 16 + 512 + 16 = 572 bytes. Transport mode: 480 + 2 = 482; the next multiple of 16 is 496, so padding is 14 bytes; total 20 + 8 + 16 + 496 + 16 = 556 bytes.

### Practice questions
**Q1.** Eavesdropping is reading traffic without changing it (interception); it breaks confidentiality. Spoofing is faking an identity such as an IP address or e-mail sender (fabrication); it breaks integrity (authenticity).

**Q2.** A DMZ is a separate network segment for servers that outsiders must reach. Web servers go there so that, if one is taken over, the firewall still stands between it and the inside network.

**Q3.** SSH 22, SMTP 25, DNS 53, HTTPS 443.

**Q4.** A false positive is an alert on harmless activity. A false negative is a real attack the IDS does not detect.

**Q5.** A one-way agreement between two IPSec peers on the protocol (AH or ESP), algorithms, keys and lifetime, identified by the SPI, the destination address and the protocol.

**Q6.** $k = R / Q = 1600 / 40 = 40$.

**Q7.** Marking points: one mark per correct criterion (any five).

- Data inside intermediate nodes: clear (link) vs encrypted (end-to-end)
- Who applies it: host or hardware, invisible to the user vs the user's application
- Implementation: usually hardware at the data-link layer vs usually software at the application or transport layer
- What is encrypted: everything including headers vs data only
- Keys: one per link vs one per pair of users or sessions
- Example: WPA2/WPA3 vs HTTPS, PGP

Model answer: Link encryption encrypts data just before it goes onto a physical link and decrypts it at the other end of that link. End-to-end encryption encrypts at the sender's application and decrypts only at the final receiver. First, with link encryption the data is in clear text inside every intermediate node, such as a router, while with end-to-end encryption it stays encrypted through all of them. Second, link encryption is applied by the host or network hardware and is invisible to the user; end-to-end encryption is applied by the user's application. Third, link encryption is usually done in hardware at the data-link layer; end-to-end is usually software at the application or transport layer. Fourth, link encryption can encrypt the whole frame, including headers, because each node decrypts it; end-to-end encryption can encrypt only the data, because routers must read the headers. Fifth, link encryption needs one key per link, while end-to-end needs one key per pair of users or sessions. Examples are WPA3 on Wi-Fi (link) and HTTPS or PGP (end-to-end). The two are used together: WPA3 hides headers from people near the access point, and TLS protects data from the access point's owner.

**Q8.** Marking points:

- Sign: hash, encrypt hash with sender's private key (1 mark)
- Compress with ZIP, and why before encryption (1 mark)
- Encrypt message with random session key (symmetric) (1 mark)
- Encrypt session key with receiver's public key; radix-64 encoding (1 mark)
- Why hybrid: symmetric is fast, public-key solves key distribution (1 mark)

Model answer: PGP works in four steps. First it **signs**: it hashes the message and encrypts the hash with the sender's private key, so the receiver can check who sent it and that it is unchanged. Second it **compresses** the message and signature with ZIP; this makes the message shorter and removes patterns, and it must happen before encryption because encrypted data does not compress. Third it **encrypts**: it generates a random session key for this message only and encrypts the compressed data with a symmetric cipher such as AES. It then encrypts the session key with the receiver's public key, for example RSA (Unit 2). Fourth it **encodes** the result with radix-64 so that mail systems can carry it as text. The receiver uses their private key to recover the session key, decrypts the message, decompresses it, and checks the signature with the sender's public key. PGP uses both kinds of encryption because each solves one problem: symmetric encryption is fast enough for long messages but needs a shared key, while public-key encryption is slow but lets anyone send a key to the receiver without meeting first. Encrypting only the short session key with the public key gives the speed of one and the key distribution of the other.

**Q9.** Marking points: (a), (b), (c) one mark each; shadowing explained (1 mark); correct fix (1 mark).

Model answer: (a) Rule 1 fails on port (80 is not 443); rule 2 matches tcp from any to 192.168.10.10 port 80, so **rule 2 allow**. (b) The source 203.0.113.77 is in the blocked network, but rule 2 matches first because its source is "any": **rule 2 allow**. (c) Rules 1 and 2 fail on port, rule 3 on source, rule 4 on destination and port, rule 5 on port (the source 10.0.0.9 matches, but the port is 3306, not 22); only **rule 6 deny** matches. Packet (b) shows that rule 3, the deny for `203.0.113.0/24`, is **shadowed** by the broad allow rules above it, because a first-match firewall stops at the first rule that matches. The fix is to move the deny rule to the top of the table, above the allow rules; then (b) is denied by the new rule 1 while (a) is still allowed.

**Q10.** Marking points:

- ClientHello with versions, cipher suites, random and key share (1 mark)
- ServerHello with choices and key share; both compute the same secret (1 mark)
- Certificate and CertificateVerify (1 mark)
- Finished messages protect the handshake (1 mark)
- How MITM is defeated (1 mark)

Model answer (with a sequence diagram like Figure 5.11): The client sends a **ClientHello** with the TLS versions and cipher suites it supports, a random number and its Diffie-Hellman key share. The server replies with a **ServerHello** that picks the version and cipher suite and carries its own random number and key share. From the two key shares, both sides compute the same shared secret and derive the session keys; an eavesdropper who sees both shares cannot compute it. The server then sends, already encrypted, its **Certificate** (its public key signed by a CA) and a **CertificateVerify**, which is a signature over the whole handshake made with the server's private key. Each side then sends a **Finished** message, a MAC over the handshake, so any change is detected. Application data follows, encrypted by the record protocol. A man in the middle could run a separate key exchange with each side, but it cannot produce a CertificateVerify for the real server's name, because it lacks the server's private key, and it cannot obtain a CA-signed certificate for that name. The client therefore rejects it.

**Q11.** Marking points:

- Packet filter explained (2 marks)
- Stateful inspection explained, with the state table (2 marks)
- Application proxy explained (2 marks)
- Comparison table with at least four criteria (2 marks)
- Justified recommendation for (a) and (b) (2 marks)

Model answer: A **packet-filtering gateway** (screening router) checks each packet on its own using header fields only: source and destination address, protocol and port. It compares the packet with an ordered rule table, top-down, and the first matching rule decides. It is fast and simple, but it cannot tell whether a packet belongs to a real connection, and it cannot see the content. A **stateful inspection firewall** does the same checks but also keeps a state table of the connections that inside hosts have opened. A reply from outside is allowed only if it matches an entry in the table, so an attacker cannot slip in a fake "reply" packet. An **application proxy gateway** is a program that speaks the application protocol, such as HTTP or SMTP. The client connects to the proxy; the proxy checks the request and its content, then makes its own connection to the server. It can block particular URLs, commands or attachments, but it is slower and needs a proxy for each protocol.

| Criterion | Packet filter | Stateful | Proxy |
|---|---|---|---|
| Looks at | Headers of one packet | Headers plus state | Full content |
| OSI layer | 3-4 | 3-4 | 7 |
| Speed | Fastest | Fast | Slowest |
| Stops fake replies | No | Yes | Yes |
| Blocks bad attachments | No | No | Yes |

(a) For the college's Internet link, a **stateful firewall** is the right choice: it handles all the traffic at high speed, lets replies back only for connections opened from inside, and with a DMZ and a default-deny rule table it lets outsiders reach only the web and mail servers. (b) For e-mail, an **application proxy** (mail gateway) should be added, because only it can read the messages and block dangerous attachments such as `.exe` files; the stateful firewall cannot see inside the mail. Using both gives overlapping controls.

**Q12.** Marking points:

- AH: integrity and authentication including fixed IP header, no encryption, fails with NAT (2 marks)
- ESP: encryption plus integrity, works with NAT traversal (2 marks)
- Transport vs tunnel mode, with where each is used (2 marks)
- Tunnel mode calculation (2 marks)
- Transport mode calculation (2 marks)

Model answer: IPSec secures IP packets at the network layer, so it protects every application without changing it. **AH** (Authentication Header) gives integrity and authentication of the packet, including the fixed fields of the IP header, but no encryption; because it authenticates the addresses, it fails when NAT changes them. **ESP** (Encapsulating Security Payload) encrypts the packet's contents and usually also authenticates them; it does not cover the outer IP header, so it works through NAT with NAT traversal on UDP 4500. ESP is the normal choice. Peers agree on keys and algorithms in one-way security associations, negotiated by IKE. In **transport mode** the original IP header is kept and only the payload is protected; it is used between two hosts. In **tunnel mode** the whole original packet is protected and a new IP header is added; it is used between gateways in a site-to-site VPN, and it hides the inside addresses.

Calculation, ESP with AES-CBC: ESP header 8 bytes, IV 16, padding to a multiple of 16, trailer 2, ICV 16.
Tunnel mode: protected data is the whole 1000-byte packet; 1000 + 2 = 1002; the next multiple of 16 is 1008, so padding is 6 bytes. Total = 20 (new IP header) + 8 + 16 + 1008 + 16 = **1068 bytes**.
Transport mode: protected data is the 980-byte TCP segment; 980 + 2 = 982; the next multiple of 16 is 992, so padding is 10 bytes. Total = 20 (original IP header) + 8 + 16 + 992 + 16 = **1052 bytes**.
Tunnel mode costs 16 bytes more here, mainly because of the extra IP header, in exchange for hiding the real addresses.

**Q13.** Marking points:

- Threats identified for this cooperative, with the C-I-A goal each breaks (2 marks)
- Firewall with default deny and a DMZ for the website; database not reachable from the Internet (2 marks)
- Site-to-site VPN to Bhairahawa and remote-access VPN with two-factor login for home staff (2 marks)
- TLS on the website and secure e-mail (S/MIME or at least TLS, SPF/DKIM/DMARC) (1 mark)
- IDS (NIDS on DMZ, HIDS on the database server) and someone to read alerts (1 mark)
- Justification using the principle of easiest penetration and overlapping controls (2 marks)

Model answer: The cooperative's main asset is the members' account database, so integrity and confidentiality matter most, and the website and branch link must stay available. The threats are eavesdropping on traffic between offices and on home Wi-Fi (confidentiality), spoofing and phishing e-mail claiming to come from the manager (integrity), denial of service against the website (availability), and port scans that find the MySQL port open (the first step of an attack on the database).

**Firewall and DMZ.** Put a stateful firewall on the Internet link, with a default-deny rule table. Place the website in a DMZ and allow the Internet to reach it only on 443 (and 80, redirected to 443). The MySQL server stays on the inside network; port 3306 is never open to the Internet, and only the web server may connect to it. Put specific deny rules above the broad allow rules so they are not shadowed. **VPNs.** Join the Bhairahawa branch with a site-to-site IPSec VPN in tunnel mode, so all traffic between offices is encrypted without changing any program. Give home staff a remote-access VPN with two-factor login, because a stolen VPN password would put the attacker inside. **TLS and e-mail.** Serve the website only over TLS 1.2 or 1.3. Publish SPF, DKIM and DMARC records so that outsiders cannot easily forge the cooperative's domain, and have the manager sign payment instructions with S/MIME. **Detection.** Run a NIDS such as Snort behind the firewall and a HIDS on the database server, and make one person responsible for reading the alerts each day. **Segmentation.** Keep the office PCs and the database in separate segments.

By the principle of easiest penetration, the attacker will use the weakest path, so protecting only the website is not enough: home logins, the branch link and staff e-mail must all be covered. The controls overlap: even if a phishing mail succeeds, the firewall still blocks the database from the Internet and the IDS can detect unusual queries.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit's wording; its network security material covers threats in networks, network security controls, firewalls, intrusion detection systems and secure e-mail.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): the security protocols material, including SSL and IPSec, and the Diffie-Hellman key exchange.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security* (4th edition, 2012): firewalls, VPNs and intrusion detection from a management point of view.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a more formal treatment of network security and its protocols.

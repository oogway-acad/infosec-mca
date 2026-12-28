# Unit 3: Program Security

## Learning objectives
By the end of this unit you will be able to:

1. Explain how nonmalicious errors (buffer overflow, incomplete mediation, TOCTTOU) and malicious code (viruses, worms, Trojans, rootkits, botnets, trapdoors, salami attacks, covert channels) harm a system. *(Understand)*
2. Trace a buffer overflow byte by byte and identify flaws in C code with a static-analysis tool such as flawfinder. *(Apply)*
3. Choose development, operating-system and administrative controls against program threats for a given program. *(Apply)*
4. Calculate physical addresses under base/bounds, segmentation and paging, and decide when the hardware must trap. *(Apply)*
5. Compare file-protection mechanisms (permission bits, ACLs, capabilities) and authentication methods, and calculate password-guessing effort and biometric error rates. *(Analyze)*
6. Decide whether an access is allowed under Bell-LaPadula, Biba, Clark-Wilson and Chinese Wall policies. *(Apply)*
7. Evaluate a trusted operating system's design and assurance using the reference monitor, the TCB, design principles and evaluation criteria (TCSEC, Common Criteria). *(Evaluate)*

## Before you start
This unit uses ideas from earlier units and courses:

- **Unit 1**: vulnerability, threat, attack and control; the C-I-A goals; the principle of easiest penetration.
- **Unit 2**: hash functions, symmetric (secret-key) and public-key encryption, and digital signatures.
- **Operating systems** (prior course): processes, memory management (paging, page tables) and Linux file permissions.
- **Programming in C** (prior course): arrays, strings ending in a zero byte (`'\0'`) and the stack used for function calls.

::: check
1. Why does a system store the *hash* of a password rather than the password itself? (Unit 2)
2. By the principle of easiest penetration, why is a program bug in a small helper module as dangerous as one in the login module? (Unit 1)
3. A C array is declared `char name[8];`. What is the longest string it can safely hold, and why?
:::

## The big picture
Most serious attacks end with a program doing something its authors never intended. In 2014 the Heartbleed bug in OpenSSL, which encrypts much of the web's traffic, let attackers read server memory, including private keys, because one length field was not checked. In 2016 the Mirai botnet took over cameras and routers that still used factory passwords and flooded the DNS company Dyn, making big websites unreachable for hours. Neither attack broke Unit 2's cryptography; both went around it.

This unit asks two questions (Figure 3.1). First, how do programs fail, by accident or by design? Second, how does the operating system (OS), the program that controls all others, protect memory, files and users, and how can we *trust* that it does?

```mermaid
%% caption: Figure 3.1 — Concept map of Unit 3
mindmap
  root((Program security))
    Program flaws
      Secure programs
      Nonmalicious errors
      Malicious code
      Targeted code
      Controls
    OS protection
      Protected objects
      Memory protection
      File protection
      User authentication
    Trusted OS
      Policies
      Models
      Design
      Assurance
      Examples
```

## 3.1 Secure programs
Your college's fee-payment app passed every test the developers wrote. A week after launch, a student pays Rs 10 for a Rs 45,000 fee by editing one number in the web address. Was the program "correct"? It did everything it was tested for. It also did something nobody tested for.

::: definition
A **secure program** is one that enforces the confidentiality, integrity and availability its users expect: it does what it is supposed to do and *nothing more*. A **program security flaw** is inappropriate program behavior caused by a program vulnerability.
:::

### Error, fault and failure
Pfleeger uses the IEEE vocabulary (Figure 3.2). A **human error** is a person's mistake in design or code. It may produce a **fault**: an incorrect step, command or data definition in the program (the developer's view). When run, a fault may cause a **failure**: behavior different from what is required (the user's view). Some faults never cause a failure.

```mermaid
%% caption: Figure 3.2 — From human error to failure
flowchart LR
  E[Human error] --> F[Fault in code]
  F -- when executed --> X[Failure seen by user]
  F -. may stay hidden .-> H[No failure yet]
```

### Penetrate and patch
Early security teams invited "tiger teams" to break into a system, then fixed (patched) each fault they found. This **penetrate-and-patch** approach is still common, but it has problems:

| Problem | Why it matters |
|---|---|
| Pressure to fix one failure quickly | The patch fixes the symptom, not the cause, and other faults remain |
| Narrow focus | The fault's cause may also exist elsewhere in the program |
| Side effects | A patch can introduce new faults in code that depended on the old behavior |

### Kinds of flaws
Landwehr and colleagues, quoted by Pfleeger, divide flaws into **intentional** (malicious, or deliberate but nonmalicious) and **inadvertent** (accidental), in six groups:

| Inadvertent flaw | Example |
|---|---|
| Validation error (incomplete or inconsistent) | Accepting a fee amount without checking it |
| Domain error | A program reads data outside the area it should use |
| Serialization and aliasing | Two processes change the same file in an unsafe order (TOCTTOU, 3.2) |
| Inadequate identification and authentication | A page that trusts a user ID sent by the browser |
| Boundary condition violation | Writing past the end of an array (buffer overflow, 3.2) |
| Other exploitable logic errors | Rounding money in the attacker's favor |

::: {.example title="Error, fault or failure in the fee app?"}
1. **Human error**: the developer assumed the browser would always send the correct fee, so they did not design a server-side check.
2. **Fault**: the program uses the `amount` value from the request without comparing it with the fee table.
3. **Failure**: the receipt says "Paid in full" for Rs 10.
4. **Flaw type**: an inadvertent *validation error* (incomplete mediation, 3.2). The fix is to remove the fault (recompute the fee on the server), not only to refund this one student.
:::

::: misconception
**"The program passed all its tests, so it is secure."** Tests show that a program does what testers expected. Security asks the opposite question: can it be made to do something *unexpected*? Testing can show the presence of faults, never their absence.
:::

::: keyidea
A secure program does what it should and nothing more; security flaws are faults that only show up when someone feeds the program input nobody planned for.
:::

::: check
1. Explain the difference between a fault and a failure, using a calculator app as an example.
2. Why can a quick patch make a program less secure?
3. Which Landwehr category fits a program that lets a user read another student's marks by changing `roll=17` to `roll=18` in a web address?
:::

## 3.2 Nonmalicious program errors
Most security holes are not planted by villains. They are ordinary programming mistakes that attackers learn to use. Pfleeger names three classic ones: buffer overflows, incomplete mediation and time-of-check to time-of-use errors.

### Buffer overflow
::: definition
A **buffer** is a fixed-size area of memory that holds data, such as an array. A **buffer overflow** happens when a program writes more data into a buffer than it can hold, so the extra bytes overwrite the memory next to it.
:::

The danger depends on what lies next to the buffer. Each C function call gets a **stack frame**: its local variables (such as `char name[8]`) and, just above them, the **return address**, where execution continues when the function ends (Figure 3.3). Input that overflows `name` can replace the return address, so the function "returns" wherever the attacker's bytes point: to a crash, or to the attacker's code.

```mermaid
%% caption: Figure 3.3 — A simplified stack frame for greet()
flowchart TB
  C[Caller's data] --- R[Return address: 4 bytes]
  R --- N[name: 8 bytes]
  N -. overflow writes upward .-> R
```

Here is the program. `strcpy` copies characters until it meets the zero byte that ends a C string; it never asks how big `name` is.

```c
#include <stdio.h>
#include <string.h>

int main(int argc, char *argv[]) {
    char name[8];                 /* room for 7 letters + '\0' */
    strcpy(name, argv[1]);        /* copies until '\0': no size check */
    printf("Hello, %s\n", name);
    return 0;
}
```

Running it with gcc 13.3 on Ubuntu 24.04 gives:

```text
$ gcc -o greet greet.c
$ ./greet Sita
Hello, Sita
$ ./greet AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Hello, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
*** stack smashing detected ***: terminated
Aborted (core dumped)
$ gcc -fno-stack-protector -o greet2 greet.c
$ ./greet2 AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Hello, AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Segmentation fault (core dumped)
```

The first build has a **stack canary** (see the defenses below), so the damage was noticed and the program stopped. The second has none, so it jumped to a nonsense address and crashed. With carefully chosen bytes, an attacker gets a jump to code of their choice instead.

To see the bytes, the Python model below copies a string into an 8-byte `name` followed by a 4-byte return address. On x86 processors the address `0x0040113a` is stored lowest byte first: `3a 11 40 00`.

```python
RET = bytes.fromhex("3a114000")   # return address 0x0040113a, stored lowest byte first (x86)

def call_greet(text, check_length=False):
    frame = bytearray(8) + bytearray(RET)    # name[8], then the return address
    data = text.encode() + b"\0"             # a C string ends with a zero byte
    if check_length and len(data) > 8:
        return f"{text!r}: rejected, {len(data)} bytes do not fit in 8"
    frame[0:len(data)] = data                # like strcpy: no size check
    ret = int.from_bytes(frame[8:12], "little")
    verdict = "normal" if frame[8:12] == RET else "HIJACKED"
    return f"{text!r}: returns to {ret:#010x} ({verdict})"

for name in ["Sita", "Kathmandu", "AAAAAAAAAAAA"]:
    print(call_greet(name))
print(call_greet("Kathmandu", check_length=True))
```

```text
'Sita': returns to 0x0040113a (normal)
'Kathmandu': returns to 0x00400075 (HIJACKED)
'AAAAAAAAAAAA': returns to 0x41414141 (HIJACKED)
'Kathmandu': rejected, 10 bytes do not fit in 8
```

::: {.example title="Tracing the Kathmandu overflow by hand"}
1. **Count the bytes.** "Kathmandu" has 9 letters; with the ending zero byte, `strcpy` writes 10 bytes.
2. **Fill the buffer.** Bytes 0 to 7 (`K a t h m a n d`) fill `name` exactly.
3. **Find the spill.** Byte 8 is `u` (hex `75`) and byte 9 is the zero byte. They replace the first two bytes of the return address, `3a 11`.
4. **Read the new address.** The four bytes are now `75 00 40 00`. Read lowest byte first, that is `0x00400075`. The function "returns" to the wrong place.
5. **Lesson.** A 9-letter town name, typed by an honest user, already corrupts control flow. Even an 8-letter name overflows: its zero byte is the ninth byte.
:::

::: {.try title="Your turn: a 64-bit stack frame"}
A function has `char buf[16];`. Above it are an 8-byte saved frame pointer and then an 8-byte return address. A user types 30 letters.

1. With the zero byte, `strcpy` writes 31 bytes, numbered 0 to 30. Bytes 0 to 15 fill `buf`.
2. Which byte numbers land in the saved frame pointer? Which in the return address? How many return-address bytes are overwritten?
3. What is the smallest number of letters whose copy changes the first byte of the return address?
:::

::: {.interactive file="buffer-overflow.html"}
Type `Kathmandu` with the canary off and predict the four return-address bytes before you press Copy all. Then switch the canary on and predict whether `Lalitpur` (8 letters) aborts and whether `Kathmandu` (9 letters) aborts. Step through to check.
:::

### Defenses against buffer overflow
| Defense | What it does | Limit |
|---|---|---|
| Bounds checking in code | Check the length before copying (`snprintf`, `strncpy` used carefully, or reject long input) | Programmers forget; one missed check is enough |
| Memory-safe languages | Python, Java, C#, Rust check array bounds automatically | Large amounts of C and C++ remain |
| Stack canary | The compiler puts a secret value between the buffers and the return address and checks it before returning; its first byte is zero, so a lone string terminator does not trip it | Detects; does not stop overwriting other variables |
| Non-executable stack (NX, DEP) | The hardware refuses to run code stored on the stack | Attackers reuse existing code instead |
| Address space layout randomization (ASLR) | Places code and stack at random addresses each run | Leaks of one address can defeat it |

### Incomplete mediation
::: definition
**Mediation** means checking a request before acting on it. **Incomplete mediation** happens when a program accepts data without fully checking that it is valid and permitted, often because it trusts a check done by the client (the browser).
:::

Pfleeger's example is a web shop that puts the price in the web address so the next page can show the total:

```text
https://shop.example.com/buy?item=phone&qty=2&price=45000
```

::: {.example title="Changing the price in a web address"}
1. **Normal order.** 2 phones at Rs 45,000 each: total Rs 90,000.
2. **Attack.** The buyer edits the address to `price=450`. The server multiplies what it receives: total Rs 900.
3. **Loss.** The shop loses Rs 89,100 on one order, and nothing in its logs looks unusual.
4. **Fix.** The server must look up the price itself from its own table and check that `qty` is a sensible whole number. Browser-side checks (JavaScript) improve convenience, never security, because the user controls the browser.
:::

### Time-of-check to time-of-use (TOCTTOU)
::: definition
A **time-of-check to time-of-use (TOCTTOU)** error happens when a program checks that an access is allowed and then, a moment later, performs the access, and the object changes in between. It is a **race condition**: the result depends on which of two activities happens first.
:::

Figure 3.4 shows a classic Linux case. A program running with administrator (root) rights writes a report for a user. It first checks that the user may write `/tmp/report`, then opens it. Between the two steps the attacker replaces `/tmp/report` with a link to the password file, so the program writes over `/etc/passwd`.

```mermaid
%% caption: Figure 3.4 — A TOCTTOU race
sequenceDiagram
  participant P as Root program
  participant FS as File system
  participant A as Attacker
  P->>FS: Check: may user write /tmp/report?
  FS-->>P: Yes
  A->>FS: Replace /tmp/report with link to /etc/passwd
  P->>FS: Open /tmp/report and write
  FS-->>P: Writes into /etc/passwd
```

Fixes: check and use in one uninterruptible step (open the file first, refusing links, then check the *opened* file), or work on a private copy.

| Error | Root cause | Typical control |
|---|---|---|
| Buffer overflow | No check on data length | Bounds checks, safe languages, canaries, NX, ASLR |
| Incomplete mediation | Trusting unchecked input or client checks | Validate every input on the server against a whitelist |
| TOCTTOU | Gap between check and use | Atomic (all-in-one-step) check-and-use; use private copies |

::: misconception
**"Buffer overflows only crash programs; crashing is not a security problem."** A crash breaks availability already. Worse, an attacker who chooses the overflowing bytes controls the return address and can run their own code with the program's rights.
:::

::: keyidea
Never trust the size, value or stability of data you did not create: check length before copying, validate input on the server, and check and use an object in one step.
:::

::: check
1. Explain why an 8-letter name overflows `char name[8]`.
2. A form checks in JavaScript that a mark is between 0 and 100. Why is this not enough? Name the error.
3. What goes wrong if a program checks a file's permissions on Monday and writes to it on Tuesday?
:::

## 3.3 Viruses and other malicious code
A student downloads a "free" cracked copy of a paid video editor. It works perfectly. Two weeks later, the student's Facebook account is posting scam links. What entered the laptop, and how did it stay hidden?

::: definition
**Malicious code** (or **malware**) is any program or part of a program that causes unanticipated or undesired effects, written deliberately by someone who intends the harm. Its main kinds are:

- **Virus**: attaches itself to another program or document and copies itself into further hosts when the host runs.
- **Worm**: a standalone program that spreads copies of itself through a network, without a host file.
- **Trojan horse**: does something useful the user wants, plus a hidden harmful action.
- **Logic bomb** / **time bomb**: triggers its harm when a condition occurs (a name removed from the payroll) or a date arrives.
- **Trapdoor** (backdoor): a hidden way into a program that skips normal checks (3.4).
- **Rabbit**: copies itself without limit to use up a resource such as disk or CPU.
- **Rootkit**: hides itself and other malware by changing how the OS reports files, processes and connections.
- **Bot**: lets a remote attacker control an infected machine; a **botnet** is many bots commanded together.
:::

These kinds overlap: the cracked video editor was a Trojan horse that installed a bot, protected by a rootkit.

### How a virus attaches
A virus must run to spread, so it attaches where it will be run (Figure 3.5). An **appended virus** adds its code so that it runs first, then hands control back. A **surrounding virus** runs before and after the program (for example, to hide itself from a file listing). An **integrated virus** inserts itself inside the program's code. A virus may also **replace** a program.

```mermaid
%% caption: Figure 3.5 — Ways a virus attaches to a program
flowchart TB
  subgraph AP[Appended]
    direction LR
    V1[Virus] --> P1[Original program]
  end
  subgraph SU[Surrounding]
    direction LR
    V2[Virus part 1] --> P2[Program] --> V3[Virus part 2]
  end
  subgraph IN[Integrated]
    direction LR
    P3[Program] --> V4[Virus] --> P4[Program]
  end
  AP ~~~ SU
  SU ~~~ IN
```

Viruses hide where code runs often: a **boot-sector virus** runs from a disk's first sector before the OS loads; a **memory-resident virus** stays in memory and infects each program that runs; a **document (macro) virus** lives in the macros (small programs) of a Word or Excel file.

### Signatures and why they fail
Antivirus software scans for **signatures**: byte patterns or hashes known to belong to a virus. A **polymorphic virus** changes its appearance each time it copies itself, for example by encrypting its body with a new key and also changing the small decryption routine, so no fixed byte pattern remains for a signature to match.

```python
import hashlib

virus   = b"\x90\x90 copy_self(); if date == 13: delete_files();"
variant = b"\x90\x91 copy_self(); if date == 13: delete_files();"   # one byte changed

known_bad = {hashlib.sha256(virus).hexdigest()}      # the scanner's signature list
pattern = b"copy_self(); if date == 13"              # a byte-pattern signature

for name, body in [("virus", virus), ("variant", variant)]:
    by_hash = hashlib.sha256(body).hexdigest() in known_bad
    by_pattern = pattern in body
    print(f"{name:8} hash match: {by_hash!s:5}  pattern match: {by_pattern}")
```

```text
virus    hash match: True   pattern match: True
variant  hash match: False  pattern match: True
```

One changed byte defeats the hash signature (Unit 2); the pattern still matches until the virus changes that part too. So modern antivirus adds **behavior detection**: watching what a program *does* (encrypting many files quickly, hiding processes).

### Worms, rootkits and botnets
The **Morris worm** (November 1988) spread using a buffer overflow in `fingerd`, a debug trapdoor in `sendmail` and guessed passwords, infecting around 6,000 computers, about a tenth of the Internet then [verify]. Worms grow roughly exponentially until vulnerable machines run out.

::: {.example title="How fast did Slammer spread?"}
In January 2003 the SQL Slammer worm attacked Microsoft SQL Server. Researchers measured that its infected population doubled about every 8.5 seconds, and it reached about 75,000 hosts [verify]. Using a simple doubling model that ignores network congestion:

1. **Model.** After $d$ doublings, one host becomes $2^d$ hosts.
2. **Find $d$.** $2^{16} = 65,536$ is less than 75,000, and $2^{17} = 131,072$ is more, so 17 doublings are needed.
3. **Time.** 17 × 8.5 s = 144.5 s, about 2.4 minutes.
4. **Compare with reality.** Growth slowed as networks filled with Slammer traffic. Either way, no human could patch in time: worms are defeated by patching *before* the attack.
:::

::: {.try title="Your turn: a slower worm"}
A worm doubles every 30 minutes and 250,000 machines are vulnerable.

1. $2^{17} = 131,072$. Is that enough?
2. Find the number of doublings needed and the time in hours.
:::

A rootkit works below the tools the user trusts, as Sony BMG's 2005 CD copy-protection software did on Windows PCs. A botnet is steered from a **command-and-control (C&C) server**; Mirai (2016, Unit 1) is a well-known botnet.

::: misconception
**"A virus and a worm are the same thing."** A virus needs a host program or document and usually a person to run it. A worm is a standalone program that spreads by itself across a network. That is why worms can spread in minutes, while viruses usually wait for people to share and open files.
:::

::: keyidea
Malware is classified by how it spreads (virus, worm), how it tricks (Trojan), how it hides (rootkit) and what it does (bomb, bot); real malware combines several.
:::

::: check
1. A USB stick holds a Word file whose macro copies itself into every document you open. Virus, worm or Trojan? Explain.
2. Explain why a polymorphic virus defeats hash-based signatures.
3. Why must defenses against fast worms be in place before the attack?
:::

## 3.4 Targeted malicious code
Some malicious code is written for one system or one victim. It is planted by someone with inside knowledge and designed to stay invisible for years.

::: definition
**Targeted malicious code** is written for a particular system, application or purpose. Pfleeger's main examples are **trapdoors** (hidden entry points), **salami attacks** (many tiny thefts) and **covert channels** (hidden ways of leaking data).
:::

### Trapdoors
A **trapdoor** (or **backdoor**) is an undocumented entry point: a secret command, password or input that skips normal checks. Many start as **debugging hooks** developers forget to remove, like the `sendmail` debug mode the Morris worm used. Others are deliberate. In his Turing Award lecture "Reflections on Trusting Trust" (given 1983, published 1984), Ken Thompson described a compiler that secretly inserts a trapdoor into `login` and into new copies of itself, so no source code shows it. The 2024 `xz` backdoor (Unit 1) was a real one.

### Salami attacks
::: definition
A **salami attack** takes very small amounts (thin "slices") from many accounts or records, each too small to notice, adding up to a large gain.
:::

Banks calculate interest to fractions of a paisa (1 rupee = 100 paisa) but can credit only whole paisa. An honest program rounds consistently; a salami program cuts the fraction off and sends it to the attacker's account.

```python
from decimal import Decimal, ROUND_DOWN

balances = [Decimal("12345.67"), Decimal("80210.05"), Decimal("4999.99"), Decimal("150000.00")]
monthly_rate = Decimal("0.06") / 12            # 6% a year, paid monthly

skimmed = Decimal(0)
for b in balances:
    exact = b * monthly_rate
    paid = exact.quantize(Decimal("0.01"), rounding=ROUND_DOWN)   # cut to whole paisa
    skimmed += exact - paid                    # the "slice" goes to the attacker
    print(f"{b:>10}  exact {exact:.5f}  paid {paid}")
print(f"slices this month: {skimmed * 100:.3f} paisa")
```

```text
  12345.67  exact 61.72835  paid 61.72
  80210.05  exact 401.05025  paid 401.05
   4999.99  exact 24.99995  paid 24.99
 150000.00  exact 750.00000  paid 750.00
slices this month: 1.855 paisa
```

::: {.example title="How big is a salami?"}
1. **Per account.** The four accounts above lose less than 1 paisa each; together 1.855 paisa.
2. **Average slice.** Over many accounts the cut fraction averages about half a paisa per account.
3. **Scale up.** A bank with 200,000 accounts, paid monthly: 200,000 × 0.5 × 12 = 1,200,000 paisa a year, that is Rs 12,000.
4. **Why it survives.** No customer complains about less than a paisa. Only an audit of the rounding code finds it.
:::

### Covert channels
::: definition
A **covert channel** is a way of passing information that uses a mechanism not intended for communication, so it escapes the system's access controls. A **storage channel** signals by the presence or absence of an object (a file, a lock); a **timing channel** signals by the speed of an event (using the CPU for a long or short time).
:::

A Trojan horse in a program that may read secret data, but not write where a low-level spy can read (3.11), can still leak: each tick it *locks* a shared file (bit 1) or leaves it unlocked (bit 0). The spy, allowed to *try* locking the file, learns one bit per tick (Figure 3.6).

```mermaid
%% caption: Figure 3.6 — A file-lock storage channel
sequenceDiagram
  participant T as Trojan (high)
  participant F as Shared file
  participant S as Spy (low)
  T->>F: Lock (bit 1)
  S->>F: Try lock: fails, so 1
  T->>F: Unlock (bit 0)
  S->>F: Try lock: works, so 0
```

::: {.example title="Leaking a key through a slow channel"}
1. **Channel speed.** The file can be checked once every 0.1 s, so the channel carries 10 bits per second.
2. **Secret size.** A 2048-bit RSA private key (Unit 2) is 2,048 bits.
3. **Time.** 2,048 ÷ 10 = 204.8 seconds, under 4 minutes.
4. **Lesson.** Even a "slow" covert channel leaks small, valuable secrets quickly. Designers can only slow channels (add noise, limit shared resources) and audit for them.
:::

| Targeted code | How it is planted | How to find or prevent it |
|---|---|---|
| Trapdoor | Developer, maintainer or compromised supplier | Code reviews, configuration control, remove debug code before release |
| Salami | Insider with access to financial code | Review rounding code; audit totals; separation of duties |
| Covert channel | Trojan in a trusted process | Shared-resource matrix analysis; limit shared resources |

::: misconception
**"A secret leaked one bit at a time is harmless."** Passwords and keys are short. A channel of just a few bits per second leaks a strong password in seconds.
:::

::: keyidea
Targeted code hides inside normal function: trapdoors skip checks, salamis steal too little to notice, and covert channels leak through mechanisms never meant for communication.
:::

::: check
1. Why do debugging hooks become security problems?
2. Explain why customers do not detect a salami attack, but an auditor reading the code can.
3. Give one storage channel and one timing channel on a shared computer.
:::

## 3.5 Controls against program threats
You cannot test security into a program at the end; flaws must be prevented while it is designed, written and maintained. Pfleeger groups the controls into three kinds.

::: definition
**Developmental controls** are good practices in designing, writing, reviewing and testing programs. **Operating-system controls** limit what any program can do while it runs. **Administrative controls** are the organization's rules for how programs are developed, approved and installed.
:::

### Developmental controls
- **Modularity, encapsulation and information hiding**: small single-purpose modules with narrow interfaces are easier to review, and a flaw in one does not spread.
- **Peer reviews**: an informal **review**, a **walk-through** (the author leads others through the code) or a formal, checklist-driven **inspection**. Reviews find faults testing misses, including trapdoors.
- **Hazard analysis**: systematic hunting for unsafe states (HAZOP, hazard and operability study; failure modes and effects analysis, fault tree analysis).
- **Testing**: unit, integration, function, performance, acceptance, installation and **regression** testing (checking that a fix broke nothing). **Black-box** testing uses only the specification; **clear-box** testing uses the code; **penetration testing** attacks like an attacker.
- **Good design**: a consistent policy for failures, fault tolerance, and failing safe (deny access when something goes wrong).
- **Static analysis**: tools that examine code without running it.
- **Configuration control**: track every change, so unauthorized changes (such as a trapdoor) are visible.

Figure 3.7 places the controls on the development life cycle.

```mermaid
%% caption: Figure 3.7 — Controls along the development life cycle
flowchart LR
  R[Requirements: hazard analysis] --> D[Design: modularity]
  D --> C[Code: reviews, static analysis]
  C --> T[Test: black-box, clear-box, penetration]
  T --> M[Maintain: configuration control]
```

### Static analysis with flawfinder (Lab 5)
**flawfinder** and **RATS** (Rough Auditing Tool for Security) scan C/C++ source for calls known to be risky, such as `strcpy`, `gets` and `printf` with a user-controlled format. Each hit gets a risk level from 0 (low) to 5 (high). Take this login check:

```c
#include <stdio.h>
#include <string.h>

int check(const char *input) {
    char name[8];
    strcpy(name, input);              /* no length check */
    printf(input);                    /* user text used as a format */
    return strcmp(name, "admin") == 0;
}
```

Running flawfinder 2.0.20 on it (output shortened to the findings):

```text
$ flawfinder login.c
login.c:6:  [4] (buffer) strcpy:
  Does not check for buffer overflows when copying to destination [MS-banned]
  (CWE-120). Consider using snprintf, strcpy_s, or strlcpy (warning: strncpy
  easily misused).
login.c:7:  [4] (format) printf:
  If format strings can be influenced by an attacker, they can be exploited
  (CWE-134). Use a constant for the format specification.
login.c:5:  [2] (buffer) char:
  Statically-sized arrays can be improperly restricted, leading to potential
  overflows or other issues (CWE-119!/CWE-120). Perform bounds checking, use
  functions that limit length, or ensure that the size is larger than the
  maximum possible length.
Hits = 3
```

**CWE** (Common Weakness Enumeration) is a public catalog of weakness types; CWE-120 is the classic buffer overflow. RATS is run the same way (`rats login.c`) and reports similar warnings with High/Medium/Low severity [verify].

::: {.example title="Fixing the flaws flawfinder found"}
1. **Line 6, `strcpy` (level 4).** Replace with `snprintf(name, sizeof name, "%s", input);`, which never writes more than 8 bytes, and reject input that was cut short.
2. **Line 7, `printf(input)` (level 4).** A user who types `%x %x %x` makes `printf` print stack memory; `%n` even writes to memory. Use a constant format: `printf("%s", input);`.
3. **Line 5, fixed array (level 2).** Not a fault by itself; it is flagged because fixed arrays are where overflows happen. After fixes 1 and 2, a reviewer marks it as checked.
4. **Re-run the tool** (regression): the level-4 hits are gone. A clean result means "no *known* risky patterns", not "secure".
:::

| Control | Finds | Misses |
|---|---|---|
| Static analysis tool | Known risky calls, quickly, in all code | Logic flaws, design flaws; gives false positives |
| Code inspection | Logic flaws, trapdoors, unclear code | Slow; depends on reviewers' skill |
| Testing | Failures on chosen inputs | Untested paths and inputs |
| Penetration testing | Real attack paths | Gives no proof that others do not exist |

### Operating-system and administrative controls
The OS can run closely examined code as **trusted software**, make programs treat each other with **mutual suspicion** (each checks the other's inputs), **confine** a program so it cannot leak data, and keep an **access log**. Administrative controls are standards of program development, audits of those standards, and **separation of duties**: the programmer who writes the payment module does not approve and install it.

::: misconception
**"flawfinder found nothing, so the program has no flaws."** Static tools look for known patterns. They cannot see a missing price check or a salami in correct-looking arithmetic. They are one layer among several.
:::

::: keyidea
Program security is built in by design, review, testing and tools, enforced at run time by the OS, and kept honest by administrative rules such as separation of duties.
:::

::: check
1. Which developmental control is most likely to find a deliberate trapdoor? Why?
2. Explain why `printf(input)` is risky but `printf("%s", input)` is not.
3. What is regression testing, and why is it needed after a security patch?
:::

## 3.6 Protection in general-purpose operating systems: protected objects and methods of protection
On a college server, a hundred students' programs run at once. None may read another's memory or delete the shared exam schedule. What does the OS protect, and how?

::: definition
A **protected object** is any resource the OS shares among users and must guard. Pfleeger lists memory; sharable I/O devices such as disks; serially reusable I/O devices such as printers; sharable programs and subprograms; networks; and sharable data.
:::

### Separation
The basis of protection is **separation**: keeping one user's objects apart from another's.

| Kind of separation | Meaning | Example |
|---|---|---|
| Physical | Processes use different physical objects | A separate printer for confidential payroll |
| Temporal | Processes with different needs run at different times | Exam processing runs only at night |
| Logical | The OS makes each process believe nothing else exists | Each process has its own address space |
| Cryptographic | Data is hidden so outsiders cannot understand it | An encrypted home folder (Unit 2) |

Strict separation is wasteful, so an OS also allows controlled **sharing**. Pfleeger lists levels of protection (Figure 3.8):

```mermaid
%% caption: Figure 3.8 — Levels of protection, from none to finest control
flowchart TB
  A[No protection] --> B[Isolation]
  B --> C[Share all or nothing]
  C --> D[Share via access limitation]
  D --> E[Share by capabilities]
  E --> F[Limit use of an object]
```

With **no protection**, sensitive work simply runs at separate times. **Isolation** shares nothing. **Share all or nothing** lets an owner make an object public or private. **Share via access limitation** checks every access against a list of who may use the object. **Share by capabilities** passes rights to processes as unforgeable tokens created at run time. **Limit use of an object** controls *how* it is used: view a document but not print it.

**Granularity** matters too: protecting a whole file is easier than protecting each field, but finer control shares more precisely (Unit 4 needs field-level control).

::: {.example title="Choosing a level of protection on campus"}
1. **Lab printer**: a serially reusable device. The OS uses temporal separation: one print job at a time, in a queue.
2. **Students' assignment folders**: share via access limitation: only the owner and the course teacher may read each folder.
3. **Final question paper on a shared PC**: cryptographic separation (an encrypted file) plus physical separation (stored offline until the exam).
:::

::: misconception
**"Separation means no sharing at all."** Complete isolation is only one level. Most of an OS's protection work is about *controlled* sharing: who may use an object, and how.
:::

::: keyidea
An OS protects memory, devices, programs, networks and data by separating users physically, in time, logically or cryptographically, and by controlling how much and how they share.
:::

::: check
1. Name the kind of separation used when a bank runs its interest calculation only after branches close.
2. What is the difference between "share via access limitation" and "limit use of an object"?
3. Why is finer granularity both more useful and more costly?
:::

## 3.7 Memory and address protection
If a student's buggy program writes to address 0, should it be able to overwrite the operating system? On a multi-user system the answer must be "never". Memory protection is done in hardware because it must check *every* memory reference, billions per second.

::: definition
**Memory protection** stops a program from reading or writing memory that belongs to the OS or to other users. The hardware compares each address a program uses against limits set by the OS and **traps** (stops the instruction and hands control to the OS) when the address is outside them.
:::

### Fence
The simplest method, from single-user systems, is a **fence**: an address that divides memory into the OS (below) and the user program (above). A **fixed fence** is built in; a **fence register** holds a fence address the OS can change. A fence protects the OS from the user, but not one user from another.

### Base and bounds registers
For many users, each program gets a **base register** (its lowest physical address) and a **bounds register** (its upper limit). Program addresses are *relative*: physical = base + program address, which must be below the bounds. Switching users means reloading the two registers.

```mermaid
%% caption: Figure 3.9 — Base and bounds check
flowchart LR
  A[Program address] --> ADD[Add base]
  ADD --> CMP{Below bounds?}
  CMP -- yes --> MEM[Access memory]
  CMP -- no --> TRAP[Trap to OS]
```

::: {.example title="Base and bounds"}
A program is loaded with base register 40,000 and bounds register 42,000 (Figure 3.9).

1. **Program address 1,500.** Physical = 40,000 + 1,500 = 41,500. It is below 42,000, so the access is allowed.
2. **Program address 2,300.** Physical = 40,000 + 2,300 = 42,300. It is not below 42,000, so the hardware traps: the program is trying to touch the next user's memory.
3. **Program address 0.** Physical = 40,000: the program's own first byte, not the OS. Relocation itself protects the OS.
:::

In a **tagged architecture**, every memory word carries tag bits (such as execute-only or read-only) checked on each access.

### Segmentation
**Segmentation** divides a program into logical pieces (code, data, stack), each with its own size and access rights. An address is a pair (segment, offset). The OS keeps a **segment table** with each segment's base, length and rights; the hardware checks that the offset is less than the length and that the operation is allowed.

| Segment | Name | Base | Length | Rights |
|---|---|---|---|---|
| 0 | CODE | 10,000 | 4,000 | Execute |
| 1 | DATA | 20,000 | 3,000 | Read, write |

Address (1, 2,500) becomes 20,000 + 2,500 = 22,500. Address (1, 3,200) traps, because offset 3,200 is not less than the length 3,000. A write to (0, 100) traps, because CODE may only be executed. Segments give per-piece protection and allow sharing one segment between users, but their sizes vary, which leaves gaps between variable-size segments that are hard to reuse, called **external fragmentation**.

### Paging
**Paging** divides the program into equal-sized **pages** and memory into **frames** of the same size. For page size $P$ and logical address $a$:

$$ p = \left\lfloor a / P \right\rfloor, \quad d = a \bmod P, \quad \text{physical} = f \times P + d $$

where $p$ is the page number, $d$ the offset inside the page (both in bytes), and $f$ the frame number the **page table** gives for page $p$. If page $p$ is not in the table, the hardware traps. Figure 3.10 shows the steps.

```mermaid
%% caption: Figure 3.10 — Paged address translation
flowchart LR
  L[Logical address] --> S[Split: page, offset]
  S --> PT{Page in table?}
  PT -- yes --> F[Frame x page size + offset]
  PT -- no --> T[Trap to OS]
```

```python
PAGE = 4096
page_table = {0: 2, 1: 7, 2: 5, 3: 9}              # page number -> frame number

def translate(logical):
    page, offset = divmod(logical, PAGE)
    if page not in page_table:
        return f"{logical}: page {page} not in table -> TRAP"
    return f"{logical}: page {page}, offset {offset} -> frame {page_table[page]} -> {page_table[page] * PAGE + offset}"

for a in [13000, 20000]:
    print(translate(a))
```

```text
13000: page 3, offset 712 -> frame 9 -> 37576
20000: page 4 not in table -> TRAP
```

::: {.example title="Translating a paged address"}
Page size 4,096 bytes; the page table maps pages 0, 1, 2, 3 to frames 2, 7, 5, 9.

1. **Split.** 13,000 ÷ 4,096 = 3 remainder 712, so page 3, offset 712.
2. **Look up.** Page 3 is in frame 9.
3. **Combine.** 9 × 4,096 + 712 = 36,864 + 712 = 37,576.
4. **A bad address.** 20,000 ÷ 4,096 = 4 remainder 3,616. Page 4 is not in the table, so the hardware traps. The program can never even *name* memory outside its pages.
:::

::: {.try title="Your turn: paging and segments"}
1. With the same page table, translate logical address 9,500. Start: 9,500 ÷ 4,096 = 2 remainder ...
2. With the segment table above, translate (0, 4,100), and (0, 3,999) for an execute.
:::

| Method | Protects | Strength | Weakness |
|---|---|---|---|
| Fence | OS from one user | Very simple | No protection between users |
| Base/bounds | OS and users from each other | Simple relocation | One region per register pair; no sharing of parts |
| Segmentation | Each logical piece, with its own rights | Meaningful rights per piece; sharing | Variable sizes: fragmentation, costly checks |
| Paging | Each page | Equal sizes: easy allocation; no fragmentation outside pages | Pages have no meaning, so rights per page are coarse |
| Paged segmentation | Both | Meaningful rights with easy allocation | More hardware and table lookups |

Modern processors put **read, write and execute bits** on each page; the non-executable stack of 3.2 is the execute bit turned off for stack pages.

::: misconception
**"The program address is the physical address."** With base/bounds, segmentation or paging, every address a program uses is translated. Two programs can both use "address 1,000" and touch different physical memory.
:::

::: keyidea
Hardware translates and checks every address (fence, base/bounds, segments, pages) and traps when a program reaches outside its own memory.
:::

::: check
1. Why must memory protection be done by hardware rather than by the OS checking each instruction?
2. A fence protects the OS. Why is it not enough for a multi-user system?
3. Compare segmentation and paging on fragmentation and on how meaningful their protection is.
:::

## 3.8 File protection mechanisms
Your teacher keeps `grades.csv` on the department server. She wants to edit it, the other teachers to read it, and students to have no access at all. How does the OS record and enforce these wishes?

::: definition
**File protection** controls which subjects (users or processes acting for them) may perform which operations (read, write, execute, delete, change rights) on each file. The **access control matrix** is the full table of rights: one row per subject, one column per object, each cell listing the rights.
:::

### From all-none to groups
Early **all-none protection** made a file public or private, perhaps with a password, so it could not be shared with only some users. **Group protection**, the Unix scheme, gives separate rights to the **owner**, one **group** and **others**. Its limit: a file has only one group.

Linux shows the rights as three triplets of `r` (read), `w` (write) and `x` (execute), written in octal (base 8) with r = 4, w = 2, x = 1:

```python
import stat

for mode in [0o640, 0o644, 0o4755]:
    # S_IFREG marks a regular file; filemode() prints it the way ls -l does
    print(oct(mode), stat.filemode(stat.S_IFREG | mode))
```

```text
0o640 -rw-r-----
0o644 -rw-r--r--
0o4755 -rwsr-xr-x
```

Mode 640 is 6 = 4 + 2 (rw-) for the owner, 4 (r--) for the group, 0 (---) for others. The leading 4 in 4755 is the **setuid bit** (the `s`): the program runs with its *owner's* rights. `/usr/bin/passwd` is setuid root so users can change their own password in a file only root may write. Pfleeger calls this **temporary acquired permission**; setuid programs must be written with great care (recall TOCTTOU).

::: {.example title="Who can do what to grades.csv?"}
`grades.csv` is owned by user `ram`, group `faculty`, mode 640.

1. **`ram` edits it.** Ram is the owner; the owner digit 6 = read + write: allowed.
2. **`sita`, a member of `faculty`, reads it.** Group digit 4 = read: allowed.
3. **`hari`, a student.** Not owner, not in `faculty`, so the others digit 0 applies: no access.
4. **The limit.** If the head of department, who is not in `faculty`, must also read the file, group protection cannot express it without adding her to the whole group. An ACL can.
:::

::: {.try title="Your turn: permission bits"}
1. A script `backup.sh` must be read, written and run by its owner, read and run by its group, and nothing for others. The owner digit is 4 + 2 + 1 = 7. Find the full octal mode.
2. Write mode 754 as an `rwx` string.
:::

### Access control lists and capabilities
The access control matrix is huge and mostly empty, so systems store it in pieces (Figure 3.11):

```mermaid
%% caption: Figure 3.11 — Storing the access control matrix by column or by row
flowchart LR
  M[Access control matrix] -- by column, per object --> ACL[Access control list]
  M -- by row, per subject --> CAP[Capability list]
```

| | grades.csv | timetable.pdf | marks_app |
|---|---|---|---|
| ram | own, read, write | read | execute |
| sita | read | read | execute |
| hari | none | read | none |

::: definition
An **access control list (ACL)** is stored with an object and lists each subject and its rights (a column of the matrix). A **capability** is an unforgeable token, held by a subject, that names an object and the rights to it (a cell of the matrix); a subject's **capability list** is its row.
:::

The ACL for `grades.csv` is "ram: own, read, write; sita: read". NTFS and Linux (`setfacl`, `getfacl`) use ACLs. The OS (or cryptography) must stop processes forging capabilities. In **procedure-oriented access control**, objects are reached only through trusted procedures that check each request.

| Criterion | ACL | Capability |
|---|---|---|
| Stored with | The object | The subject |
| Question answered quickly | Who can use this file? | What can this user use? |
| Revoking one user's access | Easy: edit one list | Hard: find every copy of the token |
| Delegating a right | Owner must edit the list | Pass the token (if allowed) |
| Example | NTFS ACLs, Linux `setfacl` | An open file descriptor (a handle) passed between processes; a Kerberos ticket (3.9) |

::: misconception
**"Unix permission bits and ACLs are unrelated."** The nine permission bits are a small, fixed ACL with exactly three entries (owner, group, others). A full ACL simply allows any number of entries.
:::

::: keyidea
File rights form an access control matrix, stored by column as ACLs (who may use this object) or by row as capabilities (what this subject may use).
:::

::: check
1. Explain why `/usr/bin/passwd` needs the setuid bit.
2. Which is easier to revoke, an ACL entry or a capability? Why?
3. Write the capability list of `sita` from the matrix above.
:::

## 3.9 User authentication
Every protection in 3.6 to 3.8 depends on one thing: the OS must know *who* is asking. If an attacker logs in as the teacher, the permission bits work perfectly, for the attacker.

::: definition
**Authentication** is proving that a user is who they claim to be. It is based on **something the user knows** (a password, PIN), **something the user has** (a card, token, phone) or **something the user is** (a biometric: fingerprint, face, voice). Using two or more different kinds together is **multi-factor authentication**.
:::

### Passwords and attacks on them
Pfleeger lists the attacks: trying every password (**exhaustive** or **brute-force** search); trying **probable** passwords and passwords **likely for this user** (family names, birthdays); a **dictionary attack** with word lists; finding an unprotected **password list**; and **asking the user** (phishing, Unit 1). An **online** attack guesses through the login screen and is slowed by lockout; an **offline** attack runs on a stolen hash file as fast as the attacker's hardware allows.

### Storing passwords: salted, slow hashes
Systems store a hash of each password (Unit 2). A **salt** is a random value stored with each user's hash and mixed into it, so equal passwords get different hashes and one precomputed table cannot crack everyone. A **slow hash** (PBKDF2, bcrypt, scrypt, Argon2) repeats the work so each guess costs more.

```python
import hashlib, hmac

def store(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000).hex()[:16]

ram  = store("dashain2081", b"ram-salt-7f3a")     # real systems use os.urandom(16)
sita = store("dashain2081", b"sita-salt-91c2")    # same password, different salt
print("Ram :", ram)
print("Sita:", sita)
print("login ok:", hmac.compare_digest(store("dashain2081", b"ram-salt-7f3a"), ram))
```

```text
Ram : deabd5def3de4aeb
Sita: 7c5657301c8e56ef
login ok: True
```

### How long does guessing take?
If a password has $L$ characters, each chosen at random from an alphabet of $C$ characters:

$$ N = C^{L}, \quad H = L \log_2 C, \quad T_{worst} = N / R, \quad T_{avg} = N / (2R) $$

where $N$ is the number of possible passwords, $H$ the **entropy** in bits (each bit doubles the attacker's work), $R$ the attacker's guessing rate in guesses per second, and $T$ the time in seconds to try all ($T_{worst}$) or, on average, half ($T_{avg}$) of them. The common alphabets are 26 lowercase letters, 62 letters and digits, and 95 printable keyboard characters. These formulas hold only for *randomly chosen* passwords; human-chosen ones fall to dictionaries far sooner.

```python
import math

RATE = 1e10                     # guesses per second (offline attack, fast hash)
policies = [("8 lowercase", 26, 8), ("8 mixed+digits", 62, 8), ("12 all printable", 95, 12)]

for name, C, L in policies:
    N = C ** L
    H = L * math.log2(C)
    worst = N / RATE            # seconds
    print(f"{name:17} N={N:.3e}  H={H:5.1f} bits  worst={worst:.3e} s")
```

```text
8 lowercase       N=2.088e+11  H= 37.6 bits  worst=2.088e+01 s
8 mixed+digits    N=2.183e+14  H= 47.6 bits  worst=2.183e+04 s
12 all printable  N=5.404e+23  H= 78.8 bits  worst=5.404e+13 s
```

::: {.example title="Comparing three password policies"}
An attacker has stolen a file of fast, unsalted hashes and tests $10^{10}$ guesses per second (a teaching figure of the right size for graphics cards).

1. **8 lowercase letters.** $N = 26^8 = 2.088 \times 10^{11}$, $H = 37.6$ bits. Worst case 20.9 seconds; on average 10.4 seconds.
2. **8 letters (upper and lower) and digits.** $N = 62^8 = 2.183 \times 10^{14}$, $H = 47.6$ bits. Worst case 21,834 seconds, about 6.1 hours.
3. **12 printable characters.** $N = 95^{12} = 5.404 \times 10^{23}$, $H = 78.8$ bits. Worst case $5.404 \times 10^{13}$ seconds, about 1.7 million years.
4. **Online instead.** A 6-digit PIN has only $10^6$ values, but with lockout allowing 480 guesses a day, trying all takes 2,083 days, about 5.7 years. Lockout and slow hashes change $R$; length changes $N$.
:::

::: {.try title="Your turn: a passphrase"}
A passphrase is made of words chosen at random from a list of 7,776 words (the Diceware list). For 4 words: $N = 7776^4 = 3.656 \times 10^{15}$, $H = 51.7$ bits, worst case $3.656 \times 10^{5}$ seconds (about 4.2 days) at $10^{10}$ guesses per second.

1. Find $N$, $H$ and the worst-case time for **5** words at the same rate.
2. Express the time in years (1 year = 31,557,600 seconds).
:::

::: {.interactive file="password-guessing.html"}
Choose lowercase only and length 8, and predict the worst-case time at $10^{10}$ guesses per second before you look. Then predict what happens when you add uppercase and digits, and when you add 4 more lowercase characters instead. Which change helps more?
:::

### Biometrics
A biometric reader does not give a yes/no answer. It gives a **match score**; the system accepts if the score is at or above a **threshold**.

::: definition
The **false acceptance rate (FAR)** is the fraction of impostor attempts that are wrongly accepted. The **false rejection rate (FRR)** is the fraction of genuine attempts that are wrongly rejected. Raising the threshold lowers FAR and raises FRR; the **equal error rate (EER)** is where they are equal.
:::

::: {.example title="Choosing a fingerprint threshold"}
A hostel tests its fingerprint door with 10 genuine attempts, scoring 92, 88, 75, 81, 58, 95, 69, 85, 90, 63, and 10 impostor attempts, scoring 12, 35, 61, 28, 44, 52, 19, 70, 31, 40. A score at or above the threshold opens the door.

1. **Threshold 60.** Genuine scores below 60: one (58), so FRR = 1/10 = 10%. Impostor scores at or above 60: two (61, 70), so FAR = 2/10 = 20%.
2. **Threshold 72.** Genuine below 72: three (58, 69, 63), so FRR = 30%. Impostors at or above 72: none, so FAR = 0%.
3. **Choose.** For a hostel door, letting in a stranger is worse than making a resident try again, so 72 is the better choice.
:::

| Factor | Strength | Weakness |
|---|---|---|
| Something you know (password) | Cheap, easy to change | Guessed, phished, reused, forgotten |
| Something you have (token, phone) | Stealing it needs physical access | Lost, stolen, SIM-swapped (an attacker gets your number moved to their SIM) |
| Something you are (biometric) | Always with you, hard to share | Cannot be changed if copied; FAR and FRR; privacy |

### Tokens and one-time passwords
A **token** generates a **one-time password (OTP)**, useless after one use. **Time-based OTP (TOTP)**, used by authenticator apps, is an HMAC (keyed hash, Unit 2) of the current 30-second window under a secret shared by phone and server. The code reproduces RFC 6238's published test value (94287082 at time 59 seconds).

```python
import hashlib, hmac, struct

def totp(secret, unix_time, digits=8, step=30):
    counter = unix_time // step                        # the 30-second window number
    mac = hmac.new(secret, struct.pack(">Q", counter), hashlib.sha1).digest()
    start = mac[-1] & 0x0F                             # "dynamic truncation" (RFC 4226)
    code = int.from_bytes(mac[start:start + 4], "big") & 0x7FFFFFFF
    return str(code % 10 ** digits).zfill(digits)

key = b"12345678901234567890"                          # RFC 6238 test key
print(totp(key, 59), totp(key, 59, digits=6), totp(key, 89, digits=6))
```

```text
94287082 287082 359152
```

A stolen code expires within seconds, and the secret never crosses the network.

### Kerberos (Lab 4)
**Kerberos**, developed at MIT, authenticates users on a network without sending passwords across it. A trusted **Key Distribution Center (KDC)** has two parts: the **Authentication Server (AS)** and the **Ticket-Granting Server (TGS)**. A **ticket** is a message, encrypted with a server's secret key, that says "this user may use this server until this time" and carries a fresh session key (Figure 3.12).

```mermaid
%% caption: Figure 3.12 — Kerberos: tickets instead of passwords
sequenceDiagram
  participant U as User's PC
  participant AS as Authentication Server
  participant TGS as Ticket-Granting Server
  participant S as File server
  U->>AS: I am ram
  AS-->>U: TGT (sealed for TGS) + session key (sealed with ram's key)
  U->>TGS: TGT + authenticator: want file server
  TGS-->>U: Service ticket for file server
  U->>S: Service ticket + authenticator
  S-->>U: Access granted
```

The AS's reply is encrypted with a key derived from Ram's password, so only the real Ram can open it; the password never travels. The **ticket-granting ticket (TGT)** lets Ram get further tickets all day without retyping it (single sign-on). Each request carries an **authenticator** with a timestamp, so a copied ticket cannot be replayed later; hence Kerberos needs synchronized clocks.

::: misconception
**"Longer passwords with symbols are always strong."** The entropy formula assumes random choice. `Kathmandu@2081` has 14 characters but follows a common pattern (place, symbol, year) that dictionary tools try early. Length helps only when the characters are unpredictable.
:::

::: keyidea
Authenticate with factors of different kinds, store passwords as salted slow hashes, and measure password strength by the attacker's work: $N = C^L$ guesses at rate $R$.
:::

::: check
1. Explain how a salt defeats a precomputed table of hashes, but does not slow down guessing one user's password.
2. A face-recognition system has FAR 1% and FRR 15%. Should the bank raise or lower its threshold if customers complain? What is the cost?
3. Why does Kerberos include a timestamp in each authenticator?
:::

## 3.10 Designing trusted OS: security policies
Before you can build an OS that "keeps data safe", you must say exactly what "safe" means. An army and a bank mean different things.

::: definition
A **security policy** is a statement of the security a system is expected to provide: which subjects may access which objects, in which ways. A **trusted system** is one that we have convincing evidence meets its security policy. **Mandatory access control (MAC)** is enforced by the system according to central rules, which owners cannot change; **discretionary access control (DAC)** lets the owner of an object decide who may use it.
:::

### Military security policy
Information is ranked: **unclassified < restricted < confidential < secret < top secret**. It may also belong to **compartments** (subjects such as "Nuclear" or "Crypto") to enforce **need-to-know**. The pair (rank, compartments) is the information's **classification**; a person's pair is their **clearance**. A subject may read an object only if the clearance **dominates** the classification: a rank at least as high *and* every compartment of the object.

### Commercial security policies
Businesses care less about secrecy levels and more about **integrity** (correct accounts) and **conflicts of interest**.

**Clark-Wilson** (1987) enforces integrity through **well-formed transactions**. Data that must stay correct are **constrained data items (CDIs)**; unchecked input is **unconstrained data items (UDIs)**. Only certified **transformation procedures (TPs)** may change CDIs; **integrity verification procedures (IVPs)** confirm CDIs are valid. Access is given as **triples** (user, TP, CDIs), and different people certify, run and audit TPs.

**Separation of duty** in general requires that critical tasks need two or more people: one person raises a purchase order, another approves it, a third pays it.

**Chinese Wall** (Brewer and Nash, 1989) prevents conflicts of interest in consulting firms. Each company's data is a **company dataset**; competing companies form a **conflict-of-interest class**. A person may read any company until they have read one in a class; then its competitors are walled off (Figure 3.13). The rule depends on access history.

```mermaid
%% caption: Figure 3.13 — Chinese Wall conflict-of-interest classes
flowchart TB
  subgraph BK[Banks]
    direction LR
    B1[Himal Bank] ~~~ B2[Sagar Bank]
  end
  subgraph TL[Telecoms]
    direction LR
    T1[Everest Telecom] ~~~ T2[Gandaki Mobile]
  end
  BK ~~~ TL
```

::: {.example title="A consultant behind the Chinese Wall"}
An auditor at a Kathmandu firm has read nothing yet. The firm's clients (fictional) are Himal Bank and Sagar Bank (class: banks) and Everest Telecom and Gandaki Mobile (class: telecoms).

1. **Read Himal Bank.** Nothing read in the bank class: allowed.
2. **Read Everest Telecom.** Different class, nothing read there: allowed.
3. **Read Sagar Bank.** She has read Himal Bank, a competitor in the same class: **denied**.
4. **Read Himal Bank again.** Same company she already chose: allowed.
5. **Write a report into Everest Telecom's dataset.** Denied: Brewer-Nash allows a write only if she has read no unsanitized (not made public-safe) data of *another* company, and she has read Himal Bank.
:::

::: {.try title="Your turn: a second consultant"}
A new consultant reads Gandaki Mobile, then asks for Everest Telecom, then Sagar Bank, then Himal Bank. Decide each request. Start: Gandaki Mobile is the first read in the telecom class, so it is allowed.
:::

| Policy | Main goal | Who decides | Example setting |
|---|---|---|---|
| Military | Confidentiality, need-to-know | Central authority (MAC) | Army, intelligence |
| Clark-Wilson | Integrity via well-formed transactions | Certifiers of TPs | Banking, accounting |
| Separation of duty | Integrity; prevent single-person fraud | Organization's rules | Purchase and payment |
| Chinese Wall | No conflict of interest | Rule using access history | Audit and consulting firms |

::: misconception
**"A security policy is the password rules document."** In trusted-OS design, a policy is a precise statement of allowed accesses that the system must enforce, ideally precise enough to model mathematically (3.11).
:::

::: keyidea
A trusted OS starts from an exact security policy: military policies protect secrecy by rank and need-to-know; commercial policies protect integrity (Clark-Wilson, separation of duty) and avoid conflicts of interest (Chinese Wall).
:::

::: check
1. A clerk with clearance (Secret, {Crypto}) asks to read a document classified (Confidential, {Nuclear}). Allowed? Why?
2. In Clark-Wilson, why may a user not edit a CDI directly with a text editor?
3. Explain why Chinese Wall decisions depend on history but military decisions do not.
:::

## 3.11 Models of security
A policy written in English can be ambiguous. A **model** states the policy mathematically, so designers can prove that a system following the rules never reaches an insecure state.

::: definition
A **security model** is a formal (mathematical) description of a security policy. A **lattice** is a set with a partial order in which every two elements have a least upper bound and a greatest lower bound; the "dominates" relation on (rank, compartments) labels forms a lattice. **Multilevel security** means one system holds data at several levels and must keep them apart.
:::

### The lattice of labels
Label $a$ dominates label $b$ (written $a \geq b$) when $a$'s rank is at least $b$'s rank and $a$'s compartments include all of $b$'s. Some pairs are **incomparable**: (Secret, {Nuclear}) and (Secret, {Crypto}) neither dominates the other. That is why it is a *partial* order and a lattice, not a simple list (Figure 3.14).

```mermaid
%% caption: Figure 3.14 — Part of a lattice of labels
flowchart BT
  L[Secret, none] --> N[Secret, Nuclear]
  L --> C[Secret, Crypto]
  N --> NC[Secret, Nuclear and Crypto]
  C --> NC
```

### Bell-LaPadula: confidentiality
::: definition
The **Bell-LaPadula (BLP) model** (1973) protects confidentiality with two rules. The **simple security property**: a subject may read an object only if the subject's label dominates the object's ("no read up"). The **\*-property** (star property): a subject may write an object only if the object's label dominates the subject's ("no write down").
:::

The \*-property stops a Trojan horse running with a Secret user's rights from copying Secret data into an Unclassified file. Information can flow only upward.

### Biba: integrity
::: definition
The **Biba model** (1977) is the mirror image for integrity. The **simple integrity property**: a subject may read an object only if the object's integrity label dominates the subject's ("no read down"). The **\*-integrity property**: a subject may write an object only if the subject's label dominates the object's ("no write up").
:::

Pfleeger states the same two rules with the write rule first and calls it the simple integrity property; in an exam, give the rule (no read down, no write up) as well as its name.

Low-integrity data (an email from outside) must not flow into high-integrity data (the system files). The code checks both models; for Biba, read the same labels as integrity levels.

```python
LEVELS = ["Unclassified", "Restricted", "Confidential", "Secret", "Top Secret"]

def dominates(a, b):
    """(level, compartments) a dominates b: level at least as high, and a superset of compartments."""
    return LEVELS.index(a[0]) >= LEVELS.index(b[0]) and set(a[1]) >= set(b[1])

def blp(subject, obj, op):      # Bell-LaPadula: confidentiality
    return dominates(subject, obj) if op == "read" else dominates(obj, subject)

def biba(subject, obj, op):     # Biba: integrity (same labels read as integrity levels)
    return dominates(obj, subject) if op == "read" else dominates(subject, obj)

major = ("Secret", {"Nuclear"})
for obj, op in [(("Confidential", set()), "read"), (("Top Secret", {"Nuclear"}), "read"),
                (("Confidential", set()), "write"), (("Secret", {"Crypto"}), "read")]:
    print(f"{op:5} {obj[0]:12} {sorted(obj[1])!s:12} BLP: {blp(major, obj, op)!s:5}  Biba: {biba(major, obj, op)}")
```

```text
read  Confidential []           BLP: True   Biba: False
read  Top Secret   ['Nuclear']  BLP: False  Biba: True
write Confidential []           BLP: False  Biba: True
read  Secret       ['Crypto']   BLP: False  Biba: False
```

::: {.example title="A major with label (Secret, {Nuclear})"}
1. **Read (Confidential, {}).** The major dominates it: BLP allows (reading down). Biba forbids (reading lower-integrity data).
2. **Read (Top Secret, {Nuclear}).** Top Secret is higher: BLP forbids (no read up). Biba allows.
3. **Write (Confidential, {}).** Writing down could leak secrets: BLP forbids. Biba allows (writing to lower integrity is safe for integrity).
4. **Read (Secret, {Crypto}).** The labels are incomparable: the major lacks Crypto, and the object lacks Nuclear. Both models forbid.
5. **Observe.** BLP and Biba give opposite answers whenever the labels are comparable and different. A system that needs both secrecy and integrity must use two separate labels per object.
:::

::: {.try title="Your turn: Bell-LaPadula decisions"}
A clerk has label (Confidential, {Crypto}). Decide BLP and Biba for: (a) read (Unclassified, {}); (b) write (Secret, {Crypto}); (c) write (Confidential, {}). Start: (a) the clerk dominates (Unclassified, {}), so BLP allows reading.
:::

::: {.interactive file="security-models.html"}
Set the subject to (Secret, {Nuclear}) and the object to (Confidential, {}). Predict the BLP and Biba answers for read and for write before you look. Then remove Nuclear from the subject and add Crypto to the object, and predict again.
:::

### Other models
The **Graham-Denning** model defines basic operations on an access control matrix (create and delete subjects and objects; grant, transfer and delete rights). **Harrison-Ruzzo-Ullman (HRU)** proved that, in general, it is *undecidable* whether a right can ever leak to a given subject: no algorithm answers this for every system. **Take-grant** systems restrict the operations so the question becomes decidable. Lesson: keep protection systems simple enough to analyze.

| Model | Protects | Read rule | Write rule |
|---|---|---|---|
| Bell-LaPadula | Confidentiality | No read up | No write down |
| Biba | Integrity | No read down | No write up |
| Lattice | Either, by information flow | Flow only up the lattice | Flow only up the lattice |

::: misconception
**"BLP lets a high user write to a low file, because higher users are more trusted."** The \*-property forbids it. The model distrusts the *programs* a user runs: a Trojan in a Secret session could hide data in a "harmless" low file.
:::

::: keyidea
Bell-LaPadula keeps secrets from flowing down (no read up, no write down); Biba keeps bad data from flowing up (no read down, no write up); both rest on the lattice "dominates" relation.
:::

::: check
1. Explain why the \*-property is needed in addition to the simple security property.
2. Give one pair of incomparable labels and say what BLP allows between them.
3. What does the HRU result mean for someone designing a protection system?
:::

## 3.12 Trusted OS design
A policy and a model say what to enforce. Now the OS must enforce it on every access, and be small and clean enough that we can believe it does.

::: definition
A **reference monitor** is the part of an OS that checks every access by a subject to an object against the policy. It must be **tamperproof** (it cannot be changed or bypassed), **always invoked** (no access avoids it) and **small enough to be analyzed and tested** completely. The **trusted computing base (TCB)** is everything in the system (hardware, firmware, software) that enforces the security policy; if any part of it fails, security fails.
:::

### Design principles
Saltzer and Schroeder (1975) gave principles that Pfleeger lists for trusted OS design:

| Principle | Meaning | Example |
|---|---|---|
| Least privilege | Each user and program gets the fewest rights needed | A web server runs as `www-data`, not root |
| Economy of mechanism | Keep the protection design small and simple | A short kernel that can be reviewed |
| Open design | Security must not depend on keeping the design secret | Published algorithms (Unit 2) |
| Complete mediation | Check every access, every time | No cached "already allowed" for changed rights |
| Permission-based (fail-safe defaults) | Default is no access; grant explicitly | New files private by default |
| Separation of privilege | Require two conditions (two keys) | Two-factor login; two officers approve |
| Least common mechanism | Minimize shared objects between users | Fewer covert channels (3.4) |
| Ease of use | If protection is hard, users avoid it | Clear permission dialogs |

### Security features of a trusted OS
A trusted OS adds: identification and authentication (3.9); **mandatory** and **discretionary access control**; **object reuse protection** (memory and disk are cleared before a new user gets them); **complete mediation**; a **trusted path** (a way to talk to the OS that no program can fake, such as Windows' Ctrl+Alt+Del login); **audit** (a protected log); and **intrusion detection**.

### The security kernel and its layers
A **security kernel** puts all security functions in one small part of the OS, below everything else; the reference monitor is its core (Figure 3.15). Being small, it can be reviewed and even formally verified (3.13). **Rings** (layers) give inner code more privilege; outer rings call inner ones only through controlled gates. On x86 the kernel runs in ring 0, applications in ring 3.

**Virtualization** gives each user a virtual machine or virtual memory, so the OS can separate users completely; the hypervisor that runs the virtual machines is then part of the TCB.

```mermaid
%% caption: Figure 3.15 — The reference monitor in the TCB
flowchart LR
  S[Subject: process] --> RM{Reference monitor}
  P[(Policy database)] --> RM
  RM -- allowed --> O[Object: file, memory]
  RM -- denied --> X[Refused]
  RM --> A[(Audit log)]
```

::: {.example title="Applying least privilege to the college web server"}
1. **Start.** The results website runs as root, so a buffer overflow in it (3.2) gives the attacker the whole server.
2. **Least privilege.** Run it as `www-data`, which can read the pages and write only its log folder.
3. **Fail-safe default.** Its database account may `SELECT` results but not `UPDATE` them.
4. **Complete mediation.** Each request is checked on the server against the logged-in student's roll number, never trusted from the URL.
5. **Result.** The same overflow now gives only `www-data`'s rights. The TCB (kernel, login service) is untouched.
:::

::: misconception
**"Trusted means the system is secure."** "Trusted" means we have *evidence* that it enforces its policy, and that we depend on it. The TCB is exactly the part whose failure breaks security, so a good design keeps it as small as possible.
:::

::: keyidea
A trusted OS enforces its policy through a reference monitor that is tamperproof, always invoked and small enough to verify, inside a minimal TCB built on least privilege and the other Saltzer-Schroeder principles.
:::

::: check
1. State the three properties of a reference monitor and say what goes wrong if each is missing.
2. Why should the TCB be as small as possible?
3. Explain the trusted path with the Windows login example.
:::

## 3.13 Assurance in trusted OS
A vendor says its OS is "military-grade secure". How can a bank, which cannot read the source code, decide whether to believe it?

::: definition
**Assurance** is the justified confidence that a system meets its security requirements. It comes from **testing**, **formal verification**, **validation** and independent **evaluation** against published criteria.
:::

### Typical flaws found
Pfleeger lists the flaws assurance work keeps finding: **user interface** problems, **ambiguity in the access policy**, **incomplete mediation** (a check skipped on one path) and **generality** (flexible features that open holes, such as letting users install device drivers).

### Methods of assurance
- **Testing** shows the system works on the cases tried; it cannot cover every case, and test code may change behavior.
- **Penetration testing** (tiger teams): experts try to break in. It finds real flaws but cannot prove there are no more.
- **Formal verification** proves mathematically, step by step, that code meets its specification. It is so costly that it is done only on small kernels; the seL4 microkernel (a very small OS kernel) was verified in 2009.
- **Validation** traces each requirement to code (**requirements checking**) and uses **design and code reviews** and **system testing**.

### Evaluation criteria
**TCSEC** (Trusted Computer System Evaluation Criteria), the US Department of Defense's "Orange Book" (1983, revised 1985), rates systems in divisions D, C, B and A:

| Class | Name | Key requirement |
|---|---|---|
| D | Minimal protection | Failed a higher evaluation |
| C1 | Discretionary security | DAC; users and data separated |
| C2 | Controlled access | Individual accountability, audit, object reuse |
| B1 | Labeled security | Labels and mandatory access control (BLP) |
| B2 | Structured protection | Formal model; covert storage channel analysis; trusted path |
| B3 | Security domains | Reference monitor small enough to analyze; covert timing channels |
| A1 | Verified design | Formal design verification |

Europe's **ITSEC** (1991) separated *functionality* from *assurance* (levels E0 to E6). Both were replaced by the international **Common Criteria** (CC, ISO/IEC 15408). A **Protection Profile (PP)** states the needs for a type of product; a vendor's **Security Target (ST)** states what its product, the **Target of Evaluation (TOE)**, claims; accredited labs evaluate the TOE to an **Evaluation Assurance Level (EAL)** (Figure 3.16).

```mermaid
%% caption: Figure 3.16 — Common Criteria evaluation
flowchart LR
  PP[Protection Profile: user needs] --> ST[Security Target: vendor claims]
  ST --> LAB[Accredited lab tests TOE]
  LAB --> EAL[Certificate with EAL]
```

| EAL | Meaning |
|---|---|
| EAL1 | Functionally tested |
| EAL2 | Structurally tested |
| EAL3 | Methodically tested and checked |
| EAL4 | Methodically designed, tested and reviewed |
| EAL5 | Semiformally designed and tested |
| EAL6 | Semiformally verified design and tested |
| EAL7 | Formally verified design and tested |

::: {.example title="Reading an evaluation result"}
A bank compares two OS products for its payment servers.

1. **Product A**: "EAL4+ against the General Purpose OS Protection Profile". The "+" means extra assurance components; the PP says which threats were considered.
2. **Product B**: "EAL6, vendor's own Security Target, no PP". Higher assurance, but perhaps of a *small* set of claims.
3. **Decision.** First check that the claims match the bank's threats, then compare EALs.
:::

::: misconception
**"A higher EAL means a more secure product."** An EAL measures the depth of evaluation of the claimed features. An EAL7 device with few claims can be less useful than an EAL4 OS whose profile covers your threats.
:::

::: keyidea
Assurance comes from testing, penetration testing, formal verification and validation, and is certified by independent evaluation: TCSEC classes D to A1, and today Common Criteria EAL1 to EAL7 against protection profiles.
:::

::: check
1. Why is formal verification usually applied only to a small kernel?
2. What does a TCSEC B1 system have that a C2 system lacks?
3. Explain the roles of the Protection Profile and the Security Target.
:::

## 3.14 Implementation examples
Three systems show this unit's policies, models and reference monitors in real code.

::: definition
**Security-Enhanced Linux (SELinux)** adds mandatory access control to Linux through **type enforcement**: every process and file gets a **security context** (user:role:type:level), and a central policy lists which process types may access which file types. **Windows** combines DAC (ACLs on objects) with a Biba-like **Mandatory Integrity Control**.
:::

### Multics and the security kernel
**Multics** (from 1965, MIT, Bell Labs and General Electric) introduced protection rings, segments with per-segment rights, and file ACLs; Unix grew from it. It was evaluated at TCSEC class B2 in 1985 [verify].

### SELinux
SELinux was developed by the US National Security Agency and released in 2000; it became part of the main Linux kernel through the Linux Security Modules framework (hooks in the kernel where security checks plug in) [verify]. Red Hat Enterprise Linux and Fedora run it in enforcing mode by default. A typical session on such a system looks like this (not run here) [verify]:

```text
$ getenforce
Enforcing
$ ls -Z /var/www/html/index.html
unconfined_u:object_r:httpd_sys_content_t:s0 /var/www/html/index.html
$ ps -eZ | grep httpd
system_u:system_r:httpd_t:s0     1234 ?        00:00:01 httpd
```

The policy has rules such as "type `httpd_t` may read files of type `httpd_sys_content_t`". After a buffer overflow (3.2) the web server is still `httpd_t`, so it cannot read `/etc/shadow` (type `shadow_t`), even running as a powerful user. The kernel hooks that check each access form a reference monitor (3.12); the `s0` level field supports BLP policies.

### Windows
Each Windows process carries an **access token** with the user's **security identifier (SID)**, group SIDs and privileges. Each object has a **security descriptor** with a **DACL** (discretionary ACL: who may do what) and a **SACL** (system ACL: what to audit). The kernel's **Security Reference Monitor** compares the two on every open (Figure 3.17). Since Windows Vista, **Mandatory Integrity Control** gives processes and objects a level (Low, Medium, High, System), and a lower process cannot write a higher object: Biba's no write up. A sandboxed browser tab runs at Low, so malware in it cannot change your Medium documents. **User Account Control (UAC)** keeps administrators at Medium until they approve a task: least privilege.

```mermaid
%% caption: Figure 3.17 — A Windows access check
flowchart LR
  T[Access token: SIDs, integrity] --> SRM{Security Reference Monitor}
  D[Security descriptor: DACL, SACL, label] --> SRM
  SRM -- integrity and DACL allow --> OK[Handle granted]
  SRM -- denied --> NO[Access denied]
  SRM --> LOG[(Audit per SACL)]
```

::: {.example title="Mapping the unit onto SELinux and Windows"}
1. **Policy (3.10).** SELinux: a central MAC policy file. Windows: owners set DACLs (DAC) plus a fixed integrity rule (MAC).
2. **Model (3.11).** SELinux type enforcement is a matrix of types; its MLS option implements BLP. Windows integrity levels implement Biba's no write up.
3. **Reference monitor (3.12).** SELinux's checks in the Linux Security Modules hooks; Windows' Security Reference Monitor.
4. **Authentication (3.9).** Linux: PAM (pluggable authentication modules) and salted hashes in `/etc/shadow`; Windows domain: Kerberos.
:::

| Feature | Multics | SELinux | Windows |
|---|---|---|---|
| Access control | ACLs, rings | DAC + MAC type enforcement | DAC (ACLs) + integrity levels |
| Model followed | Rings, segments | Type enforcement; optional BLP | Biba-like no write up |
| Reference monitor | Ring 0 supervisor | LSM hooks in kernel | Security Reference Monitor |
| Typical use today | Historical | Servers, Android | Desktops, Active Directory |

::: misconception
**"If the web server runs as root, SELinux cannot help."** Type enforcement is mandatory: even root processes are limited by their type. That is exactly the difference between MAC and DAC.
:::

::: keyidea
Real systems apply the theory: SELinux enforces type-based MAC through kernel hooks, Windows checks access tokens against DACLs and integrity levels in its Security Reference Monitor, and both trace back to Multics.
:::

::: check
1. How does SELinux limit the damage of a buffer overflow in a web server?
2. Which model does Windows Mandatory Integrity Control follow? Give the rule.
3. Name the reference monitor in Windows and in SELinux.
:::

## Connections
Unit 1 gave the vocabulary: every flaw in 3.2 to 3.4 is a vulnerability, and every control in 3.5 to 3.14 reduces one. Unit 2 supplied the tools: hashes for stored passwords, HMAC for one-time passwords, symmetric keys for Kerberos tickets.

Unit 4 applies these ideas to databases: field-level access control, integrity through well-formed updates, inference (a covert channel through queries) and multilevel databases that apply Bell-LaPadula to rows and fields. Unit 5 moves the questions onto the network.

## Summary
- A secure program does what it should and nothing more; a human error creates a fault, which causes a failure when executed.
- Buffer overflows, incomplete mediation and TOCTTOU are nonmalicious errors that attackers exploit; bounds checks, server-side validation and atomic check-and-use prevent them.
- Viruses need a host; worms spread themselves; Trojans hide harm in useful programs; rootkits hide malware; botnets obey one controller.
- Trapdoors, salami attacks and covert channels hide inside normal behavior; reviews, audits and configuration control find them.
- Program controls are developmental (design, reviews, testing, static analysis such as flawfinder), operating-system and administrative (standards, separation of duties).
- The OS separates users physically, in time, logically and cryptographically; hardware (fence, base/bounds, segments, pages) traps any address outside a program's memory.
- File rights form an access control matrix stored as ACLs (per object) or capabilities (per subject); Unix permission bits are a three-entry ACL.
- Authentication uses what you know, have and are; password strength is $N = C^L$ guesses, stored passwords need salted slow hashes, and biometrics trade FAR against FRR.
- Policies (military, Clark-Wilson, Chinese Wall) are formalized by models: Bell-LaPadula (no read up, no write down) and Biba (no read down, no write up) on a lattice of labels.
- A trusted OS has a tamperproof, always-invoked, verifiable reference monitor inside a minimal TCB; assurance comes from testing, verification and evaluation (TCSEC, Common Criteria EALs).

## Key terms
| Term | Meaning |
|---|---|
| Buffer overflow | Writing more data into a buffer than it holds, overwriting nearby memory |
| Incomplete mediation | Acting on data or requests that were not fully checked |
| TOCTTOU | A race where an object changes between the access check and its use |
| Virus | Code that attaches to a host and copies itself when the host runs |
| Worm | A standalone program that spreads itself across a network |
| Trojan horse | A useful-looking program with a hidden harmful action |
| Rootkit | Malware that hides itself and others by changing what the OS reports |
| Salami attack | Many tiny thefts that add up to a large gain |
| Covert channel | Leaking data through a mechanism not meant for communication |
| Access control list | Per-object list of subjects and their rights |
| Capability | Unforgeable token giving a subject rights to an object |
| FAR / FRR | Fractions of impostors accepted / genuine users rejected |
| Bell-LaPadula | Confidentiality model: no read up, no write down |
| Biba | Integrity model: no read down, no write up |
| Reference monitor | Tamperproof, always-invoked, verifiable access checker |
| Trusted computing base | All parts of a system that enforce its security policy |

## Practice questions

### Short answer
**Q1.** Define buffer overflow and state why it is a security problem. *[2 marks · Remember]*

**Q2.** Distinguish a virus from a worm. *[2 marks · Understand]*

**Q3.** What is a salami attack? Why is it hard to detect? *[2 marks · Remember]*

**Q4.** A 6-digit PIN system has no lockout, and an attacker makes 1,000 guesses per second. What is the worst-case time to find the PIN? *[2 marks · Apply]*

**Q5.** State the simple security property and the \*-property of the Bell-LaPadula model. *[2 marks · Remember]*

**Q6.** List the three required properties of a reference monitor. *[2 marks · Remember]*

**Q7.** Write the Linux mode 754 as an `rwx` string and say who may run the file. *[2 marks · Apply]*

### Medium answer
**Q8.** Explain incomplete mediation and time-of-check to time-of-use errors with one example each, and give a control for each. *[5 marks · Understand]*

**Q9.** Using an access control matrix for three users and three files, explain access control lists and capabilities, and compare them on revocation and delegation. *[5 marks · Analyze]*

**Q10.** A system uses pages of 2,048 bytes and the page table {0 → 6, 1 → 3, 2 → 11}. Translate the logical addresses 3,000, 5,000 and 7,000, showing your working. *[5 marks · Apply]*

**Q11.** A website stores passwords as unsalted fast hashes. Its policy is 8 characters of letters (upper and lower) and digits. Explain how an attacker who steals the hash file proceeds, estimate the worst-case guessing time at $10^{10}$ guesses per second, and recommend changes using salts and slow hashes. *[5 marks · Apply]* *(links Unit 2)*

**Q12.** A consulting firm in Kathmandu audits two rival banks and two rival telecom companies. Evaluate whether Bell-LaPadula or the Chinese Wall model suits it better, with reasons. *[5 marks · Evaluate]*

### Long answer
**Q13.** What is a trusted operating system? Explain the reference monitor, the trusted computing base and the main design principles, and discuss how assurance is obtained and evaluated (TCSEC and Common Criteria). *[10 marks · Evaluate]*

**Q14.** *Case study.* A municipality's tax-payment website is written in C and PHP. In one month: (a) a citizen paid Rs 50 for a Rs 5,000 tax by editing the amount in the web address; (b) the server crashed on an upload with a 300-character file name; (c) a file of staff password hashes (unsalted, fast hash, 8 lowercase letters) was stolen; (d) the website runs as root. Analyze each incident with this unit's terms and Unit 1's vocabulary, recommend controls, and justify their priority. *[10 marks · Evaluate]* *(links Unit 1)*

## Answers

### Before you start
1. If the password file is stolen, the attacker gets only hashes. A hash is one-way, so the attacker cannot reverse it to get the passwords and must guess them instead. The system can still check a login by hashing the typed password and comparing.
2. An attacker uses any available way in, not the most obvious one. If the helper module runs inside the same program, a bug there gives the same access as a bug in the login module, and it is probably checked less carefully.
3. Seven characters. A C string ends with a zero byte (`'\0'`), which needs the eighth place.

### 3.1 Secure programs
1. A fault is the incorrect code inside the program, for example a calculator routine that divides by the wrong variable. A failure is the wrong behavior the user sees when that code runs: 10 ÷ 2 shows 4. If nobody ever divides, the fault exists but causes no failure.
2. Under pressure, a patch fixes the symptom of one failure, not its cause, so the same fault remains elsewhere. The patch can also have side effects that introduce new faults in code that depended on the old behavior.
3. Inadequate identification and authentication (the program trusts an identity sent by the browser); it is also a validation error, since the request is not checked against the logged-in user.

### 3.2 Nonmalicious program errors
1. An 8-letter name needs 9 bytes: 8 letters plus the ending zero byte. The ninth byte is written past the end of `name`, into the memory next to it.
2. The user controls the browser and can switch off JavaScript or send a request directly, with any mark. The server must check the value itself. This is incomplete mediation.
3. The file can change in between (be replaced, linked to another file or have its permissions changed), so the check no longer applies when the write happens: a time-of-check to time-of-use error.

**Your turn:** 30 letters + 1 zero byte = 31 bytes, numbered 0 to 30. Bytes 0 to 15 fill `buf`; bytes 16 to 23 land in the saved frame pointer; bytes 24 to 30 land in the return address, so 7 of its 8 bytes are overwritten. The first return-address byte is byte 24, which is written when the copy has at least 25 bytes; with the zero byte that is 24 letters (the zero byte itself lands on byte 24 and changes it).

### 3.3 Viruses and other malicious code
1. A virus (a document or macro virus): it attaches to documents (hosts) and copies itself when they are opened. It is not a worm, because it does not spread across the network by itself.
2. A polymorphic virus changes its bytes each time it copies itself (for example, by encrypting its body with a new key and changing its decryption routine). A hash changes completely when even one byte changes, so the new copy's hash is not on the signature list.
3. A fast worm can infect all vulnerable machines within minutes, faster than anyone can download and install a patch. Only patches and other defenses already in place stop it.

**Your turn:** $2^{17} = 131,072$ is less than 250,000, so it is not enough. $2^{18} = 262,144$ is at least 250,000, so 18 doublings are needed: 18 × 30 = 540 minutes = 9 hours.

### 3.4 Targeted malicious code
1. Debugging hooks give a short cut past normal checks (for example, a command that runs anything without a password). If developers forget to remove them, they become trapdoors that anyone who knows of them can use, as the Morris worm did with `sendmail`'s debug mode.
2. Each customer loses less than one paisa, too little to notice on a statement, and the bank's totals still balance. An auditor reading the code sees that fractions are cut off and sent to one account.
3. Storage: creating or deleting a file, or locking or unlocking a shared file. Timing: using the CPU heavily (bit 1) or leaving it idle (bit 0) so the other process sees its own speed change.

### 3.5 Controls against program threats
1. Peer review, especially a formal inspection, together with configuration control. A trapdoor is written to pass tests (it does nothing unless a secret input arrives), but reviewers reading the code can see the extra path.
2. `printf` treats its first argument as a format. If the user controls it, `%x` or `%n` in the input makes `printf` read or write stack memory. With `"%s"` the format is fixed and the input is printed only as text.
3. Regression testing re-runs earlier tests after a change. A security patch may break existing functions or bring back an old fault, and regression tests catch this.

### 3.6 Protection in general-purpose operating systems: protected objects and methods of protection
1. Temporal separation.
2. Share via access limitation decides *who* may access an object (for example, an ACL check). Limit use of an object also controls *what they may do with it* after access, such as view but not print or copy.
3. Finer granularity lets the owner share exactly what is needed (one field, not the whole file), so less is exposed. But the system must store and check many more rules, which costs memory, time and administration.

### 3.7 Memory and address protection
1. Every instruction may touch memory, billions of times per second. A software check on each access would make the system far too slow, and the checking code itself would need protecting. Hardware does the check in parallel with the access.
2. A fence only separates the OS from the user area. Users above the fence can still read and write each other's memory.
3. Segmentation: variable sizes cause external fragmentation, but each segment is a meaningful unit (code, data) with its own rights. Paging: equal sizes avoid external fragmentation, but a page has no meaning, so rights per page are coarse.

**Your turn:** (1) 9,500 ÷ 4,096 = 2 remainder 1,308, so page 2, offset 1,308. Page 2 is in frame 5: 5 × 4,096 + 1,308 = 20,480 + 1,308 = 21,788. (2) (0, 4,100): offset 4,100 is not less than CODE's length 4,000, so the hardware traps. (0, 3,999) for execute: 3,999 is less than 4,000 and CODE allows execute, so physical address 10,000 + 3,999 = 13,999.

### 3.8 File protection mechanisms
1. Users must be able to change their own password, which is stored in a file only root may write. The setuid bit makes `passwd` run with its owner's (root's) rights, so it can update the file, and the program itself makes sure each user changes only their own entry.
2. An ACL entry: the owner edits the one list stored with the object. A capability may have been copied or passed to other processes, so every copy must be found or the capability must be made invalid.
3. sita: grades.csv (read), timetable.pdf (read), marks_app (execute).

**Your turn:** (1) Group r-x = 4 + 1 = 5; others = 0. Mode 750 (`rwxr-x---`). (2) 754 = 7 (rwx), 5 (r-x), 4 (r--): `rwxr-xr--`.

### 3.9 User authentication
1. A precomputed table holds hashes of many passwords computed once. With a salt, every user's hash depends on their own random salt, so the attacker would need a separate table for each salt, which is impractical. But to guess one user's password, the attacker simply hashes each guess with that user's (stored) salt, at full speed, so a salt does not slow that down; a slow hash does.
2. Customers complain about false rejections (FRR 15%), so the bank should lower the threshold. The cost is a higher FAR: more impostors are accepted.
3. So that a copied ticket and authenticator cannot be replayed later. The server accepts an authenticator only if its timestamp is recent, which needs synchronized clocks.

**Your turn:** For 5 words: $N = 7776^5 = 2.843 \times 10^{19}$, $H = 5 \log_2 7776 = 64.6$ bits, worst case $N / 10^{10} = 2.843 \times 10^{9}$ seconds. In years: $2.843 \times 10^{9} / 31,557,600$ = about 90.1 years (about 45 years on average). One more word multiplies the work by 7,776.

### 3.10 Designing trusted OS: security policies
1. Denied. Secret is higher than Confidential, but the clerk's compartments {Crypto} do not include Nuclear, so the clearance does not dominate the classification (no need-to-know).
2. Clark-Wilson allows CDIs to change only through certified transformation procedures, which keep the data consistent and are logged. An editor is not a certified TP, so it could leave the data in an invalid state.
3. Chinese Wall decides by conflict-of-interest classes and what the person has *already read*, which changes over time. Military decisions compare fixed labels (clearance and classification), which do not depend on earlier accesses.

**Your turn:** Gandaki Mobile: first read in the telecom class: allowed. Everest Telecom: a competitor of Gandaki Mobile in the same class: denied. Sagar Bank: first read in the bank class: allowed. Himal Bank: competitor of Sagar Bank, already read: denied.

### 3.11 Models of security
1. The simple security property controls only what a user reads. Without the \*-property, a Trojan horse in a Secret user's program could read Secret data (allowed) and write it into an Unclassified file (write down), where low users read it. The \*-property blocks this flow.
2. (Secret, {Nuclear}) and (Secret, {Crypto}). Neither dominates the other, so BLP allows neither reading nor writing between them.
3. There is no general algorithm to decide whether a right can leak in an arbitrary protection system. Designers should therefore keep the protection system simple and restricted (like take-grant) so that its safety can be analyzed.

**Your turn:** (a) Read (Unclassified, {}): BLP allows (reading down); Biba forbids (no read down). (b) Write (Secret, {Crypto}): the object dominates the clerk, so BLP allows (writing up); Biba forbids (no write up). (c) Write (Confidential, {}): the object does not dominate the clerk (missing Crypto), so BLP forbids (it would be a write down); the clerk dominates the object, so Biba allows.

### 3.12 Trusted OS design
1. Tamperproof: otherwise an attacker changes the checker to allow everything. Always invoked: otherwise an attacker uses the path that skips it. Small enough to analyze and test: otherwise nobody can be sure it has no flaws.
2. Every part of the TCB must be correct for security to hold, and each part must be reviewed and protected. A smaller TCB has fewer places for flaws and can be analyzed, even formally verified.
3. A trusted path is a channel to the OS that no program can fake. On Windows, Ctrl+Alt+Del is always handled by the OS, not by applications, so the login box that appears is genuine and a fake login program cannot steal the password.

### 3.13 Assurance in trusted OS
1. Proofs need a precise model of every step, and their cost grows quickly with code size. A small kernel is the only part where the cost is affordable, and it is the part whose correctness matters most.
2. B1 adds sensitivity labels and mandatory access control (Bell-LaPadula) on top of C2's discretionary control, audit and object reuse.
3. The Protection Profile states the security needs for a kind of product, independently of any vendor. The Security Target is the vendor's statement of what its particular product (the TOE) claims, often by conforming to a PP. Evaluators test the TOE against the ST.

### 3.14 Implementation examples
1. The web server process runs in a type such as `httpd_t`, and the policy allows it to access only files of web types. An attacker who takes over the process through an overflow inherits only those rights, so system files such as `/etc/shadow` stay out of reach, even if the process runs as a powerful user.
2. Biba. Its default rule is no write up: a process cannot write to an object with a higher integrity level (for example, a Low-integrity browser tab cannot change Medium-integrity documents).
3. Windows: the Security Reference Monitor in the kernel. SELinux: the checks in the Linux Security Modules hooks in the kernel.

### Practice questions
**Q1.** A buffer overflow happens when a program writes more data into a fixed-size buffer than it can hold, so the extra bytes overwrite neighboring memory. It is a security problem because the overwritten memory may be the return address or other data, letting an attacker crash the program or make it run the attacker's code.

**Q2.** A virus attaches itself to a host program or document and copies itself when the host runs, usually needing a user's action. A worm is a standalone program that spreads its own copies across a network without a host or user action.

**Q3.** A salami attack takes very small amounts, such as fractions of a paisa of interest, from many accounts and collects them in the attacker's account. It is hard to detect because each victim loses too little to notice and the totals still balance.

**Q4.** There are $10^6$ PINs. Worst case: $10^6 / 1,000$ = 1,000 seconds, about 16.7 minutes (about 8.3 minutes on average). This is why PIN systems need lockout.

**Q5.** Simple security property: a subject may read an object only if the subject's label dominates the object's (no read up). \*-property: a subject may write an object only if the object's label dominates the subject's (no write down).

**Q6.** Tamperproof (cannot be changed or bypassed); always invoked (checks every access); small enough to be analyzed and tested (verifiable).

**Q7.** 754 is `rwxr-xr--`: the owner may read, write and execute; the group may read and execute; others may only read. So the owner and group members may run it.

**Q8.** Marking points:

- Incomplete mediation defined (1 mark), with an example such as the price in a URL (1 mark)
- TOCTTOU defined as a race between check and use (1 mark), with an example such as the `/tmp` file swapped for a link (1 mark)
- A correct control for each (1 mark)

Model answer: **Incomplete mediation** happens when a program acts on data without fully checking that it is valid and allowed. A web shop that sends `price=45000` in the web address and multiplies whatever comes back is an example: a buyer who edits the address to `price=450` pays Rs 900 instead of Rs 90,000 for two phones. The program trusted data that the user controls. The control is to validate every input on the server, looking up the price from the shop's own table. A **time-of-check to time-of-use (TOCTTOU)** error is a race condition: the program checks that an access is allowed and then performs it a moment later, but the object changes in between. For example, a program running as root checks that a user may write `/tmp/report`; before it opens the file, the attacker replaces it with a link to `/etc/passwd`, so root's program overwrites the password file. The control is to make check and use one uninterruptible step, for example open the file first (refusing links) and check the opened file.

**Q9.** Marking points:

- A correct access control matrix (rows subjects, columns objects) (1 mark)
- ACL explained as a column stored with the object, with an example (1 mark)
- Capability explained as an unforgeable token, a row as a capability list, with an example (1 mark)
- Comparison on revocation (1 mark) and delegation (1 mark)

Model answer: The access control matrix lists subjects as rows and objects as columns; each cell holds the rights. The matrix is large and mostly empty, so it is stored in pieces. An **access control list** stores one column with each object: the ACL of grades.csv is "ram: own, read, write; sita: read". It answers quickly "who may use this object?". NTFS and Linux `setfacl` use ACLs. A **capability** is an unforgeable token held by a subject that names an object and the rights to it; all of a subject's capabilities form its capability list, a row of the matrix. Sita's list is grades.csv (read), timetable.pdf (read), marks_app (execute). It answers quickly "what may this user use?". **Revocation** is easy with ACLs: the owner edits one list. With capabilities it is hard, because copies of the token may have been passed to other processes and must all be found or invalidated. **Delegation** is easy with capabilities: a subject can pass a token (if the system allows it). With ACLs, the owner must edit the list for each new user.

**Q10.** Marking points: correct method (page = address ÷ page size, offset = remainder, physical = frame × page size + offset) (2 marks); each address correct (1 mark each).

Model answer: Page size $P$ = 2,048. (1) 3,000 ÷ 2,048 = 1 remainder 952: page 1, offset 952. Page 1 is in frame 3, so physical = 3 × 2,048 + 952 = 6,144 + 952 = 7,096. (2) 5,000 ÷ 2,048 = 2 remainder 904: page 2, offset 904. Page 2 is in frame 11, so physical = 11 × 2,048 + 904 = 22,528 + 904 = 23,432. (3) 7,000 ÷ 2,048 = 3 remainder 856: page 3, which is not in the page table, so the hardware traps to the OS. The program cannot reach memory outside its own pages.

**Q11.** Marking points:

- Offline attack explained: hashes guessed and compared, no lockout (1 mark)
- Correct calculation: $N = 62^8$, time at $10^{10}$ per second (1 mark)
- Effect of no salt: one guess list or table works for all users at once (1 mark)
- Salts explained (1 mark)
- Slow hashes and longer passwords recommended, with reason (1 mark)

Model answer: With the stolen hash file, the attacker works offline: no lockout applies, and the attacker hashes each guess and compares it with every stored hash (Unit 2: a hash is one-way, so guessing is the only way). The policy allows $62^8 = 2.183 \times 10^{14}$ passwords. At $10^{10}$ guesses per second, the worst case is $2.183 \times 10^{14} / 10^{10}$ = 21,834 seconds, about 6.1 hours, and dictionary guesses find human-chosen passwords much sooner. Because the hashes are unsalted, users with the same password have the same hash, and each guess is checked against all users at once; precomputed tables also work. The website should add a random **salt** per user, so each user's hash must be attacked separately and precomputed tables are useless. It should use a **slow hash** (PBKDF2, bcrypt, scrypt or Argon2) so that each guess costs far more, reducing the attacker's rate. It should also require longer passwords or passphrases, because each extra random character multiplies $N$ by 62, and add lockout and two-factor login against online guessing.

**Q12.** Marking points:

- BLP described (levels, no read up, no write down) (1 mark)
- Chinese Wall described (datasets, conflict classes, history-based rule) (1 mark)
- Applied to the firm: the problem is conflict of interest, not levels (2 marks)
- Justified conclusion (1 mark)

Model answer: **Bell-LaPadula** assigns fixed labels (rank and compartments) to subjects and objects and enforces no read up and no write down. It suits organizations where the problem is secrecy by level, such as an army. **Chinese Wall** groups company datasets into conflict-of-interest classes; a consultant may read any company until they have read one company in a class, after which its competitors are blocked. The firm's problem is not that some data is "more secret": every client's data is equally confidential. The problem is that a consultant who knows Himal Bank's data must not advise Sagar Bank. BLP cannot express this with fixed labels without permanently giving each consultant only one bank, which wastes staff, because at the start any consultant could work for either bank. Chinese Wall allows exactly this: a free first choice, then a wall. So the Chinese Wall model suits the firm better; BLP could still be used beside it for internal documents with real levels, such as board papers.

**Q13.** Marking points:

- Trusted OS defined: evidence that it meets its policy; MAC, DAC, object reuse, trusted path, audit (2 marks)
- Reference monitor and its three properties (2 marks)
- TCB and why it must be small; security kernel and rings (1 mark)
- Design principles (least privilege, economy of mechanism, open design, complete mediation, fail-safe defaults, separation of privilege, least common mechanism, ease of use) (2 marks)
- Assurance: testing, penetration testing, formal verification, validation (1 mark)
- Evaluation: TCSEC classes, Common Criteria PP, ST, TOE, EAL, with judgment (2 marks)

Model answer: A **trusted operating system** is one for which we have convincing evidence that it meets its security policy. Beyond ordinary features, it provides identification and authentication of users, mandatory access control set by central rules, discretionary access control set by owners, object reuse protection (memory and disk are cleared before reuse), complete mediation of every access, a trusted path such as Windows' Ctrl+Alt+Del login that no program can fake, and a protected audit log.

At its centre is the **reference monitor**, which checks every access by a subject to an object against the policy. It must be tamperproof, so it cannot be changed or bypassed; always invoked, so no access avoids it; and small enough to be analyzed and tested completely. The **trusted computing base (TCB)** is all the hardware, firmware and software that enforce the policy. If any part of it fails, security fails, so it must be kept small. A **security kernel** gathers the security functions in one small layer below the rest of the OS, and **rings** give inner layers more privilege, reachable only through controlled gates.

The design follows Saltzer and Schroeder's principles (table in 3.12): least privilege (a web server runs as `www-data`, not root), economy of mechanism, open design, complete mediation, fail-safe defaults, separation of privilege, least common mechanism and ease of use.

**Assurance** is justified confidence that the system meets its requirements. **Testing** shows correct behavior on chosen cases but cannot cover all cases. **Penetration testing** by expert teams finds real flaws but cannot prove that none remain. **Formal verification** proves mathematically that code meets its specification; it is costly, so it is used for small kernels, as with the seL4 microkernel in 2009. **Validation** traces each requirement to design and code, and uses reviews and system tests.

Independent **evaluation** lets buyers compare products. The US **TCSEC** (Orange Book) rated systems D (minimal), C1 and C2 (discretionary control; C2 adds individual accountability, audit and object reuse), B1 (labels and mandatory BLP control), B2 (formal model, covert storage channel analysis, trusted path), B3 (security domains, reference monitor small enough to analyze) and A1 (formally verified design). Today the **Common Criteria** (ISO/IEC 15408) are used: a **Protection Profile** states the needs for a type of product, a vendor's **Security Target** states the claims of its product (the **Target of Evaluation**), and an accredited lab evaluates it to an **EAL** from 1 (functionally tested) to 7 (formally verified design and tested). In my evaluation, the evaluation level is meaningful only together with the claims: a high EAL for claims that do not cover your threats gives little real protection, so a buyer should first check the profile or target and then the EAL.

**Q14.** Marking points:

- (a) identified as incomplete mediation, integrity broken, server-side validation (2 marks)
- (b) identified as a buffer overflow, availability broken and possible code execution, bounds checks, safe functions, canary/NX/ASLR, static analysis (2 marks)
- (c) password calculation and weaknesses (no salt, fast hash, short lowercase policy), salted slow hashes, longer passwords, two-factor login (2 marks)
- (d) violation of least privilege, consequence for (b), run as a limited user, MAC such as SELinux (2 marks)
- Priority order justified using Unit 1's ideas (easiest penetration, C-I-A) (2 marks)

Model answer: **(a) Edited amount.** The vulnerability is incomplete mediation: the server accepts the amount sent by the browser without comparing it with the tax record. The threat is any citizen who wants to pay less; the attack breaks **integrity** of the tax records and causes direct financial loss. Control: the server must look up the amount due itself and accept a payment only if it matches; all inputs must be validated on the server. This is a developmental control, reinforced by code review.

**(b) Crash on a long file name.** This is a buffer overflow in the C code: a 300-character name was copied into a smaller buffer without a length check, overwriting neighboring memory such as the return address. The crash breaks **availability**, and an attacker who chooses the bytes could run their own code, breaking all of C-I-A. Controls: check lengths and use bounded functions such as `snprintf`; compile with stack canaries, a non-executable stack and ASLR; run static analysis such as flawfinder (Lab 5).

**(c) Stolen password hashes.** Eight lowercase letters give only $26^8 = 2.088 \times 10^{11}$ possibilities. Offline at $10^{10}$ guesses per second, every password falls within 20.9 seconds in the worst case. Because the hashes are unsalted, identical passwords share a hash and each guess tests every account at once. This breaks **confidentiality** of the passwords and, through them, everything staff can access. Controls: force a reset of all staff passwords; store salted slow hashes (bcrypt or Argon2); require long passphrases; add two-factor login (a TOTP app) for staff so a cracked password alone is not enough.

**(d) Running as root.** This breaks **least privilege**. It turns every program flaw into total compromise: the overflow in (b) would give the attacker root rights, including the ability to install a rootkit or a trapdoor. Controls: run the website as a limited account; give its database account only the rights it needs; enable mandatory access control such as SELinux.

**Priority.** By the principle of easiest penetration (Unit 1), the attacker will take the cheapest path. (a) is being used already and needs no skill, so fix it first. (d) next, because it is a configuration change that limits the damage of every other flaw. Then (b), which needs code changes and testing, and (c), whose reset and rehashing can start at once but whose two-factor rollout takes longer. Overall, combine prevention, detection and recovery (defense in depth, Unit 1).

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit — secure programs, nonmalicious errors, viruses and targeted malicious code, controls against program threats, protection in general-purpose operating systems, user authentication, and designing trusted operating systems (policies, models, design, assurance and examples).
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a formal treatment of security policies, Bell-LaPadula, Biba, Clark-Wilson and Chinese Wall models, the HRU result, and assurance.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): readable chapters on authentication (passwords, biometrics, Kerberos), software flaws and malware, and multilevel security.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): malware, access control and security models from a management view.

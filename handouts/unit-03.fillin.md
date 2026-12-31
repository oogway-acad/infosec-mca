# Unit 3: Program Security

## Session 1: Secure programs (3.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A secure program does what it is supposed to do and {{nothing more}}.

**2.** A person's mistake in design or code is a human {{error}}. The wrong step it puts in the program is a {{fault}} (the developer's view). The wrong behavior seen when it runs is a {{failure}} (the user's view).

**3.** Penetrate and patch has three problems: pressure to fix one failure quickly fixes the {{symptom}}, not the cause; a narrow focus misses the same cause elsewhere; and a patch can have side {{effects}} that add new faults.

**4.** Complete the fee-app example (a student paid Rs 10 for a Rs 45,000 fee).

| Step | In the fee app |
|------|----------------|
| Human error | Developer assumed the browser always sends the correct fee |
| Fault | Uses `amount` from the request without checking the {{fee table}} |
| Failure | The receipt says "Paid in full" for Rs {{10}} |
| Flaw type | Inadvertent {{validation error}} |

**5.** Writing past the end of an array is a Landwehr {{boundary condition}} violation. Two processes changing one file in an unsafe order is serialization and {{aliasing}}.

**6.** "The program passed all its tests, so it is secure." What is wrong with this claim?

::: answer 3
Tests show only that the program does what testers expected. Security asks whether it can be made to do something unexpected. Testing can show that faults are present, never that they are absent.
:::

## Session 2: Buffer overflow (3.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A buffer overflow writes more data into a buffer than it can hold. In a stack frame, the bytes above `name[8]` hold the {{return address}}. `strcpy` copies until it meets the {{zero}} byte and never checks the size.

**2.** On x86, the address `0x0040113a` is stored {{lowest}} byte first: `3a 11 40 00`.

**3.** Trace "Kathmandu" (9 letters) into `char name[8]`. strcpy writes {{10}} bytes.

| Bytes | Written | Lands in | Effect |
|-------|---------|----------|--------|
| 0-7 | K a t h m a n d | `name` | Fills it exactly |
| 8 | `75` (u) | return byte 0 | `3a` → {{75}} |
| 9 | {{00}} (zero byte) | return byte 1 | `11` → {{00}} |
| Result | {{75 00 40 00}} | | Returns to {{0x00400075}} |

**4.** "Lalitpur" has 8 letters, so strcpy writes {{9}} bytes. Its zero byte overwrites `3a`, and the function returns to {{0x00401100}}.

**5.** The stack {{canary}} detects an overflow before the function returns. Bounds checking and memory-safe languages {{prevent}} it. ASLR places code at {{random}} addresses each run.

**6.** Why does an 8-letter name already overflow `char name[8]`?

::: answer 3
It needs 9 bytes: 8 letters plus the ending zero byte. The ninth byte is written past the end of `name`, into the memory next to it.
:::

## Session 3: Incomplete mediation, TOCTTOU, malware kinds (3.2, 3.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Incomplete mediation: a program accepts data without fully {{checking}} it, often trusting a check done in the {{browser}}.

**2.** Complete the web-shop attack (`qty=2&price=45000`).

| Step | What happens |
|------|--------------|
| Normal order | 2 phones × Rs 45,000 = Rs 90,000 |
| Attack | Buyer edits to `price=450`: total Rs {{900}} |
| Loss | Rs {{89,100}} on one order |
| Fix | The {{server}} looks up the price itself |

**3.** TOCTTOU is a {{race}} condition: the object changes between the check and the {{use}}. Fix: check and use in {{one}} uninterruptible step, or work on a private copy.

**4.** Match the kind of malware:

| Description | Kind |
|-------------|------|
| Attaches to a host; copies itself when the host runs | {{virus}} |
| Standalone; spreads through a network | {{worm}} |
| Useful program with a hidden harmful action | {{Trojan horse}} |
| Hides malware by changing what the OS reports | {{rootkit}} |
| Lets a remote attacker control the machine | {{bot}} |

**5.** A virus in Word or Excel macros is a {{document (macro)}} virus. One that runs from a disk's first sector before the OS loads is a {{boot-sector}} virus.

**6.** Why are browser (JavaScript) checks not security?

::: answer 2
The user controls the browser and can switch the checks off or send any request directly. Only checks on the server count.
:::

## Session 4: Signatures, worms, targeted code (3.3, 3.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** One changed byte gives hash match {{False}}, but the byte pattern still matches. A {{polymorphic}} virus changes its appearance each copy, so modern antivirus adds {{behavior}} detection.

**2.** Slammer doubled every 8.5 s and reached about 75,000 hosts.

| Step | Working |
|------|---------|
| Find d | 2^16^ = 65,536 < 75,000 < 2^17^ = 131,072, so d = {{17}} |
| Time | 17 × 8.5 s = {{144.5}} s |

A slower worm doubles every 30 minutes; 250,000 machines: {{18}} doublings, {{9}} hours.

**3.** A {{trapdoor}} is an undocumented entry that skips normal checks; many start as forgotten {{debugging}} hooks.

**4.** A salami attack takes thin slices. A bank with 200,000 accounts, half a paisa each, monthly: 200,000 × 0.5 × 12 = 1,200,000 paisa = Rs {{12,000}} a year.

**5.** A covert channel that signals by the presence of an object (a lock) is a {{storage}} channel; one that signals by the speed of an event is a {{timing}} channel. At 10 bits per second, a 2,048-bit key leaks in {{204.8}} seconds.

**6.** Why do customers miss a salami attack, while an auditor reading the code can find it?

::: answer 3
Each customer loses less than one paisa, too little to notice, and the bank's totals still balance. An auditor reading the code sees that fractions are cut off and sent to one account.
:::

## Session 5: Controls against program threats (3.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Pfleeger's three kinds of control: {{developmental}} (design, review, testing), {{operating-system}} (limit programs at run time) and {{administrative}} (the organization's rules).

**2.** A formal, checklist-driven review is an {{inspection}}. Re-running earlier tests after a change is {{regression}} testing. Tracking every change is {{configuration}} control.

**3.** Find the two flaws in `check()`, then complete flawfinder's view of them.

```c
int check(const char *input) {
    char name[8];
    strcpy(name, input);
    printf(input);
    return strcmp(name, "admin") == 0;
}
```

| Line | Call | Risk | CWE | Fix |
|------|---------------|------|------|----------------------------------------------|
| 6 | `strcpy` | {{4}} | {{120}} | `snprintf(name, sizeof name, "%s", input);` |
| 7 | `printf(input)` | 4 | {{134}} | {{printf("%s", input);}} |

**4.** A clean flawfinder report means no {{known}} risky patterns, not "secure". A reviewer in a code {{inspection}} sees the fee app never checks the amount; the static tool cannot.

**5.** Separation of {{duties}}: the programmer who writes the payment module does not approve and install it.

**6.** Why is `printf(input)` risky but `printf("%s", input)` is not?

::: answer 3
printf treats its first argument as a format. If the user controls it, `%x` or `%n` in the input makes printf read or write stack memory. With `"%s"` the format is fixed and the input is printed only as text.
:::

## Session 6: OS protection and memory protection (3.6, 3.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Exam processing only at night is {{temporal}} separation; an encrypted home folder is {{cryptographic}} separation.

**2.** Memory protection is done in {{hardware}}, which {{traps}} when an address is outside the limits. A fence protects the OS but not users from {{each other}}.

**3.** Base 40,000, bounds 42,000. Complete.

| Program address | Physical | Below 42,000? | Result |
|-----------------|----------|---------------|--------|
| 1,500 | 41,500 | Yes | Allowed |
| 2,300 | {{42,300}} | {{No}} | {{Trap}} |

**4.** Segment table: CODE (seg 0) base 10,000, length 4,000, execute; DATA (seg 1) base 20,000, length 3,000, read/write. (1, 2,500) → {{22,500}}. (1, 3,200) → {{trap}}. A write to (0, 100) → {{trap}}.

**5.** Paging, page size 4,096, page table {0→2, 1→7, 2→5, 3→9}. Physical = f × P + d.

| Logical | Page, offset | Frame | Physical |
|---------|--------------|-------|----------|
| 13,000 | 3, 712 | 9 | 37,576 |
| 8,200 | {{2, 8}} | {{5}} | {{20,488}} |
| 9,500 | {{2, 1,308}} | {{5}} | {{21,788}} |
| 20,000 | {{4, 3,616}} | none | {{trap}} |

**6.** Base 30,000, bounds 31,000: is program address 1,200 allowed? Show the working.

::: answer 2
No. Physical = 30,000 + 1,200 = 31,200, which is not below 31,000, so the hardware traps.
:::

## Session 7: File protection (3.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Unix group protection gives rights to the owner, one {{group}} and others. In octal, r = {{4}}, w = {{2}}, x = {{1}}.

**2.** Complete.

| Mode | rwx string |
|------|------------|
| 640 | `rw-r-----` |
| 644 | {{rw-r--r--}} |
| 750 | {{rwxr-x---}} |
| 754 | {{rwxr-xr--}} |

**3.** The leading 4 in 4755 is the {{setuid}} bit: the program runs with its {{owner's}} rights. `/usr/bin/passwd` needs it.

**4.** `grades.csv`: owner `ram`, group `faculty`, mode 640. `sita` (in faculty) may {{read}}. `hari` (a student) gets {{no access}}.

**5.** From the matrix:

| | grades.csv | timetable.pdf | marks_app |
|---|---|---|---|
| ram | own, read, write | read | execute |
| sita | read | read | execute |
| hari | none | read | none |

ACL of `timetable.pdf`: {{ram: read; sita: read; hari: read}}

Capability list of `hari`: {{timetable.pdf (read)}}

**6.** An ACL is stored with the {{object}}; a capability is held by the {{subject}}. Delegating is easy with a {{capability}}.

**7.** Which is easier to revoke, an ACL entry or a capability? Why?

::: answer 2
An ACL entry: the owner edits the one list stored with the object. A capability may have been copied and passed on, so every copy must be found.
:::

## Session 8: User authentication (3.9)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Factors: something you {{know}}, something you {{have}}, something you {{are}}. An {{offline}} attack on a stolen hash file is not slowed by lockout.

**2.** A {{salt}} makes equal passwords get different hashes, so one precomputed table cannot crack everyone. A {{slow}} hash such as PBKDF2 makes each guess cost more.

**3.** N = C^L^, T~worst~ = N / R. Complete for R = 10^10^ guesses per second.

| Policy | N | H (bits) | Worst case |
|--------------------|--------------------------|-------------|--------------------------|
| 8 lowercase | 26^8^ = 2.088 × 10^11^ | 37.6 | {{20.9 s}} |
| 8 letters + digits | 62^8^ = {{2.183 × 10^14^}} | 47.6 | {{21,834 s ≈ 6.1 h}} |
| 12 printable | 95^12^ = 5.404 × 10^23^ | {{78.8}} | about 1.7 million years |

**4.** Fingerprint scores. Genuine: 92 88 75 81 58 95 69 85 90 63. Impostor: 12 35 61 28 44 52 19 70 31 40.

| Threshold | FRR | FAR |
|-----------|-----|-----|
| 60 | 10% | {{20%}} |
| 72 | {{30%}} | {{0%}} |

Higher threshold: FAR {{down}}, FRR {{up}}.

**5.** A site salts its fast hashes. What has the salt changed for an attacker who wants only Ram's password?

::: answer 3
One precomputed table no longer cracks every user. But the attacker hashes each guess with Ram's stored salt at full speed, so guessing Ram's password alone is just as fast. Only a slow hash changes R.
:::

## Session 9: Policies and models (3.10, 3.11)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Mandatory}} access control is enforced by central rules; {{discretionary}} access control lets the owner decide.

**2.** A clearance dominates a classification when its rank is at least as high and it includes every {{compartment}} of the object.

**3.** In Clark-Wilson, only certified {{transformation procedures}} (TPs) may change constrained data items (CDIs).

**4.** Chinese Wall. Banks: Himal, Sagar. Telecoms: Everest, Gandaki. A consultant reads Gandaki Mobile, then asks for:

| Request | Decision |
|---------|----------|
| Everest Telecom | {{Denied}} |
| Sagar Bank | {{Allowed}} |
| Himal Bank | {{Denied}} |

**5.** Complete.

| Model | Protects | Read rule | Write rule |
|-------|----------|-----------|------------|
| Bell-LaPadula | {{Confidentiality}} | No read {{up}} | No write {{down}} |
| Biba | {{Integrity}} | No read {{down}} | No write {{up}} |

**6.** Subject (Secret, {Nuclear}), object (Secret, {Crypto}): the labels are {{incomparable}}, so BLP and Biba both {{deny}}.

**7.** Why does the Chinese Wall model need access history, but the military policy does not?

::: answer 3
Chinese Wall decides by what the person has already read in each conflict-of-interest class, which changes over time. Military decisions compare fixed labels (clearance and classification).
:::

## Session 10: Trusted OS design, assurance, examples (3.12-3.14)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A reference monitor must be {{tamperproof}}, always {{invoked}}, and {{small}} enough to be analyzed and tested.

**2.** The {{trusted computing base}} (TCB) is everything that enforces the security policy; it should be as small as possible.

**3.** Running the web server as `www-data`, not root, applies least {{privilege}}. Making new files private by default applies {{fail-safe}} defaults.

**4.** TCSEC class {{B1}} adds labels and mandatory access control (BLP). Class {{A1}} needs formal design verification.

**5.** Common Criteria: the {{Protection Profile}} states the needs for a type of product; the vendor's {{Security Target}} states its claims; a lab gives an {{EAL}} from 1 to 7.

**6.** SELinux uses {{type}} enforcement; Windows Mandatory Integrity Control follows {{Biba}}'s no write up.

**7.** Does EAL7 mean "more secure than EAL4"? Explain.

::: answer 3
No. An EAL measures the depth of evaluation of the claimed features. EAL7 with few claims can be less useful than EAL4 whose profile covers your threats, so first check the claims, then the EAL.
:::

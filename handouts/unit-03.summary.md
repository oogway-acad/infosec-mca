# Unit 3: Program Security — Summary

## Big ideas

- A **secure program** does what it should and nothing more. A human error creates a **fault**, which causes a **failure** when it runs.
- **Buffer overflow**, **incomplete mediation** and **TOCTTOU** are ordinary mistakes attackers exploit. Malware is classified by how it spreads (virus, worm), tricks (Trojan), hides (rootkit) and acts (bomb, bot); targeted code (trapdoor, salami, covert channel) hides inside normal behavior.
- Controls are **developmental** (reviews, testing, static analysis such as flawfinder), **OS** and **administrative** (separation of duties).
- Hardware checks **every** address (fence, base/bounds, segments, pages). File rights form an **access control matrix**, stored as ACLs or capabilities. Password strength is the attacker's work, N = C^L^ guesses at rate R.
- A trusted OS starts from a precise **policy**, formalized by **models** (Bell-LaPadula, Biba), enforced by a **reference monitor** in a small **TCB**, and backed by **assurance** (TCSEC, Common Criteria).

## Key terms

| Term | Meaning |
|------|---------|
| Buffer overflow | writing more data into a buffer than it holds, overwriting nearby memory (the return address) |
| Incomplete mediation / TOCTTOU | acting on unchecked data / the object changes between check and use |
| Virus / worm / Trojan horse | attaches to a host / standalone, spreads by network / useful program with hidden harm |
| Rootkit / bot | hides malware by changing what the OS reports / remote-controlled machine (many = botnet) |
| Trapdoor / salami / covert channel | hidden entry skipping checks / many tiny thefts / leak through a mechanism not meant for communication |
| ACL / capability | per-object list of subjects and rights / unforgeable token held by a subject |
| Salt / slow hash | random value per user, defeats precomputed tables / repeated hashing, slows each guess |
| FAR / FRR | impostors accepted / genuine users rejected; a higher threshold lowers FAR, raises FRR |
| Bell-LaPadula / Biba | confidentiality: no read up, no write down / integrity: no read down, no write up |
| Reference monitor / TCB | tamperproof, always invoked, small access checker / everything that enforces the policy |

## Algorithms and code at a glance

- **Overflow trace:** bytes written = letters + 1 (zero byte). `Kathmandu` into `name[8]`: bytes 8-9 (`75 00`) replace `3a 11`, so `3a 11 40 00` becomes `75 00 40 00` = 0x00400075. Fixes: `snprintf(name, sizeof name, "%s", input)`, `printf("%s", input)`.
- **Worm doubling:** smallest d with 2^d^ ≥ hosts; time = d × doubling time. Slammer: 17 × 8.5 s = 144.5 s.
- **Base/bounds:** physical = base + address; trap unless below bounds (40,000 + 2,300 = 42,300 → trap). **Segment:** trap unless offset < length and the right is allowed.
- **Paging:** p = ⌊a / P⌋, d = a mod P, physical = f × P + d; page not in table → trap (13,000 → 37,576).
- **Permissions:** r = 4, w = 2, x = 1 per triplet; 640 = `rw-r-----`; leading 4 = setuid.
- **Passwords:** N = C^L^, H = L log~2~ C, T~worst~ = N / R, T~avg~ = N / 2R. 8 lowercase at 10^10^/s: 20.9 s; 62^8^: about 6.1 h; 95^12^: about 1.7 million years.
- **Dominates:** rank ≥ and compartments ⊇. BLP read if subject ≥ object, write if object ≥ subject; Biba the reverse. Incomparable labels: both deny.

## Mistakes to avoid

- "It passed all its tests, so it is secure." Testing shows faults are present, never absent.
- "An 8-letter name fits in `char name[8]`." The zero byte is the ninth byte.
- "A salt slows down guessing." It only stops one table cracking everyone; a slow hash changes R.
- "A clean flawfinder report means no flaws." It finds known risky calls, not missing checks or salamis.
- "BLP and Biba always give opposite answers." Incomparable labels are denied by both.
- "A higher EAL means a more secure product." It measures depth of evaluation of the claims.

## Exam checklist

- I can define buffer overflow, virus vs worm, salami attack, and the BLP and reference-monitor properties; I can write a mode as `rwx`. *(2 marks)*
- I can explain incomplete mediation and TOCTTOU, compare ACLs and capabilities, translate paged addresses, calculate password-guessing time, and choose between BLP and Chinese Wall. *(5 marks)*
- I can evaluate a trusted OS (reference monitor, TCB, design principles, TCSEC, Common Criteria) and analyze a case study with controls and priorities. *(10 marks)*

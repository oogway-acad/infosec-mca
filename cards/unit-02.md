# Unit 2: Cryptography — Concept Cards

| Topic | Time | Difficulty | Students struggle with | Main assignment |
|------------------------|--------|------------|-----------------------|-----------------------|
| 2.1a Caesar and frequency analysis | 60 min | Easy | "huge key space = strong cipher" | Break a Caesar cipher by counting |
| 2.1b Vigenère and the one-time pad | 60 min | Medium | why pad reuse is fatal | Vigenère by hand; pad reuse explained |
| 2.2 Transpositions | 60 min | Easy | reading columns left to right, not by key order | Q12: substitution vs transposition |
| 2.3 Making "good" algorithms | 60 min | Medium | "a secret algorithm is safer" | Judge a vendor's secret cipher |
| 2.4a The Feistel structure | 60 min | Hard | thinking $F$ must be reversible | Q8: Feistel diagram and decryption |
| 2.4b DES and 3DES | 60 min | Medium | "168 key bits = three times as strong" | Q13: why DES, Double DES, 3DES lost |
| 2.5 AES | 75 min | Hard | GF($2^8$) multiplication; "AES means secure" | Q9: four steps of a round |
| 2.6a RSA | 45 min | Hard | extended Euclid signs | Q10: RSA key pair by hand |
| 2.6b Diffie-Hellman | 25 min | Medium | DH has no authentication | Q11: a small exchange |
| 2.7a Hashes and MACs | 35 min | Medium | "hashing is encryption" | Q6: HMAC vs plain hash |
| 2.7b Signatures, hybrid encryption, PKI | 60 min | Hard | which key signs, which encrypts | Q15: secure marks transfer |

**Needs from before:** Unit 1 (C-I-A, interception/modification/fabrication, the hash fingerprint in 1.4, SolarWinds); `mod` arithmetic, XOR, gcd; Python 3.8+ with `cryptography` installed. **Sets up:** Unit 3 (password hashes, authentication), Unit 4 (encrypted fields), Unit 5 (PGP, S/MIME, SSL/TLS, IPSec), Unit 7 (digital signature law in Nepal).

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1a Caesar and frequency analysis

*60 min · Session 1 · Easy*

::: keyidea
A cipher that keeps the language's letter patterns falls to frequency analysis, however many keys it has. Many keys stop only brute force.
:::

**Open with.** eSewa, Khalti and WhatsApp traffic crosses Wi-Fi routers and servers you do not own. Show Figure 2.1 as the map of the unit, then Figure 2.2: plaintext, key, ciphertext, Eve. The cipher is the lock design everyone may know; the key is yours.

**Board example.** Caesar: $C = (P + k) \bmod 26$, A = 0 … Z = 25. `ATTACK AT DAWN`, $k = 3$ → `DWWDFN DW GDZQ`. Then the exam-paper intercept `ZVOKCO COXN DRO …`: pairs count the O's first (12; nothing else above 5). O = 14, E = 4, so $k = 10$, and `ZVOKCO` → `PLEASE`. Run the frequency-analysis program live.

**Ask the class.**

1. "How many useful Caesar keys?" → **25** (shift 0 changes nothing). "26" means they missed that shift 0 is no cipher.
2. "A monoalphabetic cipher has $26!$, about $2^{88}$ keys. Safe?" → **No: frequency analysis breaks it in minutes.** "Yes" means they equate key count with strength.
3. "If O→E gives nonsense, what next?" → **try O→T, then O→A**. A blank stare means they think frequency analysis is a formula, not guessing in order.

::: misconception
"A huge number of keys makes a cipher strong." The monoalphabetic cipher has more keys than DES, yet newspaper puzzle-solvers break it. Ask: "Which attack does a big key space stop?" (only brute force).
:::

**Check before moving on.** "Decrypt `PHHW` (Caesar, $k = 3$)." (`MEET`)

**Assign.**

- **Easy:** Practice Q1, Q2.
- **Core:** Make your own 200-letter Caesar ciphertext and break it with a Python program (commonest letter → E, then T, then A). Show the output. *Rubric (4): program runs (2), output shown (1), method explained (1).*
- **Stretch:** 2.1 check Q1: why brute force beats Caesar but not the monoalphabetic cipher, though frequency analysis beats both.

**Use.** Notes 2.1, Figures 2.1–2.2, frequency-analysis example and program · Interactive: Caesar and Vigenère ciphers with letter frequencies · Exam: Q1, Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.1b Vigenère and the one-time pad

*60 min · Session 2 · Medium*

::: keyidea
Vigenère uses a different shift per letter, so the same plaintext letter gives different ciphertext letters. A one-time pad (random key, as long as the message, used once) has perfect secrecy, but reuse is fatal.
:::

**Open with.** Retrieval: decrypt `KHOR` (Caesar, $k = 3$) → `HELO`. Why does Caesar fall to brute force? Then: "How could we hide the E peak?" Use more than one shift.

**Board example.** `ATTACKATDAWN` with key `LEMON` written underneath: A+L = L, T+E = X, T+M = 31 − 26 = 5 (F), A+O = O, C+N = P … → `LXFOPVEFRNHR`. Point at the two T's: X and F. Then the pad: `HELLO` + `XMCKL` = `EQNVZ`, but key `TQURI` turns `EQNVZ` into `LATER`. Run the XOR program (`HI` → `11111010 00100101` → `HI`).

**Ask the class.**

1. "`SECURITY` with key `KEY`?" → **`CIAEVGDC`**. Wrong letters near the end usually mean they forgot to subtract 26.
2. "Two messages used the same pad. What does Eve get?" → **plaintext ⊕ plaintext, since the keys cancel**; language patterns then reveal both. "Nothing" means they think XOR output is always random.
3. "A 5-letter message, Vigenère, random 5-letter key used once. What cipher is it really?" → **a one-time pad**.

::: misconception
"Vigenère is unbreakable." It was called that for about three centuries, but once Eve finds the key length $m$, every $m$-th letter is a plain Caesar cipher. Have students colour every 5th letter of `LXFOPVEFRNHR` the same.
:::

**Check before moving on.** "Encrypt `AB` with Vigenère key `CD`. Why must a pad never be reused?" (`CE`; XOR of two ciphertexts cancels the key)

**Assign.**

- **Easy:** Finish the "Your turn: Vigenère" box.
- **Core:** Fill the four-cipher table (Caesar, monoalphabetic, Vigenère, one-time pad: key, number of keys, main weakness) from memory, then explain pad reuse with VENONA [verify]. *Rubric (6): table rows correct (1 each), reuse explained (2).*
- **Stretch:** Explain how Babbage and Kasiski found the key length from repeated letter groups [verify], and why that turns Vigenère into $m$ Caesar ciphers.

**Use.** Notes 2.1 (Vigenère, one-time pad, four-cipher table) · Interactive: Caesar and Vigenère ciphers with letter frequencies (part 2, compare the bars) · Exam: Q2.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.2 Transpositions

*60 min · Session 3 · Easy*

::: keyidea
Substitution changes the letters; transposition moves them. Transposition keeps English letter counts, so it is weak alone, but it supplies diffusion inside product ciphers.
:::

**Open with.** `LISTEN` → `SILENT`. Nothing was replaced, yet the meaning is hidden.

**Board example.** Figure 2.3 with `WEAREDISCOVEREDFLEEATONCE` under `ZEBRAS`, 5 rows, last row padded with X. Write the rank above each key letter first: Z E B R A S → 6 3 2 4 1 5. Read A, B, E, R, S, Z: `EVLNX ACDTX ESEAX ROFOX DEECX WIREE`. Decrypt: 30 letters, 6 columns, so 5 per column. Run `columnar` and `uncolumnar` live.

**Ask the class.**

1. (ConcepTest 1) "Eve's counts show E, T, A most common, in usual English proportions. Caesar, Vigenère with a long key, columnar transposition, or one-time pad?" → **columnar transposition**. Caesar: they forget the peak moves away from E. Vigenère: it flattens counts. Pad: counts are flat and random.
2. "How many column orders for an 8-letter key?" → **$8! = 40320$**, tried in a fraction of a second.
3. "Why is substitution-then-transposition harder than either alone?" → **letters changed (confusion) and spread (diffusion); Eve must undo both at once.**

::: misconception
"Scrambling the order is enough." `EVLNX ACDTX …` looks safe because it is unreadable, but the letter counts reveal a transposition at once, and a 6-letter key gives only 720 orders. Show the counts beside an English table.
:::

**Check before moving on.** "How many column orders does a 5-letter key have? Why does transposition keep the letter counts?" (120; it moves letters without changing them)

**Assign.**

- **Easy:** "Your turn": `MEET ME AT THE LIBRARY`, key `CAT` (`EMTEBR MTAHIA EETLRY`).
- **Core:** Practice Q12 in pairs, two pairs report. *Rubric (5): definitions (1), comparison of changes, frequencies, attack, modern role (2), one example each (1), telling them apart by counts (1).*
- **Stretch:** 2.2 check Q2 and Q3 in writing: why 8! is still too few, and why a product cipher is stronger.

**Use.** Notes 2.2, Figure 2.3, substitution vs transposition table · Exam: Q12.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.3 Making "good" algorithms

*60 min · Session 4 · Medium*

::: keyidea
A good cipher is public, mathematically sound and well studied, has a key too long to search, and repeats confusion (hide how the key was used) and diffusion (hide where each bit went) over many rounds.
:::

**Open with.** A Kathmandu payroll company is offered a developer's weekend cipher, "secret, so nobody can break it". Show of hands: accept it? Vote again at the end.

**Board example.** "How long does brute force take?" at $10^9$ keys/s: DES $2^{56}$ keys → about 2.3 years. AES-128 even at $10^{12}$/s → about $1.1 \times 10^{19}$ years. Each extra bit doubles the work: 128 bits is $2^{72}$ times 56 bits. Then Figure 2.4 (substitute, permute, repeat) and the stream vs block table.

**Ask the class.**

1. "One flipped bit in transit makes the rest of the file unreadable. Which Shannon characteristic is broken?" → **4: errors should not propagate.** Another number means they memorised the list without meaning.
2. "Which classical type gives confusion, which diffusion?" → **substitution → confusion; transposition → diffusion.** Swapped answers: re-draw Figure 2.4.
3. "Is a 57-bit key 1/56 stronger than a 56-bit one?" → **No: twice the work.**

::: misconception
"A secret algorithm is safer." Security through obscurity: hidden algorithms are rarely examined, so flaws stay hidden from defenders, not attackers. A patent is a public document anyway. Use Kerckhoffs: algorithms leak by reverse engineering; keys can be changed.
:::

**Check before moving on.** "Define confusion and diffusion in one line each. State Kerckhoffs's principle." (key–ciphertext link complex; each plaintext bit spread over many ciphertext bits; secure even if all but the key is public)

**Assign.**

- **Easy:** Practice Q3, Q4.
- **Core:** 2.3 check Q3 in threes: judge "patented and secret, so unbreakable" with Kerckhoffs and Pfleeger's three signs. *Rubric (6): Kerckhoffs applied (2), signs named and applied (3), patent point (1).*
- **Stretch:** Using the stream vs block table, say which suits live voice and which a payroll file, and why neither proves the data is unchanged.

**Use.** Notes 2.3, Figure 2.4, stream vs block table, brute-force example · Lab: Lab 1 brief (toy S-box is DES S1 row 0) · Exam: Q3, Q4.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4a The Feistel structure

*60 min · Session 5 · Hard (decryption without inverting $F$)*

::: keyidea
$L_i = R_{i-1}$, $R_i = L_{i-1} \oplus F(R_{i-1}, K_i)$. Decryption recomputes $F$ on a value it already has and XORs it away, so $F$ need not be reversible; the same code runs with the subkeys reversed.
:::

**Open with.** Two students hold the $L$ and $R$ cards; a third is $F$ and only reads $R$ and the key. Run rounds forward, then backward: $F$ never works in reverse.

**Board example.** Figure 2.5, then the toy cipher with $F(R, K) = S[R \oplus K]$ (DES S1 row 0). `1001 0110`, keys 1011, 0110, 1101: round 1 → $L_1$ = 0110, $R_1$ = 0000; round 2 → 0000, 1101; round 3 → 1101, 1110; swap → `1110 1101`. Decrypt with keys reversed → `1001 0110`. Run the Lab 1 program.

**Ask the class.**

1. (ConcepTest 2) "$F(R, K) = R$ AND $K$ loses information. Run with keys reversed: what happens?" → **decryption works; $F$ is recomputed and the XOR cancels**. "Fails" is the classic misconception; "only even rounds" or "only distinct keys" means they never traced a round backwards.
2. "In the interactive page, change $K_2$ to 0111. Does decryption still return the plaintext?" → **Yes. Any $F$ works.**
3. "Why swap after the last round?" → **so decryption lines up as the same procedure.**

::: misconception
"Decrypting means inverting every step." Do not start with algebra. Show the decryption table: the R ⊕ K column uses the *new* left half, which is the old right half.
:::

**Check before moving on.** "$L_0$ = 0000, $R_0$ = 0001, $K$ = 0001. Find $L_1$, $R_1$." (0001, 1110)

**Assign.**

- **Easy:** "Your turn": two rounds on `0011 1100`, $K_1$ = 0101, $K_2$ = 1110 (`0100 1001`).
- **Core:** Practice Q8. *Rubric (5): halves and round equations (1.5), labelled diagram (1), decryption argument (1.5), consequences (1).*
- **Stretch:** Lab 1 extension: replace $F$ with $R$ AND $K$ in the program and show decryption still returns the plaintext.

**Use.** Notes 2.4 (Feistel structure, toy cipher), Figure 2.5 · Interactive: Toy Feistel cipher, round by round · Lab: Lab 1 (Feistel block cipher) · Exam: Q8.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.4b DES and 3DES

*60 min · Session 6 · Medium*

::: keyidea
DES: 64-bit block, 56-bit key, 16 Feistel rounds. Its design survived analysis; its key did not. 3DES (EDE) gives about 112-bit strength, but is slow and keeps the 64-bit block.
:::

**Open with.** 1970s banks each used a home-made cipher: none could talk to another, nobody knew which was safe. They needed one public, tested standard.

**Board example.** Figure 2.6: initial permutation, 16 rounds, swap, inverse permutation; key schedule makes 16 48-bit subkeys. Round function: expand 32→48, XOR subkey, eight S-boxes 6→4 bits (the only non-linear step), permute. S1 lookup: 011011 → row 1, column 13 → 5 (0101). Run the test vector: key `133457799BBCDFF1` gives `85E813540F0AB405`. Then Figure 2.7 (EDE).

**Ask the class.**

1. (ConcepTest 3) "3DES with three independent keys: strength?" → **about 112 bits**. 168: added key bits. 57: confused with Double DES. "Three times": linear thinking.
2. "Why EDE, not EEE?" → **with K1 = K2 = K3 it equals single DES, so new equipment talks to old.**
3. "Why is Double DES not used?" → **meet in the middle: about $2^{57}$ work, not $2^{112}$.**

::: misconception
"3DES is three times as strong." Ask how many times longer $2^{128}$ takes than $2^{56}$. Strength is work, and each bit doubles it; and key length does not fix the small block.
:::

**Check before moving on.** "Why was DES retired?" (56-bit key searched; Deep Crack found a key in about 56 hours in 1998 [verify])

**Assign.**

- **Easy:** Practice Q5; 2.4 check Q2, Q3.
- **Core:** Practice Q13. *Rubric (10): DES facts (2), round function and roles (2), why replaced (2), Double DES (1.5), 3DES and AES (2.5).*
- **Stretch:** Explain why differential and linear cryptanalysis ($2^{47}$ chosen or $2^{43}$ known plaintexts [verify]) did not retire DES.

**Use.** Notes 2.4 (Inside DES, test vector, Why DES was retired, 3DES), Figures 2.6–2.7, DES/Double DES/3DES table (3DES disallowed after 2023 [verify]) · Exam: Q5, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.5 AES

*75 min · Session 7 and first 15 min of Session 8 · Hard*

::: keyidea
AES repeats SubBytes (confusion), ShiftRows and MixColumns (diffusion) and AddRoundKey (the key) on a 4 × 4 byte state for 10, 12 or 14 rounds. It must be used in a safe mode such as GCM.
:::

**Open with.** NIST's open, worldwide competition: anyone could submit or attack. The winner, Rijndael, now protects Wi-Fi, phone storage and almost every HTTPS connection.

**Board example.** Figure 2.8. Three byte rules: add = XOR; 02 • $x$ = shift, XOR 1b if the top bit was set (02 • db = ad); 03 • $x$ = 02 • $x$ ⊕ $x$. FIPS-197 round 1: first byte 02 • 63 ⊕ 03 • 53 ⊕ e0 ⊕ 8c = c6 ⊕ f5 ⊕ e0 ⊕ 8c = 5f. Run the avalanche program; class predicts first (62 of 128). Session 8: run ECB (equal blocks) and GCM (tamper rejected).

**Ask the class.**

1. "Which step is non-linear? Which two diffuse?" → **SubBytes; ShiftRows and MixColumns.** Naming AddRoundKey for confusion confuses "uses the key" with "non-linear".
2. "Why no MixColumns in the last round?" → **linear and keyless, so anyone could undo it; it adds nothing. AES is not weakened.**
3. "Two identical student records, AES-ECB. What does Eve learn?" → **that they are equal**; use AES-GCM with a fresh nonce.

::: misconception
"AES is secure, so any program using AES is secure." ECB leaks patterns, a reused GCM nonce can reveal plaintext and allow forgery, and a key in source code is no secret. Ask: "Which line would an attacker target first?"
:::

**Check before moving on.** "Compute 02 • 57." (ae)

**Assign.**

- **Easy:** "Your turn": second MixColumns byte of db 13 53 45 (4d).
- **Core:** Practice Q9. *Rubric (5): state and rounds (1), SubBytes (1), ShiftRows (1), MixColumns and last round (1), AddRoundKey (1).*
- **Stretch:** Encrypt 10 records (two identical) with AES-ECB and AES-GCM; show the ECB leak, flip one GCM byte and show rejection.

**Use.** Notes 2.5, Figure 2.8, FIPS-197 example, modes of operation, DES/3DES/AES table · Lab: Lab 3 (conventional cryptography, AES-GCM) · Exam: Q9, Q13.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.6a RSA

*45 min · Session 8 (after AES modes) · Hard*

::: keyidea
Public key: encrypt with the receiver's public key $(e, n)$; only the private key $d$ decrypts. RSA is safe because finding $d$ needs $\varphi(n)$, which needs factoring $n$.
:::

**Open with.** A customer in Biratnagar and a shop in Kathmandu have never met: how do they share a key? 100 people need 4950 secret keys. Bikash hands out open padlocks and keeps the only key (Figure 2.9).

**Board example.** $p = 5$, $q = 11$: $n = 55$, $\varphi = 40$, $e = 3$. Extended Euclid: 40 = 13 × 3 + 1, so $d = -13 \bmod 40 = 27$; check 3 × 27 = 81 = 2 × 40 + 1. Encrypt $m = 9$: $9^3 = 729$ → $c = 14$. Decrypt by square-and-multiply: 27 = 16 + 8 + 2 + 1; squares 31, 26, 16, 36; product → 9.

**Ask the class.**

1. "Same primes, $e = 5$. Why does the page refuse it?" → **gcd(5, 40) = 5, so no $d$ exists.** Guessing "5 is too small" means they skipped step 3.
2. "Which values are public?" → **$e$ and $n$**; $d$, $p$, $q$, $\varphi(n)$ stay secret. If Eve factors $n$, she gets $d$.
3. "Why not use RSA for the whole file?" → **far slower than AES; it is used for keys and signatures.**

::: misconception
Extended Euclid sign errors. Always finish with $e \times d \bmod \varphi(n) = 1$; if $d$ is negative add $\varphi(n)$ (−13 + 40 = 27). Textbook RSA also leaks: same message, same ciphertext, so real systems add OAEP padding.
:::

**Check before moving on.** "$p = 3$, $q = 11$, $e = 7$: find $d$." (3)

**Assign.**

- **Easy:** Practice Q7; "Your turn": $p = 7$, $q = 13$, $e = 5$ ($d = 29$, $c = 82$).
- **Core:** Practice Q10. *Rubric (5): $n$ and $\varphi$ (1), gcd and $d$ (1.5), encryption (1.5), decryption (1).*
- **Stretch:** Run the Lab 2 program (61, 53, 17) and the all-55-messages check; explain why real $n$ is at least 2048 bits [verify].

**Use.** Notes 2.6 (RSA), Figure 2.9 · Interactive: RSA and Diffie-Hellman with small numbers (part 1) · Lab: Lab 2 (RSA) · Exam: Q7, Q10.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.6b Diffie-Hellman

*25 min · Session 9 · Medium*

::: keyidea
Two parties agree on a shared key over a public channel without sending it: $s = B^a \bmod p = A^b \bmod p$. Eve must solve the discrete logarithm. Unauthenticated DH falls to man in the middle.
:::

**Open with.** Retrieval: one Lab 2 result. Then: "Can two strangers agree on a secret while everyone listens?"

**Board example.** Figure 2.10 with $p = 23$, $g = 5$, $a = 6$, $b = 15$. $A = 5^6 \bmod 23 = 8$; $B = 19$. Asha: $19^6 \bmod 23 = 2$; Bikash: $8^{15} \bmod 23 = 2$. Eve saw only 23, 5, 8, 19. Then the symmetric vs asymmetric table ($n(n-1)/2$ keys vs $n$ pairs).

**Ask the class.**

1. "Predict the shared key before pressing Exchange." → **2**. A different number usually means a mod slip in squaring.
2. "Eve sits in the middle of an unauthenticated exchange. What does she do?" → **runs one exchange with each side and reads or changes everything.** "She can't, she lacks $a$" means they forgot authentication is missing.
3. "Did public key replace symmetric encryption?" → **No: real systems exchange an AES key with public key methods, then use AES.**

::: misconception
"Diffie-Hellman is secure because Eve cannot find $a$." True only against a passive listener. The cure is signing the values with certificates (2.7). Draw Eve as two arrows, one to each side.
:::

**Check before moving on.** "$p = 11$, $g = 2$, $a = 3$: what does Asha send?" (8)

**Assign.**

- **Easy:** 2.6 check Q3: how Eve attacks unauthenticated DH.
- **Core:** Practice Q11. *Rubric (5): $A$ and $B$ (2), shared key both sides (1.5), what Eve sees (0.5), man in the middle and cure (1).*
- **Stretch:** Explain why the $p = 11$ exchange is easy for Eve, and what changes when $p$ is large.

**Use.** Notes 2.6 (Diffie-Hellman), Figure 2.10, symmetric vs asymmetric table · Interactive: RSA and Diffie-Hellman with small numbers (part 2) · Exam: Q11.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.7a Hashes and MACs

*35 min · Session 9 · Medium*

::: keyidea
A hash is a keyless, one-way, collision-resistant fingerprint: it detects change only if the hash itself is safe. A MAC (HMAC) mixes in a shared key, proving integrity and origin between the key holders.
:::

**Open with.** You download a banking app update. How does your phone know it came from the bank unchanged? Encryption hides data; it does not prove origin.

**Board example.** SHA-256 of `Pay Ram Rs 500` (`6347627058f1a41f…`) vs `Pay Ram Rs 5000` (`3de0ad87d6a606ba…`): one character, a completely different fingerprint. Then run the marks program: genuine record accepted `True`, Eve's forged record with a plain hash `False`. MD5 and SHA-1 are broken (collisions 2004, 2017 [verify]).

**Ask the class.**

1. "A site posts the SHA-256 of its installer on the same page. What does it protect against?" → **accidental corruption and a changed copy elsewhere; not an attacker who controls the page**, who replaces both.
2. "Can a MAC prove to a judge which bank made it?" → **No: both hold the key.**
3. "Is a hash encryption?" → **No: no key, cannot be reversed.**

::: misconception
"Hashing is a kind of encryption." Put two columns on the board: reversible with a key vs no key, one-way. A hash alone gives neither secrecy nor proof of origin.
:::

**Check before moving on.** "Hash vs MAC: what does each need, what does each prove?" (nothing, detects change only if hash safe; shared key, integrity and origin between key holders)

**Assign.**

- **Easy:** Practice Q6 in pairs (why HMAC beats Unit 1's plain hash).
- **Core:** Write a short program that sends three marks records with HMAC tags, changes one, and shows which is rejected. Explain in two lines why Eve cannot fix the tag. *Rubric (5): program runs (2), tamper detected (2), explanation (1).*
- **Stretch:** Check the RFC 4231 HMAC-SHA256 test case (key `Jefe`) against your implementation and explain why `compare_digest` is used.

**Use.** Notes 2.7 (hashes, MACs) · Exam: Q6, Q14.

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

## 2.7b Signatures, hybrid encryption, PKI

*60 min · Session 10 · Hard*

::: keyidea
Sign with the sender's private key; anyone verifies with the public key: non-repudiation. Hybrid encryption sends an AES session key under RSA. CA-signed certificates say whose public key you hold.
:::

**Open with.** Board rule: *encrypt with the receiver's public key; sign with the sender's private key.*

**Board example.** Figure 2.11, then sign with the small key ($n = 55$, $d = 27$): hash 13 → $13^{27} \bmod 55 = 7$; verify $7^3 = 343 = 6 × 55 + 13$. "Your turn": $s = 2$, hash 8 → $2^3 = 8$, valid. Then Figures 2.12 (hybrid) and 2.13 (root → intermediate → server).

**Ask the class.**

1. (ConcepTest 4) "Banks may later deny sending a file. SHA-256, shared-key HMAC, sender's signature, or AES-GCM?" → **digital signature**. Anyone recomputes a hash; HMAC and GCM: both hold the key.
2. "Certificate warning for your bank on hostel Wi-Fi?" → **likely MITM; no CA signs the bank's name for the attacker.**
3. "SolarWinds updates had valid signatures. Proof of what?" → **origin and no change after signing, not safe code.**

::: misconception
"A valid signature means safe software." SolarWinds code was added before signing. Ask: "Signed by whom, with what build system?"
:::

**In-class activity (23 min, think-pair-share in threes).** Q15 Pokhara marks transfer: alone, list threats (3); group table of goal / threat / tool / where the key lives, plus employer verification (12); two groups present, class hunts missed attacks (8). *Expect: AES-GCM, hybrid key exchange, college signature, signed marksheets, CA certificate, Electronic Transactions Act 2063 [verify].*

**Check before moving on.** "A certificate binds what? Trust starts where?" (a name to a public key; a preinstalled, self-signed root CA)

**Assign.**

- **Easy:** 2.7 check Q2, Q3.
- **Core:** Practice Q15 written up. *Rubric (10): threats (2), confidentiality (2), integrity and origin (2), key distribution (2), employer verification (2).*
- **Stretch:** Practice Q14 (revision).

**Use.** Notes 2.7, Figures 2.11–2.13, hash/MAC/signature table · Exam: Q14, Q15.

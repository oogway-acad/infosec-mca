# Unit 2: Cryptography — Teacher Guide

## At a glance
**Hours:** 10 theory hours, taught as ten 60-minute sessions. **Labs:** three of the ten course labs belong to this unit, and the notes contain the code for each one. Lab 1 (Feistel block cipher) comes after session 4. Lab 3 (conventional cryptography, AES-GCM) comes after session 7. Lab 2 (RSA) comes after session 8. Lab 4 (authentication) belongs to Unit 3. The lab code needs Python 3.8+ and `pip install cryptography`. Install it on the lab machines before session 5.

**Learning objectives**
1. Encrypt and decrypt with Caesar, Vigenère, the one-time pad and columnar transposition, and break a Caesar cipher by frequency analysis.
2. Explain confusion, diffusion and Shannon's characteristics, and judge a cipher against them.
3. Trace a small Feistel cipher by hand, and describe DES and 3DES.
4. Describe the four steps of an AES round, and check one step against FIPS-197.
5. Generate a small RSA key pair, encrypt and decrypt with it, and carry out a Diffie-Hellman exchange.
6. Compare hashes, MACs and digital signatures, and explain certificates and PKI.
7. Choose cryptographic tools for a realistic system and justify each one.

**Hardest ideas**
- A Feistel round function $F$ need not be reversible. Decryption recomputes $F$ on the same input, and XOR cancels it (2.4, Figure 2.5).
- Key bits are not strength. The monoalphabetic cipher has about $2^{88}$ keys and is still weak, and 3DES has 168 key bits but about 112 bits of strength (2.1, 2.4).
- A secure algorithm can still be used badly. ECB leaks equal blocks, and a reused GCM nonce breaks GCM (2.5). A hash alone proves nothing about origin (2.7).

## Session plan

### Session 1 (60 min): The encryption model, Caesar, monoalphabetic, frequency analysis (2.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: the three "Before you start" check questions (C-I-A, the hash fingerprint, $17 \bmod 5$ and XOR) | Before you start |
| 5-10 | Hook: eSewa and WhatsApp traffic crossing networks you do not own. Use Figure 2.1 as the map of the unit | The big picture, Figure 2.1 |
| 10-25 | Mini-lecture: plaintext, ciphertext, key, Kerckhoffs in one sentence (Figure 2.2). Then Caesar and monoalphabetic ciphers | 2.1, Figure 2.2 |
| 25-40 | Board: "Breaking a Caesar cipher by frequency analysis". Students count the O's in pairs before you show step 1 | 2.1 example |
| 40-50 | **Interactive page `classical-ciphers.html`, part 1.** Caesar with shift 3 on `ATTACK AT DAWN`. The class predicts the first word (`DWWDFN`), then press **Encrypt**. Paste the exam-paper ciphertext and press **Try all 26 Caesar keys**. Who spots PLEASE first? | 2.1 interactive box |
| 50-55 | The "huge number of keys" misconception ($2^{88}$ keys, still broken) | 2.1 misconception |
| 55-60 | Exit ticket | |

### Session 2 (60 min): Vigenère and the one-time pad (2.1)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: decrypt `KHOR` (Caesar, k = 3). Why does Caesar fall to brute force? | 2.1 |
| 5-17 | Mini-lecture: Vigenère with LEMON, done on the board | 2.1 example |
| 17-25 | "Your turn: Vigenère" alone, then compared (`CIAEVGDC`) | 2.1 try box |
| 25-32 | **`classical-ciphers.html`, part 2.** Vigenère with key `LEMON` on `ATTACKATDAWN`. The class predicts what the two T's become (X and F). Compare the frequency bars with the Caesar ones | 2.1 interactive box |
| 32-45 | One-time pad: HELLO/XMCKL/LATER, then run the XOR program. Why reusing a pad is fatal (VENONA); the four-cipher table | 2.1 one-time pad |
| 45-55 | ConcepTest 1 | |
| 55-60 | Exit ticket | |

### Session 3 (60 min): Transpositions (2.2)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.1 check questions 1-3 | 2.1 check |
| 5-18 | Mini-lecture: columnar transposition with ZEBRAS, step by step on Figure 2.3. Show decryption too | 2.2 example, Figure 2.3 |
| 18-28 | "Your turn: columnar transposition" with key CAT (`EMTEBR MTAHIA EETLRY`) | 2.2 try box |
| 28-40 | Breaking transposition: letter counts reveal it, and there are few column orders. Product ciphers | 2.2 Breaking transposition |
| 40-50 | Pairs: practice question Q12 (substitution vs transposition, and how to tell from the ciphertext). Two pairs report | Q12 |
| 50-55 | The "scrambling is enough" misconception | 2.2 misconception |
| 55-60 | Exit ticket | |

### Session 4 (60 min): Making "good" algorithms (2.3)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.2 check questions 1-3 | 2.2 check |
| 5-10 | Hook: the Kathmandu payroll company and the weekend cipher. Take a show of hands: accept it or not? | 2.3 opening |
| 10-25 | Mini-lecture: Shannon's five characteristics. Confusion and diffusion (Figure 2.4). The stream vs block table | 2.3, Figure 2.4 |
| 25-35 | Board: "How long does brute force take?" (DES about 2.3 years at $10^9$/s, AES-128 about $10^{19}$ years) | 2.3 example |
| 35-48 | In threes: answer 2.3 check Q3 (the "patented and secret" vendor) with Kerckhoffs and Pfleeger's three signs. Then the payroll vote again | 2.3 check, misconception |
| 48-55 | Lab 1 brief: the toy Feistel S-box is DES S1 row 0 | 2.4 code |
| 55-60 | Exit ticket | |

### Session 5 (60 min): The Feistel structure (2.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one finding from Lab 1, and confusion vs diffusion | 2.3 |
| 5-17 | Mini-lecture: one Feistel round (Figure 2.5), $L_i = R_{i-1}$, $R_i = L_{i-1} \oplus F(R_{i-1}, K_i)$ | 2.4, Figure 2.5 |
| 17-27 | Board: "Encrypting with a three-round Feistel cipher", including the decryption table | 2.4 example |
| 27-37 | **Interactive page `feistel-toy.html`.** **Reset to example**, then **Start**. Before each **Next round**, the class predicts the new L and R. Then press **Decrypt output** and watch the keys run in reverse. Change $K_2$ to 0111 and ask: does decryption still return the plaintext? (Yes. Any $F$ works.) | 2.4 interactive box |
| 37-45 | "Your turn: a two-round Feistel cipher" (`0100 1001`) | 2.4 try box |
| 45-55 | ConcepTest 2 | |
| 55-60 | Exit ticket | |

### Session 6 (60 min): DES and 3DES (2.4)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: 2.4 check Q1 (why $F$ need not be reversible) | 2.4 check |
| 5-20 | Mini-lecture: inside DES (Figure 2.6): initial permutation, 16 rounds, the expansion, S-boxes and permutation, the 56-bit key schedule | 2.4 Inside DES, Figure 2.6 |
| 20-27 | Run the test-vector program (`85E813540F0AB405`). Explain why 3DES with K1 = K2 = K3 is single DES | 2.4 test vector |
| 27-40 | Why DES was retired (Deep Crack). Double DES and meet in the middle. 3DES in EDE order (Figure 2.7) and its table | 2.4, Figure 2.7 |
| 40-48 | ConcepTest 3 | |
| 48-55 | Pairs: 2.4 check Q2 and Q3 | 2.4 check |
| 55-60 | Exit ticket | |

### Session 7 (60 min): AES (2.5)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: DES block size, key size, rounds; the real strength of 3DES | 2.4 |
| 5-20 | Mini-lecture: the state and the four steps (Figure 2.8); why the last round drops MixColumns; the three byte-arithmetic rules | 2.5, Figure 2.8 |
| 20-32 | Board: "Round 1 of AES-128 on the FIPS-197 test vector". Students do the AddRoundKey bytes and the c6 ⊕ f5 ⊕ e0 ⊕ 8c chain | 2.5 example |
| 32-42 | "Your turn: MixColumns by hand" (second byte 4d) | 2.5 try box |
| 42-52 | Run the avalanche program. Ask the class to predict how many of the 128 bits change before you show "62" | 2.5 code |
| 52-55 | 2.5 check Q1 | 2.5 check |
| 55-60 | Exit ticket | |

### Session 8 (60 min): Modes of operation, public key, RSA (2.5, 2.6)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: name the four AES steps and the job of each | 2.5 |
| 5-15 | ECB vs GCM: run both programs. In ECB the two blocks are equal; in GCM the tampered ciphertext is rejected. The "AES is secure, so…" misconception. Lab 3 brief | 2.5 modes, misconception, Lab 3 |
| 15-25 | Mini-lecture: why public key (Figure 2.9). RSA key generation steps | 2.6, Figure 2.9 |
| 25-40 | Board: "RSA with small primes, by hand" ($p = 5$, $q = 11$, $e = 3$, $d = 27$), including square-and-multiply | 2.6 example |
| 40-50 | "Your turn: RSA key pair" ($d = 29$, $c = 82$) | 2.6 try box |
| 50-55 | **Interactive page `rsa-toy.html`, part 1.** Enter 5, 11, 3, 9. The class predicts $c$ and $d$, then press **Generate, encrypt, decrypt**. Then $e = 5$: predict why the page refuses it | 2.6 interactive box |
| 55-60 | Exit ticket; Lab 2 brief (the 61, 53, 17 program) | Lab 2 |

### Session 9 (60 min): Diffie-Hellman; hashes and MACs (2.6, 2.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: one Lab 2 result, and 2.6 check Q1 | 2.6 check |
| 5-15 | Diffie-Hellman (Figure 2.10), worked with $p = 23$, $g = 5$ | 2.6 example, Figure 2.10 |
| 15-20 | **`rsa-toy.html`, part 2.** Diffie-Hellman panel with 23, 5, 6, 15. The class predicts the shared key (2) before you press **Exchange** | 2.6 interactive box |
| 20-27 | Man in the middle on unauthenticated DH. The symmetric vs asymmetric table | 2.6 |
| 27-42 | Mini-lecture: hash properties, SHA-256 output for "Rs 500" vs "Rs 5000", MD5 and SHA-1 broken. HMAC and the marks example | 2.7 hashes, MACs |
| 42-50 | Pairs: practice question Q6 (why HMAC beats Unit 1's plain hash) | Q6 |
| 50-55 | The "hashing is encryption" misconception | 2.7 misconception |
| 55-60 | Exit ticket | |

### Session 10 (60 min): Signatures, hybrid encryption, PKI; review (2.7)
| Time | Activity | Notes section |
|---|---|---|
| 0-5 | Retrieval starter: hash vs MAC — what does each need, and what does each prove? | 2.7 |
| 5-15 | Digital signatures (Figure 2.11). "Signing a hash with the small RSA key", then "Your turn: verify a signature" (valid) | 2.7, Figure 2.11 |
| 15-22 | Hybrid encryption (Figure 2.12). Certificates, X.509 and the chain of trust (Figure 2.13). The hash/MAC/signature table | 2.7, Figures 2.12-2.13 |
| 22-27 | ConcepTest 4 | |
| 27-50 | In-class activity (below) | Q15 |
| 50-55 | SolarWinds: what a valid signature does and does not prove (sets up Q14) | 2.7 |
| 55-60 | Exit ticket; set Q13 and Q14 as revision | Practice questions |

## ConcepTests

**1. (2.1, 2.2)** Eve counts the letters of a long ciphertext. E, T and A are the most common, in about the usual English proportions. What was most likely used?
- A. A Caesar cipher
- B. A Vigenère cipher with a long key
- C. **A columnar transposition** (correct)
- D. A one-time pad

A: students forget that a Caesar cipher shifts the peak away from E. B: Vigenère *flattens* the counts. D: they think "unreadable" means any cipher; a one-time pad gives flat, random counts.

**2. (2.4)** A student builds a Feistel cipher whose $F(R, K)$ = $R$ AND $K$. This $F$ loses information and cannot be inverted. What happens when the same code is run with the keys reversed?
- A. Decryption fails, because $F$ must be reversible
- B. **Decryption works, because it recomputes $F$ on the same input and the XOR cancels** (correct)
- C. Decryption works only if the number of rounds is even
- D. Decryption works only if all subkeys are different

A: this is the most common misconception. Students think that decrypting means inverting each step. C and D: students guess conditions because they have not traced a round backwards. Show the session 5 decryption table again.

**3. (2.4)** 3DES uses three independent 56-bit keys. About how strong is it against the best key-search attack?
- A. 168 bits
- B. **112 bits** (correct)
- C. 57 bits
- D. Three times as strong as DES

A: students add the key bits. C: this is Double DES, so they mix up the two attacks. D: "three times" is linear thinking; each extra bit doubles the work.

**4. (2.7)** Two banks exchange payment files. Either bank may later deny that it sent a file. What should protect the files?
- A. A SHA-256 hash sent with each file
- B. An HMAC with a key shared by both banks
- C. **A digital signature with the sender's private key** (correct)
- D. AES-GCM encryption with a shared key

A: anyone who changes the file can compute a new hash. B: both banks hold the key, so either one could have made the MAC (no non-repudiation). D: the GCM tag is also a shared-key check, and encryption gives secrecy, not proof of origin to a third party.

## In-class activity
**Pokhara marks transfer (groups of three, 23 minutes, session 10).** Use practice question Q15. A college sends exam marks to the university as a plain spreadsheet by e-mail. Later the university issues marksheets that employers must check online.

**Think (3 min):** Alone, each student lists the threats, using Unit 1's threat classes (interception, modification, fabrication).
**Group (12 min):** On one page, the group fills a table with these columns: goal, threat, tool from this unit, where the key lives. They then draw how an employer verifies a marksheet.
**Share (8 min):** Two groups present. The class tries to find one attack the design misses, for example a fake university website.

**Expected output:** AES-GCM for confidentiality and integrity of the marks file; the AES session key sent with RSA or agreed by authenticated Diffie-Hellman (hybrid, Figure 2.12); an HMAC or, better, the college's signature on the file, so the college cannot later deny the marks; marksheets signed with the university's private key; the university's public key in a certificate from a CA (Figure 2.13), so employers verify offline; a note on the Electronic Transactions Act 2063. Strong groups say that keys must not sit in the source code or travel by the same e-mail.

## Exit ticket
- **Session 1:** Decrypt `PHHW` (Caesar, k = 3). Why does frequency analysis beat $2^{88}$ keys?
- **Session 2:** Encrypt `AB` with Vigenère key `CD`. Why must a one-time pad never be reused?
- **Session 3:** How many column orders does a 5-letter key have? Why does transposition keep the letter counts?
- **Session 4:** Define confusion and diffusion in one line each. State Kerckhoffs's principle.
- **Session 5:** One Feistel round with $L_0$ = 0000, $R_0$ = 0001, $K$ = 0001 and the notes' S-box. Find $L_1$ and $R_1$. (0001 and 1110.)
- **Session 6:** Why EDE and not EEE? Why is Double DES not used?
- **Session 7:** Compute 02 • 57 (ae). Which AES step gives confusion?
- **Session 8:** What does ECB leak? With $p = 3$, $q = 11$, $e = 7$, find $d$ (3).
- **Session 9:** Diffie-Hellman with $p = 11$, $g = 2$, $a = 3$: what does Asha send (8)? Why does a MAC not give non-repudiation?
- **Session 10:** What does a certificate bind together? Where does the chain of trust start?

## Common sticking points
- **mod 26 arithmetic.** Students forget to subtract 26, or number letters from 1. Put a fixed A = 0 … Z = 25 strip on the board for sessions 1-3.
- **Column order in transposition.** Students read the columns left to right. Have them write the rank number above each key letter *before* reading, as in step 3 of the ZEBRAS example.
- **Feistel decryption.** Do not explain it with algebra first. Ask two students to act as $L$ and $R$, holding cards. $F$ is a third student who only reads $R$ and the key. Run the rounds forward, then backward, and the class sees that $F$ never has to work in reverse.
- **"More key bits means proportionally stronger."** Use doubling: a 57-bit key is twice the work of 56 bits, not 1/56 more. Ask how many times longer $2^{128}$ takes than $2^{56}$.
- **GF($2^8$) multiplication.** Students multiply as normal integers. Drill only the three rules: XOR to add, shift to multiply by 02 (XOR 1b if the top bit was set), and 03 • x = 02 • x ⊕ x.
- **Extended Euclid.** Students lose the signs. Always finish with the check $e \times d \bmod \varphi(n) = 1$. If $d$ comes out negative, add $\varphi(n)$ (−13 + 40 = 27).
- **Which key does what?** Write it on the board for the whole unit: *encrypt with the receiver's public key; sign with the sender's private key.*
- **Labs.** The `cryptography` package moved TripleDES into `decrepit` in version 43; the notes' `try` line handles both versions. Run all three lab programs on the lab machines once before class.

## Assignment idea
**Break it, then do it properly** (individual, 2-3 pages plus code and output). Builds on Labs 1-3.
1. Write a Python program that breaks a Caesar cipher by frequency analysis (most common letter → E, then T, then A). Run it on a 200-letter ciphertext that you make yourself, and show the output.
2. Encrypt a file of 10 student records with AES-ECB and with AES-GCM, with two identical records in it. Show what leaks in ECB. Flip one byte of the GCM ciphertext and show that it is rejected.
3. Sign the file with a 2048-bit RSA key (PSS), change one mark, and show that verification fails.
4. In one paragraph: which part of your program would an attacker target first, and why? (Expected answer: the key storage.)

| Criterion | Marks |
|---|---|
| Frequency-analysis breaker works and is explained | 4 |
| ECB leak shown and explained; GCM tamper rejected | 4 |
| Signature made and verified, and the forgery detected | 4 |
| Key-management paragraph names a real weakness | 1 |
| Clear writing, code runs as submitted | 2 |
| **Total** | **15** |

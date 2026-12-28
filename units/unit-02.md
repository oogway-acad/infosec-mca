# Unit 2: Cryptography

## Learning objectives
By the end of this unit you will be able to:

1. Encrypt and decrypt short messages with the Caesar, Vigenère, one-time pad and columnar transposition ciphers, and break a Caesar cipher by frequency analysis. *(Apply)*
2. Explain confusion, diffusion and Shannon's characteristics of a good cipher, and judge a cipher against them. *(Evaluate)*
3. Trace the rounds of a small Feistel cipher by hand and describe the structure of DES and 3DES. *(Apply)*
4. Describe the four steps of an AES round and check one step against the FIPS-197 test values. *(Understand)*
5. Generate an RSA key pair from small primes, encrypt and decrypt with it, and carry out a Diffie-Hellman key exchange. *(Apply)*
6. Compare hash functions, MACs and digital signatures, and explain how certificates and a PKI make public keys trustworthy. *(Analyze)*
7. Choose suitable cryptographic tools for a realistic system and justify the choice. *(Evaluate)*

## Before you start
This unit uses ideas from Unit 1 and from earlier courses:

- **Unit 1**: confidentiality, integrity and availability (the C-I-A triad); the threat classes interception, modification and fabrication; the hash fingerprint example in 1.4.
- **Discrete mathematics**: binary numbers, prime numbers, the remainder operation $a \bmod n$ (the remainder when $a$ is divided by $n$), and the greatest common divisor (gcd), from your maths course.
- **Programming**: Python functions, loops, lists and the bitwise XOR operator `^`, from your programming course.
- **Computer networks**: what HTTPS is, from your networks course.

::: check
1. A student reads a classmate's marks on the screen of an unlocked lab computer. Which C-I-A goal is broken, and which threat class (Unit 1) is this?
2. In Unit 1 a hash fingerprint detected a changed mark. Why did the fingerprint have to be stored where the attacker could not change it?
3. Work out $17 \bmod 5$, $1011 \oplus 0110$ (bitwise XOR: 1 where the bits differ) and gcd(12, 18).
:::

## The big picture
Every day you send secrets over networks you do not own. When you log in to a bank app, pay with eSewa or Khalti, or chat on WhatsApp, your data passes through Wi-Fi routers, telecom companies and servers in other countries. Any of them could read or change it. Unit 1 called these threats **interception** and **modification**. Cryptography is the main control against them. It also proves who sent a message, the job of the digital signature that Unit 1 mentioned in the SolarWinds case.

This unit moves from old pencil-and-paper ciphers to the algorithms inside your phone (Figure 2.1). The old ciphers matter because their weaknesses explain the design of the modern ones. You will compute with small numbers by hand and then run the real algorithms in Python, as in the lab.

```mermaid
%% caption: Figure 2.1 — Concept map of Unit 2
mindmap
  root((Cryptography))
    Classical ciphers
      Substitution: Caesar, Vigenère
      One-time pad
      Transposition: columnar
    Good algorithms
      Shannon's characteristics
      Confusion and diffusion
    Symmetric block ciphers
      DES and Feistel rounds
      3DES
      AES
    Public key
      RSA
      Diffie-Hellman
    Uses
      Hashes and MACs
      Digital signatures
      Certificates and PKI
```

## 2.1 Substitution ciphers
Rohan wants to send his friend the answer "C" to a quiz question, but the class group chat is read by everyone. How can he write it so that only his friend understands it? The oldest answer is to replace each letter with another letter.

::: definition
**Cryptography** is the study of methods that keep messages secret and unchanged. The original message is the **plaintext**; the scrambled message is the **ciphertext**. **Encryption** turns plaintext into ciphertext; **decryption** turns it back. A **cipher** is the method, and the **key** is the secret value that controls it. **Cryptanalysis** is breaking a cipher without being given the key.
:::

In plain words: the cipher is the lock design, which everyone may know; the key is your own key, which only you and your friend hold. Figure 2.2 shows the model used throughout this unit. By tradition the sender and receiver are called Alice and Bob; here they are **Asha** and **Bikash**, and the eavesdropper is **Eve**.

```mermaid
%% caption: Figure 2.2 — The basic model of encryption
flowchart LR
  P[Plaintext] --> E[Encrypt with key]
  E --> C[Ciphertext]
  C --> D[Decrypt with key]
  D --> P2[Plaintext]
  C -. reads .-> Eve[Eve]
```

::: definition
A **substitution cipher** replaces each plaintext letter (or group of letters) with another letter, number or symbol, but keeps the letters in their original order.
:::

### The Caesar cipher
Number the letters A = 0, B = 1, …, Z = 25. Julius Caesar shifted each letter three places forward. With a general key $k$:

$$C = (P + k) \bmod 26 \qquad P = (C - k) \bmod 26$$

Here $P$ is the number of the plaintext letter, $C$ the number of the ciphertext letter, and $k$ the shift (0 to 25). The $\bmod 26$ makes the alphabet wrap round, so after Z comes A again.

Encrypting `ATTACK AT DAWN` with $k = 3$ gives `DWWDFN DW GDZQ`. For example, W (22) + 3 = 25 (Z), and the shift of N (13) gives Q (16).

The Caesar cipher has only 25 useful keys (shift 0 changes nothing). Eve can simply try all of them. Trying every key is called a **brute-force attack** (or exhaustive key search). A computer does it in microseconds; a patient student does it in ten minutes.

### The monoalphabetic cipher
A **monoalphabetic** cipher uses one fixed mixed-up alphabet as the key. Any of the 26 letters can stand for A, any of the remaining 25 for B, and so on, so the number of keys is

$$26! = 403{,}291{,}461{,}126{,}605{,}635{,}584{,}000{,}000$$

that is, about $4 \times 10^{26}$, or about $2^{88}$. Here $26!$ ("26 factorial") is $26 \times 25 \times \dots \times 1$. Brute force is now hopeless. Yet these ciphers are broken in minutes, because they keep the **letter frequencies** of the language.

### Breaking substitution: frequency analysis
In English text, E is the most common letter (about 12% of letters), followed by T, A, O, I and N. A monoalphabetic cipher turns every E into the same ciphertext letter, so that letter is also the most common one. Comparing letter counts with the known frequencies of the language is **frequency analysis**. Arab scholars, notably al-Kindi in the ninth century, described it more than a thousand years ago [verify].

::: {.example title="Breaking a Caesar cipher by frequency analysis"}
Eve intercepts this message in a college office:

`ZVOKCO COXN DRO OHKW ZKZOB DY DRO ZBSXMSZKV LOPYBO DRO WOODSXQ YX PBSNKI`

1. **Count the letters.** O appears 12 times; no other letter appears more than 5 times. A single letter that dominates like this is probably E.
2. **Find the shift.** O is 14 and E is 4, so the key is $k = 14 - 4 = 10$.
3. **Decrypt with $k = 10$.** ZVOKCO becomes PLEASE, and the whole message reads `PLEASE SEND THE EXAM PAPER TO THE PRINCIPAL BEFORE THE MEETING ON FRIDAY`.
4. **Check.** The result is English, so the guess was right. If it were not, the next guess would map O to T, then to A.

The same counting breaks any monoalphabetic cipher; it just needs more guesses, and longer messages make it easier.
:::

The program below does the same steps. Run it in the lab and change the message or shift.

```python
from collections import Counter

ABC = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def caesar(text, k):
    # shift each letter k places; leave spaces alone
    return "".join(ABC[(ABC.index(c) + k) % 26] if c in ABC else c for c in text)

secret = caesar("PLEASE SEND THE EXAM PAPER TO THE PRINCIPAL BEFORE THE MEETING ON FRIDAY", 10)
print(secret)
top = Counter(c for c in secret if c in ABC).most_common(1)[0][0]
k = (ABC.index(top) - ABC.index("E")) % 26   # guess: the commonest letter stands for E
print("most common:", top, "-> key", k)
print(caesar(secret, -k))
```

```text
ZVOKCO COXN DRO OHKW ZKZOB DY DRO ZBSXMSZKV LOPYBO DRO WOODSXQ YX PBSNKI
most common: O -> key 10
PLEASE SEND THE EXAM PAPER TO THE PRINCIPAL BEFORE THE MEETING ON FRIDAY
```

### The Vigenère cipher: many alphabets
To hide frequencies, use a different shift for each letter. The **Vigenère cipher** (16th century) takes a keyword, repeats it under the message, and shifts each letter by the key letter above it:

$$C_i = (P_i + K_{i \bmod m}) \bmod 26$$

Here $P_i$ is the $i$-th plaintext letter (counting from 0), $K$ the keyword letters as numbers, and $m$ the keyword length. A cipher that uses several alphabets like this is **polyalphabetic**.

::: {.example title="Vigenère with the keyword LEMON"}
Encrypt `ATTACKATDAWN` with key `LEMON`.

1. **Write the key under the message**, repeating it: `LEMONLEMONLE`.
2. **Add letter by letter, mod 26.** A (0) + L (11) = 11 (L). T (19) + E (4) = 23 (X). T (19) + M (12) = 31 − 26 = 5 (F). A (0) + O (14) = 14 (O). C (2) + N (13) = 15 (P).
3. **Continue** the same way for the rest.
4. **Result.** `ATTACKATDAWN` with key `LEMON` gives `LXFOPVEFRNHR`.

Notice that the two T's at the start became X and F: the same plaintext letter no longer gives the same ciphertext letter, so simple letter counts no longer work.
:::

::: {.try title="Your turn: Vigenère"}
Encrypt `SECURITY` with key `KEY`. The first two letters are done: S (18) + K (10) = 28 − 26 = 2 (C), and E (4) + E (4) = 8 (I). Finish the remaining six letters.
:::

::: {.interactive file="classical-ciphers.html"}
Choose Caesar with shift 3 and type `ATTACK AT DAWN`. Predict the first word of the ciphertext before you press Encrypt. Then switch to Vigenère with key `LEMON`, type `ATTACKATDAWN`, and predict what the two T's become. Compare the frequency bars of the two ciphertexts.
:::

Vigenère was called "the unbreakable cipher" for about three centuries, but it falls once Eve learns the key length $m$. Every $m$-th letter was shifted by the same key letter, so it forms a simple Caesar cipher that frequency analysis breaks. Charles Babbage and Friedrich Kasiski found the key length in the 19th century by looking for repeated groups of letters in the ciphertext [verify].

### The one-time pad: perfect secrecy
What if the key is as long as the message, completely random, and never used again? That is the **one-time pad**, a Vigenère cipher with an endless random key. On computers it is done with bits and XOR ($\oplus$): ciphertext = plaintext $\oplus$ key, and plaintext = ciphertext $\oplus$ key.

::: definition
A **one-time pad** encrypts a message with a truly random key that is at least as long as the message and is used only once. Claude Shannon proved in 1949 that it has **perfect secrecy**: the ciphertext gives no information about the plaintext.
:::

Why perfect? Because every plaintext of the same length is equally possible. `HELLO` with key `XMCKL` gives `EQNVZ`. But if Eve guesses the key `TQURI`, that key turns `EQNVZ` into `LATER`, an equally sensible word. Without the real key she cannot tell which is right, and trying all keys just lists every five-letter word.

On a computer the letters are bytes and the shift is XOR. XOR is its own inverse: $x \oplus k \oplus k = x$, so the same operation encrypts and decrypts:

```python
msg = b"HI"
key = bytes([0b10110010, 0b01101100])   # random pad bytes, used once
ct = bytes(m ^ k for m, k in zip(msg, key))
for name, data in [("message", msg), ("key", key), ("cipher", ct)]:
    print(f"{name:8}", " ".join(f"{b:08b}" for b in data))
print("decrypted:", bytes(c ^ k for c, k in zip(ct, key)))
```

```text
message  01001000 01001001
key      10110010 01101100
cipher   11111010 00100101
decrypted: b'HI'
```

Each ciphertext bit is 1 exactly where the message bit and key bit differ. A random key bit flips each message bit with probability one half, so the ciphertext bits are random too.

The pad is perfect but hard to use. The key is as long as all the traffic, it must be truly random, it must reach Bikash secretly beforehand, and it must never be reused. If the same pad encrypts two messages, Eve XORs the two ciphertexts: the keys cancel, leaving plaintext $\oplus$ plaintext, which frequency methods break. Soviet messages reused pads in the 1940s, and the American VENONA project read many of them [verify]. One-time pads were used for diplomatic hot lines; everyday systems use the ciphers in 2.4 to 2.6 instead.

| Cipher | Key | Number of keys | Main weakness |
|---|---|---|---|
| Caesar | One shift | 25 useful | Brute force in seconds |
| Monoalphabetic | One mixed alphabet | $26!$, about $2^{88}$ | Frequency analysis |
| Vigenère | Repeated keyword | $26^m$ for length $m$ | Key length found, then frequency analysis |
| One-time pad | Random, as long as the message | Grows with the message | Key distribution; reuse is fatal |

::: misconception
**"A huge number of keys makes a cipher strong."** The monoalphabetic cipher has about $2^{88}$ keys, more than DES (2.4), yet a newspaper puzzle-solver breaks it. Many keys stop only brute force. A strong cipher must also hide the patterns of the language.
:::

::: keyidea
Substitution hides *which* letters are used, but a cipher that keeps the language's letter patterns is broken by frequency analysis, however many keys it has.
:::

::: check
1. Explain why the Caesar cipher can be broken by brute force, but the monoalphabetic cipher cannot, even though both fall to frequency analysis.
2. Two messages were encrypted with the same one-time pad. What can Eve learn, and why?
3. A message of 5 letters is encrypted with Vigenère using a 5-letter random key used only once. Which cipher is this really?
:::

## 2.2 Transpositions
The letters of `LISTEN` can be rearranged to `SILENT`. Nothing was replaced, yet the meaning is hidden. What if a cipher kept every letter but scrambled the order?

::: definition
A **transposition** (or permutation) cipher rearranges the positions of the plaintext letters without changing the letters themselves. The key says how to reorder them.
:::

In plain words: substitution changes the letters, transposition moves them. A transposition **spreads** the letters of a word across the ciphertext, which breaks up common pairs such as TH and ER.

### Columnar transposition
The common pencil-and-paper version writes the message in rows under a keyword, then reads the columns in the alphabetical order of the keyword letters (Figure 2.3). If the last row is short, it is filled with a padding letter such as X.

```mermaid
%% caption: Figure 2.3 — Columnar transposition, step by step
flowchart LR
  A[Write rows under key] --> B[Number columns alphabetically]
  B --> C[Read column 1, 2, ...]
  C --> D[Ciphertext]
```

::: {.example title="Columnar transposition with the key ZEBRAS"}
Encrypt `WE ARE DISCOVERED FLEE AT ONCE` with key `ZEBRAS`.

1. **Remove spaces**: `WEAREDISCOVEREDFLEEATONCE` (25 letters).
2. **Write in rows of 6** (the key length), padding the last row with X:

| Z | E | B | R | A | S |
|---|---|---|---|---|---|
| W | E | A | R | E | D |
| I | S | C | O | V | E |
| R | E | D | F | L | E |
| E | A | T | O | N | C |
| E | X | X | X | X | X |

3. **Number the columns** by the alphabetical order of the key letters: A is first, then B, E, R, S, Z. So the column order is 6 3 2 4 1 5 under Z E B R A S.
4. **Read the columns** in that order, top to bottom: column A gives EVLNX, B gives ACDTX, E gives ESEAX, R gives ROFOX, S gives DEECX, Z gives WIREE.
5. **Ciphertext**: `EVLNX ACDTX ESEAX ROFOX DEECX WIREE`.

To **decrypt**, Bikash knows there are 30 letters and 6 columns, so each column has 5 letters. He writes the first 5 letters down column A, the next 5 down column B, and so on, then reads across the rows.
:::

The function below does steps 1 to 5. The group-of-five output also hides where words ended.

```python
def columnar(plain, key, pad="X"):
    n = len(key)
    plain += pad * (-len(plain) % n)                     # fill the last row
    rows = [plain[i:i + n] for i in range(0, len(plain), n)]
    order = sorted(range(n), key=lambda i: (key[i], i))  # columns in alphabetical key order
    return " ".join("".join(row[i] for row in rows) for i in order)

print(columnar("WEAREDISCOVEREDFLEEATONCE", "ZEBRAS"))
```

```text
EVLNX ACDTX ESEAX ROFOX DEECX WIREE
```

::: {.try title="Your turn: columnar transposition"}
Encrypt `MEET ME AT THE LIBRARY` with key `CAT`. Step 1 gives `MEETMEATTHELIBRARY` (18 letters), and step 2 writes 6 rows of 3: MEE, TME, ATT, HEL, IBR, ARY. Number the columns and read them out in groups.
:::

Decryption reverses the steps: cut the ciphertext into equal groups, put each group back in its column, and read across the rows.

```python
def uncolumnar(cipher, key):
    cipher = cipher.replace(" ", "")
    n = len(key)
    rows = len(cipher) // n
    order = sorted(range(n), key=lambda i: (key[i], i))
    cols = [""] * n
    for k, i in enumerate(order):            # k-th group of letters fills column i
        cols[i] = cipher[k * rows:(k + 1) * rows]
    return "".join(cols[i][r] for r in range(rows) for i in range(n))

print(uncolumnar("EVLNX ACDTX ESEAX ROFOX DEECX WIREE", "ZEBRAS"))
```

```text
WEAREDISCOVEREDFLEEATONCEXXXXX
```

Bikash drops the padding X's at the end, which is why padding letters should be ones that rarely end a real message.

### Breaking transposition
A transposition keeps the letters, so the ciphertext has exactly the letter frequencies of English. That tells Eve at once that it is a transposition, not a substitution. She then tries column widths and rearranges columns until common pairs (TH, HE, IN, ER) appear across rows; this is called **anagramming**. A key of 6 letters gives only $6! = 720$ column orders, so a computer tries them all instantly.

A stronger method is a **double transposition** (transpose twice with two keys), or, better, combining both ideas: substitute and then transpose. A cipher built by combining simple steps is a **product cipher**. DES and AES (2.4 and 2.5) are product ciphers.

| Criterion | Substitution | Transposition |
|---|---|---|
| What changes | The letters | The positions |
| Letter frequencies in ciphertext | Changed (shifted to other letters) | Exactly as in the plaintext |
| Hides | Which letters are used | Where letters are, word shapes |
| Classic attack | Frequency analysis | Anagramming common pairs |
| Role in modern ciphers | Substitution steps provide confusion | Permutation steps provide diffusion |

::: misconception
**"Scrambling the order is enough."** Students often think `EVLNX ACDTX …` is safe because it is unreadable. But the letter counts reveal a transposition at once, and short keys give few orders to try. On its own, transposition is weak; inside a product cipher it is essential.
:::

::: keyidea
Transposition moves letters without changing them; it is weak alone but supplies the spreading (diffusion) that strong product ciphers need.
:::

::: check
1. Eve counts the letters of a ciphertext and finds that E, T and A are the most common, just as in English. What kind of cipher was probably used, and why?
2. How many column orders are possible for a key of 8 letters (all different)? Why is this still too few?
3. Explain why a product cipher (substitution followed by transposition) is harder to break than either step alone.
:::

## 2.3 Making "good" encryption algorithms
A company in Kathmandu wants to protect its payroll file. A developer offers a cipher he invented last weekend, "secret, so nobody can break it". Should the company accept? This topic gives the tests a good cipher must pass.

### Shannon's characteristics
In 1949 Claude Shannon listed the qualities of a good cipher. Pfleeger presents them as five characteristics:

1. **The amount of secrecy needed should decide the amount of work** for encryption and decryption. Data that is secret for one hour needs less protection than data that is secret for fifty years.
2. **The set of keys and the algorithm should be free from complexity.** Do not demand only "special" keys or awkward plaintexts.
3. **The implementation should be as simple as possible.** Complex procedures cause mistakes, and mistakes leak secrets.
4. **Errors in ciphering should not propagate** and corrupt the rest of the message. One wrong letter should not destroy the whole file.
5. **The ciphertext should be no larger than the plaintext**, because longer ciphertext costs storage and bandwidth and carries no extra secrecy.

### Confusion and diffusion
Shannon also named the two properties that defeat the attacks you saw in 2.1 and 2.2.

::: definition
**Confusion** makes the relationship between the key and the ciphertext complex, so that changing one bit of the key changes the ciphertext in unpredictable ways and Eve cannot work back to the key. **Diffusion** spreads the influence of each plaintext bit over many ciphertext bits, so that the patterns of the plaintext are dissolved.
:::

In plain words: confusion hides *how* the key was used; diffusion hides *where* each plaintext bit went. Substitution gives confusion and transposition gives diffusion (Figure 2.4). Modern ciphers repeat both many times in **rounds**.

```mermaid
%% caption: Figure 2.4 — Confusion and diffusion repeated in rounds
flowchart LR
  P[Plaintext block] --> S1[Substitute: confusion]
  S1 --> T1[Permute: diffusion]
  T1 --> R[Repeat for many rounds]
  R --> C[Ciphertext block]
  K[Key] --> S1
```

A good test of diffusion is the **avalanche effect**: change one bit of the plaintext (or key), and about half of the ciphertext bits should change. In 2.5 you will see AES change 62 of its 128 output bits when one input bit is flipped.

### Stream and block ciphers
::: definition
A **stream cipher** encrypts one bit or byte at a time, usually by XOR with a stream of key bits. A **block cipher** encrypts a fixed-size group of bits (a **block**, for example 64 or 128 bits) as one unit.
:::

| Criterion | Stream cipher | Block cipher |
|---|---|---|
| Unit encrypted | One bit or byte | A block (64 or 128 bits) |
| Speed | Fast, little delay | Must wait for a full block |
| Error propagation | Low: one bad bit spoils one bit | One bad bit spoils its block |
| Diffusion | Low: each symbol encrypted alone | High: bits mixed within the block |
| Insertions or changes | Easier for an attacker to go unnoticed | An inserted symbol garbles the whole block, so it is easy to notice |
| Examples | One-time pad, Vigenère | DES, 3DES, AES |

Neither type proves the data is unchanged; that needs a MAC or an authenticated mode such as GCM (2.5, 2.7).

### Trustworthy algorithms and Kerckhoffs's principle
How can the payroll company trust a cipher? Pfleeger lists three signs of a **commercial-grade** algorithm: it is based on sound mathematics; it has been analyzed by competent experts and found sound; and it has stood the test of time in wide use. The weekend cipher meets none of them.

In 1883 Auguste Kerckhoffs stated a rule now called **Kerckhoffs's principle**: a cipher must stay secure even if everything about it except the key is public. Secret algorithms leak (programs are reverse-engineered), but a key can be changed. So security must rest on the key alone, and the key must be long enough that brute force is impossible.

::: {.example title="How long does brute force take?"}
Suppose Eve's machine tests one billion ($10^9$) keys per second.

1. **DES key (56 bits).** There are $2^{56}$ = 72,057,594,037,927,936 keys. At $10^9$ per second, trying them all takes about 2.3 years; on average Eve finds the key after half of them. Special hardware tests far more keys per second (2.4).
2. **AES-128 key.** There are $2^{128}$ keys. Even at $10^{12}$ keys per second, trying them all takes about $1.1 \times 10^{19}$ years, nearly a billion times the age of the universe.
3. **Conclusion.** Each extra key bit doubles Eve's work. A 128-bit key is not "a bit more" than 56 bits; it is $2^{72}$ times more work.
:::

::: misconception
**"A secret algorithm is safer."** This is "security through obscurity". It is tempting because Eve cannot attack what she cannot see. But hidden algorithms are rarely examined by experts, so their flaws stay hidden from the defenders, not from determined attackers. A patent is a public document, so a patented algorithm is not secret anyway. Public, well-studied algorithms such as AES are the safe choice.
:::

::: keyidea
A good cipher is public, mathematically sound and well studied, uses a key too long to search, and repeats confusion and diffusion so that every output bit depends on every key and plaintext bit.
:::

::: check
1. Which of Shannon's characteristics does a cipher break if one flipped bit in transit makes the whole rest of the file unreadable?
2. Explain the difference between confusion and diffusion, and say which classical cipher type supplies each.
3. A vendor says, "Our algorithm is patented and secret, so it is unbreakable." Evaluate this claim using Kerckhoffs's principle and Pfleeger's three signs of trustworthiness.
:::

## 2.4 The Data Encryption Standard
In the early 1970s American banks and government offices began sending data between computers, and each used its own home-made cipher. None could talk to another, and nobody knew which ciphers were safe. They needed one public, tested standard. The answer, used worldwide for over twenty years, was DES.

::: definition
The **Data Encryption Standard (DES)** is a symmetric block cipher, developed by IBM and adopted by the US National Bureau of Standards (now the National Institute of Standards and Technology, NIST) in 1977 as Federal Information Processing Standard (FIPS) 46. It encrypts 64-bit blocks with a 56-bit key in 16 rounds of a Feistel structure. A **symmetric** cipher uses the same secret key to encrypt and to decrypt.
:::

In plain words: DES chops the data into 8-byte pieces and scrambles each piece 16 times, each time mixing in a different part of the key.

### The Feistel structure
DES is built on an idea of Horst Feistel at IBM. Split the block into a left half $L$ and a right half $R$. In each round $i$:

$$L_i = R_{i-1} \qquad R_i = L_{i-1} \oplus F(R_{i-1}, K_i)$$

Here $L_{i-1}$ and $R_{i-1}$ are the halves before the round, $K_i$ is the **subkey** (round key) for round $i$, $F$ is the **round function**, and $\oplus$ is XOR. Figure 2.5 shows one round.

```mermaid
%% caption: Figure 2.5 — One Feistel round
flowchart TB
  L0[Left half L] --> X((XOR))
  R0[Right half R] --> F[Round function F]
  K[Subkey K] --> F
  F --> X
  R0 --> L1[New left = old R]
  X --> R1[New right = L XOR F]
```

The clever part is **decryption**. Since $L_i = R_{i-1}$, Bikash already knows the input to $F$, so he recomputes $F(R_{i-1}, K_i)$ and XORs it away: $L_{i-1} = R_i \oplus F(L_i, K_i)$. Decryption is the *same* procedure with the subkeys in reverse order. Two consequences follow:

- $F$ does **not** need to be reversible. It can throw information away, which makes it easier to design for strong confusion.
- One circuit or one function encrypts and decrypts, which saved a lot of hardware in the 1970s.

After the last round the halves are swapped once more, so that the decryption procedure lines up exactly.

### A small Feistel cipher worked by hand
Real DES is too large to do on paper, so we use a toy cipher with the same structure: an 8-bit block (two 4-bit halves), three rounds, and the round function

$$F(R, K) = S[R \oplus K]$$

where $S$ is a 4-bit **S-box** (substitution box), a lookup table that replaces a 4-bit value with another. We borrow the first row of DES's own S-box S1:

| Input | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S | 14 | 4 | 13 | 1 | 2 | 15 | 11 | 8 | 3 | 10 | 6 | 12 | 5 | 9 | 0 | 7 |

::: {.example title="Encrypting with a three-round Feistel cipher"}
Plaintext `1001 0110`, so $L_0$ = 1001 and $R_0$ = 0110. Subkeys $K_1$ = 1011, $K_2$ = 0110, $K_3$ = 1101.

1. **Round 1.** $R_0 \oplus K_1$: 0110 ⊕ 1011 = 1101, which is 13. Look up S[13] = 9 = 1001. New left $L_1 = R_0$ = 0110. New right: 1001 ⊕ 1001 = 0000 (old left XOR F). So $L_1$ = 0110, $R_1$ = 0000.
2. **Round 2.** 0000 ⊕ 0110 = 0110, which is 6; S[6] = 11 = 1011. $L_2$ = 0000; $R_2$: 0110 ⊕ 1011 = 1101.
3. **Round 3.** 1101 ⊕ 1101 = 0000, which is 0; S[0] = 14 = 1110. $L_3$ = 1101; $R_3$: 0000 ⊕ 1110 = 1110.
4. **Final swap.** Output $R_3 L_3$: the ciphertext is `1110 1101`.
5. **Decrypt to check.** Run the same steps on `1110 1101` with the keys reversed (1101, 0110, 1011):

| Round | Key | R ⊕ K | F = S[R ⊕ K] | New L | New R |
|---|---|---|---|---|---|
| 1 | 1101 | 0000 | 1110 | 1101 | 0000 |
| 2 | 0110 | 0110 | 1011 | 0000 | 0110 |
| 3 | 1011 | 1101 | 1001 | 0110 | 1001 |

After the final swap the output is `1001 0110`, the original plaintext.

Look at round 1: one half was changed by a value that depended on the other half *and* the key. Each later round does the same to the other half, so the effects of the key and of every plaintext bit spread through the block.
:::

::: {.try title="Your turn: a two-round Feistel cipher"}
Encrypt plaintext `0011 1100` with two rounds, $K_1$ = 0101 and $K_2$ = 1110, using the same S-box. Round 1 is done: 1100 ⊕ 0101 = 1001, which is 9; S[9] = 10 = 1010; $L_1$ = 1100, and $R_1$: 0011 ⊕ 1010 = 1001. Do round 2 and the final swap.
:::

::: {.interactive file="feistel-toy.html"}
Load the example (plaintext `1001 0110`, keys 1011, 0110, 1101). Before each press of Next round, predict the new L and R. Then press Decrypt with the ciphertext and watch the same steps run with the keys reversed. Finally change $K_2$ to 0111 and predict whether decryption still returns the plaintext.
:::

This is Lab 1 in Python. The same function encrypts and decrypts; only the key order changes.

```python
S = [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7]  # DES S-box S1, row 0

def F(r, k):
    return S[r ^ k]                    # mix in the key, then substitute

def feistel(left, right, keys):
    for k in keys:
        left, right = right, left ^ F(right, k)
    return right, left                 # final swap: decryption is the same code

keys = [0b1011, 0b0110, 0b1101]
c = feistel(0b1001, 0b0110, keys)
print("cipher:", f"{c[0]:04b} {c[1]:04b}")
p = feistel(c[0], c[1], keys[::-1])    # same function, keys reversed
print("plain: ", f"{p[0]:04b} {p[1]:04b}")
```

```text
cipher: 1110 1101
plain:  1001 0110
```

### Inside DES
Figure 2.6 shows the whole of DES. A 64-bit block passes an **initial permutation** (a fixed reordering of bits), then 16 Feistel rounds, a swap, and the inverse of the initial permutation. The key is 64 bits, but every eighth bit is a parity bit (used to detect typing errors), so the real key is 56 bits. A **key schedule** builds 16 different 48-bit subkeys from it by splitting it into two 28-bit halves, rotating them left by one or two bits each round, and picking 48 of the 56 bits.

```mermaid
%% caption: Figure 2.6 — The structure of DES
flowchart TB
  P[64-bit plaintext] --> IP[Initial permutation]
  IP --> R1[Round 1]
  R1 --> D[Rounds 2 to 15]
  D --> R16[Round 16]
  R16 --> SW[Swap halves]
  SW --> FP[Inverse initial permutation]
  FP --> C[64-bit ciphertext]
  K[56-bit key] --> KS[Key schedule: 16 subkeys]
  KS -.-> R1
  KS -.-> D
  KS -.-> R16
```

The DES round function $F$ works on the 32-bit right half in four steps:

1. **Expansion**: copy some bits to stretch 32 bits to 48.
2. **Key mixing**: XOR with the 48-bit subkey.
3. **Substitution**: split into eight 6-bit pieces; each goes into its own S-box (S1 to S8), which outputs 4 bits, so 48 bits shrink back to 32. This is the only non-linear step and the main source of confusion. A step is **linear** if it can be written using only XOR and fixed bit moves; such steps can be undone by solving equations. A **non-linear** step, such as an S-box lookup, cannot be solved that way, which is why it gives confusion.
4. **Permutation**: reorder the 32 bits so that each S-box's output feeds several S-boxes in the next round (diffusion).

A DES S-box has 4 rows and 16 columns. For a 6-bit input, the first and last bits pick the row and the middle four bits pick the column. Here is S1:

| S1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Row 0 | 14 | 4 | 13 | 1 | 2 | 15 | 11 | 8 | 3 | 10 | 6 | 12 | 5 | 9 | 0 | 7 |
| Row 1 | 0 | 15 | 7 | 4 | 14 | 2 | 13 | 1 | 10 | 6 | 12 | 11 | 9 | 5 | 3 | 8 |
| Row 2 | 4 | 1 | 14 | 8 | 13 | 6 | 2 | 11 | 15 | 12 | 9 | 7 | 3 | 10 | 5 | 0 |
| Row 3 | 15 | 12 | 8 | 2 | 4 | 9 | 1 | 7 | 5 | 11 | 3 | 14 | 10 | 0 | 6 | 13 |

For example, input 011011 has outer bits 0 and 1, so row 01 = 1, and middle bits 1101, so column 13. S1 gives 5, output 0101.

### Checking DES with a test vector
A **test vector** is a published input with its correct output, used to check an implementation. A widely used DES teaching vector is key `133457799BBCDFF1` and plaintext `0123456789ABCDEF`. The `cryptography` package (install with `pip install cryptography`) has no separate DES, but using the same 8-byte key three times (a 24-byte key) makes 3DES equal to single DES, as explained below. Newer versions of the package keep old ciphers such as 3DES in a module called `decrepit`; the `try` line below works on old and new versions:

```python
from cryptography.hazmat.primitives.ciphers import Cipher, modes
try:
    from cryptography.hazmat.decrepit.ciphers.algorithms import TripleDES  # version 43+
except ImportError:
    from cryptography.hazmat.primitives.ciphers.algorithms import TripleDES  # older versions

key = bytes.fromhex("133457799BBCDFF1")
block = bytes.fromhex("0123456789ABCDEF")
# 3DES with K1 = K2 = K3 is single DES (the D step undoes the first E)
# ECB: encrypt one block on its own (explained in 2.5)
des = Cipher(TripleDES(key * 3), modes.ECB()).encryptor()
print(des.update(block).hex().upper())
```

```text
85E813540F0AB405
```

### Why DES was retired
DES's design has held up well: decades of analysis found no shortcut much better than trying keys. In a **known-plaintext attack** Eve has pairs of plaintext and ciphertext; in a **chosen-plaintext attack** she can choose the plaintexts that get encrypted. **Differential cryptanalysis** and **linear cryptanalysis**, published around 1990 to 1993, need $2^{47}$ chosen or $2^{43}$ known plaintexts, far too many to collect in practice [verify]. The real weakness was the **56-bit key**. In 1998 the Electronic Frontier Foundation built a machine called "Deep Crack", for under 250,000 US dollars, that found a DES key in about 56 hours [verify]. From then on DES was unsafe.

### Triple DES (3DES)
Why not simply encrypt twice with two keys? **Double DES** looks like a 112-bit key, but a **meet-in-the-middle attack** (encrypt forward from the plaintext, decrypt backward from the ciphertext, and look for a match in the middle) breaks it with about $2^{57}$ operations and a large table, little more than single DES.

::: definition
**Triple DES (3DES)** applies DES three times in encrypt-decrypt-encrypt (EDE) order: $C = E_{K3}(D_{K2}(E_{K1}(P)))$, where $E_K$ is DES encryption and $D_K$ DES decryption with key $K$.
:::

The middle step is a *decryption* for compatibility: if K1 = K2 = K3, the first two steps cancel and 3DES equals single DES, so new equipment could talk to old (Figure 2.7). With three different keys (168 key bits) the meet-in-the-middle attack still applies, so the strength is about 112 bits. 3DES is secure against brute force but three times slower than DES, and its 64-bit block is too small for today's data volumes. NIST disallowed 3DES for new encryption after 2023 [verify].

```mermaid
%% caption: Figure 2.7 — Triple DES in encrypt-decrypt-encrypt order
flowchart LR
  P[Plaintext] --> E1[DES encrypt K1]
  E1 --> D2[DES decrypt K2]
  D2 --> E3[DES encrypt K3]
  E3 --> C[Ciphertext]
```

| Criterion | DES | Double DES | 3DES (three keys) |
|---|---|---|---|
| Key bits | 56 | 112 | 168 |
| Real strength | 56 bits | About 57 bits (meet in the middle) | About 112 bits |
| Speed | Fast | 2 times slower | 3 times slower |
| Status | Broken by brute force (1998) | Never standardized | Legacy only; disallowed after 2023 [verify] |

::: misconception
**"3DES has a 168-bit key, so it is three times as strong as DES."** Key bits add, but strength is measured by the work to break it. 168 bits of key give about 112 bits of strength, and each extra bit doubles the work, so "three times" is the wrong way to think. And strength against key search does not fix the small 64-bit block.
:::

::: keyidea
DES is a 16-round Feistel cipher whose design survived decades of analysis but whose 56-bit key did not; 3DES fixed the key length at the cost of speed until AES replaced both.
:::

::: check
1. In a Feistel cipher, why does the round function $F$ not need to be reversible?
2. A colleague proposes "Double DES" to replace DES. Explain why it adds almost no security.
3. Why does 3DES use encrypt-decrypt-encrypt rather than encrypt-encrypt-encrypt?
:::

## 2.5 The AES encryption algorithm
By 1997 DES was nearly broken and 3DES was slow in software. NIST did something unusual: it ran an open, worldwide competition for a new cipher, and anyone could submit or attack the candidates. The winner now protects your Wi-Fi, your phone's storage and almost every HTTPS connection.

::: definition
The **Advanced Encryption Standard (AES)** is the symmetric block cipher Rijndael, designed by the Belgian cryptographers Joan Daemen and Vincent Rijmen, chosen by NIST in 2000 and published as FIPS 197 in 2001. It encrypts 128-bit blocks with a key of 128, 192 or 256 bits, using 10, 12 or 14 rounds.
:::

In plain words: AES is the modern replacement for DES: bigger block, longer key, faster in software, and still unbroken.

### The state and the rounds
AES is not a Feistel cipher. It is a **substitution-permutation network**: every round changes the *whole* block. The 16 bytes of the block are arranged as a 4 × 4 grid called the **state**, filled column by column. Each round has four steps (Figure 2.8):

1. **SubBytes**: replace every byte with another using one fixed 256-entry S-box. This is the non-linear step and gives confusion. The S-box is built from mathematics (the inverse in the field GF($2^8$), then a fixed bit mixing), not chosen by hand, so it has no hidden trapdoor.
2. **ShiftRows**: rotate row 0 by 0 bytes, row 1 left by 1, row 2 left by 2, row 3 left by 3. This moves bytes into different columns (diffusion between columns).
3. **MixColumns**: multiply each column by a fixed 4 × 4 matrix, so every output byte of a column depends on all four input bytes (diffusion within a column).
4. **AddRoundKey**: XOR the state with the round's 128-bit **round key**, produced from the main key by the **key expansion**.

Before round 1 there is one extra AddRoundKey. The last round leaves out MixColumns. MixColumns is linear and uses no key, so in the last round it could be moved past the final AddRoundKey (by changing that round key) and then undone by anyone; it would add no security. Leaving it out also lets decryption be written in the same order as encryption. Decryption runs the inverse of each step in reverse order. After two rounds every output bit depends on every input bit.

```mermaid
%% caption: Figure 2.8 — The steps of AES-128
flowchart TB
  P[Plaintext 16 bytes] --> A0[AddRoundKey: key 0]
  A0 --> SB[SubBytes]
  SB --> SR[ShiftRows]
  SR --> MC[MixColumns]
  MC --> AK[AddRoundKey: key i]
  AK -->|rounds 1 to 9| SB
  AK --> L[Round 10: no MixColumns]
  L --> C[Ciphertext 16 bytes]
```

### Arithmetic on bytes
MixColumns treats each byte as an element of the field GF($2^8$). You need only three rules:

- **Adding** two bytes is XOR: 57 ⊕ 83 = d4.
- **Multiplying by 02** (written 02 • $x$) shifts $x$ left by one bit; if the top bit of $x$ was 1, the result is then XORed with 1b. So 02 • 63 = c6, but 02 • db = ad (db shifted gives b6, and b6 ⊕ 1b = ad).
- **Multiplying by 03** is "times 02, then add the byte itself": 03 • 53 = (02 • 53) ⊕ 53 = a6 ⊕ 53 = f5.

### Checking one round against FIPS-197
FIPS 197 publishes every intermediate value for a test key, so you can check each step. Its Appendix C.1 uses key `000102030405060708090a0b0c0d0e0f` and plaintext `00112233445566778899aabbccddeeff`.

::: {.example title="Round 1 of AES-128 on the FIPS-197 test vector"}
1. **First AddRoundKey.** XOR plaintext with key, byte by byte: 00 ⊕ 00 = 00, 11 ⊕ 01 = 10, 22 ⊕ 02 = 20, and so on. The state is `00102030405060708090a0b0c0d0e0f0`.
2. **SubBytes.** Look up each byte: S-box(00) = 63, S-box(10) = ca, S-box(20) = b7, S-box(30) = 04. The state becomes `63cab7040953d051cd60e0e7ba70e18c`. (As another check from the standard, S-box(53) = ed.)
3. **ShiftRows.** Written as a grid, the first column is 63 ca b7 04. Row 0 stays; row 1 (ca 53 60 70) rotates to 53 60 70 ca; and so on. The state becomes `6353e08c0960e104cd70b751bacad0e7`.
4. **MixColumns, first byte.** The first column is now 63 53 e0 8c. The first output byte is 02 • 63 ⊕ 03 • 53 ⊕ e0 ⊕ 8c. We have 02 • 63 = c6 and 03 • 53 = f5. Then c6 ⊕ f5 = 33, 33 ⊕ e0 = d3, and d3 ⊕ 8c = 5f. Doing all 16 bytes gives `5f72641557f5bc92f7be3b291db9f91a`.
5. **AddRoundKey.** The first round key from the key expansion is `d6aa74fdd2af72fadaa678f1d6ab76fe`. XOR gives `89d810e8855ace682d1843d8cb128fe4`, the start of round 2.
6. **Nine more rounds** give the ciphertext `69c4e0d86a7b0430d8cdb78070b4c55a`, the value printed in FIPS 197.
:::

::: {.try title="Your turn: MixColumns by hand"}
The column db 13 53 45 is a standard MixColumns test. Its first output byte is 02 • db ⊕ 03 • 13 ⊕ 53 ⊕ 45 = ad ⊕ 35 ⊕ 53 ⊕ 45 = 8e. The second output byte is 01 • db ⊕ 02 • 13 ⊕ 03 • 53 ⊕ 01 • 45. Compute it. (02 • 13 needs no 1b, because 13 is below 80.)
:::

In practice nobody codes AES by hand; you call a tested library. This checks the final value of the example and shows the avalanche effect from 2.3:

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def aes_block(key, block):
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()  # one raw block: testing only
    return enc.update(block) + enc.finalize()

key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
pt = bytes.fromhex("00112233445566778899aabbccddeeff")
ct = aes_block(key, pt)
print(ct.hex())
pt2 = bytes([pt[0] ^ 1]) + pt[1:]      # flip one bit of the plaintext
ct2 = aes_block(key, pt2)
print(ct2.hex())
diff = int.from_bytes(ct, "big") ^ int.from_bytes(ct2, "big")
print("bits changed:", bin(diff).count("1"), "of 128")
```

```text
69c4e0d86a7b0430d8cdb78070b4c55a
a556156c72876577f67f95a9d9e640a7
bits changed: 62 of 128
```

One flipped input bit changed 62 output bits, close to the ideal of half (64).

### Using AES safely: modes of operation
A block cipher encrypts only one 16-byte block. A **mode of operation** says how to encrypt longer messages. The simplest, **ECB** (electronic codebook), encrypts each block separately, so equal plaintext blocks give equal ciphertext blocks and patterns show through: an encrypted picture still shows its outline. Use ECB only for single-block tests like the one above. This record repeats one 16-byte block twice, and ECB shows it:

```python
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

key = bytes(range(16))
data = b"PASS: Roll 17 OK" * 2              # two identical 16-byte blocks
enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
ct = enc.update(data) + enc.finalize()
print(ct[:16].hex())
print(ct[16:].hex())
print("blocks equal:", ct[:16] == ct[16:])
```

```text
168d375cc771adf9392ecb8def87a018
168d375cc771adf9392ecb8def87a018
blocks equal: True
```

Eve cannot read the blocks, but she learns that they are equal. In a class list, she could see which students got the same result.

**GCM** (Galois/Counter Mode) is the usual choice today. It encrypts and also adds an **authentication tag**, a short value that lets the receiver detect any change to the ciphertext. Each message needs a fresh **nonce** ("number used once"). This is Lab 3, conventional (symmetric) cryptography:

```python
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

key = bytes(range(16))     # demo only; real code: AESGCM.generate_key(bit_length=128)
nonce = bytes(12)          # demo only; real code: os.urandom(12), never reused with a key
aes = AESGCM(key)
ct = aes.encrypt(nonce, b"Exam at 10 am", None)
print(len(ct), "bytes:", ct.hex())
print(aes.decrypt(nonce, ct, None))
bad = bytes([ct[0] ^ 1]) + ct[1:]      # an attacker flips one bit
try:
    aes.decrypt(nonce, bad, None)
except InvalidTag:
    print("tampered ciphertext rejected")
```

```text
29 bytes: 0caee63eb9fad2acd2b95a090d70b9cc6cff3c3580ac0e3bdc5afc7f3f
b'Exam at 10 am'
tampered ciphertext rejected
```

The 13-byte message became 29 bytes: 13 bytes of ciphertext plus a 16-byte tag. The fixed key and nonce make the output repeatable for these notes; real programs must generate them randomly.

| Criterion | DES | 3DES | AES |
|---|---|---|---|
| Year standardized | 1977 | 1998 to 1999 [verify] | 2001 |
| Structure | Feistel, 16 rounds | Three DES passes, 48 rounds | Substitution-permutation, 10/12/14 rounds |
| Block size | 64 bits | 64 bits | 128 bits |
| Key size | 56 bits | 112 or 168 bits | 128, 192 or 256 bits |
| Speed in software | Moderate | Slow | Fast (and built into most CPUs) |
| Security today | Broken by brute force | Legacy only | No practical attack known |

::: misconception
**"AES is secure, so any program that uses AES is secure."** Students often think the algorithm is the whole story. ECB mode leaks patterns, a reused GCM nonce can reveal plaintext and allow forgery, and a key stored in the source code is no secret at all. Choose a safe mode, random nonces, and protect the key.
:::

::: keyidea
AES repeats SubBytes (confusion), ShiftRows and MixColumns (diffusion) and AddRoundKey (the key) on a 4 × 4 byte state for 10, 12 or 14 rounds, and it must be used in a safe mode such as GCM.
:::

::: check
1. Name the AES step that provides non-linearity, and the two steps that provide diffusion.
2. Why does the last AES round omit MixColumns, and does this weaken AES?
3. An app encrypts each 16-byte record of a student database with AES-ECB under one key. Two students have identical records. What does Eve learn, and what should the app use instead?
:::

## 2.6 Public key encryption
Every cipher so far needs Asha and Bikash to share a secret key *before* they talk. How does a customer in Biratnagar share a key with an online shop in Kathmandu she has never visited? And with 100 people who each want a private line to every other, $100 \times 99 / 2 = 4950$ secret keys are needed, each delivered safely. This is the **key distribution problem**. In 1976 Whitfield Diffie and Martin Hellman published a way out.

::: definition
In **public key** (asymmetric) **encryption** each user has a key pair: a **public key**, published for everyone, and a **private key**, kept secret. What is encrypted with one key of the pair can be decrypted only with the other, and the private key cannot feasibly be computed from the public key.
:::

In plain words: Bikash gives everyone an open padlock (his public key) but keeps the only key that opens it (his private key). Anyone can lock a box for him; only he can open it (Figure 2.9).

```mermaid
%% caption: Figure 2.9 — Public key encryption
flowchart LR
  P[Plaintext] --> E[Encrypt with Bikash's public key]
  E --> C[Ciphertext]
  C --> D[Decrypt with Bikash's private key]
  D --> P2[Plaintext]
```

The idea rests on a **one-way function**: easy to compute, but infeasible to reverse. Multiplying two large primes is easy; **factoring** the product back into the primes is, as far as anyone knows, infeasible for numbers of 600 or more decimal digits. A **trapdoor** one-way function becomes easy to reverse for someone who holds a secret (the trapdoor), and that secret is the private key.

### RSA
**RSA**, named after Ron Rivest, Adi Shamir and Leonard Adleman, who published it in 1977 to 1978, is the best-known public key system. Its security rests on the difficulty of factoring.

**Key generation:**

1. Choose two large primes $p$ and $q$, and compute $n = p \times q$.
2. Compute $\varphi(n) = (p - 1)(q - 1)$, the number of values below $n$ that share no factor with it.
3. Choose $e$ with $1 < e < \varphi(n)$ and gcd($e$, $\varphi(n)$) = 1.
4. Find $d$ with $e \times d \bmod \varphi(n) = 1$. $d$ is the **modular inverse** of $e$, found with the extended Euclidean algorithm.
5. The public key is $(e, n)$; the private key is $d$ (and $p$, $q$, $\varphi(n)$ are destroyed or kept secret).

**Encryption and decryption** of a message number $m$ with $0 \le m < n$:

$$c = m^e \bmod n \qquad m = c^d \bmod n$$

Here $m$ is the plaintext as a number, $c$ the ciphertext, $e$ the public exponent, $d$ the private exponent and $n$ the modulus. Decryption works because of a result from number theory (Euler's theorem, not needed for the exam): $m^{ed} \bmod n = m$ whenever $e \times d \bmod \varphi(n) = 1$. Eve knows $n$ and $e$; to find $d$ she needs $\varphi(n)$, and to get $\varphi(n)$ she must factor $n$.

To compute large powers by hand, use **square-and-multiply**: write the exponent as a sum of powers of 2, square repeatedly, reduce mod $n$ after each step, and multiply the needed squares together.

::: {.example title="RSA with small primes, by hand"}
Bikash chooses $p = 5$ and $q = 11$.

1. **Modulus.** $n = 5 \times 11 = 55$ and $\varphi(n) = 4 \times 10 = 40$.
2. **Public exponent.** $e = 3$ works, because gcd(3, 40) = 1.
3. **Private exponent.** Extended Euclid: 40 = 13 × 3 + 1, so 1 = 40 − 13 × 3. Then $d = -13 \bmod 40 = 27$. Check: $3 \times 27 \bmod 40 = 1$ (81 = 2 × 40 + 1).
4. **Keys.** Public key (3, 55); private key 27.
5. **Encrypt.** Asha sends $m = 9$: $9^{3} \bmod 55 = 14$, because $9^3$ = 729 and 729 = 13 × 55 + 14. So $c = 14$.
6. **Decrypt by square-and-multiply.** 27 = 16 + 8 + 2 + 1. Squares: $14^{2} \bmod 55 = 31$; $31^{2} \bmod 55 = 26$ (this is $14^4$); $26^{2} \bmod 55 = 16$ ($14^8$); $16^{2} \bmod 55 = 36$ ($14^{16}$). Multiply: $36 \times 16 \bmod 55 = 26$; $26 \times 31 \bmod 55 = 36$; $36 \times 14 \bmod 55 = 9$.
7. **Result.** $14^{27} \bmod 55 = 9$: Bikash recovers Asha's message.
:::

The same method in Python works through the bits of the exponent from the lowest. It multiplies the squares in a different order from step 6, but multiplication mod $n$ does not depend on order, so the answer is the same:

```python
def power_mod(base, exp, n):
    result, square = 1, base % n
    for bit in reversed(bin(exp)[2:]):      # bits of exp, lowest first
        if bit == "1":
            result = result * square % n    # multiply in the squares we need
            print("  use", square, "-> result", result)
        square = square * square % n        # next square
    return result

print(power_mod(14, 27, 55))
```

```text
  use 14 -> result 14
  use 31 -> result 49
  use 16 -> result 14
  use 36 -> result 9
9
```

The four squares used, 14, 31, 16 and 36, are exactly $14^1$, $14^2$, $14^8$ and $14^{16}$ from step 6. By hand (step 6) that is four squarings and three multiplications in place of 26 multiplications, and for a 2048-bit exponent this is the difference between milliseconds and forever.

::: {.try title="Your turn: RSA key pair"}
Take $p = 7$, $q = 13$ and $e = 5$. Then $n = 91$ and $\varphi(n) = 72$. Extended Euclid starts: 72 = 14 × 5 + 2, and 5 = 2 × 2 + 1. Finish it to find $d$, check $e \times d \bmod 72 = 1$, and encrypt $m = 10$.
:::

::: {.interactive file="rsa-toy.html"}
Enter $p = 5$, $q = 11$, $e = 3$, $m = 9$, and predict $c$ and $d$ before you press Generate. Then try $e = 5$ with the same primes: predict why the page refuses it. Finally use the Diffie-Hellman panel with the numbers from the next example and predict the shared key.
:::

This is Lab 2. Python's `pow(e, -1, phi)` computes the modular inverse, and `pow(m, e, n)` does square-and-multiply internally. These are the classic textbook numbers $p = 61$, $q = 53$:

```python
p, q, e = 61, 53, 17
n = p * q
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)            # modular inverse (Python 3.8+)
m = 65
c = pow(m, e, n)               # encrypt with the public key (e, n)
print("n =", n, " phi =", phi, " d =", d)
print("encrypt", m, "->", c)
print("decrypt", c, "->", pow(c, d, n))   # decrypt with the private key d
```

```text
n = 3233  phi = 3120  d = 2753
encrypt 65 -> 2790
decrypt 2790 -> 65
```

Does decryption really undo encryption for *every* message? For the small key of the example, Python can check all 55 possible messages:

```python
n, e, d = 55, 3, 27
print(all(pow(pow(m, e, n), d, n) == m for m in range(n)))
```

```text
True
```

Real RSA uses an $n$ of at least 2048 bits (about 617 decimal digits) [verify]. "Textbook" RSA as above is also unsafe in practice: the same message always gives the same ciphertext, so Eve can test guesses. Real systems add random **padding** before encrypting; OAEP is the standard random padding scheme for RSA encryption, and PSS (used in 2.7) is the one for signatures. RSA is also far slower than AES, so it is used for small things: keys and signatures.

### Diffie-Hellman key exchange
Diffie and Hellman solved a slightly different problem: two people agree on a shared secret key over a public channel, without sending the key at all.

::: definition
In the **Diffie-Hellman key exchange**, both parties agree on public values $p$ (a large prime) and $g$ (a generator: a number whose powers mod $p$ produce every value from 1 to $p - 1$). Asha picks a secret $a$ and sends $A = g^a \bmod p$; Bikash picks a secret $b$ and sends $B = g^b \bmod p$. Each then computes the same shared key $s = B^a \bmod p = A^b \bmod p$.
:::

Both get the same $s$ because $(g^b)^a = (g^a)^b = g^{ab}$. Eve sees $p$, $g$, $A$ and $B$, but to find $s$ she must recover $a$ from $A$, the **discrete logarithm problem**, which is infeasible for large $p$. Figure 2.10 shows the messages.

```mermaid
%% caption: Figure 2.10 — Diffie-Hellman key exchange
sequenceDiagram
  participant A as Asha (secret a)
  participant B as Bikash (secret b)
  A->>B: p, g, A = g^a mod p
  B->>A: B = g^b mod p
  Note over A: s = B^a mod p
  Note over B: s = A^b mod p
```

::: {.example title="Diffie-Hellman with p = 23 and g = 5"}
Asha picks $a = 6$; Bikash picks $b = 15$.

1. **Asha's public value.** $5^{2} \bmod 23 = 2$, so $5^4$ gives $2^2 = 4$, and $5^6 = 5^4 \times 5^2$: $4 \times 2 \bmod 23 = 8$. So $A = 8$, that is $5^{6} \bmod 23 = 8$.
2. **Bikash's public value.** $5^{15} \bmod 23 = 19$, so $B = 19$.
3. **Asha's key.** $19^{2} \bmod 23 = 16$; $16^{2} \bmod 23 = 3$ (this is $19^4$); $3 \times 16 \bmod 23 = 2$. So $19^{6} \bmod 23 = 2$.
4. **Bikash's key.** $8^{15} \bmod 23 = 2$. Both hold $s = 2$; Eve saw only 23, 5, 8 and 19.
:::

```python
p, g = 23, 5                   # public: everyone may know these
a, b = 6, 15                   # secret: Asha keeps a, Bikash keeps b
A, B = pow(g, a, p), pow(g, b, p)
print("Asha sends", A, "and Bikash sends", B)
print("Asha's key:", pow(B, a, p), " Bikash's key:", pow(A, b, p))
```

```text
Asha sends 8 and Bikash sends 19
Asha's key: 2  Bikash's key: 2
```

Diffie-Hellman has one serious weakness: neither side knows *who* sent the other value. In a **man-in-the-middle attack**, Eve sits between them, runs one exchange with Asha and another with Bikash, and reads everything that passes. The cure is to authenticate the values with digital signatures and certificates (2.7).

| Criterion | Symmetric (DES, AES) | Asymmetric (RSA, Diffie-Hellman) |
|---|---|---|
| Keys | One shared secret key | A public and private key pair per user |
| Keys for $n$ users | $n(n-1)/2$ | $n$ pairs |
| Speed | Very fast | Much slower |
| Key distribution | Hard: needs a secure channel first | Public keys can be published |
| Security based on | Confusion and diffusion, key length | Hard maths problems (factoring, discrete logarithm) |
| Main use | Bulk data | Key exchange, digital signatures |

::: misconception
**"Public key encryption replaced symmetric encryption."** It is tempting because it solves key distribution. But it is much slower, so real systems combine both: public key methods exchange a fresh AES key, and AES encrypts the data (2.7).
:::

::: keyidea
Public key cryptography uses a key pair, so that strangers can send secrets and agree on keys over open networks; RSA rests on factoring and Diffie-Hellman on the discrete logarithm.
:::

::: check
1. In RSA, which values are public and which are private? What would Eve gain if she could factor $n$?
2. Why must $e$ share no factor with $\varphi(n)$? Use $p = 5$, $q = 11$, $e = 5$ to explain.
3. Explain how Eve can attack an unauthenticated Diffie-Hellman exchange.
:::

## 2.7 Uses of encryption
You download a banking app update. How does your phone know it really came from the bank and was not changed on the way? Encryption alone hides data; it does not prove where data came from. This topic builds the tools that do: hashes, MACs, digital signatures and certificates. They are the controls Unit 1 promised for detecting modification and fabrication.

### Cryptographic hash functions
::: definition
A **cryptographic hash function** maps a message of any length to a short fixed-length value, the **hash** or **message digest**, such that it is infeasible to find a message with a given hash (**one-way**), and infeasible to find two different messages with the same hash (**collision-resistant**).
:::

In plain words: a hash is a fingerprint of data. Anyone can compute it, there is no key, and a tiny change gives a completely different fingerprint:

```python
import hashlib
import hmac

for msg in [b"Pay Ram Rs 500", b"Pay Ram Rs 5000"]:
    print(hashlib.sha256(msg).hexdigest()[:16], msg.decode())
tag = hmac.new(b"Jefe", b"what do ya want for nothing?", hashlib.sha256)
print(tag.hexdigest())
```

```text
6347627058f1a41f Pay Ram Rs 500
3de0ad87d6a606ba Pay Ram Rs 5000
5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843
```

The first two lines show the first 16 hex digits of the SHA-256 hashes; the third line is explained under MACs. **SHA-256** gives a 256-bit hash. Older hashes are broken: practical collisions were found for **MD5** in 2004 and for **SHA-1** in 2017, so they must not be used for signatures [verify]. SHA-2 (which includes SHA-256) and SHA-3 are the current standards (2026).

### Message authentication codes (keyed hashes)
Unit 1 noted the weakness of a plain hash: an attacker who changes the data simply computes a new hash. The fix is to mix a secret key into the hash.

::: definition
A **message authentication code (MAC)** is a short value computed from a message and a shared secret key. The receiver, who has the same key, recomputes it; a match shows that the message is unchanged and came from someone holding the key. **HMAC** is the standard way to build a MAC from a hash function.
:::

The third line of the output above is HMAC-SHA256 with the key `Jefe` and the message "what do ya want for nothing?", a published test case from RFC 4231, so you can check your own implementation against it. Eve can change the message, but without the key she cannot compute the matching MAC. Here is Unit 1's marks example again, now with a key. The college sends each record with its HMAC. Eve changes the marks, but without the key the best she can attach is a plain hash, which does not match:

```python
import hashlib
import hmac

key = b"college-secret-2026"           # shared by college and university only
def tag(data):
    return hmac.new(key, data, hashlib.sha256).hexdigest()

sent = b"Roll 17: 68 marks"
t = tag(sent)                           # college sends record + t
forged = b"Roll 17: 98 marks"
eve_t = hashlib.sha256(forged).hexdigest()   # no key: Eve's best is a plain hash
print("genuine record accepted:", hmac.compare_digest(t, tag(sent)))
print("forged record accepted: ", hmac.compare_digest(eve_t, tag(forged)))
```

```text
genuine record accepted: True
forged record accepted:  False
```

`hmac.compare_digest` compares in constant time, so the time taken does not leak how many characters matched. However, both sides hold the same key, so a MAC cannot prove to a judge *which* of them made it.

### Digital signatures
::: definition
A **digital signature** is a value computed from a message with the signer's private key, which anyone can check with the signer's public key. A good signature is **unforgeable** (only the private key holder can make it), **authentic** (anyone can verify who signed), **not alterable** (any change to the message is detected) and **not reusable** (a signature on one message cannot be moved to another message). Together these give **non-repudiation** (the signer cannot later deny signing).
:::

With RSA, signing is "encrypting" with the private key. To sign a long document, the signer first hashes it and signs only the hash, because RSA is slow and the hash is short (Figure 2.11). The verifier hashes the received document, "decrypts" the signature with the public key, and compares.

```mermaid
%% caption: Figure 2.11 — Signing and verifying a document
flowchart LR
  M[Document] --> H1[Hash]
  H1 --> S[Sign with private key]
  S --> SIG[Signature]
  M --> H2[Verifier hashes document]
  SIG --> V[Check with public key]
  H2 --> CMP{Equal?}
  V --> CMP
```

::: {.example title="Signing a hash with the small RSA key"}
Bikash's key from 2.6: $n = 55$, $e = 3$, private $d = 27$. His document's hash, reduced to a number below 55, is $h = 13$.

1. **Sign.** $s = h^d \bmod n$: $13^{27} \bmod 55 = 7$. Bikash sends the document with signature 7.
2. **Verify.** Asha computes $s^e \bmod n$: $7^{3} \bmod 55 = 13$ (343 = 6 × 55 + 13), and hashes the document herself. Both give 13, so the signature is valid.
3. **Forgery fails.** If Eve changes the document, its hash changes, and she cannot produce the matching signature without $d$.
:::

A signature proves who signed, not that what was signed is safe. In the SolarWinds attack (Unit 1) the malicious code was added inside the company's build system before signing, so the update carried a valid signature.

::: {.try title="Your turn: verify a signature"}
With the same public key (3, 55), Bikash's signature on another document is $s = 2$, and Asha's hash of the document she received is 8. Is the signature valid? The first step: $2^3 = 8$.
:::

Real signatures use 2048-bit keys and padding. Here the `cryptography` package signs a marksheet and rejects a changed copy:

```python
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.exceptions import InvalidSignature

key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
pss = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH)
doc = b"Marksheet: Sita, MCA 154, grade A"
sig = key.sign(doc, pss, hashes.SHA256())          # hash, then sign with the private key
print("signature:", len(sig), "bytes")
for text in [doc, b"Marksheet: Sita, MCA 154, grade B"]:
    try:
        key.public_key().verify(sig, text, pss, hashes.SHA256())
        print("valid  ", text.decode())
    except InvalidSignature:
        print("INVALID", text.decode())
```

```text
signature: 256 bytes
valid   Marksheet: Sita, MCA 154, grade A
INVALID Marksheet: Sita, MCA 154, grade B
```

### Key exchange: combining the tools
Real protocols combine everything (Figure 2.12). To send Bikash a large file, Asha generates a random **session key** (a key used for one session only), encrypts the file with AES under that key, and encrypts the session key with Bikash's public key. This is **hybrid encryption**: public key methods for the small key, symmetric encryption for the bulk data. If Asha also signs the session key with her private key, Bikash knows it came from her. HTTPS, Unit 5's TLS, does the same, usually with a Diffie-Hellman exchange signed by the server.

```mermaid
%% caption: Figure 2.12 — Hybrid encryption
flowchart LR
  K[Random AES session key] --> RSA[Encrypt with Bikash's public key]
  F[Large file] --> AES[Encrypt with AES session key]
  K --> AES
  RSA --> OUT[Send both to Bikash]
  AES --> OUT
```

### Certificates and PKI
Public key methods have one gap: how does Asha know that a public key really belongs to Bikash? If Eve publishes her own key under Bikash's name, Asha encrypts for Eve. This is the man-in-the-middle attack again.

::: definition
A **certificate** (public key certificate) is a document that binds a name to a public key and is digitally signed by a trusted **certification authority (CA)**. A **public key infrastructure (PKI)** is the set of CAs, policies, procedures and software that issue, store and revoke certificates.
:::

A certificate in the common **X.509** format contains the subject's name, the subject's public key, the issuing CA's name, a validity period, a serial number and the CA's signature. Your browser checks a **chain of trust** (Figure 2.13): the server's certificate is signed by an intermediate CA, whose certificate is signed by a **root CA**. Root CA certificates are self-signed and come preinstalled in your operating system or browser, so trust starts there. A certificate whose private key was stolen is **revoked**, and browsers check revocation lists or ask the CA online.

```mermaid
%% caption: Figure 2.13 — A certificate chain of trust
flowchart TB
  R[Root CA: self-signed, preinstalled] -->|signs| I[Intermediate CA]
  I -->|signs| S[Server: bank website]
  S -->|presents to| B[Your browser]
```

In Nepal, the Electronic Transactions Act 2063 (2008) gives digital signatures legal force and provides for licensed certification authorities under a Controller of Certification [verify]. Unit 7 returns to this law.

| Criterion | Hash | MAC (HMAC) | Digital signature |
|---|---|---|---|
| Key used | None | Shared secret key | Private key to sign, public key to verify |
| Detects change | Only if the hash itself is safe | Yes | Yes |
| Proves origin | No | Yes, to the other key holder | Yes, to anyone |
| Non-repudiation | No | No (both hold the key) | Yes |
| Speed | Fastest | Fast | Slow |
| Example | File download checksum | API request authentication | Signed app update, certificate |

::: misconception
**"Hashing is a kind of encryption."** Both scramble data, so students mix them up. Encryption is reversible with a key; a hash has no key and cannot be reversed. A hash on its own gives neither secrecy nor proof of origin.
:::

::: keyidea
Hashes detect change, MACs add a shared key to prove origin between two parties, digital signatures prove origin to anyone, and certificates signed by CAs tell you whose public key you hold.
:::

::: check
1. A software site publishes the SHA-256 hash of its installer on the same web page as the download. Against what does this protect, and against what does it not?
2. Two banks exchange payment files. Should they protect them with an HMAC or a digital signature if either bank might later deny sending a file? Explain.
3. Your browser shows a certificate warning for your bank's site on hostel Wi-Fi. What attack might be happening, and why does the certificate prevent it from succeeding silently?
:::

## Connections
Unit 1 named the threats; this unit supplies the main technical control against three of them. Encryption (2.1 to 2.6) defends confidentiality against **interception**. Hashes, MACs and digital signatures (2.7) detect **modification** and **fabrication**, and complete the hash fingerprint example from 1.4. The man-in-the-middle attack is fabrication and interception together.

Later units build on these tools. Unit 3 uses hashes to store passwords and keys to authenticate users, and asks how a program can keep keys safe. Unit 4 encrypts sensitive database fields. Unit 5 assembles this unit's parts into real protocols: PGP and S/MIME sign and encrypt e-mail, SSL/TLS (the S in HTTPS) uses certificates, Diffie-Hellman and AES-GCM, and IPSec encrypts whole network packets. Unit 7 returns to the legal status of digital signatures in Nepal.

In industry, nobody invents ciphers: engineers choose tested libraries, safe modes and key lengths, and spend most of their effort on key management. Every bank app, eSewa payment and software update you use depends on the ideas in this unit.

## Summary
- A cipher turns plaintext into ciphertext under the control of a key; by Kerckhoffs's principle, security must depend only on the key.
- Substitution ciphers (Caesar, monoalphabetic, Vigenère) change letters and fall to frequency analysis; the one-time pad is perfectly secret but needs a random, never-reused key as long as the message.
- Transposition ciphers move letters without changing them; they are weak alone but provide diffusion inside product ciphers.
- A good cipher combines confusion and diffusion over many rounds, is public and well studied, and has a key too long to search.
- DES is a 16-round Feistel cipher with a 64-bit block and a 56-bit key; the key was found by brute force in 1998, and 3DES (EDE, about 112-bit strength) extended its life.
- AES encrypts 128-bit blocks with 128-, 192- or 256-bit keys in 10, 12 or 14 rounds of SubBytes, ShiftRows, MixColumns and AddRoundKey, and must be used in a safe mode such as GCM.
- Public key cryptography uses a key pair: RSA rests on the difficulty of factoring $n = pq$, and Diffie-Hellman lets two parties agree on a key over an open channel.
- Hashes detect change, MACs prove origin between key holders, digital signatures prove origin to anyone with non-repudiation, and CA-signed certificates bind names to public keys.

## Key terms
| Term | Meaning |
|---|---|
| Plaintext / ciphertext | The readable message / its encrypted form |
| Key | The secret value that controls a cipher |
| Cryptanalysis | Breaking a cipher without being given the key |
| Substitution cipher | Replaces each letter with another, keeping the order |
| One-time pad | Random key as long as the message, used once; perfectly secret |
| Transposition | Rearranges letter positions without changing the letters |
| Confusion | Makes the key-to-ciphertext relationship complex |
| Diffusion | Spreads each plaintext bit over many ciphertext bits |
| Block cipher | Encrypts a fixed-size block as one unit |
| Symmetric cipher | Uses the same secret key to encrypt and decrypt |
| DES | 16-round Feistel cipher: 64-bit block, 56-bit key |
| Triple DES | DES applied three times, encrypt-decrypt-encrypt |
| AES | Rijndael: 128-bit block, 128/192/256-bit key, 10/12/14 rounds |
| Public key encryption | Key pair: public key published, private key secret |
| Diffie-Hellman key exchange | Two parties agree on a shared key over a public channel |
| Cryptographic hash function | Fixed-length, one-way, collision-resistant fingerprint |
| Message authentication code | Keyed checksum proving integrity and origin between key holders |
| Digital signature | Private-key value anyone can verify; gives non-repudiation |
| Certificate | CA-signed binding of a name to a public key |

## Practice questions

### Short answer
**Q1.** Define plaintext, ciphertext and key. *[2 marks · Remember]*

**Q2.** Encrypt `HELP` with the Caesar cipher, $k = 3$. *[2 marks · Apply]*

**Q3.** State Kerckhoffs's principle. *[2 marks · Remember]*

**Q4.** Distinguish confusion from diffusion. *[2 marks · Understand]*

**Q5.** Why was DES's key length its main weakness? *[2 marks · Understand]*

**Q6.** Unit 1 stored a hash of a student's marks to detect changes. Why does an HMAC protect better than that plain hash? *[2 marks · Analyze]* *(links Unit 1)*

**Q7.** Encrypt $m = 4$ with the RSA public key $(e, n) = (3, 55)$. *[2 marks · Apply]*

### Medium answer
**Q8.** Explain the Feistel structure with a diagram, and show why decryption uses the same algorithm as encryption. *[5 marks · Understand]*

**Q9.** Describe the four steps of an AES round and the role of each in confusion and diffusion. *[5 marks · Understand]*

**Q10.** Using $p = 3$, $q = 11$ and $e = 7$, generate an RSA key pair, encrypt $m = 5$ and decrypt the result. Show your working. *[5 marks · Apply]*

**Q11.** Carry out a Diffie-Hellman exchange with $p = 11$, $g = 2$, $a = 3$ and $b = 4$. What does an eavesdropper see, and what weakness remains? *[5 marks · Apply]*

**Q12.** Compare substitution and transposition ciphers, and explain how a cryptanalyst can tell from the ciphertext alone which kind was used. *[5 marks · Analyze]*

### Long answer
**Q13.** Explain the structure of DES, including its round function. Evaluate why DES was replaced, why Double DES was never used, and why AES rather than 3DES is the choice today. *[10 marks · Evaluate]*

**Q14.** Explain hash functions, MACs, digital signatures and certificates. Using the SolarWinds case from Unit 1, evaluate what a code signature proves about a software update and what it does not. *[10 marks · Evaluate]* *(links Unit 1)*

**Q15.** *Case study.* A college in Pokhara sends exam marks to the university over the internet, and the university later issues marksheets that employers must be able to check online. Today the marks travel as a plain spreadsheet by e-mail. Using the C-I-A goals and threat classes from Unit 1, identify the threats, and design a solution with this unit's tools: say which algorithm or mechanism protects each goal, how keys are distributed, and how an employer verifies a marksheet. *[10 marks · Create]* *(links Unit 1)*

## Answers

### Before you start
1. Confidentiality is broken; this is interception (unauthorized access to an asset).
2. A hash has no key, so anyone can compute it. An attacker who changes the marks could also compute and store a new matching hash, and the change would go unnoticed.
3. $17 \bmod 5 = 2$; 1011 ⊕ 0110 = 1101; gcd(12, 18) = 6.

### 2.1 Substitution ciphers
1. The Caesar cipher has only 25 useful keys, so trying them all is quick. The monoalphabetic cipher has $26!$ (about $2^{88}$) keys, far too many to try. Both keep each plaintext letter mapped to one ciphertext letter, so letter frequencies show through and frequency analysis breaks both.
2. XORing the two ciphertexts cancels the key and gives the XOR of the two plaintexts. Language patterns in the two messages then let Eve recover both, so reuse destroys the pad's secrecy.
3. A one-time pad: the key is random, as long as the message, and used once.

**Your turn:** After C and I: C (2) + Y (24) = 26 − 26 = 0 (A); U (20) + K (10) = 30 − 26 = 4 (E); R (17) + E (4) = 21 (V); I (8) + Y (24) = 32 − 26 = 6 (G); T (19) + K (10) = 29 − 26 = 3 (D); Y (24) + E (4) = 28 − 26 = 2 (C). So `SECURITY` with key `KEY` gives `CIAEVGDC`.

### 2.2 Transpositions
1. A transposition cipher. It moves letters without changing them, so the ciphertext keeps the letter frequencies of English. A substitution would have shifted the high counts to other letters.
2. $8! = 40320$ orders. A computer tries them all in a fraction of a second, and anagramming common pairs narrows them faster still.
3. The substitution hides the letters (confusion), and the transposition then spreads them (diffusion). Frequency analysis is defeated because letters are changed, and anagramming fails because the letters no longer form recognizable pairs. Eve must undo both steps at once.

**Your turn:** The key `CAT` puts A first, C second and T third. Column A reads EMTEBR, column C reads MTAHIA, column T reads EETLRY. So `MEETMEATTHELIBRARY` under key `CAT` gives `EMTEBR MTAHIA EETLRY`.

### 2.3 Making "good" encryption algorithms
1. Characteristic 4: errors in ciphering should not propagate and corrupt the rest of the message.
2. Confusion makes the link between key and ciphertext complex; diffusion spreads each plaintext bit over many ciphertext bits. Substitution supplies confusion; transposition supplies diffusion.
3. The claim fails. By Kerckhoffs's principle, a cipher must be safe even when everything but the key is known, because algorithms leak through reverse engineering. A secret algorithm has not been analyzed by competent experts or stood the test of time in public use, two of Pfleeger's three signs. A patent also publishes the design, so it is not even secret. A standard, public algorithm such as AES is the safer choice.

### 2.4 The Data Encryption Standard
1. Decryption never inverts $F$. It recomputes $F(L_i, K_i)$ from values it already has (the new left half equals the old right half) and XORs it away, and XOR undoes itself.
2. A meet-in-the-middle attack encrypts the plaintext under all $2^{56}$ first keys, decrypts the ciphertext under all $2^{56}$ second keys, and matches the middle values. That costs about $2^{57}$ operations, not $2^{112}$, so Double DES is barely stronger than DES.
3. With K1 = K2 = K3 the first encryption and the decryption cancel, so 3DES equals single DES. New 3DES equipment could then work with old DES equipment by using one key three times.

**Your turn:** Round 2: 1001 ⊕ 1110 = 0111, which is 7; S[7] = 8 = 1000. $L_2$ = 1001, and $R_2$: 1100 ⊕ 1000 = 0100. The final swap outputs $R_2 L_2$, so the ciphertext is `0100 1001`.

### 2.5 The AES encryption algorithm
1. SubBytes provides non-linearity (confusion). ShiftRows and MixColumns provide diffusion.
2. MixColumns is linear and uses no key, so in the last round it could be moved past the final AddRoundKey (by changing that round key) and then undone by anyone; it would add no security. Leaving it out also lets decryption be written in the same order as encryption. It does not weaken AES.
3. ECB gives identical ciphertext for identical plaintext blocks, so Eve learns that the two records are equal (and can spot repeats in general). The app should use an authenticated mode such as AES-GCM with a fresh random nonce for each record.

**Your turn:** 02 • 13 = 26 (13 is below 80, so just shift), and 03 • 53 = f5. So db ⊕ 26 = fd, fd ⊕ f5 = 08, and 08 ⊕ 45 = 4d. The second output byte is 4d.

### 2.6 Public key encryption
1. Public: $e$ and $n$. Private: $d$, and also $p$, $q$ and $\varphi(n)$. If Eve factored $n$ into $p$ and $q$, she could compute $\varphi(n)$ and then $d$, the private key, and read every message.
2. $d$ exists only if gcd($e$, $\varphi(n)$) = 1. With $p = 5$, $q = 11$, $\varphi(n) = 40$, and gcd(5, 40) = 5, so no $d$ satisfies $5 \times d \bmod 40 = 1$ ($5d$ always ends in 0 or 5), and messages could not be decrypted uniquely.
3. Eve intercepts Asha's value and sends Bikash her own, and does the same in the other direction. She then shares one key with Asha and another with Bikash, decrypts each message, reads or changes it, and re-encrypts it for the other side. Neither notices, because the values are not authenticated.

**Your turn:** Working back: 1 = 5 − 2 × 2 = 5 − 2 × (72 − 14 × 5) = 29 × 5 − 2 × 72, so $d = 29$. Check: $5 \times 29 \bmod 72 = 1$ (145 = 2 × 72 + 1). Encrypt: $10^{5} \bmod 91 = 82$, so $c = 82$.

### 2.7 Uses of encryption
1. It protects against accidental corruption and against a changed copy of the installer on another download site, if the hash is read from the real site. It does not protect against an attacker who controls the web page: he replaces both the installer and the hash. A digital signature checked with the vendor's certified public key is needed for that.
2. A digital signature. With an HMAC both banks hold the same key, so either could have made the MAC and the sender can deny it. Only the sender's private key can make a signature, which gives non-repudiation.
3. A man-in-the-middle attack: someone on the Wi-Fi is presenting their own public key for the bank's name. They cannot get a CA to sign a certificate for the bank's name, so the browser's chain-of-trust check fails and it warns you instead of connecting silently.

**Your turn:** $2^{3} \bmod 55 = 8$, which equals Asha's hash 8, so the signature is valid.

### Practice questions
**Q1.** Plaintext is the original, readable message. Ciphertext is the scrambled message produced by encryption. The key is the secret value that controls the cipher, so that only those who hold it can decrypt.

**Q2.** H (7) + 3 = 10 (K), E (4) + 3 = 7 (H), L (11) + 3 = 14 (O), P (15) + 3 = 18 (S). Ciphertext: `KHOS`.

**Q3.** A cipher must remain secure even if everything about it, except the key, is public. Security must depend only on the secrecy of the key.

**Q4.** Confusion makes the relationship between the key and the ciphertext complex, so the key cannot be worked out. Diffusion spreads each plaintext bit over many ciphertext bits, hiding plaintext patterns. S-boxes give confusion; permutations give diffusion.

**Q5.** A 56-bit key allows only $2^{56}$ keys, about $7.2 \times 10^{16}$. Special hardware could try them all: in 1998 the EFF's Deep Crack found a DES key in about 56 hours. The design was sound, but brute force succeeded.

**Q6.** Anyone can compute a plain hash, so an attacker who changes the marks can store a new matching hash. An HMAC needs the secret key, so without it the attacker cannot produce a valid code for the changed marks, and the change is detected.

**Q7.** $4^{3} \bmod 55 = 9$, since $4^3$ = 64 = 55 + 9. So $c = 9$.

**Q8.** Marking points:

- Block split into halves $L$ and $R$; round equations $L_i = R_{i-1}$, $R_i = L_{i-1} \oplus F(R_{i-1}, K_i)$ (1.5 marks)
- Labelled diagram of one round (1 mark)
- Decryption: $R_{i-1} = L_i$ is known, so $F$ is recomputed and XORed away; same procedure with subkeys reversed (1.5 marks)
- Consequence: $F$ need not be invertible; one circuit for both directions; DES as an example (1 mark)

Model answer: A Feistel cipher splits each block into a left half $L$ and a right half $R$ and runs several rounds. In round $i$ the new left half is the old right half, $L_i = R_{i-1}$, and the new right half is $R_i = L_{i-1} \oplus F(R_{i-1}, K_i)$, where $F$ is the round function and $K_i$ the subkey (draw Figure 2.5: $R$ goes into $F$ with $K$; $F$'s output is XORed into $L$; the halves change places). After the last round the halves are swapped once more. For decryption, the receiver knows $L_i$, which equals $R_{i-1}$, the input to $F$ in that round. So he computes $F(L_i, K_i)$ again and XORs it with $R_i$; because $x \oplus y \oplus y = x$, this gives $L_{i-1}$. Running the rounds with the subkeys in reverse order therefore undoes the encryption, using the same procedure. For example, in the toy cipher of this unit, plaintext `1001 0110` with keys 1011, 0110, 1101 becomes `1110 1101`, and the same code with keys 1101, 0110, 1011 returns `1001 0110`. Two benefits follow. $F$ never has to be inverted, so it can be any function, even one that loses information, which helps confusion. And one circuit or program serves for both directions. DES uses 16 Feistel rounds.

**Q9.** Marking points:

- State as a 4 × 4 byte grid; round count by key size (1 mark)
- SubBytes: S-box substitution of every byte, non-linear, confusion (1 mark)
- ShiftRows: row $r$ rotated left by $r$, diffusion across columns (1 mark)
- MixColumns: matrix multiplication of each column in GF($2^8$), diffusion within columns; omitted in last round (1 mark)
- AddRoundKey: XOR with round key from key expansion; only step using the key (1 mark)

Model answer: AES arranges the 16-byte block as a 4 × 4 grid of bytes called the state and runs 10, 12 or 14 rounds for 128-, 192- or 256-bit keys, after one initial AddRoundKey. **SubBytes** replaces each byte with another from a fixed 256-entry S-box built from inversion in GF($2^8$). It is the only non-linear step and provides confusion; for example S-box(53) = ed. **ShiftRows** rotates row 1 left by one byte, row 2 by two and row 3 by three, so the bytes of one column move into four different columns; this gives diffusion between columns. **MixColumns** multiplies each column by a fixed matrix, using XOR for addition and the "times 02" rule; each output byte depends on all four input bytes, so it gives diffusion within a column. Together, ShiftRows and MixColumns make every output bit depend on every input bit after two rounds. **AddRoundKey** XORs the state with a 128-bit round key produced by the key expansion. It is the only step that uses the key; without it the other steps could be undone by anyone. The last round omits MixColumns: it is linear and keyless, so it could be moved past the final AddRoundKey and undone by anyone, adding no security.

**Q10.** Marking points:

- $n$ and $\varphi(n)$ (1 mark)
- Check gcd($e$, $\varphi(n)$) = 1 and find $d$ with working (1.5 marks)
- Encryption with working (1.5 marks)
- Decryption recovering $m$ (1 mark)

Model answer: $n = 3 \times 11 = 33$ and $\varphi(n) = 2 \times 10 = 20$. gcd(7, 20) = 1, so $e = 7$ is valid. Extended Euclid: 20 = 2 × 7 + 6 and 7 = 1 × 6 + 1, so 1 = 7 − 6 = 7 − (20 − 2 × 7) = 3 × 7 − 20, giving $d = 3$. Check: $7 \times 3 \bmod 20 = 1$. Public key (7, 33), private key 3. Encrypt $m = 5$: $5^2 = 25$; $25 \times 25 \bmod 33 = 31$ (this is $5^4$); $31 \times 25 \bmod 33 = 16$ ($5^6$); $16 \times 5 \bmod 33 = 14$. So $5^{7} \bmod 33 = 14$ and $c = 14$. Decrypt: $14 \times 14 \bmod 33 = 31$ and $31 \times 14 \bmod 33 = 5$, so $14^{3} \bmod 33 = 5$, the original message.

**Q11.** Marking points:

- $A$ and $B$ computed (2 marks)
- Shared key computed by both sides and shown equal (1.5 marks)
- What Eve sees and why she cannot get the key (discrete logarithm) (0.5 mark)
- Man-in-the-middle weakness and its cure (1 mark)

Model answer: Asha computes $A$: $2^{3} \bmod 11 = 8$. Bikash computes $B$: $2^{4} \bmod 11 = 5$ (16 = 11 + 5). They exchange 8 and 5. Asha computes $5^{3} \bmod 11 = 4$ (125 = 11 × 11 + 4). Bikash computes $8^{4} \bmod 11 = 4$ (4096 = 372 × 11 + 4). Both hold the shared key 4. An eavesdropper sees $p = 11$, $g = 2$, $A = 8$ and $B = 5$, but not $a$, $b$ or the key; to find the key she must solve the discrete logarithm problem, which is infeasible when $p$ is large (here it is easy only because the numbers are tiny). The weakness is that the values are not authenticated: in a man-in-the-middle attack Eve replaces $A$ and $B$ with her own values and shares a separate key with each side. The cure is to sign the values, with certificates proving whose public keys are used.

**Q12.** Marking points:

- Definitions of both (1 mark)
- Comparison: what changes, frequencies, attack, role in modern ciphers (2 marks)
- An example of each (1 mark)
- How to tell them apart from letter counts (1 mark)

Model answer: A substitution cipher replaces each letter with another but keeps the order; a transposition cipher keeps the letters but changes their order. For example, Caesar with $k = 3$ turns `ATTACK AT DAWN` into `DWWDFN DW GDZQ`, while columnar transposition with key `ZEBRAS` turns `WEAREDISCOVEREDFLEEATONCE` into `EVLNX ACDTX ESEAX ROFOX DEECX WIREE`. Substitution changes the letter frequencies only by moving them to other letters, so frequency analysis maps the commonest ciphertext letter to E. Transposition leaves the frequencies exactly as in English and is attacked by anagramming common pairs such as TH. Neither is secure alone; in modern ciphers substitution (S-boxes) provides confusion and transposition (permutations) provides diffusion. A cryptanalyst counts the letters: if E, T and A are the most common, as in English, the cipher is a transposition; if other letters dominate, it is a substitution.

**Q13.** Marking points:

- DES facts: 1977 standard, 64-bit block, 56-bit key, 16 Feistel rounds, initial and final permutation, key schedule giving 48-bit subkeys (2 marks)
- Round function: expansion 32 to 48, XOR subkey, eight S-boxes 6 to 4 bits, permutation; roles in confusion and diffusion (2 marks)
- Why replaced: design sound, key too short; Deep Crack 1998 (2 marks)
- Double DES and meet in the middle, about $2^{57}$ work (1.5 marks)
- 3DES EDE, 112-bit strength, slow, 64-bit block; AES advantages (2.5 marks)

Model answer: DES became the US standard in 1977. It encrypts 64-bit blocks with a 56-bit key (64 bits including 8 parity bits). The block passes an initial permutation, 16 Feistel rounds and the inverse permutation. In each round the right half goes through the round function and is XORed into the left half, and the halves swap. A key schedule rotates two 28-bit key halves and selects a 48-bit subkey for each round. The round function expands the 32-bit half to 48 bits, XORs the subkey, splits the result into eight 6-bit pieces and passes each through an S-box that outputs 4 bits, then permutes the 32 bits. The S-boxes are the only non-linear part and provide confusion; expansion and permutation spread each bit to several S-boxes in the next round, giving diffusion.

DES was replaced not because its design failed (the best analytical attacks need impractically many plaintexts) but because $2^{56}$ keys can be searched. In 1998 the EFF's Deep Crack found a key in about 56 hours. Double DES seems to double the key to 112 bits, but a meet-in-the-middle attack encrypts forward from the plaintext and decrypts backward from the ciphertext, meeting in the middle, at a cost of about $2^{57}$ operations; so it was never used. 3DES applies DES in encrypt-decrypt-encrypt order; with three keys its strength is about 112 bits, and with equal keys it falls back to single DES for compatibility. But it is three times slower than DES and keeps the 64-bit block, which is too small for today's data volumes; NIST has now disallowed it for new encryption. AES has a 128-bit block, keys of 128 to 256 bits, is fast in software and hardware, and has no practical attack, so AES is the right choice today.

**Q14.** Marking points:

- Hash: definition, properties, example; no key (2 marks)
- MAC/HMAC: shared key, integrity and origin, no non-repudiation (2 marks)
- Digital signature: hash then sign with private key, verify with public key, four properties (2 marks)
- Certificate and CA, chain of trust (2 marks)
- SolarWinds evaluation: signature proves origin and integrity after signing, not that the code is safe (2 marks)

Model answer: A cryptographic hash function such as SHA-256 maps any message to a fixed-length digest. It is one-way and collision-resistant, and a tiny change in the input changes the digest completely. It has no key, so it detects change only if the digest itself is protected. A MAC such as HMAC mixes a shared secret key into the hash; only key holders can make a valid MAC, so it proves integrity and origin between them, but since both hold the key it cannot prove to a third party which one made it. A digital signature is made by hashing the message and signing the hash with the signer's private key; anyone verifies it with the public key. It is unforgeable, authentic, not alterable and not reusable, and together these give non-repudiation. A certificate binds a name to a public key and is signed by a certification authority; verifiers follow the chain from the server's certificate through intermediate CAs to a preinstalled root, so they know whose public key they hold.

In the SolarWinds case, attackers inserted code into the build process before the update was signed. The update carried a valid SolarWinds signature, and customers' systems trusted it. The signature proved exactly what it promises: the update came from the holder of SolarWinds' private key and was not changed *after signing*. It does not prove that the code is safe, or that the signer's own build system was clean. So signatures defeat modification in transit and fabrication by outsiders, but not a compromise inside the signer. Defenders also need secure build systems, review of what is signed, and detection controls (Unit 1's methods of defense) after installation.

**Q15.** Marking points:

- Threats named with Unit 1 classes and goals: interception of marks (confidentiality), modification in transit (integrity), fake marksheets (fabrication, authenticity) (2 marks)
- Confidentiality in transit: TLS or hybrid encryption with AES-GCM and the university's public key (2 marks)
- Integrity and origin: college signs the file with its private key; HMAC alone rejected for lack of non-repudiation (2 marks)
- Key distribution: certificates from a CA, public keys verified, private keys protected (2 marks)
- Employer verification: university signs each marksheet; employer checks with certified public key or a verification page over HTTPS (2 marks)

Model answer: Sending marks as a plain spreadsheet by e-mail exposes them to three Unit 1 threats. Anyone on the path can read them (interception, breaking confidentiality). Someone can change a mark in transit (modification, breaking integrity). And fake e-mails or fake marksheets can be produced (fabrication, breaking authenticity). The design uses this unit's tools. **Confidentiality:** the college encrypts the file with AES-GCM under a fresh session key and encrypts that key with the university's RSA public key (hybrid encryption), or uploads it over HTTPS. GCM's tag also detects any change in transit. **Integrity and origin:** the college signs the hash of the file with its private key. The university verifies with the college's public key. A digital signature is chosen over an HMAC because the college cannot later deny the marks it sent, and no shared secret has to be delivered first. **Key distribution:** each party's public key is placed in a certificate issued by a trusted CA, such as a licensed CA under the Electronic Transactions Act, so neither can be fooled by a key published by an attacker; private keys are kept on protected machines or tokens. **Employer verification:** the university signs each marksheet (or its hash) with its private key and prints the signature on the marksheet (for example as a code the employer can scan). An employer verifies it with the university's certified public key, or looks up the record on the university's HTTPS site, whose certificate proves it is genuine. If the marks are changed, the hash changes and the signature fails. Old algorithms such as DES, MD5 and SHA-1 must be avoided.

## Further reading
- Charles P. Pfleeger, *Security in Computing* (Pearson Education): the main text for this unit's syllabus wording — substitution ciphers, transpositions, making "good" encryption algorithms, DES, AES, public key encryption and uses of encryption.
- Mark Stamp, *Information Security: Principles and Practice* (Wiley): clear, worked treatment of classical ciphers, symmetric and public key cryptography, and hash functions, with exercises.
- Matt Bishop, *Computer Security: Art and Science* (Addison-Wesley): a more formal treatment of cryptography, key management and certificates.
- Michael E. Whitman and Herbert J. Mattord, *Principles of Information Security*, 4th edition (Thomson/Course Technology, 2012): cryptography from a manager's point of view, including PKI and certificates.

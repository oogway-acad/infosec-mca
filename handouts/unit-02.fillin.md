# Unit 2: Cryptography

## Session 1: The encryption model, Caesar and frequency analysis (2.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Encryption turns {{plaintext}} into {{ciphertext}}. The cipher is the method; the {{key}} is the secret that controls it. Breaking a cipher without the key is {{cryptanalysis}}.

**2.** Caesar cipher, with A = 0 … Z = 25: C = (P + k) mod {{26}}. Complete the table for k = 3.

| Plain | P | P + 3 | mod 26 | Cipher |
|-------|-----|-------|--------|--------|
| A | 0 | 3 | 3 | D |
| W | 22 | {{25}} | {{25}} | {{Z}} |
| N | 13 | {{16}} | {{16}} | {{Q}} |
| Z | 25 | {{28}} | {{2}} | {{C}} |

**3.** Caesar has only {{25}} useful keys, so Eve tries them all: a {{brute-force}} attack. The monoalphabetic cipher has 26! ≈ 2^88^ keys, yet it falls to {{frequency analysis}}.

**4.** In English the commonest letter is {{E}}, about 12% of letters. In the exam-paper message, O appears 12 times. O = 14 and E = 4, so the key is k = {{10}}, and ZVOKCO decrypts to {{PLEASE}}.

**5.** Why is the monoalphabetic cipher weak although it has about 2^88^ keys?

::: answer 3
Many keys stop only brute force. Each plaintext letter always becomes the same cipher letter, so the letter frequencies of the language show through and frequency analysis finds the key.
:::

## Session 2: Vigenère and the one-time pad (2.1)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Vigenère repeats a {{keyword}} under the message and shifts each letter by the key letter above it. A cipher that uses several alphabets is {{polyalphabetic}}.

**2.** Complete: `ATTACKATDAWN` with key `LEMON`.

| Plain | Key | Sum | mod 26 | Cipher |
|--------|--------|------|--------|--------|
| A (0) | L (11) | 11 | 11 | L |
| T (19) | E (4) | {{23}} | {{23}} | {{X}} |
| T (19) | M (12) | {{31}} | {{5}} | {{F}} |
| A (0) | O (14) | {{14}} | {{14}} | {{O}} |
| C (2) | N (13) | {{15}} | {{15}} | {{P}} |

**3.** `SECURITY` with key `KEY` gives {{CIAEVGDC}}.

**4.** A one-time pad uses a truly {{random}} key, at least as long as the message, used only {{once}}. Shannon proved it has {{perfect secrecy}}.

**5.** On a computer the pad uses {{XOR}}: x ⊕ k ⊕ k = {{x}}, so the same step encrypts and decrypts.

**6.** Why must a one-time pad never be reused?

::: answer 3
If one pad encrypts two messages, XOR of the two ciphertexts cancels the key and leaves plaintext ⊕ plaintext. Language patterns then reveal both messages.
:::

## Session 3: Transpositions (2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A transposition cipher rearranges the {{positions}} of the letters but keeps the {{letters}} themselves.

**2.** Columnar transposition with key `ZEBRAS`: number the columns by the {{alphabetical}} order of the key letters, then read each column top to bottom. Complete:

| Order | Key letter | Column |
|-------|------------|--------|
| 1 | A | EVLNX |
| 2 | B | ACDTX |
| 3 | {{E}} | {{ESEAX}} |
| 4 | {{R}} | {{ROFOX}} |
| 5 | {{S}} | {{DEECX}} |
| 6 | {{Z}} | {{WIREE}} |

**3.** `MEETMEATTHELIBRARY` with key `CAT` gives {{EMTEBR}} {{MTAHIA}} {{EETLRY}}.

**4.** A transposition keeps the letter frequencies of {{English}}, so Eve spots it at once. Rearranging columns to find pairs such as TH is {{anagramming}}. A 6-letter key gives only 6! = {{720}} orders.

**5.** A cipher built by combining simple steps (substitute, then transpose) is a {{product cipher}}.

**6.** How can a cryptanalyst tell from the ciphertext alone whether a substitution or a transposition was used?

::: answer 3
Count the letters. If E, T and A are the most common, as in English, it is a transposition, because the letters were only moved. If other letters dominate, it is a substitution.
:::

## Session 4: Making "good" encryption algorithms (2.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** Shannon's characteristics: errors in ciphering should not {{propagate}}; the ciphertext should be no {{larger}} than the plaintext.

**2.** {{Confusion}} makes the link between key and ciphertext complex. {{Diffusion}} spreads each plaintext bit over many ciphertext bits. Flip one bit and about {{half}} the output bits should change: the avalanche effect.

**3.** A {{stream}} cipher encrypts one bit or byte at a time; a {{block}} cipher encrypts a fixed-size block, such as 64 or 128 bits.

**4.** Brute force at 10^9^ keys per second:

| Key | Number of keys | Time to try all |
|----------------|-------------------|-------------------------------|
| DES, 56 bits | 2^56^ ≈ 7.2 × 10^16^ | about {{2.3}} years |
| AES-128 | 2^128^ | about {{1.1 × 10^19^}} years (at 10^12^/s) |

Each extra key bit {{doubles}} the work.

**5.** Kerckhoffs's principle: a cipher must stay secure even if everything except the {{key}} is public.

**6.** A vendor says, "Our algorithm is patented and secret, so it is unbreakable." Evaluate this claim.

::: answer 4
The claim fails. By Kerckhoffs's principle, security must rest on the key alone, because algorithms leak. A secret algorithm has not been analyzed by experts or stood the test of time. A patent is public, so it is not even secret.
:::

## Session 5: The Feistel structure (2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** One Feistel round: L~i~ = {{R~i−1~}} and R~i~ = L~i−1~ ⊕ {{F(R~i−1~, K~i~)}}. K~i~ is the {{subkey}}; F is the {{round function}}.

**2.** Decryption is the same procedure with the subkeys in {{reverse}} order. F is recomputed, never {{inverted}}, so F need not be reversible.

**3.** Toy S-box (DES S1, row 0):

| In | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S | 14 | 4 | 13 | 1 | 2 | 15 | 11 | 8 | 3 | 10 | 6 | 12 | 5 | 9 | 0 | 7 |

**4.** Encrypt `1001 0110` with K~1~ = 1011, K~2~ = 0110, K~3~ = 1101. F = S[R ⊕ K].

| Round | Key | R ⊕ K | F | New L | New R |
|-------|------|----------|------|--------|--------|
| 1 | 1011 | 1101 (13) | 1001 | 0110 | 0000 |
| 2 | 0110 | {{0110 (6)}} | {{1011}} | {{0000}} | {{1101}} |
| 3 | 1101 | {{0000 (0)}} | {{1110}} | {{1101}} | {{1110}} |

After the final swap the ciphertext is {{1110 1101}}.

**5.** A student's F loses information and cannot be inverted. Does decryption with the keys reversed still work? Why?

::: answer 3
Yes. Decryption never inverts F. The new left half equals the old right half, so it recomputes F on the same input and XORs it away; XOR undoes itself.
:::

## Session 6: DES and Triple DES (2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** DES encrypts {{64}}-bit blocks with a {{56}}-bit key in {{16}} Feistel rounds. The key schedule makes 16 subkeys of {{48}} bits.

**2.** The round function: expansion (32 → 48 bits), XOR with the subkey, eight {{S-boxes}} (6 bits in, 4 out), then a {{permutation}}. The S-boxes are the only {{non-linear}} step.

**3.** S-box input 011011: outer bits give row {{1}}, middle bits 1101 give column {{13}}; S1 gives 5, output {{0101}}.

**4.** In 1998 the EFF's {{Deep Crack}} found a DES key in about 56 hours.

**5.** Complete:

| Criterion | DES | Double DES | 3DES (three keys) |
|-----------|-----|------------|-------------------|
| Key bits | 56 | {{112}} | {{168}} |
| Real strength | 56 bits | about {{57}} bits | about {{112}} bits |
| Speed | Fast | 2 times slower | {{3}} times slower |

**6.** Double DES falls to the {{meet-in-the-middle}} attack. 3DES runs in {{EDE}} order: C = E~K3~(D~K2~(E~K1~(P))).

**7.** Why does 3DES use encrypt-decrypt-encrypt rather than encrypt-encrypt-encrypt?

::: answer 3
With K1 = K2 = K3, the first encryption and the decryption cancel, so 3DES equals single DES. New 3DES equipment could then work with old DES equipment.
:::

## Session 7: AES (2.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** AES encrypts {{128}}-bit blocks with keys of 128, 192 or 256 bits, in {{10}}, 12 or 14 rounds. The 16 bytes form a 4 × 4 grid called the {{state}}.

**2.** Complete:

| Step | What it does | Gives |
|-------------|-----------------------------------|----------------------------|
| SubBytes | each byte through one fixed S-box | {{confusion}} (non-linear) |
| ShiftRows | row r rotates left by r bytes | diffusion between {{columns}} |
| MixColumns | each column × a fixed matrix | diffusion within a {{column}} |
| AddRoundKey | XOR with the round key | the {{key}} |

**3.** The last round leaves out {{MixColumns}}.

**4.** Byte rules: adding is {{XOR}}. 02 • x shifts left one bit; if the top bit was 1, XOR with {{1b}}. 03 • x = (02 • x) ⊕ {{x}}.

**5.** 02 • 63 = c6 and 03 • 53 = f5. The first MixColumns byte is c6 ⊕ f5 = {{33}}; 33 ⊕ e0 = {{d3}}; d3 ⊕ 8c = {{5f}}.

**6.** Flipping one input bit changed {{62}} of the 128 output bits.

**7.** Why does an AES-128 round use both SubBytes and MixColumns?

::: answer 3
SubBytes is non-linear and gives confusion, so the key cannot be found by solving equations. MixColumns spreads each byte over its whole column (diffusion). A strong cipher needs both, repeated in rounds.
:::

## Session 8: Modes of operation, public key and RSA (2.5, 2.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In {{ECB}} mode, equal plaintext blocks give equal ciphertext blocks. {{GCM}} encrypts and adds an authentication {{tag}}, and needs a fresh {{nonce}} for each message.

**2.** With 100 people, a shared key for every pair needs {{4950}} keys. Public key encryption gives each user a {{public}} key and a {{private}} key.

**3.** RSA key generation: n = p × q; φ(n) = {{(p − 1)(q − 1)}}; choose e with gcd(e, φ(n)) = {{1}}; find d with e × d mod φ(n) = {{1}}.

**4.** Complete for p = 5, q = 11, e = 3:

| Step | Working | Result |
|---------|---------------------------------|------------|
| Modulus | n = 5 × 11; φ = 4 × 10 | n = 55, φ = 40 |
| d | 40 = 13 × 3 + 1, so d = −13 mod 40 | d = {{27}} |
| Encrypt m = 9 | 9^3^ = 729 = 13 × 55 + 14 | c = {{14}} |
| Decrypt | 14^27^ mod 55 | m = {{9}} |

**5.** For p = 7, q = 13, e = 5: d = {{29}} and m = 10 encrypts to c = {{82}}.

**6.** Why can the page not use e = 5 with p = 5, q = 11?

::: answer 3
φ(n) = 40 and gcd(5, 40) = 5, not 1. So no d gives 5 × d mod 40 = 1 (5d always ends in 0 or 5), and messages could not be decrypted uniquely.
:::

## Session 9: Diffie-Hellman, hashes and MACs (2.6, 2.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In Diffie-Hellman, Asha sends A = g^a^ mod p, Bikash sends B = g^b^ mod p, and both compute s = B^a^ mod p = {{A^b^}} mod p. Eve must solve the {{discrete logarithm}} problem.

**2.** Complete for p = 23, g = 5, a = 6, b = 15:

| Who | Computes | Result |
|--------------|------------|--------|
| Asha sends | 5^6^ mod 23 | A = {{8}} |
| Bikash sends | 5^15^ mod 23 | B = {{19}} |
| Asha's key | 19^6^ mod 23 | s = {{2}} |
| Bikash's key | 8^15^ mod 23 | s = {{2}} |

**3.** Unauthenticated Diffie-Hellman falls to a {{man-in-the-middle}} attack. The cure is to {{sign}} the values.

**4.** A cryptographic hash is {{one-way}} and {{collision}}-resistant, and uses no {{key}}.

**5.** A {{MAC}} is computed from the message and a shared secret key. {{HMAC}} is the standard way to build one from a hash.

**6.** Why does an HMAC protect Unit 1's marks better than a plain hash?

::: answer 3
Anyone can compute a plain hash, so an attacker who changes the marks can store a new matching hash. An HMAC needs the secret key, so the attacker cannot make a valid code for the changed marks.
:::

## Session 10: Signatures, hybrid encryption and PKI; review (2.7)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A digital signature is made with the signer's {{private}} key and checked with the {{public}} key. It gives {{non-repudiation}}: the signer cannot later deny signing.

**2.** With n = 55, e = 3, d = 27 and hash h = 13: sign s = 13^27^ mod 55 = {{7}}. Verify: 7^3^ mod 55 = {{13}}, so the signature is {{valid}}.

**3.** In hybrid encryption, a random {{session}} key encrypts the file with {{AES}}, and that key is encrypted with the receiver's {{public}} key.

**4.** A {{certificate}} binds a name to a public key and is signed by a {{certification authority}}. The chain of trust starts at a preinstalled {{root CA}}.

**5.** Complete:

| Criterion | Hash | MAC | Digital signature |
|-----------------|------|-----|-------------------|
| Key used | None | {{Shared secret}} | {{Private signs, public verifies}} |
| Non-repudiation | No | {{No}} | {{Yes}} |

**6.** The SolarWinds update carried a valid signature. What does that prove, and what does it not prove?

::: answer 3
It proves the update came from the holder of SolarWinds' private key and was not changed after signing. It does not prove the code is safe: the malicious code was added inside the build system before signing.
:::

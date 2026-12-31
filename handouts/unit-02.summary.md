# Unit 2: Cryptography — Summary

## Big ideas

- A cipher turns plaintext into ciphertext under a **key**. By Kerckhoffs's principle, security must depend only on the key.
- Substitution ciphers fall to **frequency analysis**, however many keys they have. The **one-time pad** is perfectly secret but its key is random, as long as the message and never reused.
- Good ciphers repeat **confusion** (substitution) and **diffusion** (transposition) in rounds, are public and well studied, and use keys too long to search.
- **DES** (Feistel, 56-bit key) fell to brute force in 1998; **3DES** (EDE, about 112-bit strength) extended it; **AES** replaced both and must be used in a safe mode such as **GCM**.
- **Public key** methods (RSA, Diffie-Hellman) solve key distribution. **Hashes** detect change, **MACs** prove origin between key holders, **signatures** prove origin to anyone, and **certificates** bind names to public keys.

## Key terms

| Term | Meaning |
|------|---------|
| Plaintext / ciphertext / key | readable message / its encrypted form / the secret that controls the cipher |
| One-time pad | random key as long as the message, used once; perfect secrecy |
| Confusion / diffusion | complex key-to-ciphertext link / each plaintext bit spread over many ciphertext bits |
| Feistel round | L~i~ = R~i−1~, R~i~ = L~i−1~ ⊕ F(R~i−1~, K~i~); decrypt with keys reversed |
| DES / 3DES / AES | 56-bit key (64-bit block) / EDE, about 112-bit strength / 128-bit block, 128/192/256-bit key |
| Public key / Diffie-Hellman | key pair, public key published / shared key agreed over a public channel |
| Hash / MAC | keyless one-way fingerprint / keyed checksum shared by two parties |
| Digital signature / certificate | private-key value anyone verifies (non-repudiation) / CA-signed binding of a name to a public key |

## Algorithms and code at a glance

- **Caesar:** C = (P + k) mod 26, A = 0 … Z = 25. `ATTACK AT DAWN`, k = 3 → `DWWDFN DW GDZQ`. **Vigenère:** add the repeated keyword letter: `ATTACKATDAWN` + `LEMON` → `LXFOPVEFRNHR`.
- **Frequency analysis:** commonest cipher letter → E. **Columnar transposition:** rows under the key, read columns in alphabetical key order.
- **Toy Feistel:** F(R, K) = S[R ⊕ K]; `1001 0110`, keys 1011, 0110, 1101 → `1110 1101`; same code, keys reversed, returns the plaintext.
- **DES F:** expand 32 → 48, XOR subkey, eight S-boxes (6 → 4 bits), permute. **AES round:** SubBytes (confusion), ShiftRows and MixColumns (diffusion), AddRoundKey; last round has no MixColumns. Bytes: add = XOR; 02 • x = shift left, XOR 1b if the top bit was 1; 03 • x = 02 • x ⊕ x.
- **RSA:** n = pq, φ(n) = (p − 1)(q − 1), gcd(e, φ) = 1, e × d mod φ = 1; c = m^e^ mod n, m = c^d^ mod n. p = 5, q = 11, e = 3 → d = 27; m = 9 → c = 14.
- **Diffie-Hellman:** A = g^a^ mod p, B = g^b^ mod p, s = B^a^ = A^b^ mod p. p = 23, g = 5, a = 6, b = 15 → A = 8, B = 19, s = 2.
- **Signature:** sign s = h^d^ mod n; verify s^e^ mod n = h (h = 13 → s = 7). **Hybrid:** AES session key for the data, receiver's public key for the session key.

## Mistakes to avoid

- "Many keys make a cipher strong." The monoalphabetic cipher has about 2^88^ keys and still falls to frequency analysis.
- "A secret algorithm is safer." Security through obscurity; use public, well-studied algorithms such as AES.
- "3DES's 168 key bits make it three times as strong." Its strength is about 112 bits; each bit doubles the work.
- "AES is secure, so any program using it is." ECB leaks equal blocks, a reused GCM nonce breaks GCM, and a key in the source code is no secret.
- "Hashing is encryption." A hash has no key and cannot be reversed; alone it gives neither secrecy nor proof of origin.

## Exam checklist

- I can define the key terms, state Kerckhoffs's principle, and encrypt a word with Caesar or RSA. *(2 marks)*
- I can trace a Feistel cipher, describe the four AES steps, generate an RSA key pair and do a Diffie-Hellman exchange. *(5 marks)*
- I can evaluate DES, Double DES, 3DES and AES, and explain hashes, MACs, signatures and certificates with SolarWinds. *(10 marks)*

# Cryptography Project Instructions

## Core Constraints (STRICT)
- **ZERO External Crypto Libraries:** You must implement all cryptographic math from scratch (No OpenSSL, No PyCryptodome, etc.).
- **Minimalist UX:** The app must automatically handle prime generation, key generation, and parameter selection (p, q, g, e, d). The user should only provide the message.
- **Pure Algorithms Required:** 
  1. Extended Euclidean Algorithm (for modular inverse).
  2. Binary Exponentiation / Square & Multiply (for encryption/decryption).
  3. Prime number generation and primality testing (e.g., Miller-Rabin).

## Implementation Requirements
- **RSA:** Auto-generate distinct primes `p` and `q`. Calculate `n` and `phi(n)`. Select public exponent `e` (default 65537). Compute private key `d`.
- **ElGamal:** Auto-generate a safe prime `p` and a generator `g`. Handle the ephemeral key `k` for each encryption, outputting ciphertext as `(c1, c2)`.

## Code & Execution
- **Large Integers:** Code must be robust and handle arbitrarily large integers appropriately.
- **Interface:** Provide a simple, "intelligent" CLI or Web UI that completely hides the cryptographic complexity.
- Ensure clean, modular code separating the math/crypto logic from the user interface.

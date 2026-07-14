# MIT504 - Information Security

## Course Overview

**Course Description:** This course provides comprehensive coverage of information security principles, cryptographic systems, network security, database security, intrusion detection, security operations, and digital forensics. Students learn to protect organizational assets through technical and administrative controls.

**Course Objectives:**
- Understand information security tenets, domains, and policies
- Master symmetric and asymmetric cryptographic systems
- Learn message authentication and digital signature techniques
- Understand database and data center security measures
- Analyze DoS attacks and defense mechanisms
- Implement intrusion detection and prevention systems
- Manage security operations and compliance
- Conduct digital forensics investigations

**Marks Distribution (TU Examination):**
- **Full Marks:** 100
- **Pass Marks:** 45
- **Internal Assessment:** 30% (Assignments, Quizzes, Practical/Viva)
- **Final Examination:** 70%
- **Question Pattern:**
  - Group A: Multiple Choice Questions (10 × 1 = 10 marks)
  - Group B: Short Answer Questions (8 × 5 = 40 marks)
  - Group C: Long Answer Questions (3 × 10 = 30 marks, attempt any 3 out of 5)
  - Group D: Numerical/Case Study (1 × 10 = 10 marks)

**Prerequisites:** Basic computer networking, operating systems, programming fundamentals

**Recommended Textbooks:**
1. "Cryptography and Network Security: Principles and Practice" - William Stallings (8th ed.)
2. "Computer Security: Principles and Practice" - William Stallings & Lawrie Brown
3. "Network Security Essentials" - William Stallings
4. "Digital Forensics and Incident Response" - Gerard Johansen
5. "The Web Application Hacker's Handbook" - Stuttard & Pinto

---

# Unit 1: Information Systems Security (4 Hrs)

## 1.1 Tenets of Information Security

### The CIA Triad:

```
┌─────────────────────────────────────────────────────────────┐
│                    THE CIA TRIAD                              │
│                                                              │
│              ┌─────────────────────┐                         │
│              │                     │                         │
│              │   Confidentiality   │                         │
│              │   (Secrecy/Privacy) │                         │
│              │                     │                         │
│              └─────────────────────┘                         │
│                      ▲         ▲                             │
│                     /           \                            │
│                    /             \                           │
│                   /               \                          │
│                  /                 \                         │
│  ┌──────────────┐                   ┌──────────────┐        │
│  │              │                   │              │        │
│  │  Integrity   │◀────────────────▶│ Availability  │        │
│  │ (Accuracy)   │                   │ (Accessibility)│        │
│  │              │                   │              │        │
│  └──────────────┘                   └──────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

**1. Confidentiality:**
- Ensuring information is accessible only to authorized parties
- Breach types: Unauthorized access, disclosure, theft
- Controls: Encryption, access control, classification, training

**2. Integrity:**
- Ensuring information is not modified by unauthorized parties
- Includes data integrity (content) and source integrity (origin)
- Controls: Hashing, digital signatures, version control, audit trails

**3. Availability:**
- Ensuring information is accessible when needed by authorized users
- Threats: DoS attacks, hardware failure, natural disasters
- Controls: Redundancy, backups, disaster recovery, monitoring

### Additional Security Properties:

| Property | Description | Example |
|----------|-------------|---------|
| **Authenticity** | Verifying the identity of users and systems | Passwords, biometrics, certificates |
| **Accountability** | Actions can be traced to the responsible entity | Audit logs, non-repudiation |
| **Non-Repudiation** | Cannot deny having performed an action | Digital signatures |
| **Privacy** | Protection of personal information | Data protection regulations |

## 1.2 Security Domains (ISO 27001 Areas)

1. **Information Security Policies:** Policy framework, review and approval
2. **Organization of Information Security:** Internal organization, external parties
3. **Asset Management:** Asset inventory, classification, ownership
4. **Human Resources Security:** Before, during, and after employment
5. **Physical and Environmental Security:** Secure areas, equipment security
6. **Communications and Operations Management:** Operational procedures, protection from malware, backup, network security, media handling
7. **Access Control:** User access management, user responsibilities, network access control
8. **Information Systems Acquisition, Development and Maintenance:** Security requirements, application security, cryptography
9. **Information Security Incident Management:** Reporting, response, lessons learned
10. **Business Continuity Management:** Continuity planning, testing, maintenance
11. **Compliance:** Legal compliance, security reviews, audit

## 1.3 Security Policy

### Definition:
A security policy is a formal document that defines the rules, guidelines, and procedures for protecting an organization's information assets.

### Types of Security Policies:

| Policy Type | Description | Content |
|-------------|-------------|---------|
| **Acceptable Use Policy (AUP)** | Rules for using organizational resources | Internet usage, email, software installation |
| **Access Control Policy** | Who can access what and how | Authentication requirements, authorization rules |
| **Password Policy** | Password creation and management | Complexity, expiration, storage |
| **Data Classification Policy** | How data should be classified and handled | Classification levels, handling procedures |
| **Incident Response Policy** | How security incidents are handled | Detection, reporting, response, recovery |
| **Remote Access Policy** | Rules for external access | VPN requirements, authentication |
| **BYOD Policy** | Personal device usage | Device requirements, security controls |

### Policy Hierarchy:

```
┌─────────────────────────────────────────────┐
│           Regulatory/Legal Requirements      │
│  (Laws, regulations, contractual obligations)│
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│           Organizational Policies            │
│  (High-level statements of management intent)│
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│              Standards & Procedures          │
│  (Specific requirements and step-by-step)   │
└─────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────┐
│              Guidelines & Baselines          │
│  (Recommended practices, minimum controls)  │
└─────────────────────────────────────────────┘
```

## 1.4 Data Classification

### Purpose:
Categorize data based on sensitivity and criticality to determine appropriate protection levels.

### Common Classification Levels:

| Level | Description | Examples | Protection Requirements |
|-------|-------------|----------|------------------------|
| **Public** | No harm if disclosed | Press releases, brochures | Integrity, availability |
| **Internal** | Limited harm if disclosed | Internal memos, policies | Basic access control |
| **Confidential** | Significant harm if disclosed | Customer data, financials | Encryption, strict access |
| **Restricted** | Severe harm if disclosed | Trade secrets, PII | Strong encryption, limited access |
| **Top Secret** | Critical harm if disclosed | National security | Maximum controls |

### Data Classification Process:
1. Identify data assets
2. Define classification levels
3. Assign ownership
4. Classify data based on sensitivity
5. Implement protection controls
6. Train employees on handling
7. Review and update classification

---

# Unit 2: Private/Public Cryptosystem (8 Hrs)

## 2.1 Symmetric Encryption (Private Key)

### Characteristics:
- Same key used for encryption and decryption
- Fast and efficient for large data
- Key distribution is a challenge
- Provides confidentiality, not authentication

### 2.1.1 AES (Advanced Encryption Standard)

**Overview:**
- Adopted by NIST in 2001
- Replaced DES (Data Encryption Standard)
- Block cipher: 128-bit blocks
- Key sizes: 128, 192, 256 bits
- Rounds: 10 (128-bit), 12 (192-bit), 14 (256-bit)

**AES Structure:**
```
                   Plaintext (128 bits)
                         │
                         ▼
                    AddRoundKey (XOR with round key 0)
                         │
                    ┌────┴────┐
                    │ Round 1 │  (for 128-bit key: 10 rounds total)
                    │ ┌──────┤
                    │ │SubBytes (S-box substitution)
                    │ │ShiftRows (permutation)
                    │ │MixColumns (mixing) - not in final round
                    │ │AddRoundKey (XOR with round key)
                    │ └──────┤
                    └────┬────┘
                         │
                    ┌────┴────┐
                    │ Round 2-9│
                    └────┬────┘
                         │
                    ┌────┴────┐
                    │ Round 10│ (no MixColumns)
                    └────┬────┘
                         │
                         ▼
                   Ciphertext (128 bits)
```

**AES Operations:**
1. **SubBytes:** Non-linear byte substitution using S-box
2. **ShiftRows:** Cyclic shift of rows
3. **MixColumns:** Matrix multiplication on columns (diffusion)
4. **AddRoundKey:** XOR with round key derived from original key

**Security:** Currently secure; no practical attacks exist on full-round AES

### 2.1.2 IDEA (International Data Encryption Algorithm)

**Overview:**
- Developed by James Massey and Xuejia Lai (1991)
- Block cipher: 64-bit blocks, 128-bit key
- 8.5 rounds (8 full + 1 half round)
- Based on mixed algebraic operations

**Operations:**
- XOR (⊕)
- Addition modulo 2^16 (⊞)
- Multiplication modulo 2^16+1 (⊙)

**Structure:**
- Each round uses 6 subkeys (16-bit each)
- 52 subkeys total (6 × 8 + 4)
- Known for strong cryptographic properties

### 2.1.3 RC4 (Rivest Cipher 4)

**Overview:**
- Stream cipher designed by Ron Rivest (1987)
- Variable key size (40-2048 bits)
- Used in WEP, WPA, SSL/TLS (now deprecated in TLS)

**Algorithm:**
```
1. Key Scheduling Algorithm (KSA):
   - Initialize S[0...255] with 0...255
   - Scramble S using key K
   
2. Pseudo-Random Generation Algorithm (PRGA):
   - Generate keystream bytes
   - For each byte:
       i = (i + 1) mod 256
       j = (j + S[i]) mod 256
       swap(S[i], S[j])
       output = S[(S[i] + S[j]) mod 256]
   - XOR output with plaintext
```

**Security Issues:**
- Weak keys exist (Fluhrer, Mantin, Shamir attack on WEP)
- Bias in early output bytes
- Deprecated in TLS 1.3
- Not recommended for new applications

## 2.2 Asymmetric Encryption (Public Key)

### Characteristics:
- Two keys: Public (encryption) and Private (decryption)
- Keys are mathematically related but cannot derive private from public
- Slower than symmetric encryption
- Provides: Confidentiality, authentication, non-repudiation

### 2.2.1 ElGamal Cryptosystem

**Overview:**
- Proposed by Taher Elgamal (1985)
- Based on Diffie-Hellman key exchange
- Provides encryption and digital signatures

**Key Generation:**
```
1. Choose large prime p
2. Choose generator g of Zp*
3. Choose private key x (1 < x < p-1)
4. Compute public key y = g^x mod p
5. Public key: (p, g, y)
6. Private key: x
```

**Encryption:**
```
To encrypt message M:
1. Choose random k (1 < k < p-1)
2. Compute c1 = g^k mod p
3. Compute c2 = M × y^k mod p
4. Ciphertext: (c1, c2)
```

**Decryption:**
```
Compute M = c2 × (c1^x)^(-1) mod p
          = c2 × (c1^(-x)) mod p
          = M × y^k × g^(-xk) mod p
          = M × g^(xk) × g^(-xk) mod p
          = M
```

**Security:** Based on Discrete Logarithm Problem (DLP)

### 2.2.2 Elliptic Curve Cryptography (ECC)

**Overview:**
- Proposed by Koblitz and Miller (1985)
- Uses elliptic curves over finite fields
- Same security as RSA with smaller key sizes
- Increasingly popular for mobile and IoT

**Elliptic Curve Equation:**
```
y^2 = x^3 + ax + b (over finite field)
with 4a^3 + 27b^2 ≠ 0
```

**Key Size Comparison:**
```
ECC Key Size | RSA Key Size | Security Level (bits)
─────────────┼──────────────┼───────────────────────
   160       |   1024       |    80
   224       |   2048       |    112
   256       |   3072       |    128
   384       |   7680       |    192
   521       |   15360      |    256
```

**ECC Operations:**
- Point addition: P + Q = R
- Point doubling: P + P = 2P
- Scalar multiplication: k × P (core operation)
- Security based on Elliptic Curve Discrete Logarithm Problem (ECDLP)

**Advantages:**
- Smaller key sizes
- Faster computation
- Lower power consumption
- Suitable for constrained devices

### 2.2.3 Homomorphic Encryption

**Definition:** Encryption that allows computation on ciphertexts, producing encrypted results that, when decrypted, match the result of operations on plaintexts.

**Types:**

| Type | Operations | Example |
|------|------------|---------|
| **Partially Homomorphic** | One operation (add or multiply) | RSA (multiplicative), Paillier (additive) |
| **Somewhat Homomorphic** | Limited operations of both types | BGV, FV schemes |
| **Fully Homomorphic (FHE)** | Unlimited operations | Gentry's scheme (2009) |

**Use Cases:**
- Cloud computing on encrypted data
- Privacy-preserving analytics
- Secure voting systems
- Financial data processing

**Challenges:**
- Computationally expensive
- Large ciphertext expansion
- Complex key management
- Limited practical adoption

### 2.2.4 Post-Quantum Cryptography

**Definition:** Cryptographic algorithms designed to be secure against attacks from quantum computers.

**Quantum Threat:**
- Shor's algorithm can break RSA, ECC, DLP in polynomial time
- Grover's algorithm reduces brute-force key search from 2^n to 2^(n/2)

**Post-Quantum Approaches:**

| Approach | Description | Examples |
|----------|-------------|----------|
| **Lattice-Based** | Based on lattice problems (LWE, SVP) | Kyber, Dilithium, Falcon |
| **Code-Based** | Based on error-correcting codes | McEliece, Niederreiter |
| **Multivariate** | Based on multivariate equations | Rainbow, GeMSS |
| **Hash-Based** | Based on hash function security | SPHINCS+, XMSS |
| **Isogeny-Based** | Based on elliptic curve isogenies | SIKE (broken) |

**NIST Post-Quantum Standardization:**
- Selected algorithms (2022-2024):
  - **Kyber** (KEM - Key Encapsulation Mechanism)
  - **Dilithium** (Digital Signatures)
  - **Falcon** (Digital Signatures)
  - **SPHINCS+** (Digital Signatures)

---

# Unit 3: Message Authentication & Digital Signature (8 Hrs)

## 3.1 HMAC (Hash-based Message Authentication Code)

**Definition:** A mechanism for message authentication using cryptographic hash functions combined with a secret key.

### HMAC Construction:
```
HMAC(K, M) = H((K' ⊕ opad) || H((K' ⊕ ipad) || M))

Where:
  H   = hash function (SHA-256, etc.)
  K   = secret key
  K'  = key padded to block size
  ipad = 0x36 repeated to block size
  opad = 0x5C repeated to block size
  M   = message
  ||  = concatenation
```

### HMAC Process:
```
         K ⊕ ipad                 K ⊕ opad
             │                       │
             │                       │
             ▼                       ▼
        ┌─────────┐            ┌─────────┐
   M ──▶│  Hash   │            │  Hash   │──▶ HMAC
        └─────────┘            └─────────┘
             │                       │
             └───────────┬───────────┘
                         │
                    (Inner hash)
```

### Properties:
- Provides message authentication (integrity + source authentication)
- Keyed (requires shared secret)
- No non-repudiation (key is shared)
- More secure than plain hash (prevents length extension attacks)

## 3.2 Digital Signature Techniques

### Digital Signature Process:

```
SIGNING:                           VERIFICATION:
─────────                          ────────────
Private Key                        Public Key
    │                                  │
    ▼                                  ▼
Message ──▶ Hash ──▶ Sign ──▶ Signature      Message ──▶ Hash
                                │                │          │
                                │                │          │
                                └──▶ Signature ◀──┘          │
                                     Verification           │
                                        │                   │
                                        ▼                   │
                                    Valid/Invalid ◀─────────┘
```

### 3.2.1 DSA (Digital Signature Algorithm)

**Overview:**
- NIST standard (FIPS 186)
- Based on Discrete Logarithm Problem
- Key sizes: 2048 or 3072 bits

**Key Generation:**
```
1. Choose prime q (160-256 bits)
2. Choose prime p such that q divides (p-1)
3. Choose generator g = h^((p-1)/q) mod p
4. Choose private key x (1 < x < q)
5. Compute public key y = g^x mod p
```

**Signing:**
```
To sign message M:
1. Compute hash h = H(M)
2. Choose random k (1 < k < q)
3. Compute r = (g^k mod p) mod q
4. Compute s = k^(-1)(h + x*r) mod q
5. Signature: (r, s)
```

**Verification:**
```
1. Compute h = H(M)
2. Compute w = s^(-1) mod q
3. Compute u1 = h*w mod q
4. Compute u2 = r*w mod q
5. Compute v = (g^u1 * y^u2 mod p) mod q
6. Valid if v == r
```

### 3.2.2 ElGamal Digital Signature

**Overview:**
- Based on ElGamal encryption scheme
- Randomized signature (different each time for same message)

**Key Generation:** Same as ElGamal encryption

**Signing:**
```
1. Choose random k with gcd(k, p-1) = 1
2. Compute r = g^k mod p
3. Compute s = (H(M) - x*r) * k^(-1) mod (p-1)
4. Signature: (r, s)
```

**Verification:**
```
Check: g^H(M) ≡ y^r * r^s (mod p)
```

### 3.2.3 Schnorr Signature

**Overview:**
- Proposed by Claus Schnorr (1989)
- Efficient and provably secure
- Basis for modern schemes (EdDSA)

**Key Generation:**
```
1. Choose primes p, q where q | (p-1)
2. Choose generator g of subgroup of order q
3. Choose private key x (1 < x < q)
4. Compute public key y = g^(-x) mod p
```

**Signing:**
```
1. Choose random k (1 < k < q)
2. Compute r = g^k mod p
3. Compute e = H(M || r)
4. Compute s = k + x*e mod q
5. Signature: (e, s)
```

**Verification:**
```
1. Compute r' = g^s * y^e mod p
2. Compute e' = H(M || r')
3. Valid if e' == e
```

**Advantages over DSA:**
- Shorter signatures
- Provably secure (random oracle model)
- Faster verification

### 3.2.4 ECDSA (Elliptic Curve DSA)

**Overview:**
- DSA adapted to elliptic curves
- NIST standard (FIPS 186-4)
- Smaller keys, faster than DSA

**Key Generation:**
```
1. Choose elliptic curve E over finite field
2. Choose base point G of order n
3. Choose private key d (1 < d < n)
4. Compute public key Q = d × G
```

**Signing:**
```
1. Compute e = H(M)
2. Choose random k (1 < k < n)
3. Compute point (x1, y1) = k × G
4. Compute r = x1 mod n
5. Compute s = k^(-1)(e + d*r) mod n
6. Signature: (r, s)
```

**Verification:**
```
1. Compute e = H(M)
2. Compute w = s^(-1) mod n
3. Compute u1 = e*w mod n
4. Compute u2 = r*w mod n
5. Compute point X = u1 × G + u2 × Q
6. Valid if X.x mod n == r
```

### 3.2.5 RSA-PSS (Probabilistic Signature Scheme)

**Overview:**
- RSA-based signature with randomized padding
- Provably secure (reduction to RSA problem)
- PSS (Probabilistic Signature Scheme) adds randomization

**RSA-PSS Signing:**
```
1. Generate random salt
2. Combine hash, salt, padding
3. RSA exponentiation with private key
```

**RSA-PSS Verification:**
```
1. RSA exponentiation with public key
2. Extract hash and salt
3. Verify padding structure
4. Check hash matches
```

**Advantages over PKCS#1 v1.5:**
- Provable security
- No known attacks
- Recommended for new implementations

### Signature Scheme Comparison:
| Scheme | Security Basis | Key Size | Signature Size | Performance |
|--------|---------------|----------|----------------|-------------|
| RSA-PSS | Factoring | Large | Large | Slow sign, fast verify |
| DSA | DLP | Medium | Medium | Moderate |
| ElGamal | DLP | Medium | Large (2× message) | Moderate |
| Schnorr | DLP | Medium | Small | Fast |
| ECDSA | ECDLP | Small | Small | Fast |
| EdDSA | ECDLP | Small | Small | Very fast |

---

# Unit 4: Database/Data Center Security (4 Hrs)

## 4.1 SQL Injection

### Definition:
SQL injection is a code injection technique where an attacker inserts malicious SQL statements into application queries through user input fields.

### Attack Types:

**1. In-band SQL Injection (Classic):**
```
Normal:    SELECT * FROM users WHERE id = '123'
Attack:    SELECT * FROM users WHERE id = '123' OR '1'='1'
Result:    Returns all users (authentication bypass)
```

**2. Error-based SQL Injection:**
```
Input:      ' OR 1=1; --
Query:      SELECT * FROM users WHERE username = '' OR 1=1; --'
Uses database error messages to extract information
```

**3. Blind SQL Injection:**
```
Input:      ' AND 1=1 --  (true - normal response)
Input:      ' AND 1=2 --  (false - different response)
Boolean-based or time-based inference
```

**4. Union-based SQL Injection:**
```
Input:  ' UNION SELECT username, password FROM users --
Extract data from other tables
```

### Prevention:

| Technique | Description | Effectiveness |
|-----------|-------------|---------------|
| **Parameterized Queries** | Use prepared statements with placeholders | Complete prevention |
| **Stored Procedures** | Encapsulate SQL in stored procedures | Very effective |
| **Input Validation** | Whitelist valid input patterns | Helpful, not sufficient |
| **Escaping** | Escape special characters | Less reliable |
| **Least Privilege** | Limit database user permissions | Reduces damage |
| **WAF** | Web Application Firewall | Mitigation, not prevention |

### Example - Parameterized Query (Safe):
```python
# UNSAFE:
cursor.execute(f"SELECT * FROM users WHERE username = '{input}'")

# SAFE (Parameterized):
cursor.execute("SELECT * FROM users WHERE username = ?", (input,))
```

## 4.2 Access Control

### Access Control Models:

**1. DAC (Discretionary Access Control):**
- Owners control access to their objects
- Access based on identity
- Example: Unix file permissions (rwx)

**2. MAC (Mandatory Access Control):**
- System-wide policy enforced by administrator
- Users cannot override
- Example: SELinux, military classifications

**3. RBAC (Role-Based Access Control):**
- Access based on roles assigned to users
- Roles have permissions
- Most common in enterprise systems

```
RBAC Model:
Users ───▶ Roles ───▶ Permissions ───▶ Resources
  │          │           │
  │          │           │
  └──────────┴───────────┘
     Many-to-Many    Role has multiple
     relationships   permissions
```

**4. ABAC (Attribute-Based Access Control):**
- Access based on attributes (user, resource, environment)
- Policy-based using XACML or ALFA
- Fine-grained, dynamic

**5. Rule-Based Access Control:**
- Access based on rules/firewall conditions
- Example: "Allow access only during business hours"

### Database Access Control:
```sql
-- Grant permissions
GRANT SELECT, INSERT ON employees TO hr_manager;
GRANT ALL PRIVILEGES ON database TO db_admin;

-- Revoke permissions
REVOKE DELETE ON employees FROM intern;

-- Row-level security (RLS)
CREATE POLICY emp_policy ON employees
    USING (dept_id = current_setting('app.dept_id'));
```

## 4.3 Database Encryption

### Types:

**1. Transparent Data Encryption (TDE):**
- Encrypts data at the storage level
- Automatic encryption/decryption on read/write
- No application changes needed
- Protects against physical theft of storage

**2. Column-Level Encryption:**
- Encrypts specific sensitive columns
- More granular than TDE
- Application may need to manage keys
- Example: Encrypting credit card numbers

```sql
-- Create master key
CREATE MASTER KEY ENCRYPTION BY PASSWORD = 'StrongPassword';

-- Create certificate
CREATE CERTIFICATE SensitiveCert WITH SUBJECT = 'Sensitive Data';

-- Create symmetric key
CREATE SYMMETRIC KEY SSN_Key
    WITH ALGORITHM = AES_256
    ENCRYPTION BY CERTIFICATE SensitiveCert;

-- Encrypt data
INSERT INTO employees (ssn_encrypted)
VALUES (EncryptByKey(Key_GUID('SSN_Key'), '123-45-6789'));

-- Decrypt data
SELECT CONVERT(varchar, DecryptByKey(ssn_encrypted)) as ssn
FROM employees;
```

**3. Application-Level Encryption:**
- Encrypts data before sending to database
- Maximum control
- Requires key management in application

---

# Unit 5: DoS Attacks (6 Hrs)

## 5.1 Denial of Service Overview

### Definition:
DoS attacks attempt to make a system or network resource unavailable to legitimate users by overwhelming it with malicious traffic or requests.

### Attack Categories:

```
DoS ATTACK TYPES
═══════════════════

1. Volume-Based Attacks
   - UDP floods
   - ICMP floods
   - Amplification attacks

2. Protocol Attacks
   - SYN floods
   - Ping of Death
   - Smurf attack

3. Application Layer Attacks
   - HTTP floods
   - Slowloris
   - DNS query floods
```

## 5.2 Flooding Attacks

### 5.2.1 UDP Flood:
- Sends large number of UDP packets to random ports
- Server checks for applications on each port (ICMP unreachable)
- Consumes server resources and network bandwidth

### 5.2.2 ICMP Flood (Ping Flood):
- Sends ICMP Echo Request packets
- Server responds with Echo Reply
- Consumes bandwidth and CPU
- Source IP can be spoofed

### 5.2.3 SYN Flood:
```
┌─────────────────────────────────────────────────────────────┐
│                    SYN FLOOD ATTACK                          │
│                                                              │
│  Attacker                Victim Server                       │
│      │                      │                                │
│      │──── SYN (spoofed) ──▶│  Allocates TCB                │
│      │──── SYN (spoofed) ──▶│  Allocates TCB                │
│      │──── SYN (spoofed) ──▶│  Allocates TCB                │
│      │       ...            │  SYN queue fills              │
│      │                      │                                │
│      │    (No ACK returns)  │  Legitimate connections        │
│      │                      │  are refused                  │
└─────────────────────────────────────────────────────────────┘
```

**Mechanism:**
1. Attacker sends many SYN packets with spoofed source IPs
2. Server responds with SYN-ACK and waits for ACK (half-open connection)
3. Server maintains state in SYN backlog queue
4. Queue fills, preventing legitimate connections

### 5.2.4 HTTP Flood:
- Sends seemingly legitimate HTTP GET/POST requests
- Harder to distinguish from legitimate traffic
- Consumes application server resources
- Requires less bandwidth than volume attacks

## 5.3 DDoS (Distributed Denial of Service)

### Architecture:
```
┌─────────────────────────────────────────────────────────────┐
│                    DDoS ARCHITECTURE                         │
│                                                              │
│                      Attacker                                │
│                         │                                    │
│                    Control (Handler)                         │
│                    ┌──────┴──────┐                           │
│                    │             │                           │
│              ┌─────┴─────┐ ┌─────┴─────┐                     │
│              │ Zombie 1  │ │ Zombie 2  │ ...  Zombie N      │
│              │ (Bot)     │ │ (Bot)     │      (Bot)          │
│              └─────┬─────┘ └─────┬─────┘      └──┬──┘        │
│                    │             │               │           │
│                    └─────────────┼───────────────┘           │
│                                  │                           │
│                                  ▼                           │
│                            VICTIM                            │
└─────────────────────────────────────────────────────────────┘
```

### Botnet:
- Network of compromised computers (bots/zombies)
- Controlled remotely by attacker (botmaster)
- Used for DDoS, spam, data theft
- Communication: IRC, HTTP, P2P

## 5.4 Reflector / Amplifier Attacks

### 5.4.1 Reflector Attack:
```
Attacker (spoofed victim IP)      Reflector (DNS, NTP, etc.)      Victim
      │                                     │                       │
      │── Request (src = victim) ──────────▶│                       │
      │                                     │── Response ──────────▶│
```

- Attacker sends requests with spoofed source IP (victim)
- Legitimate servers (reflectors) respond to victim
- Victim is flooded with responses

### 5.4.2 Amplification Attack:
**Definition:** Reflector attack where the response is much larger than the request, multiplying the attack traffic.

**Amplification Factors:**
| Protocol | Request Size | Response Size | Amplification Factor |
|----------|--------------|---------------|---------------------|
| DNS (ANY query) | ~60 bytes | ~4000 bytes | ~50-100x |
| NTP (monlist) | ~90 bytes | ~48000 bytes | ~550x |
| SSDP | ~50 bytes | ~7000 bytes | ~140x |
| Memcached | ~15 bytes | ~1MB+ | ~50,000x |
| CLDAP | ~60 bytes | ~7000 bytes | ~100x |

### DNS Amplification Attack Flow:
```
Attacker: Sends small DNS query (ANY type) with spoofed source = victim
Open DNS Resolver: Sends large DNS response to victim
Victim: Overwhelmed by amplified traffic (50-100x amplification)
```

## 5.5 Defense Mechanisms

### Defense Layers:
```
┌─────────────────────────────────────────────────────────────┐
│                  DDoS DEFENSE LAYERS                         │
│                                                              │
│  Layer 1: Edge / ISP                                         │
│  - Traffic scrubbing                                         │
│  - BGP blackholing                                           │
│  - Rate limiting                                             │
│                                                              │
│  Layer 2: Network Infrastructure                             │
│  - Firewalls                                                 │
│  - IPS/IDS                                                   │
│  - Load balancers                                            │
│                                                              │
│  Layer 3: Application                                        │
│  - WAF                                                       │
│  - CAPTCHA                                                   │
│  - Rate limiting                                             │
│                                                              │
│  Layer 4: Monitoring & Response                               │
│  - Anomaly detection                                         │
│  - Traffic analysis                                          │
│  - Incident response                                         │
└─────────────────────────────────────────────────────────────┘
```

### Specific Defenses:

| Defense | How it Works | Effectiveness |
|---------|-------------|---------------|
| **Ingress/Egress Filtering** | Block spoofed IPs at network edge | Prevents spoofing |
| **Rate Limiting** | Limit requests per source | Mitigation |
| **TCP SYN Cookies** | Avoid allocating state until ACK received | Effective against SYN floods |
| **Reverse Proxy** | Filter traffic before reaching server | Good |
| **DDoS Protection Service** | Cloud-based scrubbing (Cloudflare, Akamai) | Very effective |
| **Anycast Network** | Distribute traffic across multiple locations | Good |
| **CAPTCHA** | Verify human users | Effective for app-layer |
| **Blackholing** | Drop all traffic to victim (ISPs) | Stops attack but blocks legit traffic |

### TCP SYN Cookie Mechanism:
```
1. Server receives SYN, computes cookie = hash(src_ip, src_port, server_secret)
2. Sends SYN-ACK with cookie as sequence number
3. Does NOT allocate TCB (no state stored)
4. When ACK arrives, server computes cookie from ACK-1
5. If cookie matches, allocate TCB and complete connection
```

---

# Unit 6: Intrusion Detection/Prevention (6 Hrs)

## 6.1 IDS (Intrusion Detection System)

### Definition:
IDS monitors network traffic or system activity for malicious activities or policy violations and generates alerts.

### Types of IDS:

```
IDS CLASSIFICATION
════════════════════

By Detection Method:
  ├── Signature-Based (Misuse Detection)
  │   - Matches known attack patterns
  │   - Low false positives
  │   - Cannot detect new attacks
  │
  └── Anomaly-Based
      - Establishes baseline of normal behavior
      - Flags deviations
      - Can detect new attacks
      - Higher false positives

By Monitoring Scope:
  ├── NIDS (Network-based)
  │   - Monitors network traffic
  │   - Passive (sniffing)
  │   - Can monitor multiple hosts
  │
  ├── HIDS (Host-based)
  │   - Monitors single host
  │   - Logs, file integrity, system calls
  │   - Detailed analysis
  │
  └── Hybrid
      - Combines NIDS and HIDS
```

### Signature-Based Detection Example:
```
Rule: alert tcp $EXTERNAL_NET any -> $HTTP_SERVERS $HTTP_PORTS
      (msg: "SQL Injection Attempt";
       content: "' OR '1'='1"; 
       sid: 12345;)
```

### Anomaly-Based Detection:
- **Statistical:** Mean, standard deviation of traffic patterns
- **Machine Learning:** Classification, clustering
- **Knowledge-Based:** Expert systems
- **Behavioral:** User and entity behavior analytics (UEBA)

### IDS Components:
```
┌─────────────────────────────────────────────────────────────┐
│                  IDS COMPONENTS                              │
│                                                              │
│  Traffic/Audit Source                                        │
│      │                                                       │
│      ▼                                                       │
│  Sensor / Agent                                              │
│  (Captures and preprocesses data)                            │
│      │                                                       │
│      ▼                                                       │
│  Analysis Engine                                             │
│  (Signature matching / Anomaly detection)                    │
│      │                                                       │
│      ▼                                                       │
│  Alert / Response                                            │
│  (Notification, logging, blocking)                           │
│      │                                                       │
│      ▼                                                       │
│  Management Console                                          │
│  (Dashboard, reporting, configuration)                       │
└─────────────────────────────────────────────────────────────┘
```

## 6.2 Honeypots

### Definition:
Honeypots are decoy systems designed to attract and trap attackers, allowing monitoring of attack techniques.

### Types:

| Type | Description | Interaction Level |
|------|-------------|------------------|
| **Low-Interaction** | Simulates services, minimal risk | Low |
| **High-Interaction** | Real OS and applications, more data | High |
| **Production Honeypot** | Within production network | Varies |
| **Research Honeypot** | For studying attacker behavior | High |

### Honeypot Deployment:
```
┌─────────────────────────────────────────────────────────────┐
│                  HONEYPOT DEPLOYMENT                         │
│                                                              │
│  Internet                                                    │
│      │                                                       │
│      ▼                                                       │
│  ┌─────────────────────────────────┐                        │
│  │        Firewall                 │                        │
│  │   Block malicious traffic      │                        │
│  └─────────────────────────────────┘                        │
│      │                                                       │
│      ├──────────────────────┐                               │
│      │                      │                               │
│      ▼                      ▼                               │
│  ┌──────────┐          ┌──────────┐                         │
│  │ Production│          │Honeypot  │                         │
│  │ Systems   │          │(Decoy)   │                         │
│  └──────────┘          └──────────┘                         │
│                               │                              │
│                               ▼                              │
│                        Monitoring & Logging                  │
└─────────────────────────────────────────────────────────────┘
```

### Benefits:
- Early warning of attacks
- Research on attacker techniques
- Deterrence (if well-publicized)
- Distraction from real targets

### Honeypot Risks:
- Can be used to attack other systems
- Legal/privacy issues if compromised
- Maintenance overhead

## 6.3 IPS (Intrusion Prevention System)

### Definition:
IPS extends IDS by actively blocking detected threats in real-time.

### IPS vs. IDS:

| Aspect | IDS | IPS |
|--------|-----|-----|
| **Action** | Passive (alert, log) | Active (block, drop) |
| **Position** | Out-of-band (monitoring port) | In-line (traffic passes through) |
| **Latency** | No impact on traffic | Adds latency |
| **Risk** | Low (false positive = alert) | High (false positive = blocking) |
| **Fail Mode** | Fail-open (no impact) | Fail-close (stops traffic) |

### IPS Modes:
1. **Inline IPS:** Traffic passes through IPS
2. **Promiscuous IPS:** Receives copy of traffic, sends TCP resets to block
3. **Out-of-band IPS:** Similar to IDS with automated response

### Intrusion Prevention Techniques:
- **Network-Based:** Drop packets, reset connections, rate limit
- **Host-Based:** Kill process, block user, quarantine system
- **Application-Based:** Block HTTP request, terminate session

---

# Unit 7: Security Operations (5 Hrs)

## 7.1 Compliance

### Security Compliance Frameworks:

| Framework | Focus | Industry |
|-----------|-------|----------|
| **ISO 27001** | Information Security Management | Generic / All industries |
| **PCI DSS** | Payment Card Security | Financial / Retail |
| **HIPAA** | Healthcare Data Privacy | Healthcare |
| **GDPR** | Personal Data Protection | All (EU) |
| **SOX** | Financial Reporting Controls | Public companies |
| **NIST SP 800-53** | Federal Information Systems | US Government |
| **NIST CSF** | Cybersecurity Framework | Critical infrastructure |

### Compliance Process:
1. **Identify applicable regulations:** Determine which laws/standards apply
2. **Gap Analysis:** Compare current controls to requirements
3. **Remediation:** Implement missing controls
4. **Documentation:** Create evidence of compliance
5. **Audit:** Internal/external verification
6. **Continuous Monitoring:** Ongoing compliance tracking

## 7.2 Change Management

### Security Change Management Process:
```
Change Request
    │
    ▼
Classification (Standard / Emergency / Minor / Major)
    │
    ▼
Risk Assessment (Security impact analysis)
    │
    ▼
Change Approval (CAB - Change Advisory Board)
    │
    ▼
Implementation (with security controls)
    │
    ▼
Testing & Validation
    │
    ▼
Post-Implementation Review
    │
    ▼
Documentation & Closure
```

### Security Considerations in Change Management:
- **Authentication:** Verify identity of change requester
- **Authorization:** Ensure proper approvals obtained
- **Audit Trail:** Log all changes
- **Rollback Plan:** Ability to revert changes
- **Security Testing:** Test for vulnerabilities after changes
- **Communication:** Inform affected parties

## 7.3 Software Security

### Secure Software Development Lifecycle (SSDLC):

```
┌─────────────────────────────────────────────────────────────┐
│              SECURE SDLC                                     │
├─────────────────────────────────────────────────────────────┤
│  Phase           Security Activities                         │
├─────────────────────────────────────────────────────────────┤
│  Requirements    Security requirements, threat modeling     │
│  Design          Security architecture review               │
│  Implementation  Secure coding, SAST (static analysis)      │
│  Testing         DAST (dynamic analysis), pen testing       │
│  Deployment      Secure configuration, hardening            │
│  Operations      Monitoring, patch management               │
└─────────────────────────────────────────────────────────────┘
```

### Security Testing:

| Type | Description | Tools |
|------|-------------|-------|
| **SAST** (Static Analysis) | Analyze source code for vulnerabilities | SonarQube, Fortify |
| **DAST** (Dynamic Analysis) | Test running application | OWASP ZAP, Burp Suite |
| **IAST** (Interactive) | Instrument application for runtime analysis | Contrast Security |
| **Penetration Testing** | Manual ethical hacking | Metasploit, custom |
| **Fuzzing** | Input random/invalid data | AFL, Peach |
| **SCA** (Software Composition) | Analyze open source dependencies | OWASP Dependency Check |

---

# Unit 8: Digital Forensics (4 Hrs)

## 8.1 Evidence Collection

### Forensic Process:
```
Identification ──▶ Preservation ──▶ Collection ──▶ Examination ──▶ Analysis ──▶ Reporting
```

### Chain of Custody:
```
┌─────────────────────────────────────────────────────────────┐
│                  CHAIN OF CUSTODY FORM                       │
├─────────────────────────────────────────────────────────────┤
│  Evidence ID: E-2024-001                                     │
│  Description: Laptop - HP EliteBook, SN: ABC123             │
│                                                              │
│  Date/Time    | Person        | Action          | Location  │
│───────────────|───────────────|─────────────────|───────────│
│  Jan 15, 9:00 | Officer Sharma| Seized from site | Crime     │
│  Jan 15, 11:30| Forensics Lab | Received        | Lab       │
│  Jan 16, 10:00| Analyst Rai   | Imaging started  | Lab      │
│  Jan 16, 14:00| Analyst Rai   | Imaging complete | Lab      │
│  Jan 17, 9:00 | Analyst Rai   | Returned to lockup| Lab    │
└─────────────────────────────────────────────────────────────┘
```

### Evidence Types:
- **Volatile Data:** RAM contents, running processes, network connections
- **Non-Volatile Data:** Hard drive contents, backups, logs
- **Order of Volatility:** RAM > Cache > Process table > Temp files > Disk

### Acquisition Methods:
1. **Live Acquisition:** Collect volatile data from running system
2. **Dead Acquisition:** Power off and acquire disk image
3. **Logical Acquisition:** Copy specific files/folders
4. **Physical Acquisition:** Bit-for-bit copy (dd, FTK Imager)

## 8.2 Operating System Forensics

### Windows Forensics:

**Key Artifacts:**
- **Registry:** System configuration, user activity, USB devices
- **Event Logs:** Security, System, Application logs
- **Prefetch:** Recently executed programs
- **$USN Journal:** File system changes
- **Recycle Bin:** Deleted files metadata
- **Browser History:** URLs, downloads, cache
- **LNK Files:** Recently accessed files
- **Memory Dump:** Running processes, network connections

**Registry Forensics:**
```
Key: SYSTEM\CurrentControlSet\Services               (Services)
Key: SOFTWARE\Microsoft\Windows\CurrentVersion\Run    (Startup)
Key: NTUSER.DAT\Software\Microsoft\Windows\Explorer  (User activity)
Key: SAM\Domains\Account\Users                       (User accounts)
```

### Linux Forensics:

**Key Artifacts:**
- **/var/log:** System logs (auth.log, syslog, dmesg)
- **/etc/passwd, /etc/shadow:** User accounts
- **~/.bash_history:** Command history
- **/var/log/wtmp, /var/log/btmp:** Login records
- **/proc:** Running processes (volatile)
- **/home/*/.local/share/Trash:** Deleted files

**File System Timeline:**
```bash
# Create timeline of file activity
fls -r -m / /dev/sda1 > body.txt
mactime -b body.txt > timeline.csv
```

## 8.3 Mobile Forensics

### Mobile Forensic Challenges:
- Encryption (full disk, file-based)
- Secure enclaves
- Cloud backups
- App-specific encryption
- Locked devices
- Remote wipe capabilities

### Mobile Evidence Sources:

**iOS:**
- Physical: Full image (limited on modern devices)
- Logical: iTunes backup (more access)
- Cloud: iCloud data
- Key artifacts: SMS, call logs, photos, app data, keyboard cache

**Android:**
- Physical: dd image (if rooted/unlocked)
- Logical: ADB backup
- Cloud: Google Account data
- Key artifacts: MMS, contacts, installed apps, GPS data

### Acquisition Tools:
- **Cellebrite:** Commercial mobile forensics
- **Oxygen Forensics:** Mobile device analysis
- **Autopsy:** Open-source (mobile modules)
- **ADB:** Android Debug Bridge for data extraction

---

# Important for TU Exams

## Short Answer Questions (5 marks each)

### Q1. Explain the CIA triad in information security.

The CIA triad consists of three core security principles:

**Confidentiality:** Ensuring information is accessible only to authorized parties. Controls: Encryption, access control, authentication.

**Integrity:** Ensuring information is accurate and not modified by unauthorized parties. Controls: Hashing, digital signatures, version control.

**Availability:** Ensuring information is accessible when needed. Controls: Redundancy, backups, failover systems, DoS protection.

### Q2. Differentiate between AES and DES.

| Aspect | AES | DES |
|--------|-----|-----|
| Block Size | 128 bits | 64 bits |
| Key Size | 128/192/256 bits | 56 bits |
| Rounds | 10/12/14 | 16 |
| Structure | Substitution-Permutation | Feistel |
| Security | Secure | Broken (56-bit key) |
| Speed | Fast | Slow on modern hardware |
| Algorithm | Rijndael | IBM/Lucifer |

### Q3. Explain the differences between IDS and IPS.

| Aspect | IDS | IPS |
|--------|-----|-----|
| Action | Alert, log | Block, drop |
| Position | Out-of-band | In-line |
| Traffic impact | None | Adds latency |
| FP risk | Low | High |
| Fail mode | Fail-open | Fail-close |
| Example | Snort, Suricata | Snort inline, Palo Alto |

### Q4. What is SQL injection and how can it be prevented?

SQL injection is a code injection attack where malicious SQL statements are inserted through application input fields.

**Example Attack:**
- Normal: `SELECT * FROM users WHERE id = '123'`
- Attack: `SELECT * FROM users WHERE id = '123' OR '1'='1'`

**Prevention:**
1. Use parameterized queries/prepared statements
2. Use stored procedures
3. Validate and sanitize all input
4. Apply least privilege principle for database accounts
5. Use WAF as additional defense

### Q5. Explain the concept of digital signatures.

A digital signature provides message authentication, integrity, and non-repudiation. Process:
1. **Signing:** Hash message → Encrypt hash with signer's private key → Signature
2. **Verification:** Hash message → Decrypt signature with signer's public key → Compare hashes

Properties: Authenticity, integrity, non-repudiation, verifiability.

### Q6. What is a SYN flood attack and how do SYN cookies defend against it?

**SYN Flood:** Attacker sends many TCP SYN packets with spoofed source IPs, consumes server resources by filling the SYN backlog queue.

**SYN Cookie Defense:**
1. Server computes a cryptographic cookie from connection details
2. Sends SYN-ACK with cookie as sequence number
3. Does NOT allocate TCB (saves memory)
4. On receiving ACK, recomputes cookie to verify legitimacy
5. Only then allocates TCB and completes connection

### Q7. Explain the chain of custody in digital forensics.

Chain of custody is the documented chronological record of evidence handling, including who had access, when, and what actions were performed. It ensures:
- Evidence integrity and admissibility in court
- Clear handling history
- Accountability for evidence
- Tamper detection

Documentation includes: Date/time, person, action, location, purpose, signatures.

### Q8. What is the difference between symmetric and asymmetric encryption?

| Aspect | Symmetric | Asymmetric |
|--------|-----------|------------|
| Key(s) | Single shared key | Public + Private key pair |
| Speed | Fast | Slow |
| Key size | 128-256 bits | 2048-4096 bits |
| Key distribution | Challenging | Easy |
| Use case | Bulk encryption | Key exchange, signatures |
| Examples | AES, DES, RC4 | RSA, ECC, ElGamal |

### Q9. Explain RBAC with a diagram.

RBAC (Role-Based Access Control) assigns permissions to roles, and users to roles, rather than directly to users.

```
Users ──→ Roles ──→ Permissions ──→ Resources
  │         │           │
  │         │           │
  └─────────┴───────────┘
   Many-to-Many    Role has
   relationships    multiple permissions
```

### Q10. What is a DNS amplification attack?

A DNS amplification attack is a DDoS technique where attackers send small DNS queries (with spoofed source IP = victim) to open DNS resolvers, which respond with large responses, amplifying traffic.

**Flow:** Attacker (small DNS ANY query) → Open DNS Resolver (large response ~4000 bytes) → Victim
**Amplification Factor:** ~50-100x

## Long Answer Questions (10 marks each)

### Q11. Explain AES in detail with its structure, operations, and security features.

**AES (Advanced Encryption Standard)** is a symmetric block cipher adopted by NIST in 2001 to replace DES.

**Key Parameters:**
- Block size: 128 bits (4×4 byte matrix)
- Key sizes: 128, 192, 256 bits
- Rounds: 10 (AES-128), 12 (AES-192), 14 (AES-256)

**AES Structure:**
The state is organized as a 4×4 matrix of bytes. Each round transforms this state through four operations:

**1. SubBytes:**
- Non-linear byte substitution using S-box
- Each byte is replaced with another from a 16×16 lookup table
- Provides confusion (non-linear relationship between key and ciphertext)
- S-box is designed to resist linear and differential cryptanalysis

**2. ShiftRows:**
- Row 0: No shift
- Row 1: Shift left by 1
- Row 2: Shift left by 2
- Row 3: Shift left by 3
- Provides diffusion (spreads influence of bytes)

**3. MixColumns:**
- Each column is multiplied by a fixed matrix over GF(2^8)
- Combines all four bytes in each column
- Provides diffusion across columns
- Not applied in the final round

**4. AddRoundKey:**
- XOR with round key derived from original key via key expansion
- Round keys are generated through Rijndael key schedule

**Key Expansion:**
- Original key expanded into (rounds+1) round keys
- Each round key is 128 bits (4 words)
- Uses RotWord, SubWord, and Rcon operations

**Security:**
- No practical attacks on full-round AES
- Side-channel attacks (power analysis, timing) target implementations
- Quantum attacks require Grover's algorithm (effectively halves security)
- Currently recommended for all symmetric encryption needs

**AES Modes of Operation:**
- **ECB:** Simple but insecure (same plaintext = same ciphertext)
- **CBC:** Uses IV, chaining, most common
- **CTR:** Counter mode, parallelizable
- **GCM:** Authenticated encryption (encryption + MAC)
- **CCM:** Counter with CBC-MAC

### Q12. Describe the RSA-PSS digital signature scheme and compare it with DSA and ECDSA.

**RSA-PSS (Probabilistic Signature Scheme):**
RSA-PSS is a secure signature scheme based on RSA with randomized padding.

**RSA Key Generation:**
1. Choose two large primes p, q
2. Compute n = p × q
3. Compute φ(n) = (p-1)(q-1)
4. Choose e (public exponent, typically 65537)
5. Compute d = e^(-1) mod φ(n)
6. Public key: (n, e), Private key: d

**RSA-PSS Signing:**
```
1. Generate random salt
2. Create padding: 0x00 || 0x01 || PS || 0x00 || maskedHash || salt
3. Convert to integer: m = OS2IP(padded)
4. Compute signature: s = m^d mod n
```

**RSA-PSS Verification:**
```
1. Compute m' = s^e mod n
2. Convert m' to padding string
3. Verify padding structure
4. Recover and check hash
```

**Comparison:**

| Aspect | RSA-PSS | DSA | ECDSA |
|--------|---------|-----|-------|
| Security Basis | Integer factorization | Discrete logarithm | EC discrete log |
| Key Size (equiv. security) | 2048 bits | 2048 bits | 256 bits |
| Signature Size | 2048 bits | ~320 bits | ~512 bits |
| Signing Speed | Moderate (exponentiation) | Moderate | Fast |
| Verification Speed | Fast | Moderate | Moderate |
| Provable Security | Yes (random oracle) | Yes | Yes |
| Standard | FIPS 186-4 | FIPS 186-4 | FIPS 186-4 |

**When to Use Each:**
- **RSA-PSS:** When compatibility with RSA infrastructure needed, especially in legacy systems
- **DSA:** When standard compliance requires it (US government systems)
- **ECDSA:** When smaller signatures and keys are important (mobile, IoT)

### Q13. Explain DDoS attack types and defense mechanisms in detail.

**DDoS Attack Types:**

**1. Volume-Based Attacks:**
- **UDP Flood:** Overwhelms bandwidth with UDP packets
- **ICMP Flood:** Ping packets consume network resources
- **DNS Amplification:** Small queries to DNS servers generate large responses (50-100x amplification)
- **NTP Amplification:** Monlist command generates 550x amplification
- **Memcached Amplification:** Can achieve 50,000x amplification

**2. Protocol Attacks:**
- **SYN Flood:** Exhausts server's TCP connection queue
- **Ping of Death:** Oversized packets crash systems
- **Smurf Attack:** ICMP echo to broadcast address with spoofed source
- **Fragmentation Attacks:** Overlapping/malformed fragments

**3. Application Layer Attacks:**
- **HTTP Flood:** Seemingly legitimate HTTP requests consume server resources
- **Slowloris:** Slow, partial HTTP requests keep connections open
- **DNS Query Flood:** Overwhelms DNS servers
- **WordPress XML-RPC:** Pingback amplification

**Defense Mechanisms:**

**Layer 1 - Network Edge (ISP):**
- **Ingress/Egress Filtering (BCP 38):** Block packets with spoofed source IPs
- **BGP Blackholing/RTBH:** Divert attack traffic to null
- **Traffic Scrubbing:** Cloud-based DDoS protection (Cloudflare, Akamai, AWS Shield)
- **Rate Limiting:** Restrict traffic volume per source

**Layer 2 - Network Infrastructure:**
- **Firewalls:** Block specific traffic patterns
- **IPS/IDS:** Detect and block attack signatures
- **Load Balancers:** Distribute traffic across resources
- **Anycast Networks:** Distribute traffic across multiple data centers

**Layer 3 - Host/Server:**
- **SYN Cookies:** Prevent SYN flood resource exhaustion
- **Connection Limits:** Maximum connections per source IP
- **Resource Limits:** CPU/memory limits per connection
- **Application Throttling:** Rate limits for API endpoints

**Layer 4 - Detection and Response:**
- **Anomaly Detection:** Baseline traffic analysis for deviations
- **NetFlow Analysis:** Traffic flow monitoring
- **SIEM Integration:** Correlate events across sources
- **Incident Response Plan:** Prepared procedures for attack mitigation

**DDoS Response Plan:**
1. Detection: Alert from monitoring tools
2. Triage: Confirm attack, identify type and scale
3. Mitigation: Activate defense mechanisms
4. Communication: Inform stakeholders
5. Investigation: Determine attacker and method
6. Recovery: Restore normal operations
7. Post-Mortem: Improve defenses

### Q14. Explain the digital forensics process with a case study.

**Case Study: Data Breach Investigation**

**Phase 1 - Identification:**
- Incident reported: Unauthorized data access detected in HR database
- Scope: Determine systems affected (database server, web app server)
- Team: Forensic investigators, IT security, legal counsel

**Phase 2 - Preservation:**
- Isolate affected systems from network
- Create forensic images (bit-for-bit copies):
  - Database server hard drive (dd image)
  - Memory dump of web server
  - Network packet captures (PCAP files)
- Document system state with photos and notes
- Establish chain of custody for all evidence

**Phase 3 - Collection:**
- **Volatile Data (order of volatility):**
  1. RAM contents (memory dump)
  2. Network connections
  3. Running processes
  4. Open files
  5. System date/time
- **Non-Volatile Data:**
  1. Hard drive images
  2. Database transaction logs
  3. Web server access logs
  4. Firewall logs
  5. Authentication logs

**Phase 4 - Examination:**
- **Windows Registry Analysis:**
  - USB device history
  - User account activity
  - Recently accessed files
- **Event Log Analysis:**
  - Security log: Failed logins, privilege use
  - System log: Service changes, errors
- **Database Logs:**
  - SQL queries executed
  - Time of unusual queries
  - User accounts used
- **Web Server Logs:**
  - IP addresses accessing sensitive URLs
  - SQL injection attempts
  - Brute force patterns

**Phase 5 - Analysis:**
- Correlate evidence: Attacker IP (185.xxx.xxx.xx) appeared in web logs at 2:00 AM, same IP accessed database via SQL injection
- Timeline reconstruction:
  - 02:00: SQL injection attempt on login page
  - 02:05: Successful extraction of credentials
  - 02:10: Access to HR database with stolen credentials
  - 02:30: Data exfiltration (10,000 records)
- Attribution: IP traced to VPN exit node, limited attribution

**Phase 6 - Reporting:**
- Executive summary for management
- Technical report for IT team
- Evidence documentation for legal proceedings
- Recommendations:
  - Implement parameterized queries
  - Deploy WAF
  - Enable multi-factor authentication
  - Increase monitoring

### Q15. Explain Post-Quantum Cryptography. Why is it needed and what approaches exist?

**Why Post-Quantum Cryptography?**
Quantum computers pose a fundamental threat to current cryptography:
- **Shor's Algorithm:** Factors large numbers and computes discrete logarithms in polynomial time
  - Breaks RSA, DSA, ElGamal, ECDSA, ECDH
- **Grover's Algorithm:** Quadratically speeds up brute-force search
  - Effectively halves security of symmetric algorithms (AES-256 → 128-bit security)

**Timeline:**
- Cryptographically relevant quantum computer: 10-20 years (estimated)
- Need to transition before quantum computers arrive
- "Store now, decrypt later" threat

**Post-Quantum Approaches:**

**1. Lattice-Based Cryptography:**
- Based on Learning With Errors (LWE) and Shortest Vector Problem (SVP)
- Most promising and versatile approach
- **Kyber** (KEM): NIST-selected standard
- **Dilithium** (Signatures): NIST-selected standard
- **Falcon** (Signatures): NIST-selected, compact signatures

**2. Code-Based Cryptography:**
- Based on error-correcting codes (Goppa codes)
- **Classic McEliece:** Oldest candidate, very large public keys
- Very secure but impractical key sizes (1MB+)

**3. Hash-Based Signatures:**
- Based on hash function security
- **SPHINCS+:** Stateless signatures, NIST-selected
- **XMSS:** Stateful signatures (requires tracking state)
- Simple, well-understood security

**4. Multivariate Cryptography:**
- Based on multivariate quadratic equations (MQ problem)
- **Rainbow** (broken in 2022)
- Small signatures, large keys

**5. Isogeny-Based Cryptography:**
- Based on isogenies between elliptic curves
- **SIKE** (broken in 2022 by key recovery attack)
- Smallest keys, but recently broken

**NIST Standardization (2024):**
- **Kyber:** Primary KEM standard
- **Dilithium:** Primary signature standard
- **Falcon:** Alternative signature (compact)
- **SPHINCS+:** Backup signature (conservative security)

**Transition Challenges:**
- Performance: Post-quantum algorithms are slower and have larger keys
- Integration: Need hybrid schemes (classical + quantum-safe)
- Protocol updates: TLS, SSH, IPsec all need updating
- Standardization: Still evolving

---

# References

1. Stallings, W. (2022). *Cryptography and Network Security: Principles and Practice* (8th ed.). Pearson.
2. Stallings, W., & Brown, L. (2018). *Computer Security: Principles and Practice* (4th ed.). Pearson.
3. Stallings, W. (2018). *Network Security Essentials* (6th ed.). Pearson.
4. Johansen, G. (2020). *Digital Forensics and Incident Response* (2nd ed.). Packt Publishing.
5. Stuttard, D., & Pinto, M. (2011). *The Web Application Hacker's Handbook* (2nd ed.). Wiley.
6. Schneier, B. (2015). *Applied Cryptography* (20th Anniversary ed.). Wiley.
7. NIST. (2001). *FIPS 197: Advanced Encryption Standard*.
8. NIST. (2013). *FIPS 186-4: Digital Signature Standard*.
9. NIST. (2024). *FIPS 203-205: Post-Quantum Cryptography Standards*.
10. Casey, E. (2011). *Digital Evidence and Computer Crime* (3rd ed.). Academic Press.

---

*End of MIT504 - Information Security Study Notes*

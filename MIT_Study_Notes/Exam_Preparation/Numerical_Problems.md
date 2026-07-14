# Numerical Problems Compilation

## TU MIT Semester III & IV - Numerical Problem Bank

---

## Section 1: Query Optimization - Cost Calculations

### 1.1 Join Cost Estimation

**Formula Reference:**

- **Nested Loop Join:** Cost = N × M (where N = outer relation blocks, M = inner relation blocks)
- **Block Nested Loop Join:** Cost = N + N × M (with M memory blocks)
- **Merge Join:** Cost = N + M (sorted) or N log N + M log M + N + M (unsorted)
- **Hash Join:** Cost = 2(N + M) (build + probe)

**Key Parameters:**
- `n_r`: Number of tuples in relation r
- `b_r`: Number of blocks containing tuples of r
- `f_r`: Blocking factor (tuples per block) = n_r / b_r
- `V(A, r)`: Number of distinct values of attribute A in r

**Problem 1: Nested Loop Join**

**Given:**
- Relation R: n_R = 5000 tuples, b_R = 100 blocks
- Relation S: n_S = 10000 tuples, b_S = 400 blocks
- Memory available M = 5 blocks

**Find:** Cost of nested loop join (R as outer)

**Solution:**
```
Nested Loop Join Cost = b_R × b_S
= 100 × 400
= 40,000 block transfers
```

**Problem 2: Block Nested Loop Join**

**Given:**
- Same relations as Problem 1
- M = 5 blocks (M-2 = 3 blocks for outer)
- R as outer

**Find:** Cost of block nested loop join

**Solution:**
```
Blocks of R per iteration = M - 2 = 3 blocks
Number of iterations = ⌈b_R / (M-2)⌉ = ⌈100/3⌉ = 34 iterations
Cost per iteration = 3 blocks read from R + b_S blocks from S

Total cost = b_R + ⌈b_R / (M-2)⌉ × b_S
= 100 + 34 × 400
= 100 + 13,600
= 13,700 block transfers
```

**Problem 3: Merge Join**

**Given:**
- Both relations sorted on join attribute
- b_R = 100 blocks, b_S = 400 blocks

**Find:** Cost of merge join

**Solution:**
```
If both sorted:
Cost = b_R + b_S = 100 + 400 = 500 block transfers

If not sorted (need sort):
Cost = 2b_R(1 + log(b_R/M)) + 2b_S(1 + log(b_S/M)) + (b_R + b_S)
```

**Problem 4: Hash Join**

**Given:**
- b_R = 100, b_S = 400
- M = 5 blocks

**Find:** Cost of hash join

**Solution:**
```
Build phase: Cost to read/hash = 2(b_R + b_S) = 2(100+400) = 1000
Probe phase: Cost to read partitions = 2(b_R + b_S) = 1000

Total cost = 1000 + 1000 = 2000 block transfers

Check if partitions fit in memory:
Number of partitions = ⌈b_S/M⌉ = ⌈400/5⌉ = 80 partitions
Each partition of S = 400/80 = 5 blocks (fits in M-1 = 4) ✓
```

**Problem 5: Selection with Index**

**Given:**
- Relation R: n_R = 10,000 tuples, b_R = 500 blocks
- B+ tree index on attribute A with height h = 3
- V(A, R) = 50 distinct values
- Uniform distribution assumption

**Find:** Cost of selection σ_A=value(R) using index, assuming A is a key

**Solution:**
```
If A is a key (unique):
Cost = h + 1 = 3 + 1 = 4 I/O operations

If A is not a key:
Tuples satisfying condition = n_R / V(A, R) = 10,000 / 50 = 200 tuples
Blocks containing these tuples ≈ 200/f_R (where f_R = n_R/b_R = 20)

Cost = h + (tuples/v) blocks = 3 + 10 = 13 I/O operations
```

---

## Section 2: Distributed Database - Query Processing Cost

### 2.1 Semi-Join Cost Calculation

**Formula:**
- Cost without semi-join = b_R + b_S × n_R
- Cost with semi-join = b_R + b_S + b_R × |π_A(S)|

**Problem 6: Semi-Join Optimization**

**Given:**
- R located at Site 1: n_R = 1000 tuples, b_R = 100, tuple size = 200 bytes
- S located at Site 2: n_S = 5000 tuples, b_S = 500, tuple size = 250 bytes
- Join attribute A: 10 bytes
- V(A, R) = 100, V(A, S) = 200
- Network transfer rate = 1000 bytes/unit

**Find:** Cost of R ⋈ S with and without semi-join

**Solution:**
```
Without semi-join (ship R to S):
Transfer R = b_R × block_size = 100 × (200 × n_R/b_R) = 100 × 2000 = 200,000 bytes
Cost = 200,000 / 1000 = 200 units

With semi-join (R ⋉ S then join):
Step 1: Project π_A(S) → size = 200 × 10 = 2000 bytes
Transfer π_A(S) from Site 2 to Site 1
Cost₁ = 2000 / 1000 = 2 units

Step 2: Compute R' = R ⋉ π_A(S) at Site 1
|π_A(S)| ≈ V(A,S) = 200 distinct values
If uniform: R' size ≈ n_R × (V(A,S)/V(A,R)) = 1000 × (200/100) = 2000 tuples

Step 3: Transfer R' from Site 1 to Site 2
R' size ≈ (2000 × 200) = 400,000 bytes = 400 KB
Wait - recalculate: 2000 tuples × 200 bytes = 400,000 bytes
Cost₂ = 400,000 / 1000 = 400 units

Total with semi-join = Cost₁ + Cost₂ = 2 + 400 = 402 units

But without semi-join = 200 units ← better!

Let's recalculate - sometimes semi-join is better:
If V(A,S) << V(A,R) and projection is small:
Semi-join becomes more efficient.
```

### 2.2 Fragmentation Cost

**Problem 7: Vertical Fragmentation**

**Given:**
- Relation R(A, B, C, D) with size 10,000 tuples
- Application 1: Needs A, B, C from 5000 tuples
- Application 2: Needs A, D from all tuples
- Tuple size: A=10B, B=20B, C=30B, D=40B

**Find:** Optimal vertical fragmentation

**Solution:**
```
Without fragmentation (all attributes):
Each tuple = 10+20+30+40 = 100 bytes
App 1 reads: 5000 × 100 = 500,000 bytes
App 2 reads: 10000 × 100 = 1,000,000 bytes
Total I/O = 1,500,000 bytes

With fragmentation:
Fragment 1: R1(A, B, C) - each tuple = 10+20+30 = 60 bytes
Fragment 2: R2(A, D) - each tuple = 10+40 = 50 bytes

App 1 reads R1: 5000 × 60 = 300,000 bytes
App 2 reads R2: 10000 × 50 = 500,000 bytes
Total I/O = 800,000 bytes

Savings = (1,500,000 - 800,000) / 1,500,000 = 46.7%

Need join on A when both apps need all attributes.
Join cost: R1 ⋈ R2 → n_R ≈ 10,000, cost with merge join ≈ 10,000 × (60+50) = 1,100,000 bytes
Still better than 1,500,000 without fragmentation.
```

---

## Section 3: Cryptography - RSA, AES

### 3.1 RSA Algorithm - Full Worked Examples

**Problem 8: Basic RSA Parameter Generation**

**Given:** p = 17, q = 11
**Find:** n, φ(n), e, d

**Solution:**
```
Step 1: Compute n = p × q = 17 × 11 = 187

Step 2: Compute φ(n) = (p-1)(q-1) = 16 × 10 = 160

Step 3: Choose e where 1 < e < φ(n) and gcd(e, φ(n)) = 1
Try e = 7
gcd(7, 160) = 1 ✓

Step 4: Compute d ≡ e⁻¹ mod φ(n)
d × 7 ≡ 1 (mod 160)

Euclidean Algorithm:
160 = 7 × 22 + 6
7 = 6 × 1 + 1
6 = 1 × 6 + 0

Back substitution:
1 = 7 - 6 × 1
1 = 7 - (160 - 7 × 22) × 1
1 = 7 - 160 + 7 × 22
1 = 7 × 23 - 160 × 1

Therefore: d = 23

Verification: e × d mod φ(n) = 7 × 23 mod 160 = 161 mod 160 = 1 ✓

Public Key: (e=7, n=187)
Private Key: (d=23, n=187)
```

**Problem 9: RSA Encryption and Decryption**

**Given:** Public key (e=7, n=187), Private key (d=23, n=187)
**Find:** Encrypt M = 88, then decrypt

**Solution:**
```
Encryption: C = M^e mod n = 88⁷ mod 187

Step by step modular exponentiation:
88² = 7744 mod 187
187 × 41 = 7667
7744 - 7667 = 77
So 88² ≡ 77 (mod 187)

88⁴ = (88²)² = 77² = 5929 mod 187
187 × 31 = 5797
5929 - 5797 = 132
So 88⁴ ≡ 132 (mod 187)

88⁷ = 88⁴ × 88² × 88¹
= 132 × 77 × 88 mod 187
First: 132 × 77 = 10164 mod 187
187 × 54 = 10098
10164 - 10098 = 66
So 132 × 77 ≡ 66 (mod 187)

Then: 66 × 88 = 5808 mod 187
187 × 31 = 5797
5808 - 5797 = 11

C = 11

Decryption: M = C^d mod n = 11²³ mod 187

11² = 121 mod 187
11⁴ = 121² = 14641 mod 187
187 × 78 = 14586
14641 - 14586 = 55
So 11⁴ ≡ 55 (mod 187)

11⁸ = 55² = 3025 mod 187
187 × 16 = 2992
3025 - 2992 = 33
So 11⁸ ≡ 33 (mod 187)

11¹⁶ = 33² = 1089 mod 187
187 × 5 = 935
1089 - 935 = 154
So 11¹⁶ ≡ 154 (mod 187)

11²³ = 11¹⁶ × 11⁴ × 11² × 11¹
= 154 × 55 × 121 × 11 mod 187

Notice: 55 × 11 = 605, 121 × 154 = 18634
This is getting complex. Let's use repeated squaring properly:

23 in binary = 10111
So 11²³ = 11¹⁶ × 11⁴ × 11² × 11¹

We found:
11¹ ≡ 11 (mod 187)
11² ≡ 121 (mod 187)
11⁴ ≡ 55 (mod 187)
11⁸ ≡ 33 (mod 187)
11¹⁶ ≡ 154 (mod 187)

Compute stepwise:
Step 1: 154 × 55 = 8470 mod 187
187 × 45 = 8415
8470 - 8415 = 55

Step 2: 55 × 121 = 6655 mod 187
187 × 35 = 6545
6655 - 6545 = 110

Step 3: 110 × 11 = 1210 mod 187
187 × 6 = 1122
1210 - 1122 = 88

M = 88 ✓ (Matches original message)
```

**Problem 10: RSA with Different Parameters**

**Given:** p = 13, q = 19
**Find:** n, φ(n), choose appropriate e, find d, encrypt M = 20, decrypt

**Solution:**
```
n = 13 × 19 = 247
φ(n) = 12 × 18 = 216

Choose e = 5 (gcd(5, 216) = 1 ✓)

Find d = 5⁻¹ mod 216
Extended Euclidean:
216 = 5 × 43 + 1
5 = 1 × 5 + 0

Back: 1 = 216 - 5 × 43
1 = 216 - 215
So: 5 × (-43) ≡ 1 (mod 216)
d = 216 - 43 = 173

Check: 5 × 173 = 865 mod 216 = 1 ✓

Public Key: (5, 247)
Private Key: (173, 247)

Encrypt M = 20:
C = 20⁵ mod 247
20² = 400 mod 247 = 153
20⁴ = 153² = 23409 mod 247
247 × 94 = 23218
23409 - 23218 = 191
So 20⁴ ≡ 191 (mod 247)

20⁵ = 20⁴ × 20 = 191 × 20 = 3820 mod 247
247 × 15 = 3705
3820 - 3705 = 115

C = 115

Decrypt:
M = 115¹⁷³ mod 247
(This would require more extensive modular exponentiation)
```

### 3.2 Diffie-Hellman Key Exchange

**Problem 11: Diffie-Hellman**

**Given:** Prime p = 23, generator g = 5
Alice chooses private a = 6
Bob chooses private b = 15

**Find:** Shared secret key

**Solution:**
```
Step 1: Alice computes public A = g^a mod p
A = 5⁶ mod 23
5² = 25 mod 23 = 2
5⁴ = 2² = 4
5⁶ = 5⁴ × 5² = 4 × 2 = 8

A = 8 (sent to Bob)

Step 2: Bob computes public B = g^b mod p
B = 5¹⁵ mod 23
5² = 2 (from above)
5⁴ = 4
5⁸ = 4² = 16
5¹⁵ = 5⁸ × 5⁴ × 5² × 5¹
= 16 × 4 × 2 × 5 = 640 mod 23
23 × 27 = 621
640 - 621 = 19

B = 19 (sent to Alice)

Step 3: Shared Secret
Alice computes: K = B^a mod p = 19⁶ mod 23
Bob computes: K = A^b mod p = 8¹⁵ mod 23

Alice's computation:
19² = 361 mod 23 = 361 - 23×15 = 361-345 = 16
19⁴ = 16² = 256 mod 23 = 256-23×11 = 256-253 = 3
19⁶ = 19⁴ × 19² = 3 × 16 = 48 mod 23 = 2

Bob's computation:
8² = 64 mod 23 = 18
8⁴ = 18² = 324 mod 23 = 324-23×14 = 324-322 = 2
8⁸ = 2² = 4
8¹⁵ = 8⁸ × 8⁴ × 8² × 8¹ = 4 × 2 × 18 × 8 = 1152 mod 23
23 × 50 = 1150, 1152-1150 = 2

Shared Secret K = 2 ✓
```

---

## Section 4: Effort Estimation - COCOMO

### 4.1 COCOMO Basic Model

**Formulas:**
- **Organic:** E = 2.4 × (KLOC)^1.05, D = 2.5 × E^0.38
- **Semi-detached:** E = 3.0 × (KLOC)^1.12, D = 2.5 × E^0.35
- **Embedded:** E = 3.6 × (KLOC)^1.20, D = 2.5 × E^0.32

Where:
- E = Effort in Person-Months (PM)
- D = Development Time in Months
- P = Productivity = KLOC / E
- Staff = E / D

**Problem 12: Basic COCOMO - Organic Mode**

**Given:** Project size = 32 KLOC, Organic mode
**Find:** Effort, development time, staff required

**Solution:**
```
E = 2.4 × (KLOC)^1.05
E = 2.4 × 32^1.05

log(32) = 1.5051
1.05 × 1.5051 = 1.5804
32^1.05 = 10^1.5804 = 38.07

E = 2.4 × 38.07 = 91.37 Person-Months

D = 2.5 × E^0.38
D = 2.5 × 91.37^0.38

log(91.37) = 1.9608
0.38 × 1.9608 = 0.7451
91.37^0.38 = 10^0.7451 = 5.56

D = 2.5 × 5.56 = 13.9 Months

Staff = E/D = 91.37/13.9 = 6.57 ≈ 7 persons

Productivity = KLOC/E = 32/91.37 = 0.35 KLOC/PM
```

**Problem 13: Basic COCOMO - Mode Comparison**

**Given:** Project size = 50 KLOC
**Find:** Compare E, D for all three modes

**Solution:**
```
Organic:
E = 2.4 × 50^1.05
log(50) = 1.6990
1.05 × 1.6990 = 1.7840
50^1.05 = 10^1.7840 = 60.81
E = 2.4 × 60.81 = 145.94 PM

D = 2.5 × 145.94^0.38
log(145.94) = 2.1642
0.38 × 2.1642 = 0.8224
145.94^0.38 = 10^0.8224 = 6.64
D = 2.5 × 6.64 = 16.6 months

Semi-detached:
E = 3.0 × 50^1.12
log(50) = 1.6990
1.12 × 1.6990 = 1.9029
50^1.12 = 10^1.9029 = 79.96
E = 3.0 × 79.96 = 239.88 PM

D = 2.5 × 239.88^0.35
log(239.88) = 2.3799
0.35 × 2.3799 = 0.8330
239.88^0.35 = 10^0.8330 = 6.81
D = 2.5 × 6.81 = 17.0 months

Embedded:
E = 3.6 × 50^1.20
log(50) = 1.6990
1.20 × 1.6990 = 2.0388
50^1.20 = 10^2.0388 = 109.35
E = 3.6 × 109.35 = 393.66 PM

D = 2.5 × 393.66^0.32
log(393.66) = 2.5951
0.32 × 2.5951 = 0.8304
393.66^0.32 = 10^0.8304 = 6.77
D = 2.5 × 6.77 = 16.9 months

Comparison:
| Mode | Effort (PM) | Time (months) | Staff | Productivity (KLOC/PM) |
|------|------------|---------------|-------|----------------------|
| Organic | 146 | 16.6 | 8.8 | 0.343 |
| Semi-detached | 240 | 17.0 | 14.1 | 0.208 |
| Embedded | 394 | 16.9 | 23.3 | 0.127 |
```

### 4.2 Intermediate COCOMO

**Problem 14: Intermediate COCOMO with Cost Drivers**

**Given:**
- Organic mode project, 40 KLOC
- Cost Drivers (15 total, range 0.70 to 1.65):
  - Software reliability (RELY): 1.15 (high)
  - Database size (DATA): 1.08 (high)
  - Product complexity (CPLX): 1.30 (very high)
  - Execution time (TIME): 1.11 (high)
  - Storage (STOR): 1.06 (high)
  - All other drivers: 1.00 (nominal)

**Find:** Adjusted effort and development time

**Solution:**
```
Basic E = 2.4 × 40^1.05
log(40) = 1.6021
1.05 × 1.6021 = 1.6822
40^1.05 = 10^1.6822 = 48.12
E_basic = 2.4 × 48.12 = 115.49 PM

Product of cost drivers = 1.15 × 1.08 × 1.30 × 1.11 × 1.06
= 1.15 × 1.08 = 1.242
× 1.30 = 1.615
× 1.11 = 1.792
× 1.06 = 1.900

E_adjusted = 115.49 × 1.900 = 219.43 PM

D = 2.5 × E_adjusted^0.38
log(219.43) = 2.3414
0.38 × 2.3414 = 0.8897
219.43^0.38 = 10^0.8897 = 7.76
D = 2.5 × 7.76 = 19.4 months

Staff = 219.43 / 19.4 = 11.3 persons
```

---

## Section 5: Network Planning - CPM/PERT

### 5.1 Critical Path Method (CPM)

**Problem 15: CPM - Find Critical Path**

**Given:** Project activities with durations:

| Activity | Predecessor | Duration (weeks) |
|----------|-------------|------------------|
| A | - | 3 |
| B | A | 4 |
| C | A | 2 |
| D | B, C | 5 |
| E | B | 1 |
| F | D, E | 3 |

**Find:** Critical path, total project duration, float for each activity

**Solution:**
```
Network Diagram:
A(3) → B(4) → D(5) → F(3)
A(3) → C(2) → D(5) → F(3)
A(3) → B(4) → E(1) → F(3)

Forward Pass (Earliest Start/Finish):
Activity A: ES=0, EF=0+3=3
Activity B: ES=3, EF=3+4=7
Activity C: ES=3, EF=3+2=5
Activity D: ES=max(7,5)=7, EF=7+5=12
Activity E: ES=7, EF=7+1=8
Activity F: ES=max(12,8)=12, EF=12+3=15

Project Duration = 15 weeks

Backward Pass (Latest Start/Finish):
Activity F: LF=15, LS=15-3=12
Activity D: LF=12, LS=12-5=7
Activity E: LF=12, LS=12-1=11
Activity B: LF=min(7,11)=7, LS=7-4=3
Activity C: LF=7, LS=7-2=5
Activity A: LF=min(3,5)=3, LS=3-3=0

Float = LS - ES or LF - EF:
Activity A: 0-0=0 (critical)
Activity B: 3-3=0 (critical)
Activity C: 5-3=2
Activity D: 7-7=0 (critical)
Activity E: 11-7=4
Activity F: 12-12=0 (critical)

Critical Path: A → B → D → F (15 weeks)
```

### 5.2 PERT - Probabilistic Duration Estimation

**Problem 16: PERT - Expected Time and Variance**

**Given:** Three-time estimates for each activity:

| Activity | Optimistic (a) | Most Likely (m) | Pessimistic (b) |
|----------|----------------|-----------------|-----------------|
| A | 2 | 3 | 4 |
| B | 3 | 5 | 7 |
| C | 1 | 2 | 3 |
| D | 4 | 5 | 9 |
| E | 1 | 2 | 3 |
| F | 2 | 3 | 7 |

**Find:** Expected time (te) and variance for each activity

**Formulas:**
```
te = (a + 4m + b) / 6
Variance = ((b - a) / 6)²
```

**Solution:**
```
Activity A: te = (2 + 12 + 4)/6 = 18/6 = 3.0 weeks
           Var = ((4-2)/6)² = (2/6)² = (1/3)² = 0.111

Activity B: te = (3 + 20 + 7)/6 = 30/6 = 5.0 weeks
           Var = ((7-3)/6)² = (4/6)² = (2/3)² = 0.444

Activity C: te = (1 + 8 + 3)/6 = 12/6 = 2.0 weeks
           Var = ((3-1)/6)² = (2/6)² = (1/3)² = 0.111

Activity D: te = (4 + 20 + 9)/6 = 33/6 = 5.5 weeks
           Var = ((9-4)/6)² = (5/6)² = (5/6)² = 0.694

Activity E: te = (1 + 8 + 3)/6 = 12/6 = 2.0 weeks
           Var = ((3-1)/6)² = (2/6)² = (1/3)² = 0.111

Activity F: te = (2 + 12 + 7)/6 = 21/6 = 3.5 weeks
           Var = ((7-2)/6)² = (5/6)² = (5/6)² = 0.694
```

**Problem 17: PERT - Probability of Completion**

**Given:** From Problem 16, using the same precedence as Problem 15
Critical path: A(3.0) → B(5.0) → D(5.5) → F(3.5)

**Find:**
a) Expected project duration
b) Probability of completing within 18 weeks
c) Probability of completing within 16 weeks

**Solution:**
```
a) Expected project duration = Σ te on critical path
= 3.0 + 5.0 + 5.5 + 3.5 = 17.0 weeks

b) Variance on critical path = 0.111 + 0.444 + 0.694 + 0.694 = 1.943
Standard Deviation = √1.943 = 1.394 weeks

Z for 18 weeks:
Z = (18 - 17.0) / 1.394 = 1.0 / 1.394 = 0.72

From standard normal table:
P(Z ≤ 0.72) = 0.7642
Probability of completing within 18 weeks = 76.4%

c) Z = (16 - 17.0) / 1.394 = -0.72
P(Z ≤ -0.72) = 1 - 0.7642 = 0.2358
Probability of completing within 16 weeks = 23.6%
```

**Problem 18: PERT - Duration for Given Probability**

**Given:** Project with expected duration = 17.0 weeks, standard deviation = 1.394 weeks
**Find:** Duration that provides 95% probability of completion

**Solution:**
```
For 95% probability, Z = 1.645
Z = (D - te) / σ

1.645 = (D - 17.0) / 1.394
D - 17.0 = 1.645 × 1.394 = 2.293
D = 17.0 + 2.293 = 19.29 weeks

So you need to plan for ≈ 19.3 weeks to have 95% confidence.
```

---

## Section 6: Statistics - Hypothesis Testing

### 6.1 Z-Test

**Problem 19: One-Sample Z-Test**

**Given:** A company claims their software process produces code with average defect rate μ = 5 per KLOC.
Sample of 36 projects: mean defect rate x̄ = 5.8 per KLOC, σ = 1.5
α = 0.05

**Find:** Is the company's claim valid?

**Solution:**
```
Step 1: Hypotheses
H₀: μ = 5 (claim is true)
H₁: μ ≠ 5 (claim is false)

Step 2: Test statistic
z = (x̄ - μ) / (σ / √n)
z = (5.8 - 5.0) / (1.5 / √36)
z = 0.8 / (1.5 / 6)
z = 0.8 / 0.25
z = 3.2

Step 3: Critical value
For α = 0.05 (two-tailed)
z_critical = ±1.96

Step 4: Decision
z = 3.2 > 1.96
Reject H₀

Step 5: Conclusion
There is sufficient evidence to reject the company's claim.
The actual defect rate is significantly different from 5 per KLOC.
```

**Problem 20: Two-Sample Z-Test**

**Given:** Compare two development methods.
Method A: n₁ = 50, x̄₁ = 35 days, σ₁ = 8 days
Method B: n₂ = 60, x̄₂ = 40 days, σ₂ = 10 days
α = 0.01

**Find:** Is Method A significantly faster?

**Solution:**
```
Step 1: Hypotheses
H₀: μ₁ = μ₂ (no difference)
H₁: μ₁ < μ₂ (Method A is faster)

Step 2: Test statistic
z = (x̄₁ - x̄₂) / √(σ₁²/n₁ + σ₂²/n₂)
z = (35 - 40) / √(64/50 + 100/60)
z = -5 / √(1.28 + 1.667)
z = -5 / √2.947
z = -5 / 1.717
z = -2.91

Step 3: Critical value
For α = 0.01 (one-tailed)
z_critical = -2.326

Step 4: Decision
z = -2.91 < -2.326
Reject H₀

Step 5: Conclusion
Method A is significantly faster than Method B at 1% significance level.
```

### 6.2 T-Test

**Problem 21: One-Sample T-Test**

**Given:** Sample of 10 projects: effort in person-months
25, 30, 28, 35, 22, 27, 31, 33, 26, 29
Claim: μ = 30 person-months

**Find:** Test the claim at α = 0.05

**Solution:**
```
Step 1: Calculate sample statistics
n = 10
Sum = 25+30+28+35+22+27+31+33+26+29 = 286
x̄ = 286/10 = 28.6

Deviations: (25-28.6), (30-28.6), (28-28.6), (35-28.6), (22-28.6),
           (27-28.6), (31-28.6), (33-28.6), (26-28.6), (29-28.6)
= (-3.6), (1.4), (-0.6), (6.4), (-6.6), (-1.6), (2.4), (4.4), (-2.6), (0.4)

Sum of squared deviations:
12.96 + 1.96 + 0.36 + 40.96 + 43.56 + 2.56 + 5.76 + 19.36 + 6.76 + 0.16 = 134.4

s² = 134.4 / (10-1) = 134.4 / 9 = 14.933
s = √14.933 = 3.864

Step 2: Test statistic
t = (x̄ - μ) / (s / √n)
t = (28.6 - 30.0) / (3.864 / √10)
t = -1.4 / (3.864 / 3.162)
t = -1.4 / 1.222
t = -1.146

Step 3: Critical value
df = n - 1 = 9
For α = 0.05 (two-tailed)
t_critical = ±2.262

Step 4: Decision
|t| = 1.146 < 2.262
Fail to reject H₀

Step 5: Conclusion
There is not enough evidence to reject the claim that mean effort is 30 PM.
```

### 6.3 Chi-Square Test

**Problem 22: Chi-Square Test of Independence**

**Given:** Survey of programming language preference by experience level:

| | Python | Java | C++ | Total |
|---|--------|------|-----|-------|
| **Junior (< 2 yrs)** | 30 | 20 | 10 | 60 |
| **Mid (2-5 yrs)** | 25 | 35 | 20 | 80 |
| **Senior (> 5 yrs)** | 15 | 25 | 20 | 60 |
| **Total** | 70 | 80 | 50 | 200 |

**Find:** Is programming language preference independent of experience level? α = 0.05

**Solution:**
```
Step 1: Hypotheses
H₀: Preference is independent of experience
H₁: Preference depends on experience

Step 2: Expected frequencies
E = (Row Total × Column Total) / Grand Total

Junior-Python: 60 × 70 / 200 = 21
Junior-Java: 60 × 80 / 200 = 24
Junior-C++: 60 × 50 / 200 = 15

Mid-Python: 80 × 70 / 200 = 28
Mid-Java: 80 × 80 / 200 = 32
Mid-C++: 80 × 50 / 200 = 20

Senior-Python: 60 × 70 / 200 = 21
Senior-Java: 60 × 80 / 200 = 24
Senior-C++: 60 × 50 / 200 = 15

Step 3: Calculate chi-square statistic
χ² = Σ (O - E)² / E

Junior-Python: (30-21)²/21 = 81/21 = 3.857
Junior-Java: (20-24)²/24 = 16/24 = 0.667
Junior-C++: (10-15)²/15 = 25/15 = 1.667

Mid-Python: (25-28)²/28 = 9/28 = 0.321
Mid-Java: (35-32)²/32 = 9/32 = 0.281
Mid-C++: (20-20)²/20 = 0/20 = 0

Senior-Python: (15-21)²/21 = 36/21 = 1.714
Senior-Java: (25-24)²/24 = 1/24 = 0.042
Senior-C++: (20-15)²/15 = 25/15 = 1.667

χ² = 3.857 + 0.667 + 1.667 + 0.321 + 0.281 + 0 + 1.714 + 0.042 + 1.667
χ² = 10.216

Step 4: Critical value
df = (r-1)(c-1) = (3-1)(3-1) = 4
For α = 0.05, χ²_critical = 9.488

Step 5: Decision
χ² = 10.216 > 9.488
Reject H₀

Conclusion: Programming language preference is not independent of experience level.
```

**Problem 23: Chi-Square Goodness of Fit**

**Given:** A router distributes traffic across 4 servers equally (25% each).
Observed traffic in 1000 packets: Server A: 280, B: 260, C: 230, D: 230
α = 0.05

**Find:** Is the traffic distribution uniform?

**Solution:**
```
Step 1: Hypotheses
H₀: Traffic is uniformly distributed (25% each)
H₁: Traffic is not uniformly distributed

Step 2: Expected frequencies
Expected count for each server = 1000 × 0.25 = 250

Step 3: Chi-square statistic
χ² = Σ (O - E)² / E

Server A: (280-250)²/250 = 900/250 = 3.6
Server B: (260-250)²/250 = 100/250 = 0.4
Server C: (230-250)²/250 = 400/250 = 1.6
Server D: (230-250)²/250 = 400/250 = 1.6

χ² = 3.6 + 0.4 + 1.6 + 1.6 = 7.2

Step 4: Critical value
df = k - 1 = 4 - 1 = 3
For α = 0.05, χ²_critical = 7.815

Step 5: Decision
χ² = 7.2 < 7.815
Fail to reject H₀

Conclusion: Insufficient evidence to say the distribution is not uniform.
The load balancer is distributing traffic equally.
```

---

## Section 7: Mixed/Numerical from Other Topics

### 7.1 Network Addressing and Subnetting

**Problem 24: Subnet Calculation**

**Given:** IP address 192.168.15.0/24, need 4 subnets
**Find:** Subnet mask, network addresses, host ranges, broadcast addresses

**Solution:**
```
For 4 subnets, need ⌈log₂(4)⌉ = 2 subnet bits

Original mask: /24 = 255.255.255.0
New mask: /26 = 255.255.255.192

Block size = 2^(32-26) = 2^6 = 64 addresses per subnet

Subnet 1: 192.168.15.0/26
  Network: 192.168.15.0
  Host range: 192.168.15.1 - 192.168.15.62
  Broadcast: 192.168.15.63
  Usable hosts: 62

Subnet 2: 192.168.15.64/26
  Network: 192.168.15.64
  Host range: 192.168.15.65 - 192.168.15.126
  Broadcast: 192.168.15.127
  Usable hosts: 62

Subnet 3: 192.168.15.128/26
  Network: 192.168.15.128
  Host range: 192.168.15.129 - 192.168.15.190
  Broadcast: 192.168.15.191
  Usable hosts: 62

Subnet 4: 192.168.15.192/26
  Network: 192.168.15.192
  Host range: 192.168.15.193 - 192.168.15.254
  Broadcast: 192.168.15.255
  Usable hosts: 62
```

### 7.2 Data Compression

**Problem 25: Huffman Coding**

**Given:** String: "MISSISSIPPI"
**Find:** Huffman tree and average code length

**Solution:**
```
Character frequencies:
M: 1, I: 4, S: 4, P: 2
Total: 11 characters

Build Huffman tree:

Step 1: Combine M(1) + P(2) = [M,P](3)

New list: [M,P](3), S(4), I(4)

Step 2: Combine [M,P](3) + S(4) = [M,P,S](7)

New list: [M,P,S](7), I(4)

Step 3: Combine I(4) + [M,P,S](7) = [I,M,P,S](11)

Codes (assigning 0 to left, 1 to right or vice versa):
I: 0
S: 10
P: 110
M: 111

Compression:
M = 111 (3 bits)
I = 0 (1 bit)
S = 10 (2 bits)
P = 110 (3 bits)

Original in 8-bit ASCII: 11 × 8 = 88 bits
Huffman encoded: M(3) + I(1)×4 + S(2)×4 + P(3)×2
= 3 + 4 + 8 + 6 = 21 bits

Average code length = 21/11 = 1.91 bits/character
Compression ratio = 88/21 = 4.19:1
```

---

## Quick Reference: Key Formulas

### Cryptography
| RSA | n = p×q, φ(n) = (p-1)(q-1), C = M^e mod n, M = C^d mod n |
| Diffie-Hellman | A = g^a mod p, K = B^a mod p = A^b mod p |

### Query Optimization
| Nested Loop | Cost = N × M (N=outer blocks, M=inner blocks) |
| Block Nested | Cost = N + ⌈N/(M-2)⌉ × M |
| Merge Join | Cost = N + M (sorted) |
| Hash Join | Cost = 2(N + M) |

### COCOMO
| Organic | E = 2.4×KLOC^1.05, D = 2.5×E^0.38 |
| Semi-detached | E = 3.0×KLOC^1.12, D = 2.5×E^0.35 |
| Embedded | E = 3.6×KLOC^1.20, D = 2.5×E^0.32 |

### PERT
| Expected time | te = (a+4m+b)/6 |
| Variance | σ² = ((b-a)/6)² |
| Z value | Z = (D - te)/σ |

### Statistics
| Z-test | z = (x̄-μ)/(σ/√n) |
| T-test | t = (x̄-μ)/(s/√n) |
| Chi-square | χ² = Σ(O-E)²/E |
| Correlation | r = Σ(x-x̄)(y-ȳ) / √(Σ(x-x̄)² × Σ(y-ȳ)²) |

---

## References

1. Silberschatz, A., Korth, H.F., & Sudarshan, S. (2020). *Database System Concepts.* McGraw-Hill.
2. Stallings, W. (2017). *Cryptography and Network Security.* Pearson.
3. Boehm, B. (1981). *Software Engineering Economics.* Prentice Hall.
4. Kerzner, H. (2017). *Project Management: A Systems Approach.* Wiley.
5. Field, A. (2018). *Discovering Statistics Using IBM SPSS Statistics.* Sage.
6. Pressman, R. (2014). *Software Engineering: A Practitioner's Approach.* McGraw-Hill.
7. Ozsu, M.T. & Valduriez, P. (2020). *Principles of Distributed Database Systems.* Springer.

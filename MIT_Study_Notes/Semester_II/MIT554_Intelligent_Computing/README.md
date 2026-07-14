# MIT554 - Intelligent Computing

## Course Overview

**Credits:** 3  
**Total Hours:** 45  
**Course Type:** Core  
**Instructor:** [Faculty Name]  
**Prerequisites:** Linear Algebra, Probability, Basic Programming

This course covers computational intelligence paradigms including artificial neural networks, fuzzy logic, evolutionary computation, swarm intelligence, and deep learning. Students will gain both theoretical understanding and practical implementation knowledge of intelligent systems.

---

## Table of Contents

1. [Unit 1: Introduction to Computational Intelligence](#unit-1-introduction-to-computational-intelligence)
2. [Unit 2: Neural Networks](#unit-2-neural-networks)
3. [Unit 3: Fuzzy Logic](#unit-3-fuzzy-logic)
4. [Unit 4: Evolutionary Computation](#unit-4-evolutionary-computation)
5. [Unit 5: Swarm Intelligence](#unit-5-swarm-intelligence)
6. [Unit 6: Deep Learning](#unit-6-deep-learning)
7. [Important for TU Exams](#important-for-tu-exams)
8. [Numerical Problems](#numerical-problems)
9. [References](#references)

---

## Unit 1: Introduction to Computational Intelligence (2 Hrs)

### 1.1 What is Computational Intelligence (CI)?

Computational Intelligence is a set of nature-inspired computational methodologies and approaches to address complex real-world problems for which traditional approaches are ineffective or infeasible.

**CI Paradigms:**
- **Artificial Neural Networks (ANN):** Biologically inspired computing
- **Evolutionary Computation (EC):** Darwinian evolution principles
- **Swarm Intelligence (SI):** Collective behavior of social systems
- **Fuzzy Logic (FL):** Reasoning under uncertainty

**CI vs Traditional AI:**
```
Traditional AI:                  Computational Intelligence:
┌─────────────────────────────┐  ┌─────────────────────────────┐
│ Symbolic reasoning          │  │ Sub-symbolic / numeric      │
│ Rule-based expert systems  │  │ Learning from data          │
│ Knowledge representation   │  │ Adaptation and evolution    │
│ Precise logic               │  │ Approximate reasoning       │
│ Top-down approach           │  │ Bottom-up approach          │
│ Brittle (cannot handle      │  │ Robust (noise tolerance)    │
│  unexpected situations)     │  │                            │
└─────────────────────────────┘  └─────────────────────────────┘
```

**Key Characteristics of CI Systems:**
- **Adaptation:** Ability to learn and change behavior
- **Self-organization:** Emergence of structure from simple rules
- **Fault tolerance:** Graceful degradation under noise
- **Generalization:** Perform well on unseen data
- **Computational efficiency:** Parallel, distributed processing

### 1.2 CI Paradigms Overview

```
┌──────────────────────────────────────────────────────────┐
│              COMPUTATIONAL INTELLIGENCE                   │
├──────────────────────────────────────────────────────────┤
│                                                          │
│  Neural Networks       Fuzzy Logic        Evolutionary   │
│  │ Learn from data     │ Handle           │ Optimization │
│  │ Pattern recognition │ uncertainty      │ Natural      │
│  │ Classification      │ Approximate      │ selection    │
│  │ Prediction          │ reasoning        │ Genetic algo │
│  └───┬───┬───┬───┬───  └───┬──────┬───   └───┬──────┬──  │
│      │   │   │   │          │      │          │      │     │
│      │   │   │   │          │      │          │      │     │
│  ┌───┴───┴───┴───┴──────────────────────────────────┴──┐ │
│  │              Swarm Intelligence                       │ │
│  │  │ Social behavior │ PSO │ Ant Colony │ Bee Colony  │ │
│  └──────────────────────────────────────────────────────┘ │
│                                                          │
│  ┌──────────────────────────────────────────────────────┐ │
│  │              Deep Learning                            │ │
│  │  │ Multi-layer NN │ CNN │ RNN │ LSTM │ Transformers │ │
│  └──────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────┘
```

### 1.3 Applications of CI

| Domain | Application | Paradigm |
|--------|-------------|----------|
| **Healthcare** | Disease diagnosis, drug discovery | ANN, Deep Learning |
| **Finance** | Stock prediction, fraud detection | ANN, Fuzzy, PSO |
| **Robotics** | Navigation, control systems | Fuzzy, ANN, EC |
| **Image Processing** | Object detection, face recognition | CNN, Deep Learning |
| **NLP** | Translation, sentiment analysis | RNN, Transformers |
| **Optimization** | Scheduling, resource allocation | GA, PSO |
| **Control Systems** | Temperature, traffic control | Fuzzy Logic |

---

## Unit 2: Neural Networks (5 Hrs)

### 2.1 Biological Neuron vs Artificial Neuron

**Biological Neuron:**
```
Dendrites (inputs) → Cell Body (processing) → Axon (output) → Synapse (connection)
```

**Artificial Neuron (Perceptron):**
```
Inputs (x₁...xₙ) → Weighted Sum → Activation Function → Output (y)
```

**Mathematical Model:**
```
z = Σ(wᵢ × xᵢ) + b
y = φ(z)

Where:
wᵢ = weights
xᵢ = inputs
b = bias
φ = activation function
y = output
```

### 2.2 Perceptron

**Definition:** The perceptron is the simplest form of a neural network, used for binary classification.

**Perceptron Algorithm:**
```
Initialize weights w = [0, 0, ..., 0], bias b = 0
For each training example (x, y):
    Compute output: ŷ = sign(w·x + b)
    Update if misclassified:
        w = w + η × (y - ŷ) × x
        b = b + η × (y - ŷ)
Where η = learning rate (0 < η ≤ 1)
```

**Limitation:** Perceptron can only solve linearly separable problems (XOR is not linearly separable).

### 2.3 Activation Functions

| Function | Formula | Range | Use Case |
|----------|---------|-------|----------|
| **Sigmoid** | σ(z) = 1/(1+e^(-z)) | (0, 1) | Binary classification output |
| **Tanh** | tanh(z) = (e^z - e^(-z))/(e^z + e^(-z)) | (-1, 1) | Hidden layers |
| **ReLU** | max(0, z) | [0, ∞) | Deep networks (default) |
| **Leaky ReLU** | max(0.01z, z) | (-∞, ∞) | Avoiding dead neurons |
| **Softmax** | e^zⁱ / Σe^zʲ | (0, 1) sum=1 | Multi-class output |

```
Activation Functions Graph:

f(z) ▲
     │   ┌──── Sigmoid ────┐   ┌────── ReLU ──────┐
  1  │  ▄▄▀▀▀▀▀▀▀▀▀▀▀▀▀▄  │   │                 ██
     │ ▀                   ▀ │   │                 ██
  0  ─┴──────────────────────┴───┴──────────────────►
     │                         │   ██
     │                         │ ▄▄██
 -1  │                         │ ▀▀
     └─────────────────────────┴─────────────────────► z
```

### 2.4 Multi-Layer Perceptron (MLP) and Backpropagation

**Architecture:**
```
Input Layer    Hidden Layer(s)    Output Layer
    x₁ ──────┐
              ├─── h₁ ──────┐
    x₂ ──────┤             ├─── y₁
              ├─── h₂ ──────┤
    x₃ ──────┤             ├─── y₂
              └─── h₃ ──────┘
       ...           ...
```

**Backpropagation Algorithm:**

**Forward Pass:**
```
Layer 1 (Input): a⁰ = x
Layer 2 (Hidden): z¹ = W¹a⁰ + b¹, a¹ = σ(z¹)
Layer 3 (Output): z² = W²a¹ + b², a² = σ(z²)
Loss: L = (1/2)(y - a²)²
```

**Backward Pass (Gradient Computation):**
```
Output layer error: δ² = (a² - y) ○ σ'(z²)
Hidden layer error: δ¹ = (W²ᵀδ²) ○ σ'(z¹)

Gradients:
∂L/∂W² = δ² × a¹ᵀ
∂L/∂b² = δ²
∂L/∂W¹ = δ¹ × a⁰ᵀ
∂L/∂b¹ = δ¹

Weight update:
W = W - η × ∂L/∂W
b = b - η × ∂L/∂b
```

**Key Concepts:**
- **Gradient Descent:** Iterative optimization to minimize loss
- **Learning Rate (η):** Step size for weight updates
- **Epoch:** One complete pass through training data
- **Batch Size:** Number of samples per weight update
- **Vanishing Gradient:** Gradients become very small in deep networks (solved by ReLU)

### 2.5 Radial Basis Function (RBF) Networks

**Architecture:** RBF networks have three layers: input, hidden (RBF activation), and linear output.

**RBF Activation:**
```
φᵢ(x) = exp(-||x - cᵢ||² / 2σ²)

Where:
cᵢ = center of RBF unit
σ = spread parameter
||x - cᵢ|| = Euclidean distance
```

**Output:**
```
y(x) = Σ wᵢ × φᵢ(x) + bias
```

**RBF vs MLP:**

| Aspect | RBF | MLP |
|--------|-----|-----|
| Activation | Gaussian (local) | Sigmoid/ReLU (global) |
| Layers | 3 (fixed) | Variable |
| Training | Two-stage (unsupervised + supervised) | End-to-end (backprop) |
| Decision regions | Localized | Global |
| Speed | Fast training | Slower |

---

## Unit 3: Fuzzy Logic (10 Hrs)

### 3.1 Introduction to Fuzzy Logic

**Definition:** Fuzzy logic is a form of many-valued logic dealing with approximate rather than fixed and exact reasoning. Variables may have truth values ranging between 0 and 1.

**Crisp vs Fuzzy Sets:**
```
Crisp Set "Tall":              Fuzzy Set "Tall":
Membership                     Membership
 1 ┤████████████████████        1 ┤      ▄▄▄▄▄▄███▀▀
   │                            │    ▄▄▀▀
   │                            │  ▄▀
 0 ┴──────────────────►         0 ┴──────────────────►
   5'5"  5'10"  6'0"  Height     5'5"  5'10"  6'0"  Height
   (Not Tall)   (Tall)           (Degree of Tallness)
```

**Why Fuzzy Logic?**
- Handles uncertainty and imprecision
- Models human reasoning ("if-then" rules)
- Works with linguistic variables (hot, cold, fast, slow)
- Robust to noise and incomplete data

### 3.2 Fuzzy Sets

**Definition:** A fuzzy set A in a universe X is characterized by a membership function μA(x): X → [0, 1].

**Fuzzy Set Operations:**

| Operation | Formula | Description |
|-----------|---------|-------------|
| **Union** | μA∪B(x) = max(μA(x), μB(x)) | OR operation |
| **Intersection** | μA∩B(x) = min(μA(x), μB(x)) | AND operation |
| **Complement** | μA'(x) = 1 - μA(x) | NOT operation |
| **Product** | μA·B(x) = μA(x) × μB(x) | Algebraic product |
| **Bounded Sum** | μA⊕B(x) = min(1, μA(x) + μB(x)) | |

**Properties:**
- **Commutative:** A∪B = B∪A, A∩B = B∩A
- **Associative:** (A∪B)∪C = A∪(B∪C)
- **Distributive:** A∪(B∩C) = (A∪B)∩(A∪C)
- **De Morgan's:** (A∪B)' = A'∩B', (A∩B)' = A'∪B'
- **Note:** A∪A' ≠ X and A∩A' ≠ ∅ (unlike crisp sets)

### 3.3 Membership Functions

**Types of Membership Functions:**

```
1. Triangular:
   μ(x) = max(0, min((x-a)/(b-a), (c-x)/(c-b)))
   
   μ(x)▲
      1 ┤    ▄▄▄▄▄
        │  ▄▀     ▀▄
      0 ┴▀──────────►
        a   b   c   x

2. Trapezoidal:
   μ(x) = max(0, min((x-a)/(b-a), 1, (d-x)/(d-c)))
   
   μ(x)▲
      1 ┤    ▄▄▄▄▄▄▄
        │  ▄▀       ▀▄
      0 ┴▀──────────►
        a   b  c   d x

3. Gaussian:
   μ(x) = exp(-(x-c)²/2σ²)

4. Sigmoidal:
   μ(x) = 1/(1+exp(-a(x-c)))

5. Bell-shaped:
   μ(x) = 1/(1+|(x-c)/a|²ᵇ)
```

### 3.4 Fuzzy Relations

**Definition:** A fuzzy relation R between sets X and Y is a fuzzy set in the Cartesian product X × Y, characterized by μR(x, y): X × Y → [0, 1].

**Fuzzy Relation Composition:**
- **Max-Min Composition:** μR∘S(x, z) = maxy∈Y[min(μR(x, y), μS(y, z))]
- **Max-Product Composition:** μR∘S(x, z) = maxy∈Y[μR(x, y) × μS(y, z)]

### 3.5 Fuzzy Inference System (FIS)

**Mamdani Fuzzy Inference:**

```
Steps:
1. Fuzzification: Convert crisp inputs to fuzzy values
2. Rule Evaluation: Apply fuzzy rules (IF-THEN)
3. Aggregation: Combine fuzzy outputs
4. Defuzzification: Convert to crisp output

Example: Air Conditioner Controller

Rules:
IF temp is HOT AND humidity is HIGH THEN fan is FAST
IF temp is WARM THEN fan is MEDIUM
IF temp is COLD THEN fan is SLOW
```

**Mamdani vs Sugeno Inference:**

| Aspect | Mamdani | Sugeno (TSK) |
|--------|---------|--------------|
| Output | Fuzzy set | Function or constant |
| Defuzzification | Required | Not required |
| Interpretability | High | Low |
| Computational cost | Higher | Lower |
| Use case | Human-in-the-loop | Control systems |

**Sugeno Output:**
```
Rule i: IF x₁ is Aᵢ AND x₂ is Bᵢ THEN y = pᵢx₁ + qᵢx₂ + rᵢ

For zero-order Sugeno: y = constant
```

### 3.6 Defuzzification Methods

| Method | Formula | Characteristic |
|--------|---------|---------------|
| **Centroid (COG)** | x* = ∫μ(x)·x dx / ∫μ(x) dx | Most common, smooth |
| **Bisector** | ∫ₐˣ* μ(x)dx = ∫ₓ*ᵇ μ(x)dx | Equal area |
| **Mean of Max (MOM)** | x* = max(μ(x)) position | Conservative |
| **Smallest of Max (SOM)** | Minimum of max region | |
| **Largest of Max (LOM)** | Maximum of max region | |

### 3.7 Fuzzy C-Means (FCM) Clustering

**Definition:** FCM is a clustering algorithm where each data point belongs to every cluster with a degree of membership (0 to 1).

**FCM Algorithm:**
```
1. Initialize membership matrix U (C clusters, N data points)
2. Calculate cluster centers:
   cⱼ = Σ(μᵢⱼᵐ × xᵢ) / Σ(μᵢⱼᵐ)
3. Update membership values:
   μᵢⱼ = 1 / Σ((||xᵢ-cⱼ|| / ||xᵢ-cₖ||)^(2/(m-1)))
4. If ||U_new - U_old|| < ε, stop; else go to step 2

Where:
m = fuzziness parameter (typically 2)
c = number of clusters
ε = convergence threshold
```

**FCM vs K-Means:**

| Aspect | FCM | K-Means |
|--------|-----|---------|
| Membership | Fuzzy (0-1) | Crisp (0 or 1) |
| Output | Membership degrees | Hard clusters |
| Sensitivity to noise | More robust | Less robust |
| Computational cost | Higher | Lower |

### 3.8 Fuzzy Classifiers

**Definition:** Fuzzy classifiers use fuzzy rules to classify data into categories.

**Fuzzy Classification System:**
```
Input Features → Fuzzification → Rule Base → Inference → Defuzzification → Class
```

**Fuzzy Rule Generation:**
- From expert knowledge (manual)
- From data (using clustering or decision trees)
- Hybrid approaches

---

## Unit 4: Evolutionary Computation (8 Hrs)

### 4.1 Introduction to Evolutionary Computation

**Definition:** Evolutionary computation is a family of algorithms inspired by biological evolution, used for optimization and search problems.

**Darwinian Evolution Principles:**
```
Population → Variation (mutation/crossover) → Selection → Reproduction → New Population
```

**Generic Evolutionary Algorithm:**
```
1. Initialize population (random solutions)
2. Evaluate fitness of each individual
3. While (termination condition not met):
    a. Select parents (based on fitness)
    b. Apply crossover (recombination)
    c. Apply mutation (random variation)
    d. Evaluate offspring fitness
    e. Select survivors (new population)
4. Return best solution found
```

### 4.2 Genetic Algorithms (GA)

**Definition:** GA is a search and optimization technique based on natural selection and genetics.

**GA Components:**

```
┌────────────────────────────────────────────────────────┐
│                GENETIC ALGORITHM                         │
├────────────────────────────────────────────────────────┤
│                                                         │
│  Representation: Chromosome = [gene1, gene2, ..., geneN]│
│  Binary: [1 0 1 1 0 0 1 0 1 1]                         │
│  Real-valued: [3.2, 5.7, 1.8, 9.1]                     │
│  Permutation: [3, 1, 4, 2, 5] (TSP)                    │
│                                                         │
│  Initialization: Random population of N individuals     │
│                                                         │
│  Fitness Function: f(x) = objective function value      │
│                                                         │
│  Selection: Choose parents based on fitness             │
│  Crossover: Combine two parents to create offspring     │
│  Mutation: Random alteration of genes                   │
│  Replacement: Form new population                      │
│                                                         │
└────────────────────────────────────────────────────────┘
```

### 4.3 Selection Methods

| Method | Description | Pros | Cons |
|--------|-------------|------|------|
| **Roulette Wheel** | Probability proportional to fitness | Simple | Premature convergence |
| **Tournament** | Select best from random subset | Maintains diversity | Needs tournament size tuning |
| **Rank-Based** | Probability based on rank | Reduces selection pressure | Slower convergence |
| **Elitism** | Best individuals survive unchanged | Preserves best solutions | May reduce diversity |
| **Stochastic Universal** | Multiple selection points | More even selection | Slightly complex |

**Roulette Wheel Selection Example:**
```
Individual │ Fitness │ Probability │ Cumulative
A          │ 40      │ 0.40        │ 0.40
B          │ 30      │ 0.30        │ 0.70
C          │ 20      │ 0.20        │ 0.90
D          │ 10      │ 0.10        │ 1.00

Random number 0.55 → Select B
```

### 4.4 Genetic Operators

**Crossover (Recombination):**

| Type | Description | Example |
|------|-------------|---------|
| **Single-point** | Cut at one point, swap tails | P1: [A|B], P2: [C|D] → [A|D], [C|B] |
| **Two-point** | Cut at two points, swap middle | P1: [A|B|C], P2: [D|E|F] → [A|E|C], [D|B|F] |
| **Uniform** | Each gene from either parent randomly | [A,B,C] + [D,E,F] → [A,E,C] |
| **Arithmetic (real)** | Weighted average of real values | α×P1 + (1-α)×P2 |

**Mutation:**

| Type | Description | Example |
|------|-------------|---------|
| **Bit flip (binary)** | Flip a bit | [1,0,1] → [1,1,1] |
| **Swap (permutation)** | Swap two positions | [1,2,3,4] → [1,4,3,2] |
| **Gaussian (real)** | Add Gaussian noise | [1.5] → [1.5 + N(0,σ)] |
| **Scramble** | Random shuffle of subset | [1,2,3,4,5] → [1,4,3,2,5] |

**Crossover and Mutation Rates:**
- **Crossover rate:** 0.7-0.9 (70-90% of population undergoes crossover)
- **Mutation rate:** 0.01-0.1 (1-10% of genes mutated)
- Low mutation = exploitation, High mutation = exploration

### 4.5 Multi-objective Optimization

**Definition:** Multi-objective optimization involves simultaneous optimization of two or more conflicting objectives.

**Pareto Optimality:**
```
Solution A dominates Solution B if:
1. A is at least as good as B in all objectives
2. A is strictly better than B in at least one objective

Pareto Front: Set of non-dominated solutions
```

```
Objective 2 (minimize)▲
                       │
                    █  │  █ = Pareto optimal solutions
                 █     │  ○ = Dominated solutions
              █        │
           █           │
        ○              │
     ○                 │
  ○                    │
○────────────────────────► Objective 1 (minimize)
```

**Multi-Objective GA Approaches:**

| Algorithm | Description |
|-----------|-------------|
| **NSGA-II** | Non-dominated Sorting GA II - uses crowding distance for diversity |
| **SPEA2** | Strength Pareto EA - uses archive of best solutions |
| **MOEA/D** | Decomposes problem into single-objective subproblems |

### 4.6 GA Applications

| Domain | Application |
|--------|-------------|
| **Engineering** | Design optimization, structural optimization |
| **Finance** | Portfolio optimization, trading rule discovery |
| **Scheduling** | Job shop scheduling, timetabling |
| **Machine Learning** | Feature selection, hyperparameter tuning |
| **Robotics** | Path planning, robot control |

---

## Unit 5: Swarm Intelligence (9 Hrs)

### 5.1 Introduction to Swarm Intelligence

**Definition:** Swarm intelligence (SI) is the collective behavior of decentralized, self-organized systems, natural or artificial, inspired by social insects and animal societies.

**Key Principles:**
- **Self-organization:** Global patterns emerge from local interactions
- **Decentralization:** No central control
- **Stigmergy:** Indirect coordination through environment
- **Emergence:** Complex behavior from simple rules

**Natural Examples:**
- Ant colonies (foraging, nest building)
- Bee swarms (hive formation, foraging)
- Bird flocks (migration, predator avoidance)
- Fish schools (predator evasion)
- Termite mounds (nest construction)

### 5.2 Particle Swarm Optimization (PSO)

**Definition:** PSO is a population-based optimization technique inspired by social behavior of bird flocking or fish schooling, developed by Kennedy and Eberhart (1995).

**PSO Algorithm Components:**

Each particle i has:
- **Position:** xᵢ = [x₁, x₂, ..., xₙ] (candidate solution)
- **Velocity:** vᵢ = [v₁, v₂, ..., vₙ] (direction and speed)
- **Personal best:** pbestᵢ (best position found by particle)
- **Global best:** gbest (best position found by any particle)

**Velocity Update:**
```
vᵢ(t+1) = w × vᵢ(t) + c₁ × r₁ × (pbestᵢ - xᵢ(t)) + c₂ × r₂ × (gbest - xᵢ(t))

Where:
w = inertia weight (exploration vs exploitation)
c₁ = cognitive coefficient (personal influence)
c₂ = social coefficient (swarm influence)
r₁, r₂ = random numbers [0, 1]
```

**Position Update:**
```
xᵢ(t+1) = xᵢ(t) + vᵢ(t+1)
```

```
PSO Visualization:

Initially random particles → Particles move toward best solutions → Convergence

  ○ ○ ○ ○             ○→→→○              ○
    ○   ○ ○    →        ○  → ○  →       ○ ○
  ○ ○ ○ ○               →○ ○             ○
            (Iteration 1)    (Iteration N)   (Converged)
```

**PSO Algorithm Pseudocode:**
```
Initialize population of n particles with random positions and velocities
For each iteration t = 1 to T:
    For each particle i:
        Evaluate fitness f(xᵢ)
        If f(xᵢ) < f(pbestᵢ): pbestᵢ = xᵢ
        If f(xᵢ) < f(gbest): gbest = xᵢ
    
    For each particle i:
        Update velocity using formula
        Update position using formula
    
    If convergence criteria met, break
Return gbest as optimal solution
```

**Parameter Tuning:**

| Parameter | Range | Effect |
|-----------|-------|--------|
| Inertia weight (w) | 0.4-1.0 | High = exploration, Low = exploitation |
| Cognitive (c₁) | 1.5-2.5 | Higher = more individual exploration |
| Social (c₂) | 1.5-2.5 | Higher = faster convergence to swarm best |
| Swarm size | 20-50 | Larger = better coverage, slower |
| Max velocity | Vmax | Prevents explosion |

### 5.3 PSO Variations

| Variation | Description |
|-----------|-------------|
| **Standard PSO** | Basic algorithm with inertia weight |
| **Constriction Factor PSO** | K×[v + c₁r₁(p-x) + c₂r₂(g-x)] to ensure convergence |
| **Adaptive PSO** | Dynamically adjust parameters during run |
| **PSO with Mutation** | Add GA-like mutation to escape local optima |
| **Fully Informed PSO (FIPS)** | Uses all neighbors, not just best |
| **CLPSO** | Comprehensive Learning PSO (each dimension learns from different exemplars) |
| **PSO with Aging** | Particles have lifespans, replaced when old |

**Constriction Factor (χ):**
```
χ = 2 / |2 - φ - √(φ² - 4φ)|, where φ = c₁ + c₂, φ > 4

Typically: c₁ = c₂ = 2.05, φ = 4.1, χ = 0.729

Update: vᵢ(t+1) = χ × [vᵢ(t) + c₁r₁(p-x) + c₂r₂(g-x)]
```

### 5.4 Binary PSO

**Definition:** Binary PSO extends PSO to binary/discrete search spaces where each dimension is 0 or 1.

**Binary PSO Key Differences:**
- Position is binary (0 or 1), not continuous
- Velocity represents probability of being 1
- Sigmoid function converts velocity to probability

**Binary PSO Position Update:**
```
S(vᵢ) = 1 / (1 + e^(-vᵢ))  // Sigmoid function

If rand() < S(vᵢ): xᵢ = 1
Else: xᵢ = 0
```

**Applications of Binary PSO:**
- Feature selection
- Gene selection
- Network design
- Knapsack problems

### 5.5 Multi-Objective PSO (MOPSO)

**Definition:** Multi-objective PSO extends PSO to handle multiple conflicting objectives.

**MOPSO Key Features:**
- **External archive:** Stores non-dominated solutions
- **Leader selection:** Choose gbest from archive
- **Mutation:** Helps escape local optima
- **Crowding distance:** Maintain diversity in archive

**MOPSO Algorithm:**
```
1. Initialize particles
2. Evaluate all objectives for each particle
3. Identify non-dominated particles → archive
4. For each iteration:
    a. Select gbest for each particle from archive
    b. Update velocity and position
    c. Evaluate objectives
    d. Update pbest (if new dominates or is random)
    e. Update archive with non-dominated solutions
5. Return archive as Pareto front approximation
```

### 5.6 Ant Colony Optimization (ACO)

**Definition:** ACO is a probabilistic optimization technique inspired by the foraging behavior of ants.

**Key Concepts:**
- **Pheromone:** Chemical trail ants leave to mark paths
- **Heuristic information:** Problem-specific quality measure
- **Probabilistic path selection:** Based on pheromone and heuristic

**Ant Colony System (ACS) for TSP:**
```
Probability of ant k moving from city i to j:
pᵢⱼ = (τᵢⱼ^α × ηᵢⱼ^β) / Σ(τᵢₖ^α × ηᵢₖ^β)

Where:
τᵢⱼ = pheromone on edge (i,j)
ηᵢⱼ = 1/dᵢⱼ (heuristic - inverse distance)
α = pheromone importance
β = heuristic importance

Pheromone Update:
τᵢⱼ = (1-ρ) × τᵢⱼ + Σ Δτᵢⱼᵏ

Where:
ρ = evaporation rate (0 < ρ < 1)
Δτᵢⱼᵏ = Q/Lₖ (if ant k used edge (i,j))
Q = constant, Lₖ = tour length
```

### 5.7 Artificial Bee Colony (ABC)

**Definition:** ABC is an optimization algorithm inspired by the foraging behavior of honey bees.

**Bee Types in ABC:**
- **Employed bees:** Exploit specific food sources
- **Onlooker bees:** Watch employed bees and select sources
- **Scout bees:** Randomly search for new sources

**ABC Algorithm:**
```
1. Initialize food sources (solutions)
2. REPEAT:
    a. Employed bees: Search neighborhood of food sources
    b. Onlooker bees: Select sources based on probability
    c. Scout bees: Abandon exhausted sources, search randomly
    d. Update global best solution
3. UNTIL termination condition met
```

**ABC vs PSO vs GA:**

| Aspect | GA | PSO | ABC |
|--------|-----|-----|-----|
| Inspiration | Evolution | Bird flocking | Bee foraging |
| Memory | None (generational) | pbest + gbest | Food source quality |
| Operators | Crossover + mutation | Velocity update | Neighborhood search |
| Parameters | Crossover rate, mutation rate | w, c₁, c₂ | Limit, colony size |
| Convergence | Slower | Fast | Moderate |

---

## Unit 6: Deep Learning (11 Hrs)

### 6.1 Introduction to Deep Learning

**Definition:** Deep learning is a subset of machine learning using multi-layered neural networks to learn hierarchical representations of data.

**Why Deep Learning?**
- Automatic feature extraction (no manual engineering)
- Handles raw data well (pixels, text, audio)
- Scalable with data and compute
- State-of-the-art performance in many domains

**Deep Learning vs Traditional ML:**
```
Traditional ML:         Deep Learning:
┌──────────────────┐   ┌──────────────────┐
│ Raw Data          │   │ Raw Data          │
│ → Manual Features│   │ → Simple features  │
│ → Shallow Model  │   │ → Abstract features│
│ → Output         │   │ → Even more abstract│
└──────────────────┘   │ → Output           │
                        │ (end-to-end learning)│
                        └──────────────────┘
```

### 6.2 Convolutional Neural Networks (CNN)

**Definition:** CNN is a deep learning architecture designed for processing grid-like data (images), using convolutional layers to automatically learn spatial hierarchies.

**CNN Architecture:**
```
Input Image → [Conv → ReLU → Pool] × N → Flatten → Dense → Output
```

**Key Components:**

**1. Convolutional Layer:**
```
Input Image (e.g., 32×32×3)     Filter/Kernel (e.g., 3×3×3)
┌─────────────────────────┐    ┌─────────────┐
│ Image pixels            │    │ Weights      │
│                         │    │  w₁ w₂ w₃   │
│                         │ ○  │  w₄ w₅ w₆   │ = Feature Map
│                         │    │  w₇ w₈ w₉   │
└─────────────────────────┘    └─────────────┘

Feature Map = Σ(Input × Filter) + bias
Output size = (N - F + 2P) / S + 1
Where: N=input size, F=filter size, P=padding, S=stride
```

**2. Pooling Layer:**
- **Max Pooling:** Take maximum value in window
- **Average Pooling:** Take average of values
- **Purpose:** Downsampling, reduce parameters, translation invariance

```
Max Pooling (2×2, stride 2):
┌────┬────┬────┬────┐      ┌────┬────┐
│ 1  │ 5  │ 7  │ 2  │      │ 5  │ 7  │
├────┼────┼────┼────┤  →   ├────┼────┤
│ 3  │ 2  │ 4  │ 1  │      │ 4  │ 9  │
├────┼────┼────┼────┤      └────┴────┘
│ 2  │ 1  │ 8  │ 9  │
├────┼────┼────┼────┤
│ 4  │ 3  │ 6  │ 7  │
└────┴────┴────┴────┘
```

**3. Fully Connected Layer:**
- Flattened feature maps → Dense layers → Classification

**Famous CNN Architectures:**

| Architecture | Year | Key Innovation | Parameters |
|-------------|------|----------------|------------|
| **LeNet-5** | 1998 | First CNN for digit recognition | 60K |
| **AlexNet** | 2012 | Deep CNN, ReLU, dropout, data augmentation | 60M |
| **VGGNet** | 2014 | Very deep (16-19 layers), small 3×3 filters | 138M |
| **GoogLeNet** | 2014 | Inception modules, efficient | 4M |
| **ResNet** | 2015 | Skip connections, 152 layers | 25M |
| **DenseNet** | 2017 | Dense connections between layers | 8M |

### 6.3 Recurrent Neural Networks (RNN)

**Definition:** RNN is a neural network architecture designed for sequential data, with internal memory (hidden state) to capture temporal dependencies.

**RNN Structure:**
```
Unrolled RNN:
        y₀        y₁        y₂         y₃
        ↑         ↑         ↑          ↑
      ┌─┴─┐      ┌─┴─┐     ┌─┴─┐      ┌─┴─┐
      │   │      │   │     │   │      │   │
x₀ → │ W │ → x₁→│ W │→ x₂→│ W │→ x₃→│ W │→ ...
      │   │      │   │     │   │      │   │
      └───┘      └───┘     └───┘      └───┘
       ↑          ↑          ↑          ↑
       h₀         h₁         h₂         h₃

Hidden State: hₜ = tanh(Whh × hₜ₋₁ + Wxh × xₜ + bₕ)
Output: yₜ = softmax(Why × hₜ + bₒ)
```

**RNN Variants:**

| Type | Description | Use Case |
|------|-------------|----------|
| **One-to-One** | Single input → Single output | Standard NN |
| **One-to-Many** | Single input → Sequence output | Image captioning |
| **Many-to-One** | Sequence input → Single output | Sentiment analysis |
| **Many-to-Many** | Sequence input → Sequence output | Translation (seq2seq) |

**RNN Problems:**
- **Vanishing Gradient:** Gradients become very small over long sequences
- **Exploding Gradient:** Gradients become very large
- **Short-term memory:** Difficulty capturing long-range dependencies

### 6.4 Long Short-Term Memory (LSTM)

**Definition:** LSTM is a specialized RNN architecture designed to address the vanishing gradient problem through gating mechanisms.

**LSTM Cell Architecture:**
```
hₜ₋₁                                 hₜ
  ↑                                   ↑
  └──────┐                           │
         │                           │
    ┌────┴────┐                      │
    │ Forget  │←────────────────── cₜ₋₁
    │ Gate    │                      │
    │ (σ)     │←── xₜ                │
    └────┬────┘                      │
         │                           │
    ┌────┴────┐    ┌────────────┐   │
    │ Input   │    │ Candidate  │   │
    │ Gate    │    │ (tanh)     │   │
    │ (σ)     │◄───┤            │◄──┤
    └────┬────┘    └──────┬─────┘   │
         │                │         │
         └──────┬─────────┘         │
                ▼                   │
            ┌────┴────┐             │
            │ Cell    ├─────────────┤──→ cₜ
            │ Update  │             │
            └────┬────┘             │
                 │                  │
            ┌────┴────┐             │
            │ Output  │◄────────────┘
            │ Gate (σ)│
            └────┬────┘
                 │
            ┌────┴────┐
            │ Activation├──→ hₜ
            │ (tanh)  │
            └─────────┘
```

**LSTM Equations:**
```
Forget Gate: fₜ = σ(Wf × [hₜ₋₁, xₜ] + bf)
Input Gate: iₜ = σ(Wi × [hₜ₋₁, xₜ] + bi)
Candidate: C̃ₜ = tanh(Wc × [hₜ₋₁, xₜ] + bc)
Cell State: Cₜ = fₜ × Cₜ₋₁ + iₜ × C̃ₜ
Output Gate: oₜ = σ(Wo × [hₜ₋₁, xₜ] + bo)
Hidden State: hₜ = oₜ × tanh(Cₜ)
```

**LSTM vs RNN:**

| Aspect | RNN | LSTM |
|--------|-----|------|
| Memory | Short-term | Long-term (10+ steps) |
| Gradient | Vanishing/exploding | Stable (constant error flow) |
| Complexity | Simple (few params) | Complex (4 gates) |
| Performance | Poor for long sequences | Excellent for sequences |
| Training time | Faster | Slower |
| Use case | Simple sequences | Complex sequences |

**GRU (Gated Recurrent Unit):**
- Simplified LSTM: 2 gates vs 4 gates
- Reset gate + Update gate (no separate forget/input/output)
- Fewer parameters, faster training
- Comparable performance to LSTM

### 6.5 Transformers and Attention Mechanism

**Definition:** The Transformer is a deep learning architecture that relies entirely on self-attention mechanisms, dispensing with recurrence and convolutions.

**Attention Mechanism:**
```
Attention allows the model to focus on relevant parts of the input when producing output.

Scaled Dot-Product Attention:
Attention(Q, K, V) = softmax(Q × Kᵀ / √dₖ) × V

Where:
Q = Query matrix
K = Key matrix
V = Value matrix
dₖ = dimension of keys (scaling factor)
```

**Transformer Architecture:**

```
Output Probabilities
        ↑
      Softmax
        ↑
     Linear
        ↑
   Add & Norm
        ↑
   Feed Forward
        ↑
   Add & Norm
        ↑
   Multi-Head Attention (Decoder)
        ↑
         ←─ Masked Multi-Head Attention (Decoder)
        ↑
   Add & Norm
        ↑
   Multi-Head Attention (Encoder)
        ↑
Positional Encoding → Input Embedding
        ↑
      Inputs
```

**Key Components:**

**1. Multi-Head Attention:**
```
MultiHead(Q,K,V) = Concat(head₁, ..., headₕ) × Wᵒ
headᵢ = Attention(Q×WᵢQ, K×WᵢK, V×WᵢV)

Multiple attention heads capture different relationships.
```

**2. Positional Encoding:**
- Since no recurrence, need to encode position information
- Uses sine/cosine functions of different frequencies
- PE(pos, 2i) = sin(pos/10000^(2i/d_model))
- PE(pos, 2i+1) = cos(pos/10000^(2i/d_model))

**3. Self-Attention:**
- Q, K, V all come from the same sequence
- Each position attends to all positions in the sequence
- Captures long-range dependencies easily

**4. Feed-Forward Network:**
```
FFN(x) = max(0, x×W₁ + b₁) × W₂ + b₂
Two linear layers with ReLU activation
```

**Famous Transformer Models:**

| Model | Year | Description | Parameters |
|-------|------|-------------|------------|
| **Transformer** | 2017 | Original seq2seq model | 65M |
| **BERT** | 2018 | Bidirectional encoder (NLP understanding) | 340M |
| **GPT-2** | 2019 | Decoder-only (text generation) | 1.5B |
| **GPT-3** | 2020 | Large-scale language model | 175B |
| **ViT** | 2020 | Vision Transformer (image classification) | 86M |
| **T5** | 2019 | Text-to-Text Transfer Transformer | 11B |
| **CLIP** | 2021 | Vision-language understanding | 400M |

### 6.6 Training Deep Neural Networks

**Optimizers:**

| Optimizer | Update Rule | Key Feature |
|-----------|-------------|-------------|
| **SGD** | θ = θ - η × ∇L | Simple, slow convergence |
| **Momentum** | v = μv - η∇L, θ += v | Accelerates in consistent direction |
| **Adagrad** | Adaptive learning rate per parameter | Good for sparse features |
| **RMSProp** | Moving average of squared gradients | Works well for non-stationary |
| **Adam** | Adaptive Moment Estimation (momentum + RMSProp) | Default choice |

**Regularization Techniques:**

| Technique | Description | How It Works |
|-----------|-------------|--------------|
| **L1/L2 Regularization** | Add penalty to weights | Prevents overfitting |
| **Dropout** | Randomly drop neurons during training | Prevents co-adaptation |
| **Batch Normalization** | Normalize layer inputs | Stabilizes training |
| **Data Augmentation** | Create training variations | Increases dataset size |
| **Early Stopping** | Stop when validation loss increases | Prevents overfitting |
| **Label Smoothing** | Soften target labels | Reduces overconfidence |

**Hyperparameters:**
- Learning rate: 1e-6 to 1e-3
- Batch size: 32-512 (power of 2)
- Number of epochs: 10-100+
- Number of layers: 2-150+
- Number of units per layer: 64-1024
- Dropout rate: 0.1-0.5

---

## Important for TU Exams

### Short Answer Questions (2-4 marks)

**Q1. Define Computational Intelligence. List its main paradigms.**

Computational Intelligence is a set of nature-inspired computational methodologies for solving complex problems. Main paradigms: Artificial Neural Networks (ANN), Evolutionary Computation (GA), Swarm Intelligence (PSO), Fuzzy Logic, and Deep Learning.

**Q2. What is a perceptron? State its limitation.**

A perceptron is the simplest neural network unit that computes a weighted sum of inputs and applies a step function for binary classification. Limitation: Can only solve linearly separable problems (cannot learn XOR function).

**Q3. Explain the backpropagation algorithm.**

Backpropagation is a supervised learning algorithm for multi-layer neural networks. It computes gradients of the loss function with respect to weights using the chain rule, propagating errors backward through the network to update weights via gradient descent.

**Q4. What is the vanishing gradient problem?**

Vanishing gradient occurs when gradients become exponentially small as they propagate backward through deep networks, making early layers learn very slowly. Caused by sigmoid/tanh activation functions. Solutions include ReLU activation, batch normalization, and residual connections.

**Q5. Define fuzzy sets and membership functions.**

A fuzzy set A is characterized by a membership function μA(x): X → [0,1] assigning each element a degree of membership. Unlike crisp sets (0 or 1), fuzzy sets allow partial membership. Common functions: triangular, trapezoidal, Gaussian.

**Q6. Differentiate between Mamdani and Sugeno fuzzy inference.**

Mamdani outputs fuzzy sets, requires defuzzification, is more interpretable, suitable for human-in-the-loop systems. Sugeno outputs crisp values (function or constant), computationally efficient, suitable for control systems.

**Q7. What is the Pareto front in multi-objective optimization?**

The Pareto front is the set of all non-dominated solutions where no objective can be improved without degrading another. These represent optimal trade-offs between conflicting objectives.

**Q8. Explain Particle Swarm Optimization.**

PSO is a population-based optimization algorithm inspired by bird flocking. Each particle adjusts its position based on its personal best and global best positions using velocity updates, balancing exploration and exploitation through inertia weight and cognitive/social coefficients.

**Q9. Differentiate between CNN and RNN.**

CNN uses convolutional layers for spatial data (images), has local connectivity and weight sharing, captures spatial hierarchies. RNN has recurrent connections for sequential data, maintains hidden state for temporal dependencies, suffers from vanishing gradients.

**Q10. What is the attention mechanism in Transformers?**

Attention computes weighted combinations of values based on query-key relevance. Scaled dot-product attention: Attention(Q,K,V) = softmax(QKᵀ/√dₖ)V. Enables models to focus on relevant input parts, capturing long-range dependencies without recurrence.

**Q11. Define crossover and mutation in genetic algorithms.**

Crossover combines two parent solutions to create offspring, exchanging genetic material (single-point, two-point, uniform). Mutation introduces random variations to maintain diversity. Crossover exploits good solutions, mutation explores new regions.

**Q12. What is FCM clustering? How is it different from K-Means?**

Fuzzy C-Means (FCM) assigns each data point a degree of membership (0-1) to all clusters. K-Means assigns each point to exactly one cluster (hard clustering). FCM is more robust to noise but computationally more expensive.

### Long Answer Questions (8-15 marks)

**Q13. Explain the Genetic Algorithm in detail with all operators. Give an example of function optimization.**

GA is a population-based optimization algorithm inspired by natural selection.

**Algorithm:**
1. Initialize population (random solutions encoded as chromosomes)
2. Evaluate fitness of each individual
3. While termination not met:
   a. Selection (roulette wheel, tournament, rank-based)
   b. Crossover (single-point, two-point, uniform)
   c. Mutation (bit flip, swap, Gaussian)
   d. Evaluate offspring fitness
   e. Replacement (elitism, generational)
4. Return best solution

**Example: Maximize f(x) = x², where 0 ≤ x ≤ 31 (5-bit binary)**

```
Initial population: [01101, 11000, 01010, 10011]
Binary → Integer → f(x):
01101=13 → 169
11000=24 → 576
01010=10 → 100
10011=19 → 361

Roulette selection (higher fitness = higher probability):
13 (169): 169/1206 = 0.14 (14%)
24 (576): 576/1206 = 0.48 (48%)
10 (100): 100/1206 = 0.08 (8%)
19 (361): 361/1206 = 0.30 (30%)

Selected: 24 (11000) and 19 (10011)

Crossover at position 2:
110|00 → 11011 → 27 → f=729
100|11 → 10000 → 16 → f=256

Mutation (flip bit 3 of 11011): 11111 → 31 → f=961 (maximum)

After several generations, population converges to x=31 (11111).
```

**Q14. Explain Particle Swarm Optimization in detail with velocity update formula and parameter analysis.**

PSO simulates bird flocking where particles search for optimal solutions.

**Components:**
- Each particle has position x, velocity v, personal best pbest, global best gbest
- Velocity update has three components: inertia (w×v), cognitive (c₁r₁(pbest-x)), social (c₂r₂(gbest-x))

**Velocity Update Formula:**
```
vᵢ(t+1) = w × vᵢ(t) + c₁r₁(pbestᵢ - xᵢ(t)) + c₂r₂(gbest - xᵢ(t))
xᵢ(t+1) = xᵢ(t) + vᵢ(t+1)
```

**Parameters:**
- w (inertia weight, 0.4-1.0): Controls exploration vs exploitation. High w = global search, low w = local search. Typically decreases linearly from 0.9 to 0.4.
- c₁ (cognitive, 1.5-2.5): Attraction to personal best. Higher = more individual exploration.
- c₂ (social, 1.5-2.5): Attraction to global best. Higher = faster convergence.
- Vmax: Clamps velocity to prevent explosion.
- Population size: 20-50 particles typical.

**Variations:**
- Standard PSO: w = 0.729, c₁ = c₂ = 1.494 (constriction factor)
- Adaptive PSO: w changes based on diversity
- Binary PSO: Sigmoid function converts velocity to probability of [0,1]

**Example: Minimize f(x) = x₁² + x₂²**

```
Particle 1: x=[3,4], v=[1,1], pbest=[3,4], f=25
Particle 2: x=[-2,5], v=[-1,2], pbest=[-2,5], f=29
gbest = [3,4] (f=25)

Velocity update (w=0.7, c₁=c₂=1.5, r₁=0.5, r₂=0.3):
P1: v = 0.7×[1,1] + 1.5×0.5×([3,4]-[3,4]) + 1.5×0.3×([3,4]-[3,4])
     = [0.7, 0.7] + [0,0] + [0,0]
     = [0.7, 0.7]

P2: v = 0.7×[-1,2] + 1.5×0.5×([-2,5]-[-2,5]) + 1.5×0.5×([3,4]-[-2,5])
     = [-0.7, 1.4] + [0,0] + [1.5×0.5×5, 1.5×0.5×(-1)]
     = [-0.7, 1.4] + [3.75, -0.75]
     = [3.05, 0.65]

Position update:
P2: x = [-2,5] + [3.05, 0.65] = [1.05, 5.65]
f = 1.05² + 5.65² = 1.10 + 31.92 = 33.02

Particles gradually converge toward optimal [0,0].
```

**Q15. Explain the architecture and training of Convolutional Neural Networks. Discuss AlexNet or ResNet architecture.**

CNN is designed for image data, using convolutional layers that learn spatial feature hierarchies.

**Architecture Components:**
1. **Input Layer:** Raw image (e.g., 224×224×3 for RGB)
2. **Convolutional Layer:** Apply filters to detect features (edges, textures)
3. **Activation (ReLU):** Introduce non-linearity
4. **Pooling Layer (MaxPool):** Downsample, reduce parameters
5. **Fully Connected Layer:** Classification based on extracted features
6. **Softmax:** Output class probabilities

**AlexNet (2012 - Breakthrough Architecture):**
```
Input: 227×227×3
Conv1: 96 filters 11×11, stride 4 → 55×55×96 (ReLU, MaxPool 3×3)
Conv2: 256 filters 5×5, pad 2 → 27×27×256 (ReLU, MaxPool 3×3)
Conv3: 384 filters 3×3, pad 1 → 13×13×384 (ReLU)
Conv4: 384 filters 3×3, pad 1 → 13×13×384 (ReLU)
Conv5: 256 filters 3×3, pad 1 → 13×13×256 (ReLU, MaxPool 3×3)
FC6: 4096 neurons (ReLU, Dropout)
FC7: 4096 neurons (ReLU, Dropout)
FC8: 1000 neurons (Softmax)
```

**Key Innovations of AlexNet:**
- ReLU activation (faster training than tanh/sigmoid)
- Dropout regularization (prevents overfitting)
- Data augmentation (more training data)
- GPU training (2 GPUs)
- Local Response Normalization

**ResNet (2015 - Residual Networks):**
- 152-layer deep network
- Introduced skip connections (residual blocks)
- Solves degradation problem (deeper = better)
- Identity shortcut connections: y = F(x) + x

**ResNet Block:**
```
     x
     │
     ▼
┌──────────┐
│ Conv 3×3 │
│  BatchNorm│
│   ReLU   │
└────┬─────┘
     │
┌──────────┐
│ Conv 3×3 │
│  BatchNorm│
└────┬─────┘
     │
     ▼
    ──── + ──── x (identity)
     │
     ▼
    ReLU
     │
     y = F(x) + x
```

**Q16. Explain LSTM architecture. How does it solve the vanishing gradient problem of RNN?**

LSTM uses gating mechanisms to control information flow, enabling long-term memory.

**LSTM Gates:**
1. **Forget Gate (f):** Decides what to discard from cell state (sigmoid)
2. **Input Gate (i):** Decides what new information to store (sigmoid)
3. **Candidate (C̃):** Creates candidate values to add (tanh)
4. **Output Gate (o):** Decides what to output based on cell state (sigmoid)

**Equations:**
```
fₜ = σ(Wf[hₜ₋₁, xₜ] + bf)      // What to forget
iₜ = σ(Wi[hₜ₋₁, xₜ] + bi)      // What to update
C̃ₜ = tanh(Wc[hₜ₋₁, xₜ] + bc)   // Candidate values
Cₜ = fₜ∘Cₜ₋₁ + iₜ∘C̃ₜ          // New cell state
oₜ = σ(Wo[hₜ₋₁, xₜ] + bo)      // Output gate
hₜ = oₜ∘tanh(Cₜ)               // Hidden state
```

**How LSTM Solves Vanishing Gradient:**
1. **Constant Error Carousel:** The cell state Cₜ has a linear self-loop with forget gate controlling gradient flow
2. **Additive Updates:** Cell state is updated by addition (not multiplication), so gradients don't vanish
3. **Gating:** Gates learn when to remember or forget, preventing irrelevant information from causing gradient decay
4. **Identity Function:** When forget gate is 1 and input gate is 0, gradient flows through unchanged

**Q17. Explain the Transformer architecture with attention mechanism. How does multi-head attention work?**

The Transformer is a sequence-to-sequence model relying entirely on self-attention.

**Attention Mechanism:**
Attention(Q, K, V) = softmax(QKᵀ/√dₖ)V
- Q (Query): What we're looking for
- K (Key): What we can match against
- V (Value): What we retrieve
- Scaling (÷√dₖ): Prevents softmax from having extremely small gradients

**Multi-Head Attention:**
```
MultiHead(Q,K,V) = Concat(head₁, ..., headₕ) × Wᵒ
headᵢ = Attention(Q×WᵢQ, K×WᵢK, V×WᵢV)

Benefits:
- Multiple attention patterns (syntax, semantics, position)
- Each head learns different relationships
- Model capacity without increasing parameter count excessively
```

**Transformer Components:**
1. **Encoder (6 layers):** Multi-head self-attention + FFN + Add&Norm
2. **Decoder (6 layers):** Masked self-attention + encoder-decoder attention + FFN + Add&Norm
3. **Positional Encoding:** Sine/cosine functions to encode position
4. **Add & Norm:** Residual connection + layer normalization

**Advantages over RNN/LSTM:**
- Parallel computation (no sequential dependency)
- Better long-range dependencies
- More interpretable (attention weights)
- Faster training

**Q18. Explain Fuzzy C-Means clustering algorithm. Compare with K-Means.**

FCM is a soft clustering algorithm where each point belongs to all clusters with varying degrees.

**FCM Algorithm:**
1. Initialize membership matrix U (C×N) randomly, sum of memberships = 1
2. Calculate cluster centers: cⱼ = Σ(μᵢⱼᵐ × xᵢ) / Σ(μᵢⱼᵐ)
3. Update membership: μᵢⱼ = 1/Σ((dᵢⱼ/dᵢₖ)^(2/(m-1)))
4. If |U_new - U_old| < ε, stop; else go to step 2

**Parameters:**
- C: Number of clusters (user-defined)
- m: Fuzziness coefficient (typically 2, higher = fuzzier)
- ε: Convergence threshold

**Comparison:**

| Aspect | FCM | K-Means |
|--------|-----|---------|
| Membership | Soft (0-1, sum=1) | Hard (0 or 1) |
| Boundary handling | Handles ambiguous points well | Forces boundaries |
| Initialization | Sensitive | Sensitive |
| Noise sensitivity | More robust | Less robust |
| Computation | O(N×C²×I) | O(N×C×I) |
| Output | Membership degrees | Cluster assignments |
| Applications | Image segmentation, pattern recognition | General clustering |

**Example:**
Points: A(0,0), B(1,0), C(0,1), D(5,5), E(6,5), F(5,6)
C=2 clusters, m=2

FCM would give:
- Points A, B, C: High membership (0.9) to cluster 1, low to cluster 2
- Points D, E, F: Low membership (0.1) to cluster 1, high to cluster 2
- Point (2,2): Fuzzy membership (~0.5 to both clusters) - shows FCM's advantage

---

## Numerical Problems

### Problem 1: Single Neuron (Perceptron) Computation

**Problem:** A neuron has inputs x = [1, -2, 3], weights w = [0.5, -1.5, 2.0], bias b = 1.0. Calculate output with sigmoid activation.

**Solution:**
```
z = 1×0.5 + (-2)×(-1.5) + 3×2.0 + 1.0
z = 0.5 + 3.0 + 6.0 + 1.0
z = 10.5

σ(z) = 1/(1+e^(-10.5)) = 1/(1+0.000027) = 0.99997
Output ≈ 1 (strong activation)
```

### Problem 2: Backpropagation Example

**Problem:** Simple network: Input=1, weight=0.5, bias=0. Target=0.8. Learning rate=0.1. Calculate one step of gradient descent using sigmoid.

**Solution:**
```
Forward:
z = 0.5×1 + 0 = 0.5
ŷ = σ(0.5) = 1/(1+e^(-0.5)) = 0.6225
L = 0.5 × (0.6225 - 0.8)² = 0.5 × 0.0315 = 0.0158

Backward:
∂L/∂ŷ = ŷ - y = 0.6225 - 0.8 = -0.1775
∂ŷ/∂z = σ(z)(1-σ(z)) = 0.6225 × 0.3775 = 0.2350
∂z/∂w = x = 1

∂L/∂w = ∂L/∂ŷ × ∂ŷ/∂z × ∂z/∂w = -0.1775 × 0.2350 × 1 = -0.0417

Update: w_new = 0.5 - 0.1 × (-0.0417) = 0.5 + 0.00417 = 0.5042
```

### Problem 3: Fuzzy Set Operations

**Problem:** Given fuzzy sets A = {x₁/0.3, x₂/0.7, x₃/1.0, x₄/0.5} and B = {x₁/0.8, x₂/0.2, x₃/0.6, x₄/0.9}. Find A∪B, A∩B, A'.

**Solution:**
```
Union (max): A∪B = {x₁/0.8, x₂/0.7, x₃/1.0, x₄/0.9}
Intersection (min): A∩B = {x₁/0.3, x₂/0.2, x₃/0.6, x₄/0.5}
Complement: A' = {x₁/0.7, x₂/0.3, x₃/0.0, x₄/0.5}
```

### Problem 4: Defuzzification (Centroid)

**Problem:** A fuzzy output has membership function: μ(y) = {0 at y=0, 0.5 at y=2, 1.0 at y=4, 0.5 at y=6, 0 at y=8}. Find centroid.

**Solution:**
```
Using discrete approximation:
COG = Σ(y × μ(y)) / Σ(μ(y))

y = [0, 2, 4, 6, 8]
μ = [0, 0.5, 1.0, 0.5, 0]

Σ(y×μ) = 0×0 + 2×0.5 + 4×1.0 + 6×0.5 + 8×0 = 0 + 1 + 4 + 3 + 0 = 8
Σ(μ) = 0 + 0.5 + 1.0 + 0.5 + 0 = 2.0

Centroid = 8/2.0 = 4
```

### Problem 5: PSO Update

**Problem:** Particle at x=[2,3], v=[1,-1], pbest=[2.5,2.5], gbest=[0,0]. w=0.7, c₁=c₂=1.5, r₁=r₂=0.5. Find updated velocity and position.

**Solution:**
```
Cognitive component: 1.5×0.5×([2.5,2.5]-[2,3]) = 0.75×[0.5,-0.5] = [0.375,-0.375]
Social component: 1.5×0.5×([0,0]-[2,3]) = 0.75×[-2,-3] = [-1.5,-2.25]
Inertia: 0.7×[1,-1] = [0.7,-0.7]

v_new = [0.7,-0.7] + [0.375,-0.375] + [-1.5,-2.25] = [-0.425,-3.325]
x_new = [2,3] + [-0.425,-3.325] = [1.575,-0.325]
```

### Problem 6: CNN Output Size

**Problem:** Input image 32×32×3, apply 10 filters of size 5×5 with stride 1 and padding 0. What's the output size and parameter count?

**Solution:**
```
Output size = (N - F + 2P)/S + 1 = (32 - 5 + 0)/1 + 1 = 28
Output volume: 28×28×10

Parameters per filter: 5×5×3 + 1 (bias) = 76
Total parameters: 76 × 10 = 760
```

---

## References

1. Haykin, S. (2009). *Neural Networks and Learning Machines*. Pearson.
2. Russell, S. & Norvig, P. (2020). *Artificial Intelligence: A Modern Approach*. Pearson.
3. Bishop, C.M. (2006). *Pattern Recognition and Machine Learning*. Springer.
4. Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*. MIT Press.
5. Engelbrecht, A.P. (2007). *Computational Intelligence: An Introduction*. Wiley.
6. Jang, J.S.R., Sun, C.T. & Mizutani, E. (1997). *Neuro-Fuzzy and Soft Computing*. Prentice Hall.
7. Kennedy, J. & Eberhart, R. (2001). *Swarm Intelligence*. Morgan Kaufmann.
8. Goldberg, D.E. (1989). *Genetic Algorithms in Search, Optimization and Machine Learning*. Addison-Wesley.
9. Vaswani, A. et al. (2017). "Attention is All You Need". *NeurIPS*.
10. Hochreiter, S. & Schmidhuber, J. (1997). "Long Short-Term Memory". *Neural Computation*.
11. Krizhevsky, A., Sutskever, I. & Hinton, G. (2012). "ImageNet Classification with Deep Convolutional Neural Networks". *NeurIPS*.
12. He, K. et al. (2016). "Deep Residual Learning for Image Recognition". *CVPR*.
13. Zadeh, L.A. (1965). "Fuzzy Sets". *Information and Control*.
14. Bezdek, J.C. (1981). *Pattern Recognition with Fuzzy Objective Function Algorithms*. Plenum Press.
15. Eberhart, R. & Kennedy, J. (1995). "A New Optimizer Using Particle Swarm Theory". *IEEE MHS*.

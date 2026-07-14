# MIT501 - Object Oriented Analysis and Design

## Course Overview

**Course Description:** This course provides a comprehensive understanding of object-oriented concepts and their application in system analysis and design. It covers the complete software development lifecycle from requirements gathering through analysis, design, construction, deployment, and maintenance using object-oriented methodologies.

**Course Objectives:**
- Understand the role and skills of a systems analyst in modern software development
- Master the System Development Life Cycle (SDLC) and various methodologies
- Apply Unified Modeling Language (UML) for system modeling
- Perform requirements determination and create analysis models
- Design system architecture including data management, HCI, and physical layers
- Understand construction, testing, deployment, and change management processes

**Marks Distribution (TU Examination):**
- **Full Marks:** 100
- **Pass Marks:** 45
- **Internal Assessment:** 20% (Assignments, Quizzes, Attendance)
- **Final Examination:** 80%
- **Question Pattern:**
  - Group A: Multiple Choice Questions (10 × 1 = 10 marks)
  - Group B: Short Answer Questions (6 × 5 = 30 marks, attempt any 6 out of 8)
  - Group C: Long Answer Questions (3 × 10 = 30 marks, attempt any 3 out of 5)
  - Group D: Case Study / Application (1 × 10 = 10 marks)

**Prerequisites:** Basic understanding of programming concepts, fundamental knowledge of information systems

**Recommended Textbooks:**
1. "Object-Oriented Analysis and Design with Applications" - Grady Booch
2. "Object-Oriented Systems Analysis and Design" - Joey George, Dinesh Batra, Joseph Valacich, Jeffrey Hoffer
3. "Applying UML and Patterns" - Craig Larman
4. "The Unified Modeling Language User Guide" - Grady Booch, James Rumbaugh, Ivar Jacobson

---

# Unit 1: Introduction (9 Hrs)

## 1.1 Roles and Skills of a Systems Analyst

### Definition
A **Systems Analyst** is an IT professional who studies organizational problems and needs, determines the appropriate technology solutions, and coordinates the development and implementation of those solutions.

### Key Roles

| Role | Description |
|------|-------------|
| **Consultant** | Hired to develop systems for clients; must build trust and provide objective advice |
| **Supporting Expert** | Works within an organization; provides technical guidance to other departments |
| **Agent of Change** | Introduces and manages organizational change due to new technology adoption |

### Skills Required

**1. Technical Skills:**
- Understanding of hardware, software, networks, databases
- Knowledge of programming languages and development platforms
- Familiarity with operating systems and system software
- Understanding of database design and data modeling
- Knowledge of security principles

**2. Analytical Skills:**
- Problem identification and decomposition
- Systems thinking and holistic analysis
- Critical evaluation of alternatives
- Logical reasoning and decision making
- Requirements gathering and specification

**3. Management Skills:**
- Project management and resource allocation
- Risk assessment and mitigation
- Team coordination and leadership
- Time management and prioritization
- Change management

**4. Interpersonal Skills:**
- Effective communication (written and verbal)
- Interviewing and facilitation
- Negotiation and conflict resolution
- Stakeholder management
- User training and support

**5. Ethical Responsibilities:**
- Maintaining confidentiality of organizational information
- Avoiding conflicts of interest
- Ensuring system integrity and security
- Following professional codes of conduct
- Protecting user privacy

## 1.2 System Development Life Cycle (SDLC)

SDLC is a structured framework consisting of sequential phases through which a system passes during its development.

### Phases of SDLC

```
┌─────────────────────────────────────────────────────────────┐
│                    SDLC PHASES                              │
│                                                             │
│  ┌──────────┐    ┌──────────┐    ┌──────────┐              │
│  │ Planning │───▶│ Analysis │───▶│  Design  │              │
│  └──────────┘    └──────────┘    └──────────┘              │
│                        │              │                     │
│                        │              ▼                     │
│                        │         ┌──────────┐              │
│                        │         │Construction             │
│                        │         └──────────┘              │
│                        │              │                     │
│                        ▼              ▼                     │
│                   ┌──────────────────────────┐             │
│                   │ Installation & Deployment │             │
│                   └──────────────────────────┘             │
│                              │                              │
│                              ▼                              │
│                   ┌──────────────────────────┐             │
│                   │    Operations & Support   │             │
│                   └──────────────────────────┘             │
└─────────────────────────────────────────────────────────────┘
```

**Phase 1: Planning**
- Define system scope and objectives
- Conduct feasibility study (technical, economic, operational, schedule, legal)
- Develop project plan and schedule
- Estimate costs and resources
- Deliverable: Project Plan, Feasibility Report

**Phase 2: Analysis**
- Gather detailed requirements from stakeholders
- Study existing system processes
- Identify business rules and constraints
- Create analysis models (use cases, data models)
- Deliverable: System Requirements Specification (SRS)

**Phase 3: Design**
- Design system architecture
- Design databases, user interfaces, and network architecture
- Create detailed design specifications
- Design security controls and backup procedures
- Deliverable: System Design Document (SDD)

**Phase 4: Construction**
- Write and compile code
- Perform unit testing and integration testing
- Create user manuals and technical documentation
- Conduct system testing
- Deliverable: Tested and documented system

**Phase 5: Installation & Deployment**
- Convert data from old to new system
- Install hardware and software
- Train users
- Deploy the system (direct cutover, parallel, phased, pilot)
- Deliverable: Deployed system

**Phase 6: Operations & Support**
- Provide ongoing maintenance (corrective, adaptive, perfective, preventive)
- Monitor system performance
- Handle user support requests
- Evaluate system effectiveness
- Deliverable: Maintenance reports

## 1.3 System Development Methodologies

### 1.3.1 Structured Design (Waterfall Model)

**Characteristics:**
- Linear, sequential approach
- Each phase must be completed before next begins
- Heavy documentation at each stage
- Works well for small, well-understood projects

**Advantages:**
- Simple to understand and manage
- Clear milestones and deliverables
- Easy to measure progress
- Works well when requirements are stable

**Disadvantages:**
- Inflexible - difficult to accommodate changes
- Late feedback cycle - users see product only at end
- High risk for complex projects
- Not suitable for projects with evolving requirements

### 1.3.2 Rapid Application Development (RAD)

**Characteristics:**
- Iterative development with short cycles (60-90 days)
- Heavy user involvement throughout
- Use of prototyping (throwaway or evolutionary)
- CASE tools for rapid development

**Key Techniques:**
- **Prototyping:** Creating working models for user feedback
- **JAD (Joint Application Development):** Intensive workshops with users and developers
- **Timeboxing:** Fixed deadlines, features can be cut

**Phases:**
1. Requirements Planning
2. User Design (iterative)
3. Construction (iterative)
4. Cutover

**Advantages:**
- Faster development time
- Better user satisfaction
- Reduced risk through early feedback

**Disadvantages:**
- Requires committed user involvement
- May lead to system with limited scalability
- Less formal documentation
- Not suitable for large, complex systems

### 1.3.3 Object-Oriented Analysis & Design (OOAD)

**Characteristics:**
- Focuses on objects (data + behavior) rather than functions
- Uses UML for modeling
- Iterative and incremental
- Seamless transition between analysis and design

**Core Principles:**
- **Abstraction:** Focusing on essential characteristics
- **Encapsulation:** Bundling data and methods
- **Inheritance:** Deriving new classes from existing ones
- **Polymorphism:** Same interface, different implementations
- **Modularity:** Breaking system into manageable modules

**Advantages:**
- Reusable components
- Better mapping to real-world problems
- Easier maintenance and extension
- Natural fit for complex systems

### 1.3.4 Agile Development

**Characteristics:**
- Individuals and interactions over processes and tools
- Working software over comprehensive documentation
- Customer collaboration over contract negotiation
- Responding to change over following a plan

**Agile Methodologies:**
- **Scrum:** Sprints (2-4 weeks), Product Backlog, Sprint Backlog, Daily Standups
- **XP (Extreme Programming):** Pair programming, TDD, continuous integration
- **Kanban:** Visual workflow, WIP limits, continuous delivery

**Advantages:**
- High adaptability to requirements changes
- Early and continuous delivery of value
- Close customer collaboration
- Rapid feedback cycles

**Disadvantages:**
- Requires experienced, self-organizing teams
- May lack documentation
- Difficult to predict completion dates
- Not ideal for large, distributed teams

### 1.3.5 DevOps

**Definition:** DevOps integrates development (Dev) and operations (Ops) to improve collaboration, automation, and continuous delivery.

**Key Practices:**
- Continuous Integration (CI): Frequent code merges with automated testing
- Continuous Delivery (CD): Automated deployment pipeline
- Infrastructure as Code (IaC): Managing infrastructure through code
- Monitoring and Logging: Real-time system monitoring
- Microservices Architecture: Small, independent services

**Benefits:**
- Faster time to market
- Improved deployment frequency
- Reduced failure rate of releases
- Faster recovery from failures

### 1.3.6 Custom Methodology

- Hybrid approach combining elements from various methodologies
- Tailored to specific organizational needs and project constraints
- Often incorporates best practices from multiple frameworks

## 1.4 Unified Process (UP)

The Unified Process is a popular iterative and incremental software development framework.

### Key Characteristics:
- **Use-Case Driven:** Development is driven by use cases
- **Architecture-Centric:** Focus on robust architecture
- **Iterative and Incremental:** System grows through iterations

### Phases:

```
┌──────────────────────────────────────────────────────────────────┐
│                   UNIFIED PROCESS PHASES                          │
├──────────┬──────────┬──────────┬──────────┬───────────────────────┤
│Inception │Elaboration│Construction│Transition │                    │
│          │           │            │           │                    │
│◄──────►  │◄─────────►│◄─────────►│◄────────►  │                    │
│          │           │            │           │                    │
│ ┌────────┴─────────────┴──────────┴─────────┐ │                    │
│ │    Iterations (each produces increment)    │ │                    │
│ └────────────────────────────────────────────┘ │                    │
└──────────────────────────────────────────────────────────────────┘
```

**Phase 1: Inception**
- Define project scope and vision
- Identify key stakeholders
- Develop business case
- Create initial use case model
- Milestone: Lifecycle Objectives

**Phase 2: Elaboration**
- Refine requirements
- Establish architecture baseline
- Mitigate major risks
- Create detailed plans for construction
- Milestone: Lifecycle Architecture

**Phase 3: Construction**
- Detailed design and implementation
- Complete remaining requirements
- Extensive testing
- Milestone: Initial Operational Capability

**Phase 4: Transition**
- Beta testing and user acceptance
- Deployment
- User training
- Milestone: Product Release

### Workflows (Disciplines):
- **Business Modeling:** Understanding business processes
- **Requirements:** Gathering and managing requirements
- **Analysis & Design:** Creating analysis and design models
- **Implementation:** Writing code
- **Testing:** Verifying the system
- **Deployment:** Delivering the system

## 1.5 Unified Modeling Language (UML)

UML is a standardized visual language for specifying, constructing, and documenting software systems.

### Versions:
- UML 1.x (1997-2005)
- UML 2.0 (2005) - Major revision with 13 diagram types
- UML 2.5 (2015) - Current version

### Diagram Categories:

#### Structure Diagrams (Static):
1. **Class Diagram** - Classes, attributes, methods, relationships
2. **Object Diagram** - Object instances at a point in time
3. **Component Diagram** - Physical components and dependencies
4. **Deployment Diagram** - Hardware nodes and software artifacts
5. **Package Diagram** - Package organization and dependencies
6. **Composite Structure Diagram** - Internal structure of a class

#### Behavior Diagrams (Dynamic):
7. **Use Case Diagram** - System functionality from user perspective
8. **Activity Diagram** - Workflow of activities and actions
9. **State Machine Diagram** - State changes of an object
10. **Sequence Diagram** - Time-ordered message sequences
11. **Communication Diagram** - Message flow between objects
12. **Timing Diagram** - Timing constraints on messages
13. **Interaction Overview Diagram** - High-level view of interactions

```
UML DIAGRAM TYPES
│
├── STRUCTURE DIAGRAMS
│   ├── Class Diagram
│   ├── Object Diagram
│   ├── Component Diagram
│   ├── Deployment Diagram
│   ├── Package Diagram
│   └── Composite Structure Diagram
│
└── BEHAVIOR DIAGRAMS
    ├── Use Case Diagram
    ├── Activity Diagram
    ├── State Machine Diagram
    ├── Sequence Diagram
    ├── Communication Diagram
    ├── Timing Diagram
    └── Interaction Overview Diagram
```

## 1.6 Object-Oriented Characteristics

### 1.6.1 Abstraction
- Focusing on essential features while ignoring irrelevant details
- Example: A Car class abstracts away engine details while providing drive() method

### 1.6.2 Encapsulation
- Bundling data and methods within a single unit (object)
- Hiding internal state and requiring interaction through public interface
- Also called "information hiding"
- Example: BankAccount class with private balance and public deposit/withdraw methods

### 1.6.3 Inheritance
- A class (child) acquires properties and behaviors from another class (parent)
- Promotes code reuse and establishes hierarchical relationships
- Types: Single, Multiple (in some languages), Multilevel, Hierarchical

### 1.6.4 Polymorphism
- Same operation may behave differently on different classes
- Types:
  - **Compile-time (Overloading):** Multiple methods with same name but different parameters
  - **Run-time (Overriding):** Child class redefines a method of parent class

### 1.6.5 Modularity
- Breaking a system into cohesive, loosely coupled modules
- Each module has a well-defined interface
- Facilitates parallel development and maintenance

### 1.6.6 Encapsulation vs. Data Hiding
- Encapsulation is the mechanism
- Data hiding is the result
- Not all encapsulated data is hidden (public attributes are encapsulated but not hidden)

---

# Unit 2: Analysis Modeling (18 Hrs)

## 2.1 Requirements Determination

### Types of Requirements:
- **Functional Requirements:** What the system must do (features, capabilities)
- **Non-Functional Requirements:** Quality attributes (performance, security, usability)
- **Domain Requirements:** Specific to the application domain

### Requirements Elicitation Techniques:

| Technique | Description | When to Use |
|-----------|-------------|-------------|
| **Interview** | Structured/unstructured Q&A | All projects |
| **Questionnaire** | Written survey with stakeholders | Large, distributed groups |
| **Observation** | Watching users perform tasks | Understanding current processes |
| **Document Analysis** | Reviewing existing documentation | System replacement projects |
| **JAD Workshop** | Facilitated group sessions | Complex systems with multiple stakeholders |
| **Prototyping** | Building quick mockups | Unclear requirements |
| **Brainstorming** | Creative idea generation | New systems |

### Requirements Analysis Steps:
1. **Identify Stakeholders:** Users, managers, customers, IT staff
2. **Gather Information:** Using elicitation techniques
3. **Analyze Requirements:** Check for completeness, consistency, clarity
4. **Prioritize Requirements:** Must-have vs. Nice-to-have
5. **Validate Requirements:** Review with stakeholders
6. **Document Requirements:** Create SRS (Software Requirements Specification)

## 2.2 Business Process / Functional Modeling

### 2.2.1 Use Case Modeling

**Use Case:** A sequence of actions that a system performs to yield an observable result of value to a particular actor.

**Components:**
- **Actor:** External entity that interacts with the system (user, external system, hardware)
- **Use Case:** A specific functionality provided by the system
- **System Boundary:** Defines the scope of the system
- **Relationships:** Association, Include, Extend, Generalization

#### Relationships in Use Case Diagram:

```
┌──────────────────────────────────────────────────────────────────┐
│                    USE CASE RELATIONSHIPS                         │
│                                                                  │
│  (Actor)──◀━━━━━━(Use Case)        Association (line)          │
│                                                                  │
│  (UC1)◀────«include»────────(UC2)  Include (dashed arrow)       │
│                                                                  │
│  (UC1)◀────«extend»────────(UC2)   Extend (dashed arrow)        │
│                                                                  │
│  (Parent UC)◀────(Child UC)         Generalization              │
│                  (empty triangle)    (solid line, hollow arrow)  │
└──────────────────────────────────────────────────────────────────┘
```

**Include Relationship:**
- One use case (base) includes behavior of another (included)
- Base use case is incomplete without included use case
- Example: Withdraw Money includes Validate Account

**Extend Relationship:**
- One use case (extension) adds behavior to another (base)
- Base use case works without extension
- Extension occurs only under certain conditions
- Example: Withdraw Money may extend to Print Receipt

**Generalization:**
- A child use case inherits behavior from parent
- Child can override or add behavior
- Example: Payment (parent), CreditCard Payment (child)

**Guidelines for Writing Use Case Descriptions:**

```
USE CASE: Withdraw Money
──────────────────────────────────────────────────────────────────
Use Case Name:    Withdraw Money
Actor:            Bank Customer
Precondition:     User is authenticated and account has sufficient funds
Postcondition:    Cash dispensed, account balance updated
Normal Flow:
  1. Customer inserts ATM card
  2. System validates card
  3. Customer enters PIN
  4. System validates PIN
  5. Customer selects Withdrawal option
  6. Customer enters amount
  7. System checks balance
  8. System deducts amount from account
  9. System dispenses cash
  10. System prints receipt
  11. System ejects card
Alternative Flows:
  - Invalid PIN: Show error, retry, or block card after 3 attempts
  - Insufficient funds: Show error message
  - Network failure: Roll back transaction
Exceptions:
  - Card jammed: Log error, notify maintenance
  - Power failure: Complete recovery procedure
```

#### Sample Use Case Diagram (ATM):

```
┌─────────────────────────────────────────────────────────────────────┐
│                       ATM SYSTEM                                    │
│                                                                     │
│  ┌──────────┐                                                      │
│  │          │                    ┌──────────────┐                   │
│  │Customer  │───────────────────▶│Withdraw Money │                  │
│  │          │                    └──────┬───────┘                   │
│  └──────────┘                           │«include»                  │
│                                         ▼                          │
│                                    ┌──────────┐                    │
│                                    │Validate   │                    │
│                                    │Account    │                    │
│                                    └──────────┘                    │
│                                                                     │
│  ┌──────────┐                    ┌──────────────┐                  │
│  │          │───────────────────▶│Deposit Money  │                  │
│  │Customer  │                    └──────────────┘                  │
│  │          │                                                       │
│  │          │                    ┌──────────────┐                  │
│  │          │───────────────────▶│Check Balance  │                  │
│  └──────────┘                    └──────────────┘                  │
│                                                                     │
│  ┌──────────┐                    ┌──────────────┐   «extend»       │
│  │  Bank    │◀───────────────────│Process Bill   │───────────────▶ │
│  │  System  │                    └──────────────┘  ┌─────────────┐│
│  └──────────┘                                      │Print Receipt││
│                                                    └─────────────┘│
└─────────────────────────────────────────────────────────────────────┘
```

### 2.2.2 Activity Diagrams

**Purpose:** Model the flow of control from one activity to another, showing business workflows and concurrent activities.

**Components:**
- **Initial Node:** Starting point (filled circle)
- **Final Node:** Ending point (filled circle with border)
- **Activity:** A task or step (rounded rectangle)
- **Decision Node:** Conditional branching (diamond)
- **Merge Node:** Joins alternative paths (diamond)
- **Fork Node:** Splits flow into concurrent paths (horizontal/vertical bar)
- **Join Node:** Synchronizes concurrent paths (horizontal/vertical bar)
- **Swimlanes:** Partition activities by actor/role
- **Object Flow:** Shows objects passing between activities

#### Activity Diagram Example (Withdrawal):

```
┌──────────────────────────────────────────────────────────────────────┐
│           ACTIVITY DIAGRAM - ATM Withdrawal                          │
├──────────────────────────────────────────────────────────────────────┤
│                                                                      │
│      Customer                     ATM System                         │
│      ────────                     ──────────                         │
│                                                                      │
│        ● (Start)                                                     │
│        │                                                             │
│        ▼                                                             │
│   ┌──────────┐                                                       │
│   │Insert Card│                                                      │
│   └─────┬────┘                                                       │
│         │                            ┌─────────┐                     │
│         ├───────────────────────────▶│Validate  │                     │
│         │                            │ Card     │                     │
│         │                            └────┬────┘                     │
│         │                                 │                          │
│         │                          ┌──────┴──────┐                   │
│         │                     ◀───│   Valid?     │──────▶[Invalid]───│
│         │                          └──────┬──────┘                   │
│         │                                 │(Valid)                   │
│         │                            ┌────┴────┐                    │
│         │◀───────────────────────────│Enter PIN │                    │
│         │                            └────┬────┘                    │
│         │                                 │                          │
│         │                          ┌──────┴──────┐                   │
│         │                     ◀───│   Valid?     │──────▶[Invalid]───│
│         │                     │    └──────┬──────┘                   │
│   [Block│                     │           │(Valid)                   │
│    Card]│                     │    ┌──────┴──────┐                   │
│         │                     │    │ Show Menu    │                   │
│         │                     │    └──────┬──────┘                   │
│   ┌─────┴─────┐               │           │                          │
│   │Select     │───────────────┘           │                          │
│   │Withdrawal │                           │                          │
│   └─────┬─────┘                           │                          │
│         │                                 ▼                          │
│         │                           ┌──────────┐                     │
│         ├──────────────────────────▶│ Enter Amt │                     │
│         │                           └─────┬────┘                     │
│         │                                 │                          │
│         │                          ┌──────┴──────┐                   │
│         │                     ◀───│ Sufficient?  │──────▶[No]─────── │
│         │                          └──────┬──────┘                   │
│         │                                 │(Yes)                     │
│         │                           ┌─────┴─────┐                   │
│         │◀──────────────────────────│Dispense    │                   │
│         │                           │Cash        │                   │
│         │                           └─────┬─────┘                   │
│         │                                 │                          │
│         │                           ┌─────┴─────┐                   │
│         │◀──────────────────────────│Update      │                   │
│         │                           │Balance     │                   │
│         │                           └─────┬─────┘                   │
│         │                                 │                          │
│         │                           ┌─────┴─────┐                   │
│         │◀──────────────────────────│Print Receipt│                 │
│         │                           └─────┬─────┘                   │
│         │                                 │                          │
│   ┌─────┴─────┐                           │                          │
│   │Take Card  │◀──────────────────────────┘                          │
│   └─────┬─────┘                                                      │
│         │                                                             │
│         ▼                                                             │
│        ● (End)                                                        │
└──────────────────────────────────────────────────────────────────────┘
```

## 2.3 Structural Modeling

### 2.3.1 CRC Cards (Class-Responsibility-Collaboration)

CRC cards are a brainstorming technique for identifying classes, their responsibilities, and their collaborations.

**Format:**

```
┌────────────────────────────────────┐
│          Class Name                │
├────────────────────────────────────┤
│ Responsibilities:                  │
│  - Knowledge maintained           │
│  - Actions performed              │
│                                    │
├────────────────────────────────────┤
│ Collaborations:                    │
│  - Other classes interacted with  │
│  - Services used                  │
└────────────────────────────────────┘
```

#### Example CRC Card:

```
┌────────────────────────────────────────────┐
│            Order                           │
├────────────────────────────────────────────┤
│ Responsibilities:                          │
│  - Know order ID, date, status             │
│  - Know customer who placed order          │
│  - Know list of order items                │
│  - Calculate order total                   │
│  - Submit order for processing             │
│  - Cancel order                            │
│  - Track order status                      │
├────────────────────────────────────────────┤
│ Collaborations:                            │
│  - Customer                                │
│  - OrderItem                               │
│  - Product                                 │
│  - PaymentProcessor                        │
│  - InventorySystem                         │
│  - ShippingService                         │
└────────────────────────────────────────────┘
```

### 2.3.2 Class Diagrams

**Purpose:** Illustrate the static structure of a system - classes, attributes, methods, and relationships.

#### Class Notation:

```
┌──────────────────────────────┐
│        Class Name            │  (name - bold, centered)
├──────────────────────────────┤
│ - privateAttribute: type     │  (attributes section)
│ # protectedAttribute: type   │
│ + publicAttribute: type      │
├──────────────────────────────┤
│ + publicMethod(params): ret  │  (methods section)
│ - privateMethod(params): ret │
│ # protectedMethod(params):ret│
└──────────────────────────────┘
```

**Visibility Notation:**
- `+` Public: Accessible from any class
- `-` Private: Accessible only within the class
- `#` Protected: Accessible within class and subclasses
- `~` Package: Accessible within the same package

#### Class Relationships:

| Relationship | Notation | Description |
|--------------|----------|-------------|
| **Association** | `─────` | Structural relationship (uses, knows about) |
| **Aggregation** | `◇─────` | Has-a (whole-part, parts can exist without whole) |
| **Composition** | `◆─────` | Strong has-a (parts cannot exist without whole) |
| **Inheritance** | `────▷` | Is-a (generalization/specialization) |
| **Dependency** | `- - -▶` | Uses temporarily (weaker than association) |
| **Realization** | `- - -▷` | Implements an interface |

**Multiplicity:**
- `0..1` : Zero or one
- `1` : Exactly one
- `0..*` (or `*`): Zero or more
- `1..*` : One or more
- `m..n` : From m to n

#### Class Diagram Example (Banking System):

```
┌─────────────────────────────────────────────────────────────────────────┐
│                      CLASS DIAGRAM - Banking System                     │
│                                                                         │
│  ┌──────────────┐           ┌──────────────────┐                       │
│  │   Customer    │           │     Account      │                       │
│  ├──────────────┤           ├──────────────────┤                       │
│  │ -customerId  │──────────▶│ -accountNumber   │                       │
│  │ -name        │1       *  │ -balance: double │                       │
│  │ -address     │           │ -type: String     │                       │
│  │ -phone       │           │ -openDate: Date   │                       │
│  ├──────────────┤           ├──────────────────┤                       │
│  │ +getDetails()│           │ +deposit(amt)    │                       │
│  │ +updateInfo()│           │ +withdraw(amt)   │                       │
│  └──────┬───────┘           │ +getBalance()    │                       │
│         │                   │ +closeAccount()  │                       │
│         │                   └────────┬─────────┘                       │
│         │                            │                                  │
│         │                            │◀────────────(generalization)    │
│         │                            │                                  │
│         │    ┌───────────────────────┼──────────────────────┐          │
│         │    │                       │                       │          │
│         ▼    ▼                       ▼                       ▼          │
│  ┌──────────────┐     ┌──────────────────────┐  ┌──────────────────┐   │
│  │  Transaction   │     │    SavingsAccount    │  │  CheckingAccount │   │
│  ├──────────────┤     ├──────────────────────┤  ├──────────────────┤   │
│  │ -transId     │     │ -interestRate: double│  │ -overdraftLimit  │   │
│  │ -type        │     │ -minBalance: double  │  │ -monthlyFee      │   │
│  │ -amount      │     ├──────────────────────┤  ├──────────────────┤   │
│  │ -date        │     │ +calcInterest()      │  │ +manageOverdraft()│   │
│  │ -account     │     │ +checkMinBalance()   │  │ +applyMonthlyFee()│   │
│  ├──────────────┤     └──────────────────────┘  └──────────────────┘   │
│  │ +getTransInfo│                                                           
│  └──────┬───────┘                                                       
│         │                                                                 
│         │                                                                 
│  ┌──────┴───────┐                                                       
│  │    Branch    │                                                       
│  ├──────────────┤                                                       
│  │ -branchCode  │                                                       
│  │ -name        │                                                       
│  │ -address     │                                                       
│  ├──────────────┤                                                       
│  │ +getBranch() │                                                       
│  └──────────────┘                                                       
└─────────────────────────────────────────────────────────────────────────┘
```

#### Steps to Create a Class Diagram:

1. **Identify Classes:** Use nouns from requirements, CRC cards
2. **Identify Attributes:** Characteristics of each class
3. **Identify Methods:** Responsibilities / operations
4. **Define Relationships:** Associations, multiplicity, dependencies
5. **Identify Inheritance:** Generalization hierarchies
6. **Add Constraints:** Business rules, invariants

## 2.4 Behavioral Modeling

### 2.4.1 Interaction Diagrams

**Purpose:** Model the dynamic behavior of objects - how they collaborate and exchange messages over time.

#### Sequence Diagrams

**Components:**
- **Lifeline:** Vertical dashed line representing an object over time
- **Activation Bar:** Rectangle on lifeline showing when object is active
- **Message:** Arrow between lifelines representing communication
- **Self-Message:** Object sends message to itself
- **Reply:** Return value (dashed arrow)
- **Combined Fragment:** Conditional/looping behavior

```
LIFELINE NOTATION:
┌──────────┐
│ :ClassName│   OR    ┌──────────┐
└──────────┘         │objectName│
     │               └──────────┘
     │                     │
     │ (lifeline line)    │
     │                     │
     ▼                     ▼
```

**Message Types:**
- `────▶` Synchronous (caller waits)
- `- - ▶` Asynchronous (caller continues)
- `- - ▶` Return message

#### Sequence Diagram Example (Withdrawal):

```
┌─────────────────────────────────────────────────────────────────────────┐
│              SEQUENCE DIAGRAM - Withdrawal Process                      │
│                                                                         │
│  :Customer     :ATM         :BankSystem     :Account      :Database    │
│      │           │              │               │              │        │
│      │  insertCard│             │               │              │        │
│      ├──────────▶│             │               │              │        │
│      │           │  validate()  │               │              │        │
│      │           ├────────────▶│               │              │        │
│      │           │              │  findAcct()    │              │        │
│      │           │              ├──────────────▶│              │        │
│      │           │              │  getDetails()  │              │        │
│      │           │              │              ├─────────────▶│        │
│      │           │              │              │◀──────────────│        │
│      │           │  cardOK      │◀──────────────│              │        │
│      │           │◀────────────│               │              │        │
│      │ promptPIN │             │               │              │        │
│      │◀──────────│             │               │              │        │
│      │           │             │               │              │        │
│      │ enterPIN  │             │               │              │        │
│      ├──────────▶│             │               │              │        │
│      │           │ verifyPIN() │               │              │        │
│      │           ├────────────▶│               │              │        │
│      │           │  validPIN   │               │              │        │
│      │           │◀────────────│               │              │        │
│      │ showMenu  │             │               │              │        │
│      │◀──────────│             │               │              │        │
│      │           │             │               │              │        │
│      │ selectWd  │             │               │              │        │
│      ├──────────▶│             │               │              │        │
│      │           │  enterAmt   │               │              │        │
│      │           │◀────────────────────────────│              │        │
│      │ enterAmt  │             │               │              │        │
│      ├──────────▶│             │               │              │        │
│      │           │ withdraw()  │               │              │        │
│      │           ├────────────▶│               │              │        │
│      │           │              │ checkBalance()│              │        │
│      │           │              ├──────────────▶│              │        │
│      │           │              │            [sufficient]      │        │
│      │           │              │  debit()      │              │        │
│      │           │              ├──────────────▶│              │        │
│      │           │              │              │ updateDB()   │        │
│      │           │              │              ├─────────────▶│        │
│      │           │              │              │◀──────────────│        │
│      │           │              │◀──────────────│              │        │
│      │           │ success      │               │              │        │
│      │           │◀────────────│               │              │        │
│      │ dispense  │             │               │              │        │
│      │◀──────────│             │               │              │        │
│      │           │             │               │              │        │
│      │ takeCash  │             │               │              │        │
│      ├──────────▶│             │               │              │        │
│      │           │ printReceipt │              │              │        │
│      │           ├───────────────────────────────────────────▶│        │
│      │           │◀───────────────────────────────────────────│        │
│      │           │             │               │              │        │
└─────────────────────────────────────────────────────────────────────────┘
```

**Combined Fragments:**
- `alt` : Alternative (if-else)
- `opt` : Optional
- `loop` : Repetition
- `par` : Parallel processing
- `ref` : Reference to another diagram
- `break` : Break condition

#### Communication Diagrams (formerly Collaboration Diagrams)

**Difference from Sequence Diagrams:**
- Sequence diagrams emphasize time ordering
- Communication diagrams emphasize structural relationships (links)

**Notation:**
```
┌──────────┐         ┌──────────┐
│ :ObjectA │─────────│ :ObjectB │
└──────────┘  1: msg │──────────┘
     │               │
     │2: msg          │
     ▼               │
┌──────────┐         │
│ :ObjectC │◀────────┘
└──────────┘   3: msg
```

### 2.4.2 State Machine Diagrams

**Purpose:** Model the different states an object can be in and how it transitions between states based on events.

**Components:**
- **State:** A condition or situation during an object's life
- **Initial State:** Starting point (filled circle)
- **Final State:** Termination point (filled circle with border)
- **Transition:** Movement from one state to another (arrow)
- **Event:** Something that triggers a transition
- **Guard Condition:** Condition that must be true for transition
- **Action:** Activity performed during transition
- **Entry/Exit Actions:** Actions on entering/exiting a state

**State Notation:**
```
┌───────────────────────┐
│       State Name       │
├───────────────────────┤
│ entry/ action1        │
│ do/ action2           │
│ exit/ action3         │
└───────────────────────┘
```

**Transition Notation:**
```
event(parameters) [guard] / action
```

#### State Diagram Example (Order):

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    STATE DIAGRAM - Order Processing                     │
│                                                                         │
│                          ┌──────────────┐                               │
│                          │    Placed    │                               │
│                          └──────┬───────┘                               │
│                                 │                                        │
│                     [Payment received] / send confirmation              │
│                                 │                                        │
│                                 ▼                                        │
│                          ┌──────────────┐                               │
│                          │  Confirmed   │                               │
│                          └──────┬───────┘                               │
│                                 │                                        │
│                     [Check inventory]                                    │
│                    ┌────────────┼────────────┐                          │
│                    │            │             │                          │
│                    ▼            ▼             ▼                          │
│              ┌──────────┐ ┌──────────┐ ┌──────────┐                     │
│              │In Stock   │ │Partial    │ │Out of     │                   │
│              │          │ │Stock      │ │Stock     │                   │
│              └────┬─────┘ └─────┬─────┘ └─────┬────┘                    │
│                   │             │              │                         │
│                   │             │              │                         │
│                   ▼             ▼              │                         │
│              ┌──────────────────────┐          │                         │
│              │   Processing         │◀─────────┘                         │
│              └──────────┬───────────┘                                    │
│                         │                                                │
│              [Shipment dispatched]                                       │
│                         │                                                │
│                         ▼                                                │
│              ┌──────────────────────┐  [Delivery confirmed]              │
│              │      Shipped        │────────────────────────┐            │
│              └──────────┬───────────┘                        │            │
│                         │                                   │            │
│                         │                                   ▼            │
│                         │                            ┌──────────┐       │
│                         │                            │Delivered │       │
│                         │                            └────┬─────┘       │
│                         │                                 │              │
│                         │                    [Customer returns item]    │
│                         │                                 │              │
│                         │                                 ▼              │
│                         │                            ┌──────────┐       │
│                         └──────────────────────────▶│ Returned  │       │
│                            [Return initiated]        └──────────┘       │
│                                                                         │
│              ┌──────────────────────┐                                   │
│              │      Cancelled      │◀───[Cancel at any stage]          │
│              └──────────────────────┘                                   │
└─────────────────────────────────────────────────────────────────────────┘
```

**Types of States:**
- **Simple State:** No substructure
- **Composite State:** Contains nested states
- **Concurrent State:** Multiple independent sub-states running simultaneously
- **History State:** Remembers the last active substate

---

# Unit 3: Design Modeling (12 Hrs)

## 3.1 Moving to Design

### Analysis vs. Design
| Aspect | Analysis | Design |
|--------|----------|--------|
| **Focus** | What the system does | How the system does it |
| **Abstraction** | High-level, conceptual | Detailed, concrete |
| **Scope** | Problem domain | Solution domain |
| **Language** | User-oriented terms | Technical terms |
| **Granularity** | Coarse-grained | Fine-grained |

### Design Process
1. **Review Analysis Models:** Validate completeness and consistency
2. **Refine Class Design:** Add design-specific attributes and methods
3. **Apply Design Principles:** SOLID, loose coupling, high cohesion
4. **Optimize for Performance:** Consider memory, speed, scalability
5. **Define Interfaces:** Component and system interfaces
6. **Select Design Patterns:** Apply established solutions

### Design Principles (SOLID)

| Principle | Description |
|-----------|-------------|
| **S**ingle Responsibility | A class should have only one reason to change |
| **O**pen/Closed | Open for extension, closed for modification |
| **L**iskov Substitution | Subtypes must be substitutable for base types |
| **I**nterface Segregation | Many specific interfaces better than one general |
| **D**ependency Inversion | Depend on abstractions, not concretions |

## 3.2 Class / Method Design

### Techniques:
- **Refinement:** Adding detail to analysis classes
- **Complete Attribute Definition:** Data types, constraints, visibility
- **Method Signatures:** Parameter types and return types
- **Error Handling:** Exception conditions and responses
- **Access Control:** Encapsulation design

### Coupling and Cohesion

**Coupling** (inter-module dependency):
- **Content Coupling** (worst): Module modifies internal data of another
- **Common Coupling:** Modules share global data
- **Control Coupling:** One module controls the logic of another
- **Stamp Coupling:** Modules share composite data structure
- **Data Coupling** (best): Modules communicate via simple parameters

**Cohesion** (intra-module relatedness):
- **Coincidental** (worst): Unrelated elements grouped arbitrarily
- **Logical:** Elements grouped by category (e.g., all input functions)
- **Temporal:** Elements grouped by time (e.g., initialization)
- **Procedural:** Elements grouped by sequence of execution
- **Communicational:** Elements that operate on same data
- **Sequential:** Output of one is input to another
- **Functional** (best): Elements work together for single function

## 3.3 Data Management Layer Design

### Responsibilities:
- Store and retrieve persistent objects
- Map objects to database structures
- Handle transaction management
- Ensure data integrity and security
- Optimize database access

### Object-Relational Mapping (ORM):
- Map classes to tables
- Map attributes to columns
- Map associations to foreign keys
- Map inheritance hierarchies

### Mapping Strategies for Inheritance:

```
STRATEGIES FOR MAPPING INHERITANCE TO RELATIONAL:
──────────────────────────────────────────────────

1. SINGLE TABLE (One table for entire hierarchy):
   ┌─────────────────────────────────────────┐
   │                 Vehicle                  │
   ├─────┬───────────┬──────────┬────────────┤
   │ PK  │ Vehicle   │ Type     │ ....       │
   │     │ Type      │ Desc     │ attributes │
   ├─────┼───────────┼──────────┼────────────┤
   │  1  │ Car       │ Sedan    │ ...        │
   │  2  │ Truck     │ Pickup   │ ...        │
   └─────┴───────────┴──────────┴────────────┘
   Pros: Simple, no joins required
   Cons: Many nullable columns, wasted space

2. CLASS TABLE (One table per class):
   ┌──────────────────┐  ┌──────────────────┐
   │     Vehicle      │  │      Car         │
   ├──────────────────┤  ├──────────────────┤
   │ PK │ VehicleID   │  │ PK │ CarID       │
   │    │ Type        │  │ FK │ VehicleID   │
   └──────────────────┘  │    │ NumDoors    │
                          └──────────────────┘
   Pros: Normalized, no wasted space
   Cons: Requires joins for queries

3. CONCRETE TABLE (One table per concrete class):
   ┌────────────────────────────┐  ┌────────────────────────────┐
   │           Car              │  │          Truck              │
   ├────────────────────────────┤  ├────────────────────────────┤
   │ PK │ CarID                 │  │ PK │ TruckID               │
   │    │ Make, Model, NumDoors│  │    │ Make, Model, PayloadCap│
   └────────────────────────────┘  └────────────────────────────┘
   Pros: Fastest for single-class queries
   Cons: Duplicated columns, hard to maintain
```

## 3.4 HCI Layer Design

### Human-Computer Interaction Principles

**Golden Rules (Shneiderman's 8):**
1. **Consistency:** Use consistent terminology, layout, operation
2. **Shortcuts:** Provide shortcuts for frequent users
3. **Feedback:** Provide informative feedback for every action
4. **Dialogs:** Design dialogs to yield closure
5. **Error Handling:** Simple error handling with corrective guidance
6. **Easy Reversal:** Allow undoing of actions
7. **User Control:** Let the user be in control
8. **Reduce Memory Load:** Keep short-term memory burden low

### UI Design Process:
1. **User Analysis:** Identify user types, skill levels, tasks
2. **Task Analysis:** Break tasks into steps
3. **Prototyping:** Create wireframes, mockups, prototypes
4. **Usability Testing:** Test with representative users
5. **Implementation:** Develop final interface
6. **Evaluation:** Assess against usability goals

### UI Design Patterns:
- **Model-View-Controller (MVC):** Separates data (model), display (view), and logic (controller)
- **Model-View-ViewModel (MVVM):** For modern frameworks
- **Observer Pattern:** Update views when model changes

#### MVC Architecture:

```
┌──────────────────────────────────────────────────────────────────┐
│                    MVC PATTERN                                    │
│                                                                   │
│                    ┌──────────────┐                               │
│                    │   Model      │                               │
│                    │ (Data+Logic) │                               │
│                    └──────┬───────┘                               │
│                           │                                       │
│              updates      │      manipulates                      │
│                           │                                       │
│          ┌────────────────┼────────────────┐                     │
│          │                │                 │                     │
│          ▼                ▼                  ▼                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐            │
│  │    View      │  │  Controller  │  │    ...       │            │
│  │ (Interface)  │  │  (Logic)     │  │              │            │
│  └──────────────┘  └──────────────┘  └──────────────┘            │
│                                                                   │
│  User ──► Controller ──► Model ──► View ──► User                │
└──────────────────────────────────────────────────────────────────┘
```

### Usability Heuristics (Nielsen's 10):
1. Visibility of system status
2. Match between system and real world
3. User control and freedom
4. Consistency and standards
5. Error prevention
6. Recognition rather than recall
7. Flexibility and efficiency of use
8. Aesthetic and minimalist design
9. Help users recognize, diagnose, and recover from errors
10. Help and documentation

## 3.5 Physical Architecture Layer Design

### Components:
- **Network Architecture:** LAN, WAN, cloud, hybrid
- **Hardware Configuration:** Servers, clients, devices
- **Software Distribution:** Application components across nodes
- **Communication Protocols:** HTTP, TCP/IP, message queues

### Architecture Styles:

**Client-Server Architecture:**
```
┌──────────┐           ┌──────────┐
│  Client  │◀─────────▶│  Server  │
│ (Thin)   │  Network  │ (Fat)    │
└──────────┘           └──────────┘
```

**N-Tier Architecture:**
```
┌──────────┐    ┌──────────┐    ┌──────────┐
│Presentation    │Business   │    │   Data    │
│   Tier    │◀──▶│  Logic    │◀──▶│   Tier   │
│ (Client)  │    │  Tier     │    │ (Database)│
└──────────┘    └──────────┘    └──────────┘
```

**Service-Oriented Architecture (SOA):**
```
┌─────────────────────────────────────────────┐
│           Enterprise Service Bus (ESB)       │
├──────────┬──────────┬──────────┬────────────┤
│  Auth    │ Payment  │ Inventory│  Shipping  │
│ Service  │ Service  │ Service  │  Service   │
└──────────┴──────────┴──────────┴────────────┘
```

### Deployment Diagram Components:
- **Node:** Hardware device (cube shape)
- **Artifact:** Physical file on a node
- **Component:** Software module
- **Association:** Communication path

---

# Unit 4: Construction, Installation & Operation (6 Hrs)

## 4.1 Managing Programming

### Programming Best Practices:
- Follow coding standards and conventions
- Use version control (Git, SVN)
- Conduct code reviews
- Implement continuous integration
- Use test-driven development (TDD)

### Version Control:
- Centralized (SVN, CVS): Single repository
- Distributed (Git, Mercurial): Each developer has full copy
- Branching strategies: GitFlow, GitHub Flow, Trunk-based

### Coding Standards:
- Naming conventions (PascalCase, camelCase, snake_case)
- File organization
- Commenting guidelines
- Error handling patterns

## 4.2 Documentation

### Types of Documentation:

| Type | Audience | Content |
|------|----------|---------|
| **System Documentation** | Developers, Maintenance | Requirements, design, architecture, API docs |
| **User Documentation** | End Users | User manuals, help systems, tutorials |
| **Operations Documentation** | IT Operations | Installation, configuration, backup procedures |
| **Maintenance Documentation** | Maintenance team | Known issues, change history, support procedures |

## 4.3 Testing

### Testing Levels:

```
TESTING PYRAMID:
─────────────────

        /\               Manual / E2E Tests
       /  \              (Few)
      /    \
     /      \            Integration Tests
    /────────\           (Some)
   /          \
  /            \         Unit Tests
 /──────────────\        (Many - Foundation)
```

**1. Unit Testing:**
- Test individual components/classes in isolation
- Using testing frameworks (JUnit, pytest, NUnit)
- Automated, run frequently

**2. Integration Testing:**
- Test interaction between components
- Types: Big Bang (all at once), Top-down, Bottom-up, Sandwich

**3. System Testing:**
- Test the complete, integrated system
- Functional testing, performance testing, security testing

**4. User Acceptance Testing (UAT):**
- Tested by end users in real-world conditions
- Alpha testing (in-house), Beta testing (limited external)

### Testing Techniques:

**Black Box Testing (Functional):**
- Equivalence partitioning
- Boundary value analysis
- Decision table testing
- State transition testing

**White Box Testing (Structural):**
- Statement coverage
- Branch coverage
- Path coverage
- Condition coverage

## 4.4 System Conversion Strategies

```
CONVERSION STRATEGIES:
──────────────────────

1. DIRECT CUTOVER (Abrupt):
   ┌─────────┐    ┌─────────┐
   │  Old    │─┬─▶│  New    │
   │ System  │  │  │ System  │
   └─────────┘  │  └─────────┘
                │  High Risk
                │               Old     New
                │  Timeline:    ████████░░
                │                ░░░░████████
                
2. PARALLEL CONVERSION:
   ┌─────────┐
   │  Old    │───▶ Compare results
   │ System  │
   └─────────┘         ┌─────────┐
   ┌─────────┐         │  New    │
   │  New    │────────▶│ System  │
   │ System  │         └─────────┘
   └─────────┘
                Low risk, but high cost (dual operation)
                Timeline: ████████████
                           ░░████████████

3. PHASED CONVERSION:
   ┌─────────┐    ┌─────────┐
   │Module A │───▶│ New A   │
   └─────────┘    └─────────┘
   ┌─────────┐    ┌─────────┐
   │Module B │───▶│ New B   │
   └─────────┘    └─────────┘
   Gradual rollout by module

4. PILOT CONVERSION:
   ┌─────────┐    ┌─────────┐
   │Branch X │───▶│ Pilot   │
   │(Old)    │    │ Branch  │
   └─────────┘    └─────────┘
   Deploy to one location first, then all
```

## 4.5 Change Management

### Organizational Change Management:
- **Unfreezing:** Creating awareness and readiness for change
- **Moving:** Implementing the change
- **Refreezing:** Stabilizing and reinforcing the change

### User Training Approaches:
- **Formal Training:** Classroom sessions
- **Computer-Based Training (CBT):** Online modules
- **On-the-Job Training:** Learning while working
- **Train the Trainer:** Train key users who train others

## 4.6 Post-Implementation

### Maintenance Types:
1. **Corrective:** Fixing bugs and errors
2. **Adaptive:** Adapting to environmental changes
3. **Perfective:** Improving performance or adding minor enhancements
4. **Preventive:** Proactive measures to prevent future issues

### System Evaluation:
- **Operational Effectiveness:** Does it meet user needs?
- **Technical Performance:** Is it reliable, fast, available?
- **Cost-Benefit Analysis:** Is it providing expected ROI?
- **User Satisfaction:** Are users happy with the system?

### Post-Implementation Review:
- Conduct 3-6 months after deployment
- Assess against objectives
- Document lessons learned
- Plan for future improvements

---

# Important for TU Exams

## Short Answer Questions (5 marks each)

### Q1. Differentiate between structured analysis and object-oriented analysis.

| Aspect | Structured Analysis | Object-Oriented Analysis |
|--------|-------------------|-------------------------|
| **Focus** | Processes/functions | Objects (data + behavior) |
| **Modeling** | DFDs, ERDs, Structure Charts | UML diagrams (use case, class, sequence) |
| **Decomposition** | Functional decomposition | Object decomposition |
| **Reusability** | Low (functions) | High (classes, inheritance) |
| **Transition** | Gap between analysis and design | Seamless transition |
| **Data & Process** | Separate modeling | Integrated modeling |

### Q2. What are the three types of relationships in use case diagrams? Explain with examples.

1. **Include Relationship:** Base use case always includes behavior of another use case. Example: "Withdraw Money" includes "Validate PIN" - withdrawal cannot proceed without PIN validation.

2. **Extend Relationship:** Base use case may optionally include extension use case behavior, based on conditions. Example: "Withdraw Money" extends to "Print Receipt" - printing is optional.

3. **Generalization:** Child use case inherits behavior from parent use case. Example: "Payment" is parent, "Credit Card Payment" and "Cash Payment" are children.

### Q3. Explain the concept of encapsulation with a real-world example.

Encapsulation is the bundling of data and methods that operate on that data within a single unit (object), hiding internal state from outside access. It provides controlled access through well-defined interfaces.

**Example:** A BankAccount class encapsulates balance (private data) and provides deposit() and withdraw() methods (public interface). External objects cannot directly modify the balance; they must use the provided methods which enforce business rules (e.g., cannot withdraw more than balance).

```python
class BankAccount:
    def __init__(self):
        self.__balance = 0  # Private - cannot access directly
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            return amount
        return 0
    
    def get_balance(self):
        return self.__balance
```

### Q4. What is the difference between aggregation and composition?

| Aggregation | Composition |
|-------------|-------------|
| Weak "has-a" relationship | Strong "has-a" relationship |
| Parts can exist without the whole | Parts cannot exist without the whole |
| Represented with hollow diamond (◇) | Represented with filled diamond (◆) |
| Example: Department has Teachers (teacher exists if department closes) | Example: House has Rooms (room does not exist if house is demolished) |
| Life independence | Life dependency |

### Q5. List and explain any four testing techniques.

1. **Equivalence Partitioning:** Divides input data into partitions/classes. If one test case in a partition works, all should. Example: For age field (0-120), partitions: Invalid (≤-1), Valid (0-120), Invalid (≥121).

2. **Boundary Value Analysis:** Tests at boundaries of equivalence partitions. Example: For age 0-120, test -1, 0, 1, 119, 120, 121.

3. **Decision Table Testing:** Creates table of conditions and actions to test combinations of business rules.

4. **State Transition Testing:** Tests the system's behavior as it moves through different states, covering all transitions.

### Q6. Explain the MVC architectural pattern.

MVC (Model-View-Controller) separates application into three components:
- **Model:** Manages data, business logic, and rules. Responds to requests for state information and instructions to change state.
- **View:** Renders the model into a suitable user interface. Gets data from model for display.
- **Controller:** Accepts user input and converts it to commands for model or view. Handles event processing.

Benefits: Separation of concerns, multiple views for same model, easier maintenance and testing.

### Q7. What is the Unified Process? Explain its four phases.

Unified Process is an iterative and incremental software development framework consisting of four phases:

1. **Inception:** Define project scope, vision, and business case. Identify key stakeholders and risks.
2. **Elaboration:** Refine requirements, establish architecture baseline, mitigate major risks, create detailed project plans.
3. **Construction:** Detailed design, implementation, and testing. Complete remaining requirements.
4. **Transition:** Beta testing, deployment, user training, and final release.

### Q8. What are the differences between SDLC and Agile methodologies?

| SDLC (Waterfall) | Agile |
|-----------------|-------|
| Sequential phases | Iterative cycles (sprints) |
| Requirements fixed upfront | Requirements evolve continuously |
| Heavy documentation | Minimal necessary documentation |
| User involvement limited | Continuous user collaboration |
| Testing at end | Testing throughout (TDD) |
| Change is difficult | Change is welcomed |
| Suitable for stable requirements | Suitable for evolving requirements |

## Long Answer Questions (10 marks each)

### Q9. Draw a complete class diagram for a Library Management System and explain each component.

```mermaid
classDiagram
    class Library {
        -libraryId: String
        -name: String
        -address: String
        -books: List<Book>
        +addBook(book: Book): void
        +removeBook(bookId: String): void
        +registerMember(member: Member): void
        +issueBook(memberId: String, bookId: String): void
        +returnBook(memberId: String, bookId: String): void
    }
    
    class Book {
        -isbn: String
        -title: String
        -author: String
        -publisher: String
        -year: int
        -status: BookStatus
        +getDetails(): String
        +changeStatus(status: BookStatus): void
    }
    
    class Member {
        -memberId: String
        -name: String
        -address: String
        -phone: String
        -email: String
        -issueLimit: int
        +getMemberInfo(): String
        +canIssue(): boolean
    }
    
    class Transaction {
        -transactionId: String
        -issueDate: Date
        -dueDate: Date
        -returnDate: Date
        -fineAmount: double
        -status: TransactionStatus
        +calculateFine(): double
        +processReturn(): void
    }
    
    class Librarian {
        -employeeId: String
        -name: String
        +issueBook(member: Member, book: Book): void
        +receiveReturn(book: Book): void
        +manageCatalog(): void
    }
    
    class Fine {
        -fineId: String
        -amount: double
        -reason: String
        -paid: boolean
        +calculateFine(daysLate: int): double
        +receivePayment(): void
    }
    
    Library "1" *-- "many" Book : contains
    Library "1" *-- "many" Member : registered
    Library "1" *-- "many" Transaction : has
    Library "1" -- "1..*" Librarian : employs
    Book "1" -- "many" Transaction : involved in
    Member "1" -- "many" Transaction : performs
    Transaction "1" -- "0..1" Fine : generates
    Book ".." -- ".." BookStatus : <<enum>>
    Transaction ".." -- ".." TransactionStatus : <<enum>>
```

**Explanation:**
- **Library:** Central class managing the entire system, maintains collections of books and members
- **Book:** Represents a book with unique ISBN, title, author, and current status
- **Member:** Library member who can issue books (limited to issueLimit)
- **Transaction:** Records the issue/return of books with date tracking
- **Librarian:** Employee who performs library operations
- **Fine:** Generated when books are returned late
- **BookStatus enum:** Available, Issued, Reserved, Under Repair
- **TransactionStatus enum:** Issued, Returned, Overdue

### Q10. Describe the complete SDLC process with a case study of developing a hospital management system.

**Case Study: Hospital Management System**

**Phase 1 - Planning:**
- **Feasibility Study:** 
  - Technical: Existing hospital IT infrastructure can support the new system
  - Economic: Cost of development ($200,000) vs. benefits (reduced paperwork, faster patient processing)
  - Operational: Staff willing to adopt new system with proper training
  - Schedule: Development within 8 months
- **Project Plan:** Define scope (patient registration, appointment scheduling, billing, pharmacy management)

**Phase 2 - Analysis:**
- **Requirements Gathering:**
  - Interviews with doctors, nurses, administrative staff, pharmacists
  - Observation of current manual processes
  - Document analysis of existing forms and reports
- **Requirements Identified:**
  - Patient registration and history management
  - Appointment scheduling with doctor availability
  - Billing and insurance processing
  - Pharmacy inventory management
  - Laboratory test ordering and results
  - Reporting (daily census, revenue, etc.)
- **Use Case Diagram:** 15 use cases identified: Register Patient, Schedule Appointment, Process Billing, Order Lab Test, View Test Results, Manage Inventory, etc.

**Phase 3 - Design:**
- **Architecture:** 3-tier architecture (Client-Business Logic-Database)
- **Database Design:** Tables for Patients, Doctors, Appointments, Bills, Medications, Lab Tests
- **UI Design:** Web-based responsive interface with role-based dashboards
- **Security:** Role-based access control, data encryption, audit trails

**Phase 4 - Construction:**
- **Technology Stack:** Java Spring Boot (backend), React (frontend), PostgreSQL (database)
- **Sprint Plan:** 4 iterations of 3 weeks each
- **Testing:** Unit tests (JUnit), Integration tests, System tests

**Phase 5 - Installation:**
- **Conversion Strategy:** Phased (deploy registration and appointment modules first, then billing, then pharmacy)
- **Training:** 2-day training for each user group
- **Data Migration:** Import patient records from existing CSV files

**Phase 6 - Operations:**
- **Support:** Help desk with 2-week on-site support
- **Maintenance:** Corrective (bug fixes), Adaptive (regulatory changes), Perfective (performance optimization)
- **Review:** Monthly review meetings for 6 months post-implementation

### Q11. Compare and contrast all system development methodologies discussed in the course.

| Criteria | Structured | RAD | OOAD | Agile | DevOps |
|----------|-----------|-----|------|-------|--------|
| **Approach** | Linear sequential | Iterative short cycles | Iterative & incremental | Adaptive, collaborative | Continuous delivery pipeline |
| **User Involvement** | At requirements and delivery | Continuous via JAD workshops | Throughout through use cases | Continuous via product owner | Via feedback loops |
| **Documentation** | Heavy | Moderate | Moderate | Light | Automated |
| **Flexibility** | Low | Medium | Medium | High | High |
| **Risk** | High (late feedback) | Medium | Medium | Low (early feedback) | Low |
| **Team Size** | Large | Small to medium | Medium | Small, cross-functional | Small, DevOps culture |
| **Project Size** | Small, stable | Small to medium | Medium to large | Medium | Any |
| **Best For** | Well-understood systems | Simple UI-focused | Complex enterprise | Evolving requirements | Cloud-native, microservices |
| **Testing** | End of cycle | Throughout | Throughout | Continuous (TDD) | Automated CI/CD |
| **Delivery** | Single final delivery | Multiple prototypes | Incremental releases | Frequent small releases | Continuous delivery |

### Q12. Explain various UML diagrams with examples. Categorize them into structure and behavior.

**Structural Diagrams (Static):**

1. **Class Diagram:** Shows classes, attributes, methods, and relationships.
   - Example: Library system with Book, Member, Librarian classes

2. **Object Diagram:** Instance of class diagram at a point in time.
   - Example: A specific book "Harry Potter" issued to "John" on Jan 15

3. **Component Diagram:** Physical components and their dependencies.
   - Example: Web app components - Frontend, Backend API, Database

4. **Deployment Diagram:** Hardware nodes and software deployment.
   - Example: Web Server node running Tomcat, Database Server node running MySQL

5. **Package Diagram:** Organizes model elements into packages.
   - Example: UI package, Business Logic package, Data Access package

6. **Composite Structure Diagram:** Internal structure of a classifier.
   - Example: Car class containing Engine, Transmission, Wheels

**Behavioral Diagrams (Dynamic):**

7. **Use Case Diagram:** System functionality from user's perspective.
   - Example: ATM uses cases - Withdraw, Deposit, Check Balance

8. **Activity Diagram:** Workflow of business processes.
   - Example: Order processing flow from placement to delivery

9. **State Machine Diagram:** State changes of an object over time.
   - Example: Order states - Placed, Confirmed, Shipped, Delivered, Cancelled

10. **Sequence Diagram:** Time-ordered message exchanges between objects.
    - Example: ATM withdrawal message sequence

11. **Communication Diagram:** Object interactions emphasizing structural links.
    - Example: Same as sequence but shows link structure

12. **Timing Diagram:** Timing constraints on state changes.
    - Example: Signal timing in real-time systems

13. **Interaction Overview Diagram:** High-level view of interaction flow.
    - Example: Overall login process composed of smaller sequence diagrams

### Q13. Design a complete sequence diagram for an online shopping checkout process.

**Actors and Objects:** Customer, Shopping Cart, Order, Payment Gateway, Inventory System, Shipping System, Confirmation

**Flow:**

```
Customer    Cart        Order       PaymentGW   Inventory   Shipping    Confirmation
   │          │           │            │           │           │            │
   │checkout() │           │            │           │           │            │
   ├─────────▶│           │            │           │           │            │
   │          │createOrder│            │           │           │            │
   │          ├──────────▶│            │           │           │            │
   │          │           │            │           │           │            │
   │          │           │calcTotal() │           │           │            │
   │          │◀──────────│            │           │           │            │
   │showTotal()│           │            │           │           │            │
   │◀─────────│           │            │           │           │            │
   │          │           │            │           │           │            │
   │confirm() │           │            │           │           │            │
   ├─────────▶│           │            │           │           │            │
   │          │processPayment()        │           │           │            │
   │          ├──────────▶│            │           │           │            │
   │          │           │charge()    │           │           │            │
   │          │           ├───────────▶│           │           │            │
   │          │           │            │paymentOK  │           │            │
   │          │           │◀───────────│           │           │            │
   │          │           │            │           │           │            │
   │          │           │checkStock()            │           │            │
   │          │           ├───────────────────────▶│           │            │
   │          │           │inStock                 │           │            │
   │          │           │◀───────────────────────│           │            │
   │          │           │            │           │           │            │
   │          │           │arrangeShipping()        │           │            │
   │          │           ├──────────────────────────────────▶│            │
   │          │           │shippingConfirmed        │           │            │
   │          │           │◀──────────────────────────────────│            │
   │          │           │            │           │           │            │
   │          │           │sendConfirmation()                   │            │
   │          │           ├───────────────────────────────────────────────▶│
   │          │           │confirmMsg                                  │
   │          │orderConfirmed│          │           │           │◀─────────│
   │◀─────────│◀──────────│            │           │           │            │
```

### Q14. What are the different types of coupling and cohesion? Explain with examples.

**Coupling (Inter-module Dependency):**

| Type | Description | Example |
|------|-------------|---------|
| **Content** | Module modifies internal data of another | `moduleA.data = 5` directly in moduleB |
| **Common** | Modules share global data | Global variable `currentUser` accessed by 10 modules |
| **Control** | Module controls flow of another by passing control flag | `processOrder(type)` where type determines behavior |
| **Stamp** | Modules share a composite data structure, but only use parts | Passing entire `Employee` object when only `name` is needed |
| **Data** | Modules communicate via simple parameters | `calcTax(amount, rate)` - only primitive data |

**Cohesion (Intra-module Relatedness):**

| Type | Description | Example |
|------|-------------|---------|
| **Coincidental** | Unrelated elements grouped arbitrarily | `Utilities` class with `print(), save(), calcTax()` |
| **Logical** | Elements grouped by category | `MathOperations` with `add(), subtract(), multiply()` |
| **Temporal** | Elements grouped by execution time | `Initialize()` setting up connection, loading config, creating logs |
| **Procedural** | Elements follow a sequence | `ReadFile() -> ParseData() -> ValidateData()` in same module |
| **Communicational** | Elements operate on same data | `calculateTotal() and printInvoice()` both using `orderData` |
| **Sequential** | Output of one is input to another | `parseXML() -> extractNodes() -> transformData()` |
| **Functional** | All elements contribute to single function | `CalculateLoanPayment()` - all variables and methods related to this task |

**Design Goal:** LOW coupling, HIGH cohesion (aim for data coupling and functional cohesion)

---

# References

1. Booch, G., Rumbaugh, J., & Jacobson, I. (2005). *The Unified Modeling Language User Guide* (2nd ed.). Addison-Wesley.
2. Larman, C. (2004). *Applying UML and Patterns: An Introduction to Object-Oriented Analysis and Design and Iterative Development* (3rd ed.). Prentice Hall.
3. George, J. F., Batra, D., Valacich, J. S., & Hoffer, J. A. (2007). *Object-Oriented Systems Analysis and Design* (2nd ed.). Pearson.
4. Pressman, R. S. (2014). *Software Engineering: A Practitioner's Approach* (8th ed.). McGraw-Hill.
5. Sommerville, I. (2015). *Software Engineering* (10th ed.). Pearson.
6. Fowler, M. (2003). *UML Distilled: A Brief Guide to the Standard Object Modeling Language* (3rd ed.). Addison-Wesley.
7. Booch, G. (2007). *Object-Oriented Analysis and Design with Applications* (3rd ed.). Addison-Wesley.
8. Shneiderman, B., & Plaisant, C. (2009). *Designing the User Interface* (5th ed.). Addison-Wesley.
9. Jacobson, I., Booch, G., & Rumbaugh, J. (1999). *The Unified Software Development Process*. Addison-Wesley.
10. Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley.

---

*End of MIT501 - Object Oriented Analysis and Design Study Notes*

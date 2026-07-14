# MIT553 - IT Project Management

## Course Overview

**Credits:** 3  
**Total Hours:** 45  
**Course Type:** Core  
**Instructor:** [Faculty Name]  
**Prerequisites:** Software Engineering Concepts

This course covers principles and practices of IT project management including project evaluation, planning, estimation, risk management, resource allocation, quality management, and people management. Students will learn both traditional and agile project management methodologies.

---

## Table of Contents

1. [Unit 1: Introduction to IT Project Management](#unit-1-introduction-to-it-project-management)
2. [Unit 2: Project Evaluation](#unit-2-project-evaluation)
3. [Unit 3: Project Planning](#unit-3-project-planning)
4. [Unit 4: Software Effort Estimation](#unit-4-software-effort-estimation)
5. [Unit 5: Activity Planning](#unit-5-activity-planning)
6. [Unit 6: Risk Management](#unit-6-risk-management)
7. [Unit 7: Resource Allocation](#unit-7-resource-allocation)
8. [Unit 8: Monitoring & Control](#unit-8-monitoring--control)
9. [Unit 9: Managing Contracts](#unit-9-managing-contracts)
10. [Unit 10: Managing People](#unit-10-managing-people)
11. [Unit 11: Software Quality](#unit-11-software-quality)
12. [Important for TU Exams](#important-for-tu-exams)
13. [Numerical Problems](#numerical-problems)
14. [References](#references)

---

## Unit 1: Introduction to IT Project Management (4 Hrs)

### 1.1 Definition and Key Concepts

**Project:** A temporary endeavor undertaken to create a unique product, service, or result.

**Project Management:** The application of knowledge, skills, tools, and techniques to project activities to meet project requirements.

**Key Characteristics of Projects:**
- Temporary (definite start and end)
- Unique deliverables
- Progressive elaboration
- Requires resources (people, materials)
- Has a primary sponsor/customer
- Involves uncertainty

### 1.2 Software Projects vs Other Projects

| Aspect | Software Projects | Engineering/Construction Projects |
|--------|-------------------|-----------------------------------|
| **Product** | Intangible (code, data) | Tangible (buildings, bridges) |
| **Process** | Creative, iterative | Well-defined, sequential |
| **Change** | Frequent requirements changes | Changes are costly and rare |
| **Visibility** | Low (invisible product until deployment) | High (visible progress) |
| **Complexity** | High complexity, hard to visualize | Complexity is predictable |
| **Team** | Small to medium teams | Large teams, diverse skills |
| **Measurement** | Difficult (lines of code, function points) | Easy (tons, cubic meters) |
| **Replication** | Easy (copy software) | Expensive (rebuild) |
| **Failure Mode** | Budget/time overrun | Structural failure |

**Unique Challenges of Software Projects:**
- **Invisibility:** Software cannot be visualized
- **Complexity:** No two software projects are alike
- **Flexibility:** Software can be changed easily → scope creep
- **Conformity:** Must conform to different platforms, standards
- **Human Factors:** Heavy dependence on individual skills

### 1.3 Stakeholders

**Definition:** Stakeholders are individuals, groups, or organizations that may affect, be affected by, or perceive themselves to be affected by a project.

**Stakeholder Categories:**

```
┌────────────────────────────────────────────────────────┐
│                    STAKEHOLDERS                          │
├────────────────────────────────────────────────────────┤
│ Internal (Project Team)     External                    │
│ ├── Project Manager         ├── Client/Customer         │
│ ├── Developers              ├── End Users               │
│ ├── Testers                 ├── Suppliers/Vendors        │
│ ├── Designers               ├── Regulatory Bodies        │
│ └── Business Analysts       ├── Competitors             │
│                              ├── Community/Public        │
│ Internal (Organization)      └── Investors/Shareholders  │
│ ├── Senior Management                                    │
│ ├── PMO                                                   │
│ ├── Functional Managers                                   │
│ └── Finance Department                                    │
└──────────────────────────────────────────────────────────┘
```

**Stakeholder Management Process:**
1. **Identify:** List all potential stakeholders
2. **Analyze:** Assess power, interest, influence
3. **Plan:** Develop engagement strategies
4. **Engage:** Communicate and manage expectations
5. **Monitor:** Track stakeholder relationships

**Power-Interest Grid:**
```
High Power  │ Keep Satisfied     │ Manage Closely
Low Power   │ Monitor (minimal   │ Keep Informed
            │ effort)            │
            └───────────────────────────────────
            Low Interest          High Interest
```

### 1.4 Project Success and Failure

**Definition of Success:**
- **Traditional:** On time, within budget, meeting requirements
- **Modern:** Stakeholder satisfaction, business value, strategic alignment

**Iron Triangle:**
```
          Quality
             │
             │
    Time ────┼──── Cost
             │
           Scope
```

**Standish Group CHAOS Report Factors:**

**Top Success Factors:**
1. Executive support (20%)
2. User involvement (15%)
3. Clear business objectives (12%)
4. Emotional maturity (10%)
5. Optimizing scope (8%)
6. Agile process (8%)
7. Project management expertise (6%)
8. Financial management (4%)

**Top Failure Factors:**
1. Incomplete requirements
2. Lack of user involvement
3. Lack of resources
4. Unrealistic expectations
5. Lack of executive support
6. Changing requirements and specifications
7. Lack of planning
8. Technology incompetence

---

## Unit 2: Project Evaluation (5 Hrs)

### 2.1 Portfolio Management

**Definition:** Portfolio management is the centralized management of one or more project portfolios to achieve strategic objectives.

**Project Portfolio vs Program vs Project:**

| Level | Definition | Duration | Focus |
|-------|-----------|----------|-------|
| **Portfolio** | Collection of programs and projects | Ongoing | Strategic alignment |
| **Program** | Group of related projects | Long-term | Benefits management |
| **Project** | Single endeavor | Temporary | Deliverable completion |

**Portfolio Management Process:**
```
Strategic Planning
      │
      ▼
Identify Potential Projects
      │
      ▼
Evaluate and Prioritize
      │
      ▼
Select Projects (Balanced Portfolio)
      │
      ▼
Allocate Resources
      │
      ▼
Monitor and Control
```

**Portfolio Evaluation Techniques:**
- **Benefit-Cost Analysis**
- **Net Present Value (NPV)**
- **Internal Rate of Return (IRR)**
- **Payback Period**
- **Weighted Scoring Models**
- **Risk-Return Analysis**

### 2.2 Cost-Benefit Analysis

**Definition:** Cost-Benefit Analysis (CBA) is a systematic approach to comparing the expected costs and benefits of a project.

**Types of Costs:**
- **Direct Costs:** Salaries, hardware, software licenses
- **Indirect Costs:** Overhead, utilities, facilities
- **Fixed Costs:** Do not change with output (equipment)
- **Variable Costs:** Change with output (cloud usage)
- **Sunk Costs:** Already incurred, cannot be recovered
- **Opportunity Costs:** Value of alternative not chosen

**Types of Benefits:**
- **Tangible Benefits:** Revenue increase, cost reduction
- **Intangible Benefits:** Brand reputation, customer satisfaction
- **Direct Benefits:** Attributable to project
- **Indirect Benefits:** Secondary effects

**Financial Evaluation Methods:**

**1. Net Present Value (NPV):**
```
NPV = Σ (Cash Flow / (1 + r)^t) - Initial Investment

Where:
r = Discount rate (cost of capital)
t = Time period (year)

Decision: Accept if NPV > 0
Higher NPV = More profitable
```

**Example:**
```
Year 0: -$100,000 (investment)
Year 1: +$30,000
Year 2: +$40,000
Year 3: +$50,000
Discount rate: 10%

NPV = -100,000 + 30,000/1.1 + 40,000/1.21 + 50,000/1.331
NPV = -100,000 + 27,273 + 33,058 + 37,565
NPV = -$2,104 (Reject - negative NPV)
```

**2. Internal Rate of Return (IRR):**
```
Discount rate where NPV = 0
Decision: Accept if IRR > Cost of Capital
```

**3. Payback Period:**
```
Time required to recover initial investment
Decision: Shorter payback period = Better (less risk)
```

**4. ROI (Return on Investment):**
```
ROI = (Total Benefits - Total Costs) / Total Costs × 100
```

### 2.3 Risk Evaluation

**Definition:** Risk evaluation is the process of comparing estimated risks against given risk criteria to determine the significance of risks.

**Risk Evaluation Techniques:**

**1. Risk Probability and Impact Matrix:**
```
Impact →
Prob     │ Negligible   Minor   Moderate   Major   Critical
↓        │
Very Likely│   Low        Low      High      High    Extreme
Likely    │   Low        Low      Medium    High    High
Possible  │   Low        Medium   Medium    High    High
Unlikely  │   Low        Low      Low       Medium  Medium
Very Unlikely Low      Low      Low       Low     Low
```

**2. Risk Exposure (RE):**
```
Risk Exposure = Probability × Impact

Example:
Probability of server failure: 0.05 (5%)
Impact if fails: $500,000
RE = 0.05 × $500,000 = $25,000
```

**3. Decision Tree Analysis:**
```
Decision Tree for Project Choice:

        ┌── Good Market (60%) → NPV = $500,000
        │
Build A ─┤
        │
        └── Bad Market (40%) → NPV = $100,000

Expected Value = 0.6 × 500,000 + 0.4 × 100,000 = $340,000
```

---

## Unit 3: Project Planning (3 Hrs)

### 3.1 Traditional vs Agile Planning

**Traditional Planning (Waterfall):**
```
Requirements → Design → Implementation → Testing → Deployment
     │            │           │              │            │
     └────────────┴───────────┴──────────────┴────────────┘
            Sequential phases, no overlap
```

**Agile Planning:**
```
Sprint 1  │ Sprint 2 │ Sprint 3 │ Sprint 4 │ Sprint 5
[Planning] [Planning] [Planning] [Planning] [Planning]
[  Dev   ] [  Dev   ] [  Dev   ] [  Dev   ] [  Dev   ]
[ Test   ] [ Test   ] [ Test   ] [ Test   ] [ Test   ]
[Review  ] [Review  ] [Review  ] [Review  ] [Review  ]
                      Incremental delivery
```

### 3.2 Extreme Programming (XP)

**Definition:** XP is an agile software development methodology intended to improve software quality and responsiveness to changing customer requirements.

**XP Values:**
1. **Communication:** Face-to-face conversation, daily stand-ups
2. **Simplicity:** Do the simplest thing that could possibly work
3. **Feedback:** Rapid feedback from tests, customers, team
4. **Courage:** Refactor code fearlessly, be honest about estimates
5. **Respect:** Respect team members, their contributions

**XP Practices:**

```
XP PRACTICES
│
├── Fine-Scale Feedback
│   ├── Pair Programming (two developers, one workstation)
│   ├── Test-Driven Development (TDD)
│   ├── Planning Game (release + iteration planning)
│   └── Whole Team (customer on-site)
│
├── Continuous Process
│   ├── Continuous Integration (build multiple times/day)
│   ├── Refactoring (improve design without changing behavior)
│   └── Small Releases (frequent, incremental releases)
│
├── Shared Understanding
│   ├── Coding Standards (consistent style)
│   ├── Collective Code Ownership
│   ├── Simple Design
│   └── System Metaphor (shared vision of system)
│
└── Developer Welfare
    └── Sustainable Pace (40-hour week)
```

**XP Roles:**
- **Customer:** Defines features, prioritizes, provides feedback
- **Developer:** Estimates, implements, tests
- **Tracker:** Tracks progress, velocity
- **Coach:** Guides XP practices
- **Tester:** Helps customer write acceptance tests

### 3.3 Scrum

**Definition:** Scrum is an agile framework for managing complex projects, emphasizing iterative progress, collaboration, and accountability.

**Scrum Roles:**

| Role | Responsibility |
|------|--------------|
| **Product Owner** | Defines product vision, manages backlog, prioritizes features |
| **Scrum Master** | Facilitates Scrum process, removes impediments, coaches team |
| **Development Team** | Self-organizing, cross-functional, delivers increments |

**Scrum Artifacts:**

```
Product Backlog (prioritized list of all features)
      │
      ▼ (Sprint Planning)
Sprint Backlog (selected items for current sprint)
      │
      ▼ (Development)
Potentially Shippable Product Increment
```

**Scrum Events:**

```
Sprint (2-4 weeks)
├── Sprint Planning (plan work for sprint)
├── Daily Scrum (15 min stand-up meeting)
│   └── What did I do yesterday?
│   └── What will I do today?
│   └── What blockers?
├── Sprint Review (demo completed work to stakeholders)
└── Sprint Retrospective (inspect and adapt process)
```

**Scrum vs XP Comparison:**

| Aspect | Scrum | XP |
|--------|-------|-----|
| Focus | Management practices | Engineering practices |
| Iterations | 2-4 weeks | 1-3 weeks |
| Roles | PO, SM, Dev Team | Customer, Developer, Coach |
| Practices | Stand-ups, planning, review | TDD, pair programming, CI |
| Documentation | Minimal | Minimal |
| Change | Welcomed | Welcomed |

### 3.4 Agile Planning Levels

```
Portfolio Vision (12+ months)
      │
      ▼
Roadmap (6-12 months)
      │
      ▼
Release Plan (2-6 months)
      │
      ▼
Sprint Plan (2-4 weeks)
      │
      ▼
Daily Plan (1 day)
```

**User Stories:**
```
Format: As a [user role], I want [goal] so that [reason]

Example: "As a customer, I want to search products by category
         so that I can find items quickly."

Acceptance Criteria (Given/When/Then):
Given user is on the homepage
When they select a category
Then show only products in that category
```

---

## Unit 4: Software Effort Estimation (5 Hrs)

### 4.1 Estimation Challenges

**Why Estimation is Difficult:**
- Unique nature of software projects
- Unclear/unstable requirements
- Complexity and interdependencies
- Human factors (developer skill, motivation)
- Technology uncertainty
- Political pressure

**Estimation Accuracy:**
```
Project Phase                 Estimation Error
Concept/Early Requirements    │ -50% to +100%
Approved Requirements         │ -25% to +50%
Architecture/Design Complete  │ -10% to +25%
Development Complete          │ -5% to +10%
```

**Estimation Techniques:**
```
┌────────────────────────────────────────────────────────┐
│               ESTIMATION TECHNIQUES                     │
├────────────────────────────────────────────────────────┤
│                                                         │
│  Top-Down                         Bottom-Up             │
│  (Based on overall project)       (Based on components) │
│  ├── Expert Judgement             ├── WBS-based         │
│  ├── Analogy (similar projects)   ├── Function Points   │
│  ├── Parametric (COCOMO)          ├── Use Case Points   │
│  └── PERT (3-point)               └── Delphi method     │
│                                                         │
└────────────────────────────────────────────────────────┘
```

### 4.2 Expert Judgment

**Definition:** Consulting with experts who have experience with similar projects to produce estimates.

**Delphi Technique:**
```
1. Coordinator distributes specification to experts
2. Experts provide anonymous estimates
3. Coordinator summarizes and shares results
4. Experts revise estimates based on group feedback
5. Repeat until convergence (2-4 rounds)
6. Final estimate = median or mean
```

**Wideband Delphi:**
```
1. Team selection (3-7 experts)
2. Kickoff meeting (presentation of requirements)
3. Individual preparation (private estimates)
4. Estimation session (discussion + anonymous voting)
5. Iterate until consensus
6. Final estimate documented
```

### 4.3 COCOMO II

**Definition:** Constructive Cost Model II (Boehm, 2000) is an algorithmic software cost estimation model.

**Three Models in COCOMO II:**

| Model | Phase | Use |
|-------|-------|-----|
| **Application Composition** | Early design | Prototyping |
| **Early Design** | Requirements/Architecture | Rough estimates |
| **Post-Architecture** | Design complete | Detailed estimates |

**COCOMO II Post-Architecture Formula:**
```
Effort (Person-Months) = A × Size^E × ∏ EMᵢ

Where:
A = 2.94 (calibration constant)
Size = KDSI (thousand delivered source instructions) or
       Function Points → converted to SLOC
E = Scaling exponent (sum of 5 scale factors)
EM = Effort multiplier (17 cost drivers)
```

**Scale Factors (E):**
```
E = 0.91 + 0.01 × Σ(SFᵢ)

Scale Factors (SF):
1. PREC (Precedentedness)
2. FLEX (Development Flexibility)
3. RESL (Architecture/Risk Resolution)
4. TEAM (Team Cohesion)
5. PMAT (Process Maturity)

Each rated Very Low (5) to Extra High (0)
```

**Effort Multipliers (17 EM):**

| Category | Cost Drivers |
|----------|-------------|
| **Product** | RELY, DATA, CPLX, RUSE, DOCU |
| **Platform** | TIME, STOR, PVOL |
| **Personnel** | ACAP, PCAP, PCON, APEX, PLEX, LTEX |
| **Project** | TOOL, SITE, SCED |

**Effort and Schedule Equations:**
```
Effort: PM = 2.94 × KSLOC^E × ∏EM

Schedule: TDEV = 3.67 × PM^(0.28 + 0.2 × (E - 0.91))

Average Staff: PM / TDEV
```

**COCOMO II Example:**
```
Project: 50 KSLOC, all scale factors nominal (E = 1.0)
Product complexity: High (CPLX = 1.17)

PM = 2.94 × 50^1.0 × 1.17
PM = 2.94 × 50 × 1.17
PM = 171.99 Person-Months

Schedule: TDEV = 3.67 × 171.99^(0.28 + 0.2 × 0.09)
TDEV = 3.67 × 171.99^0.298
TDEV = 3.67 × 4.63
TDEV = 17 months

Staff = 172 / 17 = 10.1 people (≈10)
```

### 4.4 Function Point Analysis

**Definition:** Function Point Analysis (FPA) measures software size by quantifying the functionality provided to the user, independent of technology.

**Function Point Components:**

| Component Type | Complexity (Low/Avg/High) | Example |
|---------------|---------------------------|---------|
| **External Inputs (EI)** | 3/4/6 | Data entry forms, transactions |
| **External Outputs (EO)** | 4/5/7 | Reports, invoices |
| **External Inquiries (EQ)** | 3/4/6 | Queries, searches |
| **Internal Logical Files (ILF)** | 7/10/15 | Database tables/files |
| **External Interface Files (EIF)** | 5/7/10 | Files from other systems |

**Function Point Calculation Steps:**

**Step 1: Count Unadjusted Function Points (UFP)**
```
UFP = Σ(Count × Weight) for each component type
```

**Step 2: Determine Value Adjustment Factor (VAF)**

The VAF is based on 14 General System Characteristics (GSC), each rated 0-5:
```
GSC factors:
1. Data communications
2. Distributed data processing
3. Performance
4. Heavily used configuration
5. Transaction rate
6. Online data entry
7. End-user efficiency
8. Online update
9. Complex processing
10. Reusability
11. Installation ease
12. Operational ease
13. Multiple sites
14. Facilitate change

VAF = 0.65 + 0.01 × Σ(GSCᵢ)
Σ(GSC) ranges from 0 to 70
VAF ranges from 0.65 to 1.35
```

**Step 3: Calculate Adjusted Function Points (AFP)**
```
AFP = UFP × VAF
```

**Function Point Example:**
```
Component    │ Low │ Avg │ High │ Total
EI           │  2  │  3  │  1   │ 2×3 + 3×4 + 1×6 = 24
EO           │  1  │  2  │  0   │ 1×4 + 2×5 = 14
EQ           │  3  │  1  │  0   │ 3×3 + 1×4 = 13
ILF          │  1  │  2  │  1   │ 1×7 + 2×10 + 1×15 = 42
EIF          │  2  │  0  │  0   │ 2×5 = 10

UFP = 24 + 14 + 13 + 42 + 10 = 103

GSC Sum = 35
VAF = 0.65 + 0.01 × 35 = 1.0

AFP = 103 × 1.0 = 103 function points
```

**Conversion to LOC:**
```
Language           SLOC per FP
C                  150
C++                55-80
Java               40-60
Python             20-35
C#                 40-60
JavaScript         40-60
SQL                15-30
```

---

## Unit 5: Activity Planning (5 Hrs)

### 5.1 Network Models

**Definition:** Network models are graphical representations of project activities and their dependencies, used for scheduling and critical path analysis.

**Key Concepts:**
- **Activity:** A task that consumes time and resources
- **Event/Milestone:** A point in time marking start/end of activities
- **Dependency:** Logical relationship between activities
- **Duration:** Time required to complete an activity
- **Float/Slack:** Amount of time an activity can be delayed

**Activity-on-Node (AON) Notation:**
```
┌──────────────────────────────────────────┐
│            Activity-on-Node               │
├──────────────────────────────────────────┤
│                                          │
│    Early Start│ Activity │Early Finish    │
│               │ Duration │               │
│    Late Start │          │Late Finish    │
│               │ Float    │               │
│              └──────────┘               │
│                                          │
└──────────────────────────────────────────┘
```

**Activity-on-Arrow (AOA) Notation:**
```
Activity A (duration)
Event i ──────────────────► Event j
```

### 5.2 Dependencies (Precedence Relationships)

| Type | Notation | Description | Example |
|------|----------|-------------|---------|
| **Finish-to-Start (FS)** | A → B | B starts after A finishes | Code → Test |
| **Start-to-Start (SS)** | A → B | B starts when A starts | Design → Review |
| **Finish-to-Finish (FF)** | A → B | B finishes when A finishes | Test → Doc |
| **Start-to-Finish (SF)** | A → B | B finishes when A starts | Rarely used |

**Lags and Leads:**
- **Lead:** Overlap between dependent activities (negative lag)
- **Lag:** Delay between dependent activities

### 5.3 Forward Pass

**Purpose:** Calculate the earliest start and finish times for all activities.

**Process:**
```
1. Start at the first activity (Early Start = 0)
2. Early Finish = Early Start + Duration
3. For successor activities:
   Early Start = max(Early Finish of all predecessors)
4. Repeat until all activities completed
```

**Forward Pass Example:**
```
Activity A (5 days): ES=0, EF=5
Activity B (3 days): ES=0, EF=3
Activity C (4 days): ES=3, EF=7 (depends on B)
Activity D (6 days): ES=5, EF=11 (depends on A)
Activity E (2 days): ES=11, EF=13 (depends on D)
Activity F (5 days): ES=max(7,11)=11, EF=16 (depends on C, D)
Activity G (3 days): ES=max(13,16)=16, EF=19 (depends on E, F)
```

### 5.4 Backward Pass

**Purpose:** Calculate the latest start and finish times without delaying the project.

**Process:**
```
1. Start at the last activity (Late Finish = Project Duration)
2. Late Start = Late Finish - Duration
3. For predecessor activities:
   Late Finish = min(Late Start of all successors)
4. Repeat until all activities completed
```

**Backward Pass Example (continuing from above):**
```
Project duration = 19 days

Activity G: LF=19, LS=19-3=16
Activity F: LF=16, LS=16-5=11
Activity E: LF=16, LS=16-2=14
Activity D: LF=11, LS=11-6=5
Activity C: LF=11, LS=11-4=7
Activity B: LF=7, LS=7-3=4
Activity A: LF=5, LS=5-5=0
```

### 5.5 Critical Path

**Definition:** The critical path is the longest path through the project network, determining the shortest possible project duration.

**Characteristics:**
- Activities on critical path have ZERO float
- Delay in any critical path activity delays the project
- A project can have multiple critical paths
- Critical path can change during project execution

**Float/Slack Types:**

| Type | Formula | Description |
|------|---------|-------------|
| **Total Float (TF)** | LS - ES or LF - EF | Time activity can be delayed without affecting project end |
| **Free Float (FF)** | min(ES of successors) - EF | Time activity can be delayed without affecting successors |
| **Independent Float (IF)** | max(0, min(ES_succ) - max(LF_pred) - D) | Float that doesn't affect any other activity |

**Critical Path Method (CPM) Steps:**
```
1. Identify all activities and dependencies
2. Draw network diagram
3. Perform forward pass
4. Perform backward pass
5. Calculate float for each activity
6. Identify critical path (float = 0)
7. Use for schedule optimization
```

### 5.6 Gantt Charts

**Definition:** A Gantt chart is a bar chart that illustrates a project schedule, showing activities, durations, and dependencies over time.

```
Gantt Chart Example:
Activity    │ Week1 │ Week2 │ Week3 │ Week4 │ Week5
────────────┼───────┼───────┼───────┼───────┼───────
A. Analysis │ ██████│       │       │       │
B. Design   │       │ ██████│ ████  │       │
C. Coding   │       │       │ ██████│ ██████│
D. Testing  │       │       │       │       │ ██████
```

---

## Unit 6: Risk Management (5 Hrs)

### 6.1 Definition and Concepts

**Risk:** An uncertain event or condition that, if it occurs, has a positive or negative effect on project objectives.

**Risk Management Process:**
```
Risk Management Planning
      │
      ▼
Risk Identification
      │
      ▼
Risk Analysis (Qualitative + Quantitative)
      │
      ▼
Risk Response Planning
      │
      ▼
Risk Monitoring and Control
```

### 6.2 Risk Categories

**IT Project Risk Categories:**

```
PROJECT RISK CATEGORIES
│
├── Technical Risks
│   ├── Technology maturity
│   ├── Complexity
│   ├── Performance issues
│   └── Integration problems
│
├── Management Risks
│   ├── Inadequate planning
│   ├── Poor communication
│   ├── Resource constraints
│   └── Scope creep
│
├── Organizational Risks
│   ├── Organizational change
│   ├── Stakeholder conflicts
│   ├── Budget cuts
│   └── Priority changes
│
├── External Risks
│   ├── Market changes
│   ├── Regulatory changes
│   ├── Supplier failure
│   └── Force majeure
│
└── Personnel Risks
    ├── Staff turnover
    ├── Skill gaps
    ├── Team conflicts
    └── Availability issues
```

### 6.3 Risk Identification Techniques

| Technique | Description | Best For |
|-----------|-------------|----------|
| **Brainstorming** | Team generates ideas | Comprehensive view |
| **Delphi Technique** | Anonymous expert consensus | Reducing bias |
| **SWOT Analysis** | Strengths/Weaknesses/Opportunities/Threats | Strategic risks |
| **Checklists** | Based on historical data | Common risks |
| **Interviewing** | One-on-one with stakeholders | Detailed insights |
| **Root Cause Analysis** | Identify underlying causes | Prevention |
| **Assumptions Analysis** | Challenge project assumptions | Early identification |

### 6.4 Risk Assessment Matrix

| Probability | Impact | Risk Level | | |
|---|---|---|---|---|
| Very Likely (0.9) | High | Extreme | Extreme | High |
| Likely (0.7) | High | High | High | Medium |
| Possible (0.5) | High | Medium | Medium | Low |
| Unlikely (0.3) | Medium | Medium | Low | Low |
| Very Unlikely (0.1) | Low | Low | Low | Low |
| | **Negligible** | **Minor** | **Moderate** | **Major** |

**Risk Score = Probability × Impact**

### 6.5 Risk Response Strategies

| Strategy | Description | Positive Risk (Opportunity) |
|----------|-------------|----------------------------|
| **Avoid** | Eliminate the risk | **Exploit**: Ensure opportunity happens |
| **Transfer** | Shift risk to third party | **Share**: Allocate to third party |
| **Mitigate** | Reduce probability/impact | **Enhance**: Increase probability/impact |
| **Accept** | Acknowledge and monitor | **Accept**: Acknowledge without action |

**Risk Response Examples:**
```
Technical Risk (Server Failure):
- Avoid: Use redundant servers
- Transfer: Purchase insurance, use cloud provider SLA
- Mitigate: Regular backups, monitoring
- Accept: Accept downtime risk, have contingency plan

Schedule Risk (Delay):
- Avoid: Buffer time in schedule
- Transfer: Fixed-price contract with penalties
- Mitigate: Critical path monitoring
- Accept: Communicate delays to stakeholders
```

### 6.6 PERT (Program Evaluation and Review Technique)

**Definition:** PERT is a statistical technique for estimating activity durations using three time estimates.

**Three Time Estimates:**
```
Optimistic (O): Best case - minimum time
Most Likely (M): Normal conditions - most probable time
Pessimistic (P): Worst case - maximum time
```

**PERT Calculations:**

**Expected Duration (TE):**
```
TE = (O + 4M + P) / 6
```

**Standard Deviation (σ):**
```
σ = (P - O) / 6
```

**Variance (σ²):**
```
σ² = ((P - O) / 6)²
```

**PERT Example:**
```
Activity: Develop module
O = 10 days, M = 15 days, P = 26 days

TE = (10 + 4×15 + 26) / 6 = (10 + 60 + 26) / 6 = 96/6 = 16 days
σ = (26 - 10) / 6 = 16/6 = 2.67 days
σ² = 2.67² = 7.11

Project Duration = Sum of TE on critical path
Project Variance = Sum of variances on critical path
Project σ = √(Project Variance)
```

**Probability of Completion:**
```
Z = (Target Date - Expected Date) / Project σ

Using Z-table:
Z = 0 → 50% probability
Z = 1 → 84.1% probability
Z = 2 → 97.7% probability
Z = -1 → 15.9% probability
```

### 6.7 Monte Carlo Simulation

**Definition:** Monte Carlo simulation is a computerized technique that performs risk analysis by running multiple simulations with random variable inputs.

**Process:**
```
1. Identify variables that affect outcomes (duration, cost)
2. Define probability distributions for each variable
3. Run 1000+ simulations, selecting random values
4. Collect results
5. Analyze statistical distribution of outcomes
```

**Example Output:**
```
Project Completion (1000 simulations):

Completion Time   │ Frequency   │ Cumulative %
12 months         │ 50          │ 5%
13 months         │ 150         │ 20%
14 months         │ 300         │ 50%
15 months         │ 250         │ 75%
16 months         │ 150         │ 90%
17 months         │ 70          │ 97%
18 months         │ 30          │ 100%

P50 (50% confidence): 14 months
P80 (80% confidence): 15.5 months
P95 (95% confidence): 17 months
```

---

## Unit 7: Resource Allocation (4 Hrs)

### 7.1 Resource Concepts

**Definition:** Resource allocation is the process of assigning and scheduling resources (people, equipment, materials) to project activities.

**Types of Resources:**
- **Labor:** People with specific skills
- **Equipment:** Machines, servers, tools
- **Materials:** Consumables, components
- **Space:** Office, lab, data center
- **Financial:** Budget allocation

**Resource Characteristics:**
- **Availability:** When resources are free
- **Capacity:** Maximum work a resource can handle
- **Efficiency:** Productivity level
- **Cost:** Rate per time unit

### 7.2 Resource Scheduling

**Resource Scheduling Approaches:**

**1. Resource Loading:**
- Amount of resources required per time period
- Creates resource histogram

```
Resource Histogram (Developers needed):
Week 1 │ ████████████ 12
Week 2 │ ██████████ 10
Week 3 │ ████████████████████ 20 (OVERLOAD)
Week 4 │ ████████████████ 16
Week 5 │ ████████ 8
```

**2. Resource Leveling:**
- Smooth resource demand by adjusting schedule
- Keep resource usage within limits
- May extend project duration

```
Before Leveling:          After Leveling:
Week 1 │ 12               Week 1 │ 12
Week 2 │ 10               Week 2 │ 12
Week 3 │ 20 ← OVERLOAD    Week 3 │ 12
Week 4 │ 16               Week 4 │ 12
Week 5 │ 8                Week 5 │ 12
```

**3. Resource Smoothing:**
- Level resources without changing project end date
- Uses activities with float for adjustment

### 7.3 Resource Allocation Methods

**1. Critical Path Method (for resources):**
- Prioritize critical path activities first
- Schedule non-critical activities using float
- Resource conflicts resolved by delaying non-critical tasks

**2. Heuristic Methods:**
- **Minimum Slack Rule:** Schedule activity with least float first
- **Greatest Resource Demand:** Schedule most resource-intensive first
- **Greatest Resource Cost:** Schedule most expensive first

**3. Optimization Methods:**
- **Linear Programming:** Mathematical optimization
- **Genetic Algorithms:** Evolutionary search for optimal schedule
- **Constraint Programming:** Solve resource constraints

### 7.4 Resource Schedule

**Resource Schedule Format:**
```
Activity │ Resource │ Duration │ Start │ End │ Week1 │ Week2 │ Week3
─────────┼──────────┼──────────┼───────┼─────┼───────┼───────┼───────
Design   │ Sr. Dev  │ 2 weeks  │ Wk1   │ Wk2 │ 100%  │ 100%  │
Code     │ Dev 1    │ 3 weeks  │ Wk2   │ Wk4 │       │ 100%  │ 100%
Code     │ Dev 2    │ 3 weeks  │ Wk2   │ Wk4 │       │ 100%  │ 100%
Test     │ Tester   │ 2 weeks  │ Wk4   │ Wk5 │       │       │
```

**Resource Constraints:**
- **Finite Resources:** Limited number available
- **Skill Requirements:** Specific skills needed
- **Geographic Constraints:** Location of resources
- **Time Constraints:** Availability windows

---

## Unit 8: Monitoring & Control (4 Hrs)

### 8.1 Monitoring Concepts

**Definition:** Project monitoring is the process of collecting, recording, and reporting information about project performance.

**Monitoring vs Controlling:**
- **Monitoring:** Observing and measuring progress
- **Controlling:** Taking corrective action based on monitoring

**Monitoring Areas:**
- Schedule progress
- Cost performance
- Quality metrics
- Risk status
- Team performance
- Stakeholder satisfaction

### 8.2 Earned Value Analysis (EVA)

**Definition:** EVA is a quantitative technique for evaluating project performance by comparing planned work with completed work and actual costs.

**Key EVA Terms:**

| Term | Abbrev | Definition | Formula |
|------|--------|------------|---------|
| **Planned Value** | PV | Budgeted cost of work scheduled | |
| **Earned Value** | EV | Budgeted cost of work performed | |
| **Actual Cost** | AC | Actual cost of work performed | |
| **Budget at Completion** | BAC | Total project budget | |
| **Estimate at Completion** | EAC | Expected total cost | BAC / CPI |

**EVA Variances:**

| Variance | Formula | Interpretation |
|----------|---------|---------------|
| **Schedule Variance (SV)** | EV - PV | Positive = ahead of schedule |
| **Cost Variance (CV)** | EV - AC | Positive = under budget |
| **Schedule Performance Index (SPI)** | EV / PV | >1 = ahead of schedule |
| **Cost Performance Index (CPI)** | EV / AC | >1 = under budget |

**EVA Example:**
```
Project: Build website, budget $100,000, duration 10 months
After 5 months:
PV = $50,000 (planned to complete 50%)
EV = $40,000 (actually completed 40%)
AC = $60,000 (actual cost)

SV = EV - PV = $40,000 - $50,000 = -$10,000 (behind schedule)
CV = EV - AC = $40,000 - $60,000 = -$20,000 (over budget)
SPI = $40,000 / $50,000 = 0.8 (20% behind schedule)
CPI = $40,000 / $60,000 = 0.67 (33% over budget)

EAC = BAC / CPI = $100,000 / 0.67 = $149,254 (projected total cost)
ETC = EAC - AC = $149,254 - $60,000 = $89,254 (remaining cost)
```

**EVA Graph:**
```
Budget ($)
  100K     │                    ╱ BAC
           │                  ╱
   80K     │                ╱
           │              ╱
   60K     │         ───/── AC (Actual)
           │       ╱    │
   40K     │     ╱      │
           │   ╱        │
   20K     │ ╱          │
           ││           │
           ││           │
           │PV          EV
           Time (months)   5
```

### 8.3 Change Control

**Definition:** Change control is the process of managing changes to the project scope, schedule, cost, or quality.

**Change Control Process:**
```
Change Request Submitted
      │
      ▼
Impact Assessment
├── Schedule impact
├── Cost impact
├── Quality impact
├── Risk impact
└── Resource impact
      │
      ▼
Change Control Board (CCB) Review
      │
      ├── Approve → Update baseline documents
      ├── Reject → Notify requester with reasons
      └── Defer → Revisit at later date
```

**Change Control Board (CCB):**
- **Members:** Project Manager, Sponsor, Key Stakeholders
- **Role:** Review and approve/reject change requests
- **Frequency:** As needed or scheduled

**Configuration Management:**
- Identify configuration items
- Control changes to items
- Record and report status
- Audit compliance

### 8.4 Software Configuration Management (SCM)

**Definition:** SCM is the process of identifying and controlling changes to software throughout its lifecycle.

**SCM Activities:**

```
SCM ACTIVITIES
│
├── Configuration Identification
│   ├── Identify items to control
│   ├── Assign unique identifiers
│   └── Define relationships
│
├── Configuration Control
│   ├── Version control
│   ├── Change management
│   └── Baseline management
│
├── Configuration Status Accounting
│   ├── Record status of items
│   ├── Track changes
│   └── Report status
│
└── Configuration Auditing
    ├── Verify conformance
    ├── Validate baselines
    └── Ensure completeness
```

**Version Control Systems:**
- Centralized: SVN, CVS
- Distributed: Git, Mercurial
- Key Features: Branching, merging, tagging, history

**Baselines:**
- **Functional Baseline:** Approved requirements
- **Allocated Baseline:** Approved design specifications
- **Product Baseline:** Completed and tested product

---

## Unit 9: Managing Contracts (3 Hrs)

### 9.1 Contract Types

**Definition:** A contract is a mutually binding agreement between two or more parties for the provision of goods or services.

**Contract Types Spectrum:**

```
          More Risk for Buyer ←──→ More Risk for Seller

Fixed Price     │ Cost Reimbursable   │ Time & Materials
                │                     │
Less Risk       │ More Risk           │ Most Risk
for Seller      │ for Seller          │ for Buyer
```

### 9.2 Fixed Price Contracts (FP)

**Description:** Seller agrees to perform work for a fixed price regardless of actual costs.

**Variants:**
- **Firm Fixed Price (FFP):** Price fixed, seller bears cost risk
- **Fixed Price Incentive Fee (FPIF):** Target cost + incentive for underrun
- **Fixed Price with Economic Price Adjustment (FPEPA):** Adjusts for inflation

**Advantages:**
- Buyer knows exact cost upfront
- Minimal administrative overhead
- Seller motivated to control costs

**Disadvantages:**
- Risk of disputes over scope
- Seller may cut quality corners
- Higher price to cover seller risk
- Difficult to change scope

**Best For:** Well-defined requirements, stable scope

### 9.3 Cost Reimbursable Contracts (CR)

**Description:** Buyer pays seller's actual costs plus a fee.

**Variants:**
- **Cost Plus Fixed Fee (CPFF):** Actual cost + fixed fee
- **Cost Plus Incentive Fee (CPIF):** Actual cost + incentive based on performance
- **Cost Plus Award Fee (CPAF):** Actual cost + award based on subjective criteria

**Advantages:**
- Flexible for changing requirements
- Higher quality likely (less cost pressure)
- Suitable for R&D projects

**Disadvantages:**
- Requires detailed cost tracking
- Less incentive for cost control
- Buyer bears cost risk
- More administrative overhead

**Best For:** Research, uncertain scope, complex projects

### 9.4 Time and Materials Contracts (T&M)

**Description:** Buyer pays fixed hourly rates for labor plus materials cost.

**Advantages:**
- Flexible, fast to set up
- Suitable for small/urgent work
- Simple administration

**Disadvantages:**
- No cost guarantee for buyer
- Seller may inflate hours
- Requires close monitoring

**Best For:** Staff augmentation, maintenance, small projects

### 9.5 Contract Selection Criteria

| Factor | FFP | CR | T&M |
|--------|-----|-----|-----|
| Scope clarity | Required | Not required | Partial |
| Cost certainty | High | Low | None |
| Risk allocation | Seller | Buyer | Buyer |
| Change flexibility | Low | High | High |
| Admin overhead | Low | High | Medium |
| Quality incentive | Low | High | Medium |

---

## Unit 10: Managing People (4 Hrs)

### 10.1 Team Structures

**Organizational Structures:**

```
┌────────────────────────────────────────────────────────┐
│              ORGANIZATIONAL STRUCTURES                   │
├────────────────────────────────────────────────────────┤
│                                                         │
│  Functional              Matrix               Project  │
│  Structure              Structure            Structure │
│                                                         │
│  ┌────────┐            ┌────────┐           ┌────────┐ │
│  │  CEO   │            │  CEO   │           │  CEO   │ │
│  ├────────┤            ├────────┤           ├────────┤ │
│  │Engineering│        │Eng│Mkt│Fin│        │Proj Mgr│  │
│  │ Marketing │        │└──┴──┴──┘│        │  PMO   │  │
│  │ Finance  │        │  Pool of  │        ├────────┤ │
│  └──────────┘        │resources │        │Proj A  │  │
│                      └──────────┘        │Proj B  │  │
│   Weak Matrix: FM controls resources     │Proj C  │  │
│   Balanced: PM/FM share control          └────────┘  │
│   Strong: PM controls resources                       │
│                                                         │
└────────────────────────────────────────────────────────┘
```

**Comparison of Structures:**

| Aspect | Functional | Matrix | Project |
|--------|-----------|--------|---------|
| PM Authority | Minimal | Low to High | Full |
| Resource Utilization | Good | Good | Poor |
| Career Development | Excellent | Good | Limited |
| Communication | Vertical | Vertical + Horizontal | Horizontal |
| Response Time | Slow | Medium | Fast |
| Cost | Low | Medium | High |

### 10.2 Project Team Development (Tuckman Model)

```
Forming
  │ (Team meets, polite, dependent)
  ▼
Storming
  │ (Conflict, disagreement, resistance)
  ▼
Norming
  │ (Agreement, cooperation, norms established)
  ▼
Performing
  │ (High performance, synergy, trust)
  ▼
Adjourning
  (Project ends, team disbands)
```

### 10.3 Motivation Theories

**1. Maslow's Hierarchy of Needs:**
```
        /\
       / Self \
      /Actualiz\
     /  ation   \
    /  Esteem    \
   /  Social      \
  /  Safety        \
 / Physiological    \
/____________________\
```

**2. Herzberg's Two-Factor Theory:**
- **Hygiene Factors:** Salary, work conditions, company policy (prevent dissatisfaction)
- **Motivators:** Achievement, recognition, responsibility (create satisfaction)

**3. McGregor's Theory X and Theory Y:**
- **Theory X:** People are lazy, need control, avoid responsibility
- **Theory Y:** People are self-motivated, seek responsibility, creative

### 10.4 Leadership Styles

| Style | Description | Best When |
|-------|-------------|-----------|
| **Autocratic** | PM makes all decisions | Crisis, inexperienced team |
| **Democratic** | Team participates in decisions | Team is experienced, buy-in needed |
| **Laissez-Faire** | Team manages itself | Highly skilled, self-motivated team |
| **Situational** | Adapt style to situation | Variable team maturity |

**Situational Leadership (Hersey-Blanchard):**
```
Team Maturity → Leadership Style
M1 (Low)      → Telling (high task, low relationship)
M2 (Moderate) → Selling (high task, high relationship)
M3 (Medium)   → Participating (low task, high relationship)
M4 (High)     → Delegating (low task, low relationship)
```

---

## Unit 11: Software Quality (3 Hrs)

### 11.1 Quality Concepts

**Definition:** Software quality is the degree to which a software product meets specified requirements, needs, and expectations.

**Quality vs Grade:**
- **Quality:** Degree of excellence (fitness for use)
- **Grade:** Category of features (e.g., basic vs premium)

**Quality Dimensions (McCall's Model):**
```
Product Operation:
├── Correctness: Does it do what's required?
├── Reliability: Does it perform consistently?
├── Efficiency: Resource usage
├── Integrity: Security
└── Usability: Ease of use

Product Revision:
├── Maintainability: Ease of modification
├── Flexibility: Ease of change
└── Testability: Ease of testing

Product Transition:
├── Portability: Move to other environments
├── Reusability: Use in other applications
└── Interoperability: Work with other systems
```

### 11.2 Quality Metrics

**Categories of Metrics:**

| Category | Metrics |
|----------|---------|
| **Product Metrics** | Defect density, complexity, lines of code, coupling |
| **Process Metrics** | Defect removal efficiency, cycle time, process maturity |
| **Project Metrics** | Schedule variance, cost variance, effort variance |
| **Customer Metrics** | Customer satisfaction, Net Promoter Score (NPS) |

**Defect Metrics:**
```
Defect Density = Total Defects / Size (KLOC or FP)

Defect Removal Efficiency (DRE):
DRE = Defects Found Before Release / Total Defects × 100

Example:
100 defects found during testing
20 defects found after release
Total = 120
DRE = 100/120 × 100 = 83.3%
```

### 11.3 Quality Management

**Quality Management Processes:**
1. **Quality Planning:** Identify quality standards and how to meet them
2. **Quality Assurance (QA):** Process-oriented, prevention
3. **Quality Control (QC):** Product-oriented, inspection/testing

```
QA (Process) ──→ Prevents defects
QC (Product) ──→ Detects defects
```

**Quality Standards:**

| Standard | Focus |
|----------|-------|
| **ISO 9001** | General quality management |
| **ISO 25000 (SQuaRE)** | Software quality requirements and evaluation |
| **IEEE 730** | Software quality assurance plans |
| **CMMI** | Process maturity model |

**Testing Levels:**
```
Unit Testing → Integration Testing → System Testing → Acceptance Testing
  (Developers)   (Integration team)   (QA team)     (Users/Customer)
```

### 11.4 Capability Maturity Model (CMM)

**Definition:** CMM is a framework for assessing and improving software development processes.

**CMM Levels:**

```
Level 5: Optimizing
    └── Continuous process improvement, quantitative feedback
        │
Level 4: Quantitatively Managed
    └── Quantitative goals, statistical process control
        │
Level 3: Defined
    └── Standard processes, documented, organization-wide
        │
Level 2: Managed
    └── Project-level processes, planning, measurement
        │
Level 1: Initial
    └── Ad hoc, chaotic, no formal processes
```

**Key Process Areas (KPAs) by Level:**

| Level | Key Process Areas |
|-------|------------------|
| 2 (Managed) | RM, PP, PMC, SAM, PPQA, CM, MA |
| 3 (Defined) | RD, TS, PI, VER, VAL, OPF, OPD, OT, IPM, RSKM, DAR |
| 4 (Quantitative) | OPP, QPM |
| 5 (Optimizing) | OID, CAR |

**CMMI for Different Disciplines:**
- CMMI-Dev: Development
- CMMI-SVC: Services
- CMMI-ACQ: Acquisition

---

## Important for TU Exams

### Short Answer Questions (2-4 marks)

**Q1. What is a project? Differentiate between software projects and other projects.**

A project is a temporary endeavor to create a unique product or service. Software projects differ from other projects in being intangible, more complex, facing frequent requirement changes, lower visibility, and easier replication. They are more dependent on human skills.

**Q2. Define stakeholders. Explain their categories.**

Stakeholders are individuals or groups affected by a project. Categories: Internal (project team, management, PMO) and External (clients, end-users, suppliers, regulators, investors). They should be managed based on power and interest.

**Q3. What is the Iron Triangle in project management?**

The Iron Triangle represents three competing project constraints: Time, Cost, and Scope. Quality is at the center. Changing one constraint affects the others. Also known as Triple Constraint.

**Q4. Define portfolio, program, and project. Differentiate them.**

Portfolio is a collection of programs/projects at an organizational level (ongoing). Program is a group of related projects (long-term). Project is a single endeavor (temporary). Portfolio focuses on strategic alignment, program on benefits, project on deliverables.

**Q5. What is NPV? How is it used in project evaluation?**

Net Present Value calculates the present value of future cash flows minus initial investment. NPV > 0 indicates a profitable project. Higher NPV is better. NPV = Σ CFt/(1+r)^t - Initial Investment.

**Q6. What is the payback period?**

Payback period is the time required to recover the initial investment from project returns. Shorter payback periods are preferred as they indicate lower risk and faster return.

**Q7. Differentiate between COCOMO and Function Points.**

COCOMO is a parametric estimation model based on project size (KLOC) and cost drivers. Function Points measure software size based on functionality provided (inputs, outputs, files, queries), independent of technology.

**Q8. What is the critical path? Why is it important?**

The critical path is the longest path through the project network, determining minimum project duration. Activities on it have zero float. It is important because any delay in critical activities delays the entire project.

**Q9. Define total float, free float, and independent float.**

Total Float = Late Start - Early Start (delay without affecting project end). Free Float = min(ES of successors) - EF (delay without affecting successors). Independent Float = max(0, min(ES_succ) - max(LF_pred) - Duration).

**Q10. What is PERT? Explain three time estimates.**

PERT (Program Evaluation and Review Technique) uses three time estimates: Optimistic (best case), Most Likely (normal), Pessimistic (worst case). Expected duration = (O + 4M + P)/6.

**Q11. Define risk and explain risk response strategies.**

Risk is an uncertain event that may affect project objectives. Response strategies: Avoid (eliminate), Transfer (shift to third party), Mitigate (reduce probability/impact), Accept (acknowledge and monitor).

**Q12. What is Earned Value Analysis? Explain SPI and CPI.**

EVA compares planned value, earned value, and actual cost to measure project performance. SPI = EV/PV (>1 = ahead of schedule). CPI = EV/AC (>1 = under budget). Both are efficiency indicators.

**Q13. Differentiate between fixed price and cost reimbursable contracts.**

Fixed Price: Price fixed upfront, seller bears cost risk, well-defined scope needed. Cost Reimbursable: Buyer pays actual costs plus fee, buyer bears cost risk, flexible for changing requirements.

**Q14. Explain the Tuckman team development model.**

Forming (meeting, polite) → Storming (conflict) → Norming (cooperation) → Performing (high synergy) → Adjourning (disband). Teams progress through these stages to become effective.

**Q15. What is CMM? List the maturity levels.**

CMM (Capability Maturity Model) is a framework for process improvement. Levels: 1-Initial (chaotic), 2-Managed (project-level processes), 3-Defined (organization-wide standard), 4-Quantitatively Managed (metrics-driven), 5-Optimizing (continuous improvement).

### Long Answer Questions (8-15 marks)

**Q16. Explain COCOMO II model in detail with an example of effort and schedule estimation.**

COCOMO II (Constructive Cost Model II) has three models: Application Composition, Early Design, and Post-Architecture.

**Post-Architecture Formula:**
```
Effort (PM) = A × Size^E × Π EMᵢ
Schedule (TDEV) = 3.67 × PM^(0.28 + 0.2×(E-0.91))
```

Where A = 2.94, E = 0.91 + 0.01×Σ(SFᵢ). SF includes 5 scale factors (PREC, FLEX, RESL, TEAM, PMAT). There are 17 effort multipliers (EM) covering Product, Platform, Personnel, and Project categories.

**Example:**
```
KSLOC = 40 (40,000 lines of Java)
SF all nominal: PREC=3, FLEX=3, RESL=3, TEAM=3, PMAT=3
E = 0.91 + 0.01×15 = 1.06

Effort Multipliers:
- RELY (required reliability): Nominal = 1.00
- CPLX (product complexity): High = 1.17
- TIME (execution time): Nominal = 1.00
- ACAP (analyst capability): High = 0.85
- PCAP (programmer capability): High = 0.88
- Others all nominal = 1.00

ΠEM = 1.00 × 1.17 × 1.00 × 0.85 × 0.88 = 0.875

Effort = 2.94 × 40^1.06 × 0.875
log(40^1.06) = 1.06 × log(40) = 1.06 × 1.602 = 1.698
40^1.06 = 10^1.698 = 49.9

Effort = 2.94 × 49.9 × 0.875 = 128.4 Person-Months

Schedule = 3.67 × 128.4^(0.28 + 0.2×0.15)
= 3.67 × 128.4^(0.31)
= 3.67 × 4.48 = 16.4 months

Staff = 128.4 / 16.4 = 7.8 ≈ 8 people
```

**Q17. Explain Function Point Analysis with a detailed example.**

Function Points measure software size based on user-visible functionality.

**Components:** EI (External Inputs - 3/4/6 points), EO (External Outputs - 4/5/7), EQ (External Inquiries - 3/4/6), ILF (Internal Logical Files - 7/10/15), EIF (External Interface Files - 5/7/10).

**14 General System Characteristics** rated 0-5 determine Value Adjustment Factor (VAF = 0.65 + 0.01 × ΣGSC).

**Example:**
```
Component      │ Count │ Complexity │ Weight │ Points
External Inputs│   4   │  Avg(2), H(1), L(1) │ 2×4+1×6+1×3=17
External Outpts│   3   │  Avg(1), H(1), L(1) │ 1×5+1×7+1×4=16
External Inqry │   2   │  Avg(1), L(1)       │ 1×4+1×3=7
Int Logical Fl │   3   │  H(1), Avg(2)       │ 1×15+2×10=35
Ext Interface  │   1   │  Avg(1)             │ 1×7=7

UFP = 17+16+7+35+7 = 82

GSC sum = 40
VAF = 0.65 + 0.01×40 = 1.05
AFP = 82 × 1.05 = 86.1 function points

If implemented in Java (50 SLOC/FP):
Estimated LOC = 86.1 × 50 = 4,305 lines
```

**Q18. Explain the Critical Path Method (CPM) with forward pass, backward pass, and float calculation.**

**Project Activities:**
```
Activity │ Predecessor │ Duration (days)
A        │ -           │ 5
B        │ -           │ 3
C        │ B           │ 4
D        │ A           │ 6
E        │ D           │ 2
F        │ C, D        │ 5
G        │ E, F        │ 3
```

**Forward Pass:**
```
A: ES=0, EF=5
B: ES=0, EF=3
C: ES=3, EF=7
D: ES=5, EF=11
E: ES=11, EF=13
F: ES=max(7,11)=11, EF=16
G: ES=max(13,16)=16, EF=19
Project Duration = 19 days
```

**Backward Pass:**
```
G: LF=19, LS=16
F: LF=16, LS=11
E: LF=16, LS=14
D: LF=11, LS=5
C: LF=11, LS=7
B: LF=7, LS=4
A: LF=5, LS=0
```

**Float Calculation:**
```
A: TF=0, FF=0 (CRITICAL)
B: TF=4, FF=0 (B→C→F, B's ES=0, C's ES=3, F's ES=11)
C: TF=4, FF=4 (min(ES_F)=11, EF_C=7, FF=4)
D: TF=0, FF=0 (CRITICAL)
E: TF=3, FF=3
F: TF=0, FF=0 (CRITICAL)
G: TF=0, FF=0 (CRITICAL)
```

**Critical Path:** A → D → F → G (19 days)

**Q19. Explain Earned Value Analysis with formulas, example, and interpretation of variances.**

EVA compares three values:
- PV (Planned Value): Budgeted cost of work scheduled
- EV (Earned Value): Budgeted cost of work performed
- AC (Actual Cost): Actual cost of work performed

**Variances and Indices:**
```
SV = EV - PV (Schedule Variance)
CV = EV - AC (Cost Variance)
SPI = EV / PV (Schedule Performance Index)
CPI = EV / AC (Cost Performance Index)
EAC = BAC / CPI (Estimate at Completion)
ETC = EAC - AC (Estimate to Complete)
VAC = BAC - EAC (Variance at Completion)
```

**Interpretation:**
```
SPI = 1.0: On schedule      CPI = 1.0: On budget
SPI > 1.0: Ahead of schedule  CPI > 1.0: Under budget
SPI < 1.0: Behind schedule    CPI < 1.0: Over budget

SV > 0: Ahead of schedule    CV > 0: Under budget
SV < 0: Behind schedule      CV < 0: Over budget
```

**Example:**
```
BAC = $200,000 (10-month project)
At month 4:
PV = $80,000 (planned 40% complete)
EV = $60,000 (actual 30% complete)
AC = $90,000 (spent $90,000)

SV = $60,000 - $80,000 = -$20,000 (behind schedule)
CV = $60,000 - $90,000 = -$30,000 (over budget)
SPI = 0.75 (25% behind schedule)
CPI = 0.67 (33% over budget)
EAC = $200,000 / 0.67 = $298,507
ETC = $298,507 - $90,000 = $208,507
VAC = $200,000 - $298,507 = -$98,507 (projected overrun)
```

**Q20. Explain Monte Carlo Simulation for risk analysis. How is it used in project management?**

Monte Carlo Simulation is a computerized technique that runs multiple simulations to model the probability of different outcomes.

**Steps:**
1. Identify activities with uncertain durations/costs
2. Define probability distributions (triangular, beta, normal) for each
3. Use software to run 1,000-10,000 iterations
4. Each iteration randomly samples from distributions
5. Calculate project duration/cost for each iteration
6. Analyze statistical distribution of results

**Example Output:**
```
Project Cost Distribution:
Confidence │ Cost
P10        │ $95,000 (10% chance of being ≤ this)
P50        │ $110,000 (50% chance - median)
P90        │ $130,000 (90% chance)
P95        │ $140,000 (95% chance)
```

**Uses:**
- Determine realistic cost/schedule contingencies
- Identify critical risks through sensitivity analysis
- Communicate uncertainty to stakeholders objectively
- Support go/no-go decisions
- Optimize resource allocation

**Q21. Compare and contrast Agile (Scrum/XP) with Traditional (Waterfall) project management.**

**Traditional (Waterfall):**
- Sequential phases: Requirements → Design → Implement → Test → Deploy
- Extensive upfront planning and documentation
- Fixed scope, variable time/cost
- Changes difficult and costly
- Customer sees product at end
- Best for stable, well-understood requirements

**Agile (Scrum/XP):**
- Iterative/incremental development in sprints
- Minimal planning, adaptive
- Fixed time/cost, variable scope
- Welcomes changes, low change cost
- Customer involved throughout
- Best for uncertain, evolving requirements

**Comparison:**

| Aspect | Waterfall | Agile |
|--------|-----------|-------|
| Requirements | Fixed upfront | Emergent through iteration |
| Planning | Detailed upfront | Just-in-time |
| Delivery | Single release at end | Frequent (2-4 week) releases |
| Customer Involvement | At milestones | Continuous |
| Documentation | Comprehensive | Minimal, just enough |
| Risk | High (late discovery) | Lower (early feedback) |
| Team | Roles defined | Self-organizing |
| Change | Expensive | Intentional |
| Testing | At the end | Continuous (TDD/CI) |

When to use Waterfall: Safety-critical systems, fixed-price contracts, clear requirements
When to use Agile: Innovative products, changing markets, time-to-market critical

---

## Numerical Problems

### Problem 1: NPV Calculation

**Problem:** Project cost $150,000, expected cash flows: Year 1=$40,000, Year 2=$50,000, Year 3=$60,000, Year 4=$40,000. Discount rate = 12%. Calculate NPV and decide if project should be accepted.

**Solution:**
```
NPV = -150,000 + 40,000/(1.12)^1 + 50,000/(1.12)^2 + 60,000/(1.12)^3 + 40,000/(1.12)^4
NPV = -150,000 + 35,714 + 39,859 + 42,707 + 25,421
NPV = -150,000 + 143,701
NPV = -$6,299

Since NPV < 0, the project should be REJECTED.
```

### Problem 2: COCOMO II Estimation

**Problem:** Estimate effort and duration for a project with 30 KSLOC, scale factors all nominal (E=1.06), effort multipliers all nominal except CPLX=1.17 and PCAP=0.86.

**Solution:**
```
E = 1.06 (given)
ΠEM = 1.17 × 0.86 = 1.0062

Effort = 2.94 × 30^1.06 × 1.0062
30^1.06 = 10^(1.06 × log(30)) = 10^(1.06 × 1.477) = 10^1.566 = 36.8
Effort = 2.94 × 36.8 × 1.0062 = 108.8 PM

TDEV = 3.67 × 108.8^(0.28 + 0.2×0.15)
= 3.67 × 108.8^0.31
= 3.67 × 4.26 = 15.6 months

Staff = 109/15.6 ≈ 7 people
```

### Problem 3: Function Points

**Problem:** Calculate Function Points for a system with: 5 EI (3 low, 2 avg), 4 EO (1 low, 2 avg, 1 high), 3 EQ (2 low, 1 avg), 2 ILF (1 avg, 1 high), 1 EIF (1 low). GSC sum = 45.

**Solution:**
```
UFP Calculation:
EI: 3×3 + 2×4 = 9 + 8 = 17
EO: 1×4 + 2×5 + 1×7 = 4 + 10 + 7 = 21
EQ: 2×3 + 1×4 = 6 + 4 = 10
ILF: 1×10 + 1×15 = 25
EIF: 1×5 = 5

UFP = 17 + 21 + 10 + 25 + 5 = 78
VAF = 0.65 + 0.01 × 45 = 1.10
AFP = 78 × 1.10 = 85.8 FP

If Java (50 SLOC/FP): 85.8 × 50 = 4,290 LOC
```

### Problem 4: PERT Estimation

**Problem:** An activity has optimistic=5, most likely=8, pessimistic=15 days. Calculate expected duration, variance, and probability of completion within 10 days.

**Solution:**
```
TE = (5 + 4×8 + 15)/6 = (5 + 32 + 15)/6 = 52/6 = 8.67 days
σ = (15 - 5)/6 = 10/6 = 1.67 days
σ² = 2.78

Z = (10 - 8.67)/1.67 = 1.33/1.67 = 0.80
Z = 0.80 → Probability ≈ 78.8%
```

### Problem 5: EVA

**Problem:** BAC=$500,000, project 50% complete by schedule. Actual: 45% work complete, cost incurred=$280,000. Calculate PV, EV, AC, SV, CV, SPI, CPI, EAC.

**Solution:**
```
PV = 50% × $500,000 = $250,000
EV = 45% × $500,000 = $225,000
AC = $280,000

SV = 225,000 - 250,000 = -$25,000 (behind)
CV = 225,000 - 280,000 = -$55,000 (over)
SPI = 225,000/250,000 = 0.9 (10% behind)
CPI = 225,000/280,000 = 0.804 (20% over)
EAC = 500,000/0.804 = $621,890
VAC = 500,000 - 621,890 = -$121,890
```

---

## References

1. Schwalbe, K. (2018). *Information Technology Project Management*. Cengage Learning.
2. Sommerville, I. (2016). *Software Engineering*. Pearson.
3. PMI (2021). *A Guide to the Project Management Body of Knowledge (PMBOK Guide)*. PMI.
4. Boehm, B. (2000). *Software Cost Estimation with COCOMO II*. Prentice Hall.
5. Pressman, R. (2014). *Software Engineering: A Practitioner's Approach*. McGraw-Hill.
6. Cockburn, A. (2006). *Agile Software Development*. Addison-Wesley.
7. Beck, K. (2000). *Extreme Programming Explained*. Addison-Wesley.
8. Schwaber, K. & Sutherland, J. (2020). *The Scrum Guide*. Scrum.org.
9. Kerzner, H. (2017). *Project Management: A Systems Approach to Planning, Scheduling, and Controlling*. Wiley.
10. CMMI Institute. *CMMI for Development*. https://cmmiinstitute.com/
11. Standish Group. *CHAOS Report*. https://standishgroup.com/

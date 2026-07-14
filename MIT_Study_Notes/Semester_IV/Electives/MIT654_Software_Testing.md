# MIT654 - Software Testing

## Course Overview
Software Testing covers the principles, techniques, and tools used to verify and validate software systems. It includes test design, automation, management, and quality assurance practices across the software development lifecycle.

## Course Objectives
- Understand testing fundamentals and the software testing lifecycle
- Learn white-box and black-box testing techniques
- Apply test design methods for effective coverage
- Implement test automation frameworks
- Manage test processes and defect tracking
- Understand performance, security, and acceptance testing

---

## Topic 1: Testing Fundamentals

### Definitions
- **Testing**: Process of executing programs to find errors
- **Verification**: Are we building the product right? (static)
- **Validation**: Are we building the right product? (dynamic)
- **Error**: Developer mistake in code
- **Fault (Bug)**: Manifestation of error in software
- **Failure**: Observable incorrect behavior at runtime

### Testing Principles (Myers)
1. Testing shows presence of defects, not their absence
2. Exhaustive testing is impossible
3. Early testing saves time and cost
4. Defects cluster together (Pareto: 80% defects in 20% modules)
5. Pesticide paradox: Same tests become ineffective over time
6. Testing is context-dependent
7. Absence-of-errors fallacy: Error-free ≠ useful system

### Software Testing Lifecycle (STLC)

| Phase | Activity | Deliverables |
|-------|----------|-------------|
| 1. Requirement Analysis | Understand requirements, identify testable items | RTM (Requirements Traceability Matrix) |
| 2. Test Planning | Strategy, scope, resources, schedule | Test Plan |
| 3. Test Case Design | Create test cases and scenarios | Test Cases |
| 4. Test Environment Setup | Prepare hardware, software, data | Environment Ready |
| 5. Test Execution | Run tests, log results | Execution Reports |
| 6. Defect Reporting | Report and track bugs | Defect Reports |
| 7. Test Closure | Summarize, retrospect | Test Summary Report |

### Levels of Testing

**Unit Testing**
- Test individual components/functions
- Usually automated, done by developers
- Tools: JUnit, NUnit, PyTest, Jest

**Integration Testing**
- Test interactions between components
- Approaches: Big Bang, Top-down, Bottom-up, Sandwich
- Focus: Interface contracts, data flow

**System Testing**
- Test complete system against requirements
- Functional and non-functional testing
- End-to-end scenarios

**Acceptance Testing**
- User validates the system meets needs
- Alpha (controlled), Beta (real environment)
- UAT (User Acceptance Testing)

### V-Model (Verification & Validation)
- Left side: Verification phases (Requirements → Design → Code)
- Right side: Validation phases (Unit → Integration → System → Acceptance)
- Each verification phase maps to a validation level

---

## Topic 2: Black-Box Testing Techniques

### Equivalence Partitioning (EP)
- Divide input domain into equivalence classes
- Test one value from each class
- Assumes same behavior for all values in class
- Valid (within range) and Invalid (outside range) partitions

**Example**: Age field (0-120)
- Valid: {0 ≤ age ≤ 120} → test age = 25
- Invalid: {age < 0}, {age > 120} → test age = -5, age = 150

### Boundary Value Analysis (BVA)
- Test boundaries of equivalence partitions
- Defects commonly occur at boundaries
- Values: min, min-1, min+1, max, max-1, max+1

**Example**: Quantity (1-100)
- Test: 0, 1, 2, 99, 100, 101

### Decision Table Testing
- For complex business logic with multiple conditions
- Tabular representation of conditions and actions
- Steps:
  1. Identify conditions (C1, C2, C3)
  2. Identify actions (A1, A2)
  3. Create all condition combinations
  4. Determine expected actions

### State Transition Testing
- For systems with defined states
- States, transitions, events, actions
- Coverage: All-states, all-transitions, all-event-pairs

**Example**: Login system
- States: LoggedOut, LoggedIn, Locked
- Events: Login success, Login fail, Logout

### Use Case Testing
- Test based on user interaction scenarios
- Covers end-to-end workflows
- Derives test cases from use case descriptions

### Orthogonal Array Testing
- Combinatorial testing to reduce test cases
- Pairwise/All-pairs testing: Test all pairs of variables
- Tools: PICT (Microsoft), allpairs

---

## Topic 3: White-Box Testing Techniques

### Statement Coverage
- Every statement executed at least once
- Weakest coverage criterion
- May miss branch conditions

### Branch/Decision Coverage
- Every decision (if, while, case) evaluated true/false
- Stronger than statement coverage
- Still may miss compound condition issues

### Condition Coverage
- Every condition in decision takes all outcomes
- For compound condition (A && B): A=true, A=false, B=true, B=false

### Modified Condition/Decision Coverage (MC/DC)
- Required for safety-critical systems (DO-178C)
- Each condition independently affects decision outcome
- Every condition shown to independently change decision

### Path Coverage
- Execute all possible paths through code
- Strongest metric but exponential paths
- Often impossible for loops (use loop testing)

### Loop Testing
- **Simple loops**: n=0, n=1, n=2, n=m, n=m-1, n=m+1
- **Nested loops**: Test innermost first, then outer
- **Concatenated loops**: Independent vs. dependent

### Basis Path Testing (McCabe)
- **Cyclomatic Complexity** = E - N + 2P
  - E = edges, N = nodes, P = connected components
  - Also = number of decision points + 1
  - Provides upper bound on number of independent paths
- Derive basis paths; test each path

### Data Flow Testing
- Track definition and usage of variables
- **def-use pairs**: Where variable defined → where it's used
- Coverage: All-defs, all-uses, all-du-paths

---

## Topic 4: Test Automation

### Why Automate?
- Regression testing efficiency
- Faster feedback (CI/CD pipelines)
- Reduces human error in repetitive tasks
- Runs 24/7 without supervision
- Consistent test execution

### Automation Pyramid (Cohn's Test Pyramid)
1. **Unit Tests** (Base) - Fast, many, isolated
2. **Integration Tests** - Fewer, test component interaction
3. **UI / E2E Tests** (Top) - Slow, few, simulate real user

### Automation Frameworks

| Framework | Description | Tools |
|-----------|-------------|-------|
| **Data-Driven** | Tests driven by external data (CSV, Excel) | TestNG, JUnit |
| **Keyword-Driven** | Actions defined as keywords | Robot Framework, Katalon |
| **Hybrid** | Combines data-driven + keyword-driven | Selenium + TestNG |
| **BDD (Behavior-Driven)** | Tests in natural language (Gherkin) | Cucumber, SpecFlow |
| **Page Object Model (POM)** | UI pages as objects | Selenium, Cypress |

### Popular Automation Tools

**Web Testing**
- **Selenium WebDriver** - Browser automation (Java, Python, C#)
- **Cypress** - Modern JS-based E2E testing
- **Playwright** - Multi-browser automation by Microsoft
- **Puppeteer** - Chrome/Chromium only

**API Testing**
- **Postman** - Manual and automated API testing
- **REST Assured** - Java library for REST API testing
- **SoapUI** - SOAP and REST testing
- **JMeter** - Performance + API testing

**Mobile Testing**
- **Appium** - Cross-platform mobile automation
- **Espresso** - Android UI testing (Google)
- **XCUITest** - iOS UI testing (Apple)

**Load Testing**
- **JMeter** - Apache, extensible, GUI-based
- **Gatling** - Scala-based, high performance
- **k6** - Modern, developer-centric, JavaScript
- **Locust** - Python-based, distributed

### CI/CD Integration
- Jenkins, GitHub Actions, GitLab CI, Azure DevOps
- Tests run automatically on commits
- Pipeline includes: compile → unit → integration → deploy
- Quality gates (coverage %, test pass %)

---

## Topic 5: Test Management and Defect Tracking

### Test Plan Components (IEEE 829)
1. Test Plan Identifier
2. Introduction (objectives, scope)
3. Test Items (what to test)
4. Features to be Tested / Not Tested
5. Approach (strategies, techniques)
6. Pass/Fail Criteria
7. Suspension and Resumption Criteria
8. Test Deliverables
9. Environmental Needs
10. Schedule and Estimation
11. Staffing and Training
12. Risks and Contingencies

### Test Estimation Techniques
- **Function Point Analysis** - Measure software size
- **Use Case Points** - Based on actors and use cases
- **Delphi Technique** - Expert consensus
- **Three-Point Estimation** - Optimistic + Pessimistic + Most Likely
- **Work Breakdown Structure (WBS)** - Decompose testing tasks

### Defect Lifecycle
1. **New** - Defect identified and logged
2. **Assigned** - Developer assigned
3. **Open** - Developer working on fix
4. **Fixed** - Code change committed
5. **Retest** - QA retests the defect
6. **Verified** - Fix confirmed
7. **Closed** - Defect resolved

**Rejected / Deferred / Duplicate** - Alternative end states

### Defect Severity vs. Priority

| | **High Priority** | **Low Priority** |
|---|---|---|
| **High Severity** | Critical - fix immediately | Significant but can wait |
| **Low Severity** | Cosmetic but urgent (CEO's name wrong) | Trivial bug, low urgency |

- **Severity**: Technical impact on system
  - Critical, Major, Minor, Trivial
- **Priority**: Business urgency to fix
  - P1-Critical, P2-High, P3-Medium, P4-Low

### Test Metrics

**Quantitative**
- Total test cases / executed / passed / failed
- Defect density (defects per KLOC)
- Test coverage (% requirements/statements/branches)
- Test execution time
- Automation coverage %

**Qualitative**
- Test team productivity
- Defect leakage (bugs found in production)
- Customer satisfaction score

### Defect Tracking Tools
- **JIRA** - Most popular, agile project management
- **Bugzilla** - Open-source defect tracker
- **MantisBT** - Lightweight, PHP-based
- **Azure DevOps** - Microsoft ALM
- **GitHub Issues** - Integrated with GitHub repos

---

## Topic 6: Specialized Testing and Emerging Trends

### Performance Testing

**Types**
- **Load Testing** - Normal expected load
- **Stress Testing** - Beyond normal, breaking point
- **Endurance Testing** - Long duration, memory leaks
- **Spike Testing** - Sudden increase in load
- **Volume Testing** - Large data volumes

**Key Metrics**
- Response time (avg, p50, p95, p99)
- Throughput (requests/sec)
- Error rate
- Resource utilization (CPU, memory, I/O)

### Security Testing

**Types**
- **SAST (Static Application Security Testing)** - Source code scanning
  - Tools: SonarQube, Fortify, Checkmarx
- **DAST (Dynamic Application Security Testing)** - Runtime scanning
  - Tools: OWASP ZAP, Burp Suite, Acunetix
- **Penetration Testing** - Active exploitation
- **Vulnerability Scanning** - Automated checks for known vulnerabilities

**OWASP Top 10 (2021)**
1. Broken Access Control
2. Cryptographic Failures
3. Injection (SQL, NoSQL, OS)
4. Insecure Design
5. Security Misconfiguration
6. Vulnerable Components
7. Auth Failures
8. Data Integrity Failures
9. Logging/Monitoring Failures
10. SSRF

### Mobile Testing
- Device fragmentation (OS versions, screen sizes)
- Network conditions (WiFi, 4G, 5G, offline)
- Interruptions (calls, SMS, notifications)
- Gesture testing (tap, swipe, pinch, long-press)
- Battery consumption testing

### AI in Testing
- **Test Generation** - AI generates test cases from requirements
- **Visual Testing** - AI compares screenshots (Applitools)
- **Self-Healing Tests** - Tests auto-fix when UI changes
- **Predictive Analytics** - Identify high-risk areas for testing
- **Test Optimization** - Reduce redundant tests

### DevOps and Testing
- **Shift Left** - Test earlier in SDLC
- **Shift Right** - Test in production (canary, A/B)
- **Chaos Engineering** - Intentionally break system to test resilience
- **Feature Toggles** - Test in production safely

### Testing Standards
- **ISO/IEC 25010** - System and software quality model
- **ISO/IEC 29119** - Software testing standards
- **TMMi** - Test Maturity Model integration

---

## Important Exam Questions

1. Explain the difference between verification and validation with examples.
2. Compare black-box and white-box testing techniques.
3. What is equivalence partitioning? Explain with an example.
4. How does boundary value analysis differ from equivalence partitioning? When would you use both?
5. Explain McCabe's cyclomatic complexity and basis path testing.
6. Compare statement, branch, and path coverage. Which is strongest and why?
7. Describe the V-model of software testing.
8. What is the test automation pyramid? Explain each level.
9. Explain the Page Object Model (POM) design pattern in test automation.
10. Describe the defect lifecycle with a diagram.
11. What is the difference between severity and priority? Provide examples.
12. Explain MC/DC coverage. Why is it important for safety-critical systems?
13. Compare functional and non-functional testing with examples.
14. Describe performance testing types: load, stress, endurance, spike.
15. What is the OWASP Top 10? Explain the top three vulnerabilities.
16. How does AI impact software testing? Discuss self-healing tests.
17. Explain state transition testing with an example.
18. What are the key components of a test plan (IEEE 829)?
19. Compare Selenium, Cypress, and Playwright for web automation.
20. Discuss the role of testing in CI/CD pipelines.

---

## Key Definitions

| Term | Definition |
|------|------------|
| **Test Case** | Set of inputs, execution conditions, and expected results |
| **Test Suite** | Collection of test cases for a component/system |
| **Test Harness** | Framework of stubs and drivers to execute tests |
| **Stub** | Dummy component called by module under test |
| **Driver** | Dummy component that calls module under test |
| **Coverage** | % of code/requirements exercised by tests |
| **Defect** | Flaw in software that can cause failure |
| **RTM** | Requirements Traceability Matrix |
| **SUT** | System Under Test |

---

## References

1. Myers, G. (2011). *The Art of Software Testing*. 3rd Ed., Wiley.
2. Pressman, R. (2014). *Software Engineering: A Practitioner's Approach*. 8th Ed., McGraw Hill.
3. Sommerville, I. (2015). *Software Engineering*. 10th Ed., Pearson.
4. Copeland, L. (2004). *A Practitioner's Guide to Software Test Design*. Artech House.
5. Fewster, M. & Graham, D. (1999). *Software Test Automation*. Addison-Wesley.
6. Crispin, L. & Gregory, J. (2014). *More Agile Testing*. Addison-Wesley.
7. OWASP Foundation. *OWASP Top 10 - 2021*.
8. ISO/IEC 29119 - Software Testing Standards.
9. Beck, K. (2002). *Test Driven Development: By Example*. Addison-Wesley.
10. Cohn, M. (2009). *Succeeding with Agile*. Addison-Wesley.

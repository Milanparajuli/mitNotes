# MIT652 - Thesis/Project

## Course Overview

| Detail | Information |
|--------|-------------|
| **Course Code** | MIT652 |
| **Credit Hours** | 8 |
| **Prerequisite** | MIT604 (Term Paper) |
| **Course Type** | Core (Capstone) |
| **Evaluation** | Internal: 60% + External: Defense: 40% |

The thesis/project is the capstone of the MIT program. Students conduct original research or implement a significant IT project demonstrating mastery of their specialization. This 8-credit course spans the entire semester.

---

## Unit 1: Thesis vs. Project

### 1.1 Types of Capstone Work

```mermaid
graph TD
    subgraph "Capstone Options"
        A[Thesis - Research Focused]
        B[Project - Implementation Focused]
        C[Case Study - Analysis Focused]
    end
```

| Aspect | Thesis | Project | Case Study |
|--------|--------|---------|------------|
| **Primary Goal** | Contribute new knowledge | Build a working system | Deep analysis |
| **Output** | Research paper | Working prototype + report | Analysis report |
| **Methodology** | Scientific research | SDLC/Agile | Case analysis |
| **Contribution** | Theoretical/empirical | Practical artifact | Insights/recommendations |
| **Length** | 60-100 pages | 40-60 pages | 30-50 pages |
| **Evaluation** | Novelty + rigor | Functionality + documentation | Depth + insight |

### 1.2 Choosing Your Approach

**Choose Thesis if:**
- You want to pursue PhD/research career
- You enjoy deep literature analysis
- You want to contribute theoretical knowledge
- Your topic requires empirical data collection

**Choose Project if:**
- You prefer building practical solutions
- You want a portfolio artifact
- Your topic involves system development
- You enjoy hands-on implementation

---

## Unit 2: Research Methodology for Thesis

### 2.1 Types of Research

| Type | Description | Example |
|------|-------------|---------|
| **Experimental** | Controlled variable manipulation | Algorithm performance comparison |
| **Survey** | Large-scale data collection | Technology adoption study |
| **Case Study** | In-depth single context | Organization digital transformation |
| **Design Science** | Create and evaluate artifact | New framework development |
| **Action Research** | Solve problem while researching | Process improvement study |
| **Grounded Theory** | Theory from data | User behavior patterns |

### 2.2 Design Science Research

```mermaid
graph TD
    A[Problem Identification] --> B[Define Solution Objectives]
    B --> C[Design & Development]
    C --> D[Demonstration]
    D --> E[Evaluation]
    E --> F[Communication]
    F -.-> A
```

**Design Science Outputs:**
- **Construct:** Vocabulary and concepts
- **Model:** Representations of relationships
- **Method:** Processes and algorithms
- **Instantiation:** Working implementation
- **Design Theory:** Principles for design

### 2.3 Quantitative vs. Qualitative Methods

| Aspect | Quantitative | Qualitative |
|--------|--------------|-------------|
| **Data** | Numbers, statistics | Words, observations |
| **Sample** | Large, random | Small, purposeful |
| **Analysis** | Statistical tests | Thematic coding |
| **Generalizability** | High | Limited (transferability) |
| **Tools** | SPSS, R, Python | NVivo, ATLAS.ti |
| **Strength** | Precision, replicability | Depth, context |

### 2.4 Mixed Methods

**Sequential Explanatory:** QUANT → qual
**Sequential Exploratory:** QUAL → quant
**Concurrent Triangulation:** QUANT + QUAL simultaneously
**Concurrent Embedded:** One primary, one secondary

---

## Unit 3: Proposal Writing

### 3.1 Proposal Structure

```mermaid
graph TD
    A[Title Page] --> B[Introduction]
    B --> C[Problem Statement]
    C --> D[Research Questions]
    D --> E[Literature Review]
    E --> F[Methodology]
    F --> G[Timeline & Budget]
    G --> H[References]
```

### 3.2 Proposal Components

| Section | Content | Length |
|---------|---------|--------|
| **Title** | Concise, descriptive | 12-18 words |
| **Introduction** | Background, context, motivation | 2-3 pages |
| **Problem Statement** | Gap, significance | 1 page |
| **Research Questions** | 2-5 specific questions | 0.5 page |
| **Objectives** | SMART goals | 0.5 page |
| **Literature Review** | Key theories, prior work | 5-8 pages |
| **Methodology** | Design, methods, analysis | 3-5 pages |
| **Timeline** | Gantt chart | 1 page |
| **References** | Bibliography | 2-3 pages |

### 3.3 Writing Research Questions

**Characteristics:**
- **Focused:** Specific, not broad
- **Researchable:** Can be investigated with available resources
- **Feasible:** Within time and scope constraints
- **Original:** Adds to existing knowledge
- **Relevant:** Important to the field
- **Clear:** Understandable to readers

**Frameworks:**

| Type | Structure | Example |
|------|-----------|---------|
| **Descriptive** | What is...? | "What are the factors affecting AI adoption in Nepali banks?" |
| **Comparative** | How does X differ from Y? | "How does agile compare to waterfall for government IT projects?" |
| **Relational** | What is relationship between X and Y? | "What is the relationship between digital literacy and e-governance satisfaction?" |
| **Causal** | Does X affect Y? | "Does cloud migration affect IT operational costs?" |

### 3.4 Literature Review Approaches

- **Narrative:** Broad overview
- **Systematic:** Rigorous, replicable search
- **Meta-analysis:** Statistical synthesis
- **Scoping:** Map key concepts
- **Critical:** Evaluative and analytical

---

## Unit 4: Project Development Methodology

### 4.1 SDLC Models

```mermaid
graph TD
    subgraph "Waterfall"
        A1[Requirements] --> A2[Design]
        A2 --> A3[Implementation]
        A3 --> A4[Testing]
        A4 --> A5[Deployment]
    end
    subgraph "Agile"
        B1[Sprint 1] --> B2[Sprint 2]
        B2 --> B3[Sprint 3]
        B3 --> B4[Sprint 4]
    end
```

| Model | Strengths | Weaknesses | Best For |
|-------|-----------|------------|----------|
| **Waterfall** | Clear stages, documentation | Rigid, late feedback | Well-defined requirements |
| **Agile/Scrum** | Flexible, iterative, fast feedback | Less documentation | Evolving requirements |
| **Prototyping** | User involvement, visual | May miss non-functional | UI-focused projects |
| **Spiral** | Risk management | Complex, expensive | High-risk projects |
| **DevOps** | Continuous delivery | Requires automation | Operations-focused |

### 4.2 Project Management

**Scrum Framework:**

| Role | Responsibilities |
|------|-----------------|
| **Product Owner** | Requirements, prioritization, stakeholder |
| **Scrum Master** | Process facilitation, impediment removal |
| **Development Team** | Implementation, testing, delivery |

**Artifacts:**
- **Product Backlog:** Prioritized requirements
- **Sprint Backlog:** Tasks for current sprint
- **Increment:** Working product at sprint end

**Ceremonies:**
- **Sprint Planning:** Plan upcoming sprint
- **Daily Standup:** 15-minute daily sync
- **Sprint Review:** Demonstrate completed work
- **Sprint Retrospective:** Process improvement

### 4.3 Documentation Standards

| Document | Content | Tools |
|----------|---------|-------|
| **SRS** | Functional/non-functional requirements | Word, LaTeX |
| **SDD** | System architecture, design decisions | Draw.io, diagrams |
| **API Docs** | Endpoints, parameters, responses | Swagger, Postman |
| **User Manual** | Installation, usage instructions | PDF, HTML |
| **Test Plan** | Test cases, scenarios | Excel, TestRail |
| **Deployment Guide** | Environment setup, configuration | Markdown |

---

## Unit 5: Data Analysis and Interpretation

### 5.1 Quantitative Data Analysis

**Descriptive Statistics:**
- Frequency distributions
- Measures of central tendency (mean, median, mode)
- Measures of dispersion (SD, variance, range)

**Inferential Statistics:**

| Test | Purpose | Assumptions |
|------|---------|-------------|
| **T-test** | Compare two means | Normal distribution |
| **ANOVA** | Compare 3+ means | Normal, equal variance |
| **Chi-square** | Categorical associations | Expected > 5 |
| **Pearson r** | Linear correlation | Normal, linear |
| **Regression** | Predict outcome | Linear, independent errors |

**Statistical Software:**
- SPSS (GUI-based)
- R (Programming, comprehensive)
- Python (scipy, statsmodels)
- Excel (Basic analysis)

### 5.2 Qualitative Data Analysis

**Thematic Analysis Process (Braun & Clarke):**
1. **Familiarization:** Read and re-read data
2. **Coding:** Label meaningful segments
3. **Theme Generation:** Group codes into themes
4. **Theme Review:** Check against data
5. **Theme Definition:** Refine and name themes
6. **Writing:** Report findings

**Coding Approaches:**
- **Deductive:** Pre-defined codes from theory
- **Inductive:** Codes emerge from data
- **Axial:** Relationships between codes
- **Selective:** Core category identification

### 5.3 Validity and Reliability

| Concept | Quantitative | Qualitative |
|---------|--------------|-------------|
| **Internal Validity** | Causal inference | Credibility |
| **External Validity** | Generalizability | Transferability |
| **Reliability** | Reproducibility | Dependability |
| **Objectivity** | Bias-free | Confirmability |

**Ensuring Validity:**
- **Triangulation:** Multiple data sources/methods
- **Member checking:** Participants verify findings
- **Peer review:** Colleagues review analysis
- **Audit trail:** Document all decisions
- **Reflexivity:** Acknowledge researcher bias

---

## Unit 6: Writing the Thesis/Report

### 6.1 Thesis Structure

| Chapter | Content | Pages |
|---------|---------|-------|
| **1-Introduction** | Background, problem, objectives, scope | 5-10 |
| **2-Literature Review** | Theoretical foundation, prior work | 15-25 |
| **3-Methodology** | Research design, data collection, analysis | 10-15 |
| **4-Findings/Implementation** | Results (quant) or system (project) | 15-25 |
| **5-Discussion** | Interpretation, comparison, implications | 10-15 |
| **6-Conclusion** | Summary, contributions, limitations, future | 5-8 |

### 6.2 Writing Tips

**Style Guidelines:**
- Use formal academic language
- Write in third person (passive voice acceptable)
- Define all abbreviations on first use
- Use consistent terminology
- Include transitions between sections

**Common Problems to Avoid:**
- Overuse of direct quotes
- Weak topic sentences
- Missing citations
- Results without interpretation
- Conclusions not supported by findings

### 6.3 Tables and Figures

**Guidelines:**
- Every table/figure must be referenced in text
- Number sequentially (Table 1, Figure 1)
- Place near relevant text
- Include clear captions
- Use readable fonts
- Cite source if reproduced

**Software for Diagrams:**
- **Flowcharts:** Draw.io, Lucidchart
- **Architecture:** Microsoft Visio
- **Data Visualizations:** Tableau, Matplotlib
- **Gantt Charts:** Microsoft Project, GanttPro
- **UML Diagrams:** StarUML, PlantUML

---

## Unit 7: Defense Preparation

### 7.1 Presentation Structure

**Typical 20-30 minute Defense:**

| Section | Time | Slides | Content |
|---------|------|--------|---------|
| **Introduction** | 2 min | 1-2 | Title, outline, motivation |
| **Problem & Objectives** | 3 min | 2-3 | Problem statement, research questions |
| **Literature** | 3 min | 2-3 | Key theories, research gap |
| **Methodology** | 3 min | 2-3 | Design, methods, tools |
| **Findings/System** | 8 min | 5-8 | Key results / system demo |
| **Discussion** | 3 min | 2-3 | Interpretation, implications |
| **Conclusion** | 2 min | 1-2 | Contributions, limitations |
| **Q&A** | 5-10 min | - | Questions from committee |

### 7.2 Sample Defense Questions

**Introduction/Problem:**
- Why did you choose this topic?
- What is the significance of your research?
- How is your work different from existing research?

**Methodology:**
- Why did you choose this methodology?
- How did you ensure validity/reliability?
- What were your sampling criteria?
- What are the limitations of your approach?

**Findings:**
- What is your most important finding?
- How do your results compare with prior research?
- Were there any surprising findings?
- How do you explain contradictory results?

**Conclusion:**
- What is the main contribution of your work?
- What are the practical implications?
- How can this research be extended?
- What are the limitations?

### 7.3 Defense Best Practices

**Before Defense:**
- Practice full presentation at least 3 times
- Prepare backup slides for likely questions
- Test all equipment/demos
- Get feedback from peers/advisor
- Know your paper thoroughly

**During Defense:**
- Stay calm and confident
- Listen to entire question before answering
- If unsure, acknowledge and think
- Don't be defensive about honest limitations
- Maintain eye contact with committee

---

## Unit 8: Evaluation Criteria and Grading

### 8.1 Evaluation Rubric

| Criteria | Weight | Excellent | Good | Satisfactory |
|----------|--------|-----------|------|--------------|
| **Problem Statement** | 10% | Novel, well-defined | Clear, relevant | Basic |
| **Literature Review** | 15% | Comprehensive, critical | Adequate, organized | Limited |
| **Methodology** | 15% | Rigorous, appropriate | Appropriate | Weak |
| **Analysis/Implementation** | 25% | Deep, insightful / Working system | Good analysis / functional | Basic |
| **Discussion** | 15% | Insightful interpretation | Adequate | Superficial |
| **Writing Quality** | 10% | Clear, professional | Good | Adequate |
| **Defense** | 10% | Confident, comprehensive | Prepared, adequate | Basic |

### 8.2 Common Reasons for Thesis Rejection

1. **Plagiarism:** Copying without attribution
2. **No original contribution:** Just restating known work
3. **Methodological flaws:** Invalid conclusions
4. **Insufficient depth:** Superficial analysis
5. **Poor writing:** Unclear, disorganized
6. **Unsupported claims:** Claims without evidence
7. **Missing key section:** Incomplete chapters
8. **No defense preparation:** Inability to answer questions

---

## Important Exam Questions

### Short Answer Questions

**Q1: Differentiate between a thesis and a project.**

**A:** A thesis contributes new knowledge through original research using scientific methods, resulting in a research paper (60-100 pages). A project builds a working system/artifact using SDLC, resulting in a prototype plus implementation report (40-60 pages).

**Q2: What are the key components of a thesis proposal?**

**A:** Title, introduction (background, motivation), problem statement, research questions/objectives, literature review, methodology, timeline, budget, references.

**Q3: List the characteristics of good research questions.**

**A:** Focused (specific), Researchable (investigable), Feasible (within time/resources), Original (adds knowledge), Relevant (important to field), Clear (understandable).

**Q4: Explain triangulation in research.**

**A:** Triangulation uses multiple data sources, methods, investigators, or theories to study the same phenomenon. It enhances validity by cross-verifying findings and reducing bias from single-method approaches.

**Q5: What is the difference between validity and reliability?**

**A:** Validity ensures research measures what it claims to measure (accuracy). Reliability ensures results are consistent and reproducible (consistency). A study can be reliable without being valid.

**Q6: List the six phases of thematic analysis.**

**A:** 1) Familiarization with data, 2) Generating initial codes, 3) Searching for themes, 4) Reviewing themes, 5) Defining/naming themes, 6) Producing the report.

**Q7: What should be included in a thesis defense presentation?**

**A:** Introduction, problem & objectives, literature review summary, methodology, key findings/system demo, discussion, conclusion (contributions, limitations), Q&A.

**Q8: Name three types of research validity and their qualitative equivalents.**

**A:** 1) Internal Validity = Credibility, 2) External Validity = Transferability, 3) Reliability = Dependability. (Also: Objectivity = Confirmability)

### Long Answer Questions

**Q9: Explain the complete thesis process from proposal to defense.**

**A:** Thesis Process:

1. **Topic Selection:** Identify area of interest, consult advisor
2. **Proposal Development:** Write and defend research proposal
3. **Literature Review:** Comprehensive review of existing work
4. **Methodology Design:** Select research design and methods
5. **Data Collection:** Gather data using approved methods
6. **Data Analysis:** Process and interpret data
7. **Writing:** Compile thesis chapters
8. **Review:** Advisor feedback, revisions
9. **Pre-submission:** Formatting, plagiarism check, final review
10. **Submission:** Submit to department
11. **Defense:** Present and defend before committee
12. **Final Revision:** Incorporate defense feedback

**Q10: Explain the Design Science Research methodology and its application in IT research.**

**A:** Design Science Research creates and evaluates IT artifacts to solve organizational problems.

**Process (Peffers et al., 2007):**
1. **Problem Identification:** Define research problem and justify value
2. **Define Objectives:** Specify solution objectives
3. **Design & Development:** Create artifact (construct, model, method, instantiation)
4. **Demonstration:** Show artifact solves problem
5. **Evaluation:** Measure how well artifact works
6. **Communication:** Publish results

**Outputs:**
- Constructs (vocabulary)
- Models (representations)
- Methods (processes)
- Instantiations (working systems)
- Design theory (principles)

**Example:** Developing a new framework for e-government interoperability, implementing it as a prototype, evaluating it in a government context.

**Q11: How do you prepare for a thesis defense? Discuss common questions and strategies.**

**A:** Defense Preparation:

**Before Defense:**
1. Know your thesis inside-out
2. Prepare concise presentation (20-30 min)
3. Create backup slides for anticipated questions
4. Practice 3+ times with different audiences
5. Prepare one-sentence answers for main findings
6. Test equipment, have backups

**Common Questions & Strategies:**
- "Why this topic?" → Show motivation and relevance
- "Why this methodology?" → Justify with research context
- "What is your contribution?" → Be specific and clear
- "Limitations?" → Acknowledge honestly, explain mitigation
- "Future work?" → Show thought beyond current scope

**During Defense:**
- Listen completely before answering
- Structure answers (point-by-point)
- Admit if you don't know (offer to follow up)
- Stay calm, maintain eye contact
- Thank committee for feedback

---

## References

1. Creswell, J.W. (2018). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches.* Sage.
2. Saunders, M., Lewis, P., & Thornhill, A. (2019). *Research Methods for Business Students.* Pearson.
3. Peffers, K., et al. (2007). "A Design Science Research Methodology for Information Systems Research." *Journal of MIS*, 24(3), 45-77.
4. Braun, V. & Clarke, V. (2006). "Using Thematic Analysis in Psychology." *Qualitative Research in Psychology*, 3(2), 77-101.
5. Yin, R.K. (2018). *Case Study Research and Applications.* Sage.
6. Field, A. (2018). *Discovering Statistics Using IBM SPSS Statistics.* Sage.
7. Eco, U. (2015). *How to Write a Thesis.* MIT Press.
8. Booth, W.C., et al. (2016). *The Craft of Research.* University of Chicago Press.
9. Swales, J.M. & Feak, C.B. (2012). *Academic Writing for Graduate Students.* University of Michigan Press.
10. Creswell, J.W. & Creswell, J.D. (2018). *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches.* Sage.

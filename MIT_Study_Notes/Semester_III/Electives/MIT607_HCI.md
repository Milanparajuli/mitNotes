# MIT607 - Human-Computer Interaction

## Course Overview
Human-Computer Interaction (HCI) focuses on the design, evaluation, and implementation of interactive computing systems for human use. It covers usability principles, interaction design, user-centered design processes, and accessibility.

## Course Objectives
- Understand HCI principles and theoretical foundations
- Learn usability evaluation methods and techniques
- Apply user-centered design methodologies
- Design effective interfaces considering human cognitive capabilities
- Evaluate interactive systems for accessibility and usability

---

## Topic 1: Foundations of HCI

### Definition and Scope
- HCI: Study of how people interact with computers and to what extent computers are developed for successful interaction
- Interdisciplinary: CS, psychology, cognitive science, ergonomics, design

### Historical Evolution
1. **Batch Processing (1940s-50s)** - No direct interaction
2. **Command Line (1960s-70s)** - Text-based, expert users
3. **Graphical User Interface (1980s)** - Xerox Star, Macintosh
4. **Web-based Interaction (1990s)** - Hyperlinks, browsers
5. **Mobile & Touch (2000s)** - Smartphones, gestures
6. **Natural & Ubiquitous (2010s+)** - Voice, VR/AR, AI assistants

### Goals of HCI
- **Usability** - Easy to learn, efficient to use, error-tolerant
- **User Experience (UX)** - Satisfying, enjoyable, meaningful
- **Accessibility** - Usable by people of all abilities
- **Safety** - Prevent errors, reduce harm

### Human Capabilities and Limitations

**Perception**
- Visual: Color perception, pattern recognition, Gestalt principles
  - Proximity, Similarity, Closure, Continuity, Figure-Ground
- Auditory: Sound localization, speech recognition
- Haptic: Touch feedback, tactile perception

**Memory**
- Sensory memory (milliseconds) - Iconic, echoic
- Short-term/Working memory (15-30 sec, 7±2 chunks)
- Long-term memory (unlimited, permanent)
- Recognition vs. Recall: Recognition is easier

**Attention**
- Selective attention (focus on relevant stimuli)
- Divided attention (multitasking limitations)
- Sustained attention (vigilance over time)

---

## Topic 2: Interaction Design Principles

### Norman's Design Principles (Don Norman)
1. **Visibility** - Relevant controls visible
2. **Feedback** - Immediate response to actions
3. **Affordance** - Perceived properties that suggest use
4. **Mapping** - Relationship between controls and results
5. **Constraints** - Limiting possible actions to prevent errors
6. **Consistency** - Similar operations at similar elements

### Shneiderman's Eight Golden Rules
1. Strive for consistency
2. Enable frequent users to use shortcuts
3. Offer informative feedback
4. Design dialogues to yield closure
5. Offer error prevention and simple error handling
6. Permit easy reversal of actions
7. Support internal locus of control
8. Reduce short-term memory load

### Nielsen's 10 Usability Heuristics
1. **Visibility of system status**
2. **Match between system and real world**
3. **User control and freedom**
4. **Consistency and standards**
5. **Error prevention**
6. **Recognition rather than recall**
7. **Flexibility and efficiency of use**
8. **Aesthetic and minimalist design**
9. **Help users recognize, diagnose, and recover from errors**
10. **Help and documentation**

### Gestalt Principles in Interface Design
- **Proximity** - Related items placed together
- **Similarity** - Similar elements perceived as related
- **Closure** - Mind fills gaps in incomplete shapes
- **Continuity** - Smooth lines perceived as continuous
- **Figure-Ground** - Distinguishing foreground from background

---

## Topic 3: User-Centered Design (UCD)

### UCD Process
1. **Analyze** - Understand user needs and context
2. **Design** - Create prototypes and wireframes
3. **Evaluate** - Test with real users
4. **Iterate** - Refine based on feedback

### UCD Principles (ISO 13407)
- Active involvement of users
- Appropriate allocation of function (human/computer)
- Iteration of design solutions
- Interdisciplinary design teams
- User-centered throughout development

### User Research Methods

**Contextual Inquiry**
- Observe users in their natural environment
- Four principles: Context, Partnership, Interpretation, Focus

**Interviews**
- Structured (same questions), Semi-structured (guide), Unstructured (open)
- One-on-one or group (focus groups)

**Surveys and Questionnaires**
- Large-scale data collection
- Likert scales, multiple choice, open-ended

**Personas**
- Fictional characters representing user types
- Include: name, photo, demographics, goals, behaviors, pain points

**Scenarios and Use Cases**
- Narrative description of user interaction
- Step-by-step task completion

### Task Analysis
- **Hierarchical Task Analysis (HTA)** - Break tasks into subtasks
- **GOMS Model** - Goals, Operators, Methods, Selection rules
- **Cognitive Walkthrough** - Evaluate learnability from user's perspective

---

## Topic 4: Interface Design and Prototyping

### Types of Interfaces

**Command Line Interface (CLI)**
- Efficient for expert users
- High learning curve, error-prone

**Graphical User Interface (GUI)**
- Visual, WIMP paradigm (Windows, Icons, Menus, Pointer)
- Direct manipulation: drag-drop, resize, select
- WYSIWYG (What You See Is What You Get)

**Natural User Interface (NUI)**
- Touch, gesture, voice, eye tracking
- Invisible interaction, learn by doing

**Web Interfaces**
- Hyperlinks, navigation, responsive design
- Forms, search, pagination

**Mobile Interfaces**
- Touch-centric, gesture-based
- Responsive, adaptive to screen size
- Thumb zone design

### Prototyping Fidelity

| Type | Fidelity | Purpose | Tools |
|------|----------|---------|-------|
| Low-fidelity | Low | Concept validation | Paper, whiteboard, wireframes |
| Medium-fidelity | Medium | Layout and flow testing | Balsamiq, Figma |
| High-fidelity | High | Visual design, interactions | Sketch, Adobe XD, Axure |

### Design Patterns
- Navigation patterns: Tab bar, drawer, hamburger menu
- Input patterns: Form, search, autocomplete
- Feedback patterns: Toast, snackbar, modal
- Social patterns: Share, like, comment

### Information Architecture
- Organization systems (hierarchical, sequential, matrix)
- Navigation systems (global, local, contextual)
- Labeling systems (icons, terminology)
- Search systems (search algorithms, filters)

---

## Topic 5: Evaluation Methods

### Evaluation Categories

**Formative Evaluation** - During design to refine
**Summative Evaluation** - After completion to assess

### Analytical Methods (No Users)

**Heuristic Evaluation**
- Expert reviewers evaluate against usability heuristics
- Nielsen suggests 3-5 evaluators
- Each violation: severity rating (0-4)

**Cognitive Walkthrough**
- Evaluate learnability of task-based interface
- Walk through steps asking four questions about each action
  1. Will user try to achieve correct effect?
  2. Will user notice correct control is available?
  3. Will user associate control with effect?
  4. Will user get feedback confirming correct action?

**GOMS Analysis**
- Predict task completion time
- Keystroke-Level Model (KLM): Measure execution time

### Empirical Methods (With Users)

**Think Aloud Protocol**
- Users verbalize thoughts while performing tasks
- Reveals mental model, confusion, expectations

**Cooperative Evaluation**
- User and evaluator work together, user can ask questions

**Controlled Experiments**
- Independent variable (manipulated), Dependent variable (measured)
- Between-subjects, Within-subjects designs

**A/B Testing**
- Compare two versions of interface
- Measure conversion, completion rate, time

**Field Studies**
- Observe users in natural environment
- High ecological validity

### Metrics (ISO 9241-11)
- **Effectiveness** - Can users complete tasks? (success rate, errors)
- **Efficiency** - How fast? (time, steps, clicks)
- **Satisfaction** - Did users like it? (SUS, QUIS, Likert scales)

### System Usability Scale (SUS)
- 10-item questionnaire, score 0-100
- Score > 68 is above average

---

## Topic 6: Accessibility, Emerging Trends, and Ethics

### Accessibility (WCAG 2.1)
**Four Principles (POUR)**
1. **Perceivable** - Content must be detectable by senses
2. **Operable** - Interface must work with various input methods
3. **Understandable** - Content and navigation clear
4. **Robust** - Works with assistive technologies

**WCAG Levels**: A (minimum), AA (standard), AAA (highest)

**Assistive Technologies**
- Screen readers (JAWS, NVDA, VoiceOver)
- Screen magnifiers
- Speech-to-text, text-to-speech
- Switch controls, eye gaze
- Braille displays

### Universal Design (Inclusive Design)
- Equitable use
- Flexibility in use
- Simple and intuitive
- Perceptible information
- Tolerance for error
- Low physical effort
- Size and space for approach and use

### Emerging Trends

**Voice User Interfaces (VUI)**
- Amazon Alexa, Google Assistant, Siri
- Turn-based conversations, confirmation loops
- No visual feedback, rely on audio

**Augmented and Virtual Reality**
- AR: Overlay digital on physical (Hololens, ARKit)
- VR: Immersive virtual environment (Quest, HTC Vive)
- New interaction paradigms: gaze, hand tracking, controllers

**Brain-Computer Interfaces (BCI)**
- Direct neural control
- Applications: accessibility, gaming, medical

**AI in HCI**
- Adaptive interfaces that learn from user behavior
- Intelligent agents and chatbots
- Predictive text, autocomplete, recommendations

### Ethical Considerations
- Dark patterns (deceptive UI design)
- Privacy and data collection
- Algorithmic bias in adaptive systems
- Digital addiction and time well spent
- Inclusive and equitable design

---

## Important Exam Questions

1. Explain Norman's design principles with examples for each.
2. Describe Nielsen's 10 usability heuristics and how they apply to interface design.
3. What is User-Centered Design? Explain the UCD process.
4. Compare formative and summative evaluation methods with examples.
5. Explain the Think Aloud protocol. What are its advantages and limitations?
6. Describe the Gestalt principles of perception and their application in GUI design.
7. What is heuristic evaluation? Why is it recommended to use 3-5 evaluators?
8. Explain the difference between recognition and recall in memory. How does this affect interface design?
9. Discuss the WCAG 2.1 accessibility principles (POUR) with examples.
10. What is a cognitive walkthrough? Use an example to explain the four questions.
11. Compare low-fidelity and high-fidelity prototyping. When would you use each?
12. Explain Shneiderman's Eight Golden Rules of interface design.
13. Discuss dark patterns in UI design. Provide examples and ethical concerns.
14. How does GOMS and KLM help in evaluating interface efficiency?
15. Explain the role of personas and scenarios in the UCD process.

---

## Key Definitions

| Term | Definition |
|------|------------|
| **Affordance** | Property that indicates how an object should be used |
| **Signifier** | Visual indicator that communicates affordance existence |
| **Mental Model** | User's internal representation of how a system works |
| **Feedback** | System response indicating an action has been received |
| **Mapping** | Relationship between controls and their effects |
| **Fitts' Law** | Time to reach target = a + b log₂(D/W + 1) |
| **Hick's Law** | Decision time increases with number of choices |
| **Usability** | How effectively, efficiently, and satisfactorily users achieve goals |
| **User Experience** | Overall experience including emotions, perceptions, and responses |
| **Prototype** | Early sample/model to test concepts |
| **Wireframe** | Low-fidelity outline of interface layout |
| **Persona** | Fictional archetype representing a user group |
| **Heuristic** | Usability guideline or rule of thumb |
| **Accessibility** | Design usable by people with diverse abilities |

---

## References

1. Norman, D. (2013). *The Design of Everyday Things*. Basic Books.
2. Shneiderman, B. et al. (2016). *Designing the User Interface*. 6th Ed., Pearson.
3. Nielsen, J. (1994). *Usability Engineering*. Morgan Kaufmann.
4. Dix, A. et al. (2004). *Human-Computer Interaction*. 3rd Ed., Pearson.
5. Preece, J., Rogers, Y. & Sharp, H. (2015). *Interaction Design*. 4th Ed., Wiley.
6. Krug, S. (2014). *Don't Make Me Think*. 3rd Ed., New Riders.
7. Cooper, A. et al. (2014). *About Face: The Essentials of Interaction Design*. 4th Ed., Wiley.
8. W3C. *Web Content Accessibility Guidelines (WCAG) 2.1*.
9. ISO 9241-11:2018 - Ergonomics of human-system interaction.
10. ISO 13407:1999 - Human-centred design processes.

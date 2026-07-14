# MIT502 - Advanced Database System

## Course Overview

**Course Description:** This course covers advanced database concepts including object-oriented databases, query processing and optimization, distributed databases, NoSQL technologies, big data processing, enhanced data models, and information retrieval. The course bridges traditional relational databases with modern data management paradigms.

**Course Objectives:**
- Understand object-relational and object-oriented database models
- Master query processing and cost-based optimization techniques
- Learn distributed database design and transaction management
- Explore NoSQL databases and big data technologies
- Study enhanced data models (temporal, spatial, multimedia, active, deductive)
- Understand information retrieval and web search fundamentals

**Marks Distribution (TU Examination):**
- **Full Marks:** 100 | **Pass Marks:** 45
- **Internal Assessment:** 30% (Assignments, Quizzes, Practical/Viva)
- **Final Examination:** 70%
- **Question Pattern:**
  - Group A: Multiple Choice Questions (10 x 1 = 10 marks)
  - Group B: Short Answer Questions (8 x 5 = 40 marks, attempt any 8 out of 10)
  - Group C: Long Answer Questions (3 x 10 = 30 marks, attempt any 3 out of 5)

**Recommended Textbooks:**
1. "Database System Concepts" - Silberschatz, Korth, Sudarshan (7th ed.)
2. "Fundamentals of Database Systems" - Elmasri & Navathe (7th ed.)
3. "NoSQL Distilled" - Pramod Sadalage & Martin Fowler
4. "Introduction to Information Retrieval" - Manning, Raghavan, Schutze

---

# Unit 1: Object/Object-Relational Databases (5 Hrs)

## 1.1 Object-Oriented Concepts for Databases

### Core Concepts:
- **Object Identity (OID):** Each object has a unique, immutable identifier, independent of its value
- **Encapsulation:** Data and methods bundled together; internal state hidden behind public interface
- **Inheritance:** Classes organized in hierarchies; child inherits parent attributes and methods
- **Polymorphism:** Same operation behaves differently for different types
- **Complex Objects:** Objects can contain other objects (nesting), supporting hierarchical data

### Limitations of Relational Databases:
- Impedance mismatch between OOP languages and relational tables
- Poor support for complex data types (geometric, multimedia)
- Difficulty handling inheritance hierarchies
- No direct support for user-defined types (UDTs) with methods

## 1.2 ODMG (Object Data Management Group) Standard

### Architecture:
```
+---------------------------------------+
|           ODMG Standard                |
+---------------------------------------+
|  Object Model (core definitions)      |
+---------------------------------------+
|  ODL  |  OQL  | Language Bindings     |
+---------------------------------------+
```

### Components:
- **Object Model:** Defines OO concepts for databases
- **ODL (Object Definition Language):** DDL equivalent for OODB
- **OQL (Object Query Language):** Query language for objects
- **Language Bindings:** C++, Java, Smalltalk APIs

## 1.3 ODL (Object Definition Language)

### Syntax:
```
interface <class_name> (extent <extent_name> key <key_list>) {
    attribute <type> <attribute_name>;
    relationship <type> <relationship_name>
        inverse <class>::<relationship_name>;
    <return_type> <method_name>(<parameters>);
};
```

### Example:
```
interface Employee (extent employees key emp_id) {
    attribute integer emp_id;
    attribute string name;
    attribute float salary;
    attribute Department dept;
    relationship Department works_for
        inverse Department::has_employees;
    float calculate_bonus(in float percentage);
};
```

### Key Concepts:
- **Extent:** Set of all persistent objects of a type (like a table)
- **Key:** Uniquely identifies objects in an extent
- **Inverse:** Specifies bidirectional relationship navigation
- **Collection Types:** Set<T>, Bag<T>, List<T>, Array<T>, Dictionary<K,V>

## 1.4 OQL (Object Query Language)

### Examples:
```
-- Basic query
SELECT e.name, e.salary FROM employees e WHERE e.salary > 50000;

-- Path expressions (dot notation)
SELECT e.name, e.works_for.dept_name FROM employees e;

-- Aggregation
SELECT e.works_for.dept_name, AVG(e.salary)
FROM employees e GROUP BY e.works_for.dept_name;

-- Method call in query
SELECT e.name, e.calculate_bonus(0.10) FROM employees e;
```

### OQL vs SQL:
| Aspect | SQL | OQL |
|--------|-----|-----|
| Data Model | Tables | Objects |
| Navigation | Joins | Path expressions (dot notation) |
| Complex Objects | Normalized | Directly supported |
| Methods | No | Yes |
| Inheritance | No | Yes |

## 1.5 Object-Relational Databases (ORDBMS)

### Features:
- User-Defined Types (UDTs) with methods
- Nested relations (complex attributes)
- Type inheritance
- SQL:1999 object extensions

### SQL:1999 Example:
```sql
CREATE TYPE Address AS (
    street VARCHAR(100), city VARCHAR(50), zip VARCHAR(10)
);
CREATE TABLE Person (
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    address Address  -- complex attribute
);
CREATE TYPE Student UNDER Person AS (
    student_id VARCHAR(20), major VARCHAR(50)
);
```

### Advantages: Bridges OOP and relational, reuses existing infrastructure, gradual migration path
### Disadvantages: Increased complexity, performance overhead, vendor-specific implementations vary

---

# Unit 2: Query Processing & Optimization (11 Hrs)

## 2.1 SQL to Relational Algebra

### Mapping:
| SQL | Relational Algebra |
|-----|-------------------|
| SELECT A, B FROM R | pi[A,B](R) |
| WHERE C | sigma[C](R) |
| FROM R1, R2 | R1 x R2 |
| JOIN condition | R1 bowtie[cond] R2 |
| GROUP BY A | gamma[A, agg()](R) |
| ORDER BY A | tau[A](R) |
| DISTINCT | delta(R) |

### Example:
```sql
SELECT e.name FROM employees e, departments d
WHERE e.dept_id = d.dept_id AND e.salary > 50000;
```
**Before optimization:** pi[name](sigma[salary>50000 AND match](employees x departments))
**After optimization:** pi[name]((sigma[salary>50000](employees)) bowtie[dept_id] departments)

## 2.2 External Sorting

### Why: Data too large for memory

### External Merge Sort:
**Phase 1 - Run Generation:** Read M blocks, sort, write as run. N/M runs.
**Phase 2 - Merging:** Merge d runs at a time (d = M-1). Each pass reduces runs by factor d.

### Example: 108 blocks, 5 memory blocks
- Phase 1: 108/5 = 22 runs
- Pass 1: merge 4 runs at a time -> 22/4 = 6 runs
- Pass 2: merge 4 runs -> 6/4 = 2 runs
- Pass 3: merge 2 runs -> 1 final sorted file

**I/O Cost:** 2N x (1 + log_d(N/M)) I/Os

## 2.3 SELECT Algorithms

| Algorithm | Cost | When to Use |
|-----------|------|-------------|
| Linear Scan | b_r (blocks) | No index |
| Binary Search | log2(b_r) + matches | Sorted data |
| Primary Index | h_i + 1 (equality) | Index on key |
| Secondary Index | h_i + matching records | Non-key index |
| Hash Index | ~2 | Best for equality |

## 2.4 JOIN Algorithms

### Nested-Loop Join:
```
for each tuple t_r in R:
    for each tuple t_s in S:
        if match: output
```
Cost: n_r x b_s (worst), Best for: very small relations

### Block Nested-Loop Join:
Cost: b_r + ceil(b_r/(M-2)) x b_s
If R fits in memory: b_r + b_s

### Indexed Nested-Loop Join:
Cost: b_r + n_r x c (c = index cost)
Best for: indexed inner relation

### Sort-Merge Join:
1. Sort both relations
2. Merge simultaneously
Cost: b_r log b_r + b_s log b_s + b_r + b_s
Best for: already sorted or orderable data

### Hash Join:
1. Partition both relations by hash on join key
2. Probe matching partitions
Cost: 3(b_r + b_s) I/Os
Best for: large unsorted data (most common case)

## 2.5 Pipelining

**Concept:** Pass results directly between operations without writing intermediate results to disk.
- **Demand-driven (lazy):** Parent requests tuples from child
- **Producer-driven (eager):** Child pushes tuples to parent
- **Benefits:** Eliminates intermediate writes, reduces memory, improves response time
- **Limitation:** Blocking operations (sort, hash) cannot be pipelined

## 2.6 Query Trees

### Transformations for Optimization:
1. **Selection Pushdown:** Move sigma closer to leaves (reduce rows early)
2. **Projection Pushdown:** Remove unneeded attributes early (reduce columns)
3. **Join Reordering:** Smaller relations first
4. **Replace Cartesian Product with Join** when condition exists

## 2.7 Cost-Based Optimization

### Steps:
1. Parse SQL to parse tree
2. Convert to relational algebra
3. Generate alternative execution plans
4. Estimate cost using statistics (n_r, b_r, V(A,r), SC(A,r))
5. Choose plan with minimum cost

**Cost Formula:** Cost = total I/Os (dominant factor)

---

# Unit 3: Distributed Databases (7 Hrs)

## 3.1 Concepts

**Definition:** Collection of logically interrelated databases distributed across a computer network.

**Types:** Homogeneous (same DBMS) vs. Heterogeneous (different DBMS)

## 3.2 Fragmentation

### Types:

**1. Horizontal Fragmentation:** Split rows by condition
```
employees: Frag1 = sigma[location='Ktm'], Frag2 = sigma[location='Pkr']
```

**2. Vertical Fragmentation:** Split columns into groups
```
Emp1 = pi[ID, Name, Dept], Emp2 = pi[ID, Salary, Location]
```

**3. Mixed (Hybrid):** Combination of both

### Rules: Completeness, Reconstruction (UNION/ JOIN), Disjointness

## 3.3 Replication

| Type | Description |
|------|-------------|
| Full Replication | Complete copy at every site |
| Partial Replication | Selected fragments at selected sites |
| Snapshot | Periodic refresh |

**Synchronous:** All copies updated immediately (strong consistency, high overhead)
**Asynchronous:** Updates propagated after commit (eventual consistency, better performance)

## 3.4 Concurrency Control

### Challenges:
- Distributed deadlocks
- Multiple copies
- Site failures and network partitions

### Approaches:
- **Centralized Lock Manager:** Single site manages locks
- **Primary Copy:** Each item has primary site for locking
- **Distributed Lock Manager:** Each site manages local locks
- **Timestamp Ordering:** Unique timestamps, older = higher priority
- **MVCC:** Multiple versions, readers never block writers

## 3.5 Distributed Transaction Management

### Two-Phase Commit (2PC):
**Phase 1 - Voting:** Coordinator sends PREPARE. Participants vote YES (ready) or NO (abort)
**Phase 2 - Decision:** All YES -> COMMIT. Any NO -> ABORT

**Problem:** Blocking if coordinator fails (solved by 3PC)

### Three-Phase Commit (3PC):
Phase 1: CanCommit, Phase 2: PreCommit, Phase 3: DoCommit
Non-blocking protocol

## 3.6 Distributed Query Processing

### Steps:
1. Query Decomposition (SQL to algebra)
2. Data Localization (fragment identification)
3. Global Optimization (site selection, join ordering)
4. Local Optimization (per-site optimization)

### Semi-Join Optimization:
Instead of sending full relations, send only join attribute projections to reduce data transfer.

---

# Unit 4: NoSQL & Big Data Storage (6 Hrs)

## 4.1 CAP Theorem

### Definition:
A distributed system can only guarantee at most two of three properties:
- **C - Consistency:** Every read gets the most recent write
- **A - Availability:** Every request gets a (non-error) response
- **P - Partition Tolerance:** System operates despite network failures

### Combinations:
| Choice | Sacrifice | Examples |
|--------|-----------|----------|
| CA | Partition tolerance | Traditional RDBMS |
| CP | Availability during partition | HBase, MongoDB |
| AP | Consistency (eventual) | Cassandra, DynamoDB |

## 4.2 MongoDB (Document Store)

### Key Concepts:
- **Document:** JSON/BSON data structure (schemaless)
- **Collection:** Group of documents (like table)
- Embedded documents and arrays for nested data

### CRUD:
```javascript
db.users.insertOne({name: "Ram", email: "ram@e.com"})
db.users.find({name: "Ram"})
db.users.updateOne({name: "Ram"}, {$set: {email: "new@e.com"}})
db.users.deleteOne({name: "Ram"})
```

### Aggregation Pipeline:
```javascript
db.orders.aggregate([
    {$match: {status: "delivered"}},
    {$group: {_id: "$customer", total: {$sum: "$amount"}}},
    {$sort: {total: -1}}
])
```

## 4.3 Key-Value Stores

**Examples:** Redis, DynamoDB, Riak
**Characteristics:** Simplest model, key-value pairs, very fast lookups, no query language

**Redis Data Types:** STRING, LIST, SET, HASH, SORTED SET
**Use Cases:** Caching, session management, real-time analytics

## 4.4 Column-Family Stores

**Examples:** Cassandra, HBase, Bigtable
**Characteristics:** Column-oriented, flexible schema, optimized for write-heavy workloads

**Cassandra CQL:**
```sql
CREATE KEYSPACE store WITH replication = {'class':'SimpleStrategy','replication_factor':3};
CREATE TABLE users (user_id UUID PRIMARY KEY, name TEXT, email TEXT);
INSERT INTO users (user_id, name, email) VALUES (uuid(), 'Ram', 'ram@e.com');
```

## 4.5 Neo4j (Graph Database)

### Property Graph Model:
- **Nodes:** Entities (people, products, etc.)
- **Relationships:** Edges connecting nodes (labeled, directed)
- **Properties:** Key-value pairs on both nodes and relationships

### Cypher Query Language:
```cypher
CREATE (ram:Employee {name:"Ram", salary:60000})
CREATE (ram)-[:WORKS_IN]->(it:Department {name:"IT"})
MATCH (e:Employee)-[:WORKS_IN]->(d:Department)
WHERE e.salary > 50000 RETURN e.name
```

---

# Unit 5: Big Data Technologies (5 Hrs)

## 5.1 MapReduce

### Programming Model:
- **Map:** Input (k1,v1) -> Intermediate (k2,v2) pairs
- **Shuffle/Sort:** Automatic grouping by key
- **Reduce:** Input (k2, list(v2)) -> Output (k3,v3)

### Word Count Example:
```
Map: (doc, text) -> for each word w: emit(w, 1)
Reduce: (word, [1,1,1,...]) -> emit(word, sum)
```

### Execution:
1. Split input into M pieces
2. M map workers process in parallel, write intermediate to local disk
3. Partition by key, transfer to R reduce workers
4. Reduce workers sort, apply reduce function, write output

## 5.2 Hadoop

**Definition:** Open-source framework for distributed storage and processing

### Ecosystem Components:
- **HDFS:** Distributed file system (storage)
- **MapReduce/YARN:** Processing and resource management
- **Hive:** SQL-like query layer on Hadoop
- **HBase:** NoSQL column store on HDFS
- **Spark:** In-memory processing engine

## 5.3 HDFS (Hadoop Distributed File System)

### Architecture:
- **NameNode (Master):** Manages metadata, tracks DataNodes
- **DataNodes (Slaves):** Store actual data blocks (default 128MB)
- **Replication:** Default 3 copies for fault tolerance
- **Rack Awareness:** Copies on different racks

**Write:** Client -> NameNode -> DN1 -> DN2 -> DN3 (pipeline replication)
**Read:** Client -> NameNode -> read from nearest DataNode

## 5.4 Hive

**Data warehouse infrastructure on Hadoop.** Translates SQL-like queries (HiveQL) to MapReduce/Tez/Spark jobs.

### Table Types:
- **Managed:** Data controlled by Hive (deleted with table)
- **External:** Data outside Hive (not deleted)
- **Partitioned:** Improved query performance

## 5.5 YARN (Yet Another Resource Negotiator)

### Components:
- **ResourceManager:** Global scheduler
- **NodeManager:** Per-node agent managing containers
- **ApplicationMaster:** Per-application coordinator
- **Container:** Unit of resources (CPU, memory)

---

# Unit 6: Enhanced Data Models (5 Hrs)

## 6.1 Active Databases

**Definition:** Databases that react automatically to events using ECA (Event-Condition-Action) rules.

### Trigger Example:
```sql
CREATE TRIGGER salary_check
AFTER UPDATE OF salary ON employees
FOR EACH ROW
WHEN (NEW.salary > OLD.salary * 1.5)
BEGIN
    INSERT INTO audit_log VALUES (:OLD.emp_id, :OLD.salary, :NEW.salary);
END;
```

### Trigger Types: Row-level vs. Statement-level, BEFORE vs. AFTER vs. INSTEAD OF

## 6.2 Temporal Databases

**Definition:** Manage time-varying data. Maintains past, present, and future states.

### Types of Time:
- **Valid Time:** When fact is true in reality
- **Transaction Time:** When fact is stored in database
- **Bitemporal:** Both valid and transaction time

### SQL Example:
```sql
CREATE TABLE employee_salary (
    emp_id INT, salary DECIMAL(10,2),
    valid_from DATE, valid_to DATE
);
SELECT * FROM employee_salary
WHERE '2024-06-15' BETWEEN valid_from AND valid_to;
```

## 6.3 Spatial Databases

**Definition:** Optimized for spatial data (points, lines, polygons).

**Types:** Point, Linestring, Polygon, Geometry Collection
**Indexing:** R-tree, Grid, Quadtree
**Operations:** ST_Within, ST_Contains, ST_Intersects, ST_DWithin

## 6.4 Multimedia Databases

**Definition:** Manage images, audio, video, text data.
**Storage Strategies:** BLOB in DB, File System, Hybrid, Object Store
**Content-Based Retrieval:** Color histograms (images), MFCC (audio), Scene detection (video)

## 6.5 Deductive Databases

**Definition:** Derive new facts from stored facts using logic rules (Datalog).

### Datalog Example:
```prolog
parent(ram, sita). parent(sita, gita).  -- Facts (EDB)
ancestor(X,Y) :- parent(X,Y).           -- Rules (IDB)
ancestor(X,Y) :- parent(X,Z), ancestor(Z,Y).
?- ancestor(ram, X).  -- Query: X = sita, X = gita
```

**Advantages:** Recursive queries, declarative, formal semantics

### Comparison of Enhanced Data Models:

| Model | Key Feature | Best For | Example |
|-------|-------------|----------|---------|
| **Active** | ECA rules, triggers | Automated workflows | Audit logging |
| **Temporal** | Time-varying data | Historical analysis | Salary history |
| **Spatial** | Geometric data | GIS applications | Location services |
| **Multimedia** | Images, audio, video | Content management | Digital libraries |
| **Deductive** | Logic-based inference | Complex rules | Expert systems |

---

# Unit 7: IR & Web Search (6 Hrs)

## 7.1 Information Retrieval Models

**Definition:** Finding unstructured material that satisfies an information need.

### Models:
1. **Boolean Model:** Exact match with AND/OR/NOT. No ranking.
2. **Vector Space Model:** Documents/queries as vectors. Cosine similarity for ranking.
3. **Probabilistic Model:** Estimate P(relevance|document). BM25 is most popular.
4. **Language Model:** P(query|document). Documents ranked by query likelihood.

## 7.2 Text Preprocessing

### Steps:
1. **Tokenization:** Split text into tokens
2. **Stop Word Removal:** Remove common words (the, a, is)
3. **Stemming:** Reduce to base form (running -> run)
4. **Lemmatization:** Dictionary-based root form (better -> good)

### Example:
```
Input: "The cats were running quickly"
Tokens: [The, cats, were, running, quickly]
Stop removed: [cats, running, quickly]
Stemmed: [cat, run, quick]
```

## 7.3 Inverted Indexing

**Structure:** term -> [list of document IDs]

### Construction:
1. Tokenize documents -> (term, docID) pairs
2. Sort by term, then docID
3. Merge into posting lists
4. Optionally add term frequency and positions

### Query Processing:
- AND: Intersect postings lists
- OR: Union postings lists
- Phrase: Need positional information

## 7.4 Evaluation Measures

### Confusion Matrix:
```
              Relevant  Non-Relevant
Retrieved       TP         FP
Not Retrieved   FN         TN
```

### Key Metrics:
- **Precision = TP/(TP+FP):** Of retrieved, how many are relevant?
- **Recall = TP/(TP+FN):** Of relevant, how many were retrieved?
- **F1 = 2PR/(P+R):** Harmonic mean of precision and recall
- **MAP:** Mean Average Precision across queries
- **NDCG:** Normalized Discounted Cumulative Gain (handles graded relevance)

---

# Important for TU Exams

## Short Answer Questions (5 marks each)

### Q1. Explain the CAP theorem with examples.

The CAP theorem states that a distributed data system can guarantee at most two of three properties:
- **C - Consistency:** Every read receives the most recent write. All nodes see the same data.
- **A - Availability:** Every request receives a (non-error) response, without guarantee of latest data.
- **P - Partition Tolerance:** System continues operating despite network failures.

**Examples:** CP (MongoDB, HBase - sacrifice availability during partition), AP (Cassandra, DynamoDB - eventual consistency), CA (Traditional RDBMS - cannot handle partitions).

### Q2. Differentiate between OODBMS and ORDBMS.

| Aspect | OODBMS | ORDBMS |
|--------|--------|--------|
| Base Model | Pure object-oriented | Extended relational |
| Query Language | OQL | SQL with object extensions |
| Complex Objects | Native | Via UDTs |
| Inheritance | Full | Limited |
| Migration | New paradigm | Gradual extension |
| Examples | ObjectStore | PostgreSQL, Oracle |

### Q3. Explain external merge sort with example.

**Example:** Sort 108 blocks with 5 memory blocks.
- Phase 1: 108/5 = 22 initial sorted runs
- Pass 1: Merge 4 at a time -> 6 runs
- Pass 2: Merge 4 at a time -> 2 runs
- Pass 3: Merge 2 runs -> 1 final sorted file
- I/O Cost: 2N x (1 + log_d(N/M)) = 648 I/Os

### Q4. What is two-phase commit? Explain its phases.

2PC ensures atomicity in distributed transactions.
- **Phase 1 (Voting):** Coordinator sends PREPARE to all participants. Each votes YES/NO.
- **Phase 2 (Decision):** All YES -> COMMIT. Any NO -> ABORT. Participants acknowledge.

### Q5. Explain the four NoSQL types with examples.

1. **Document Stores (MongoDB, CouchDB):** JSON/BSON documents, schemaless
2. **Key-Value Stores (Redis, DynamoDB):** Key-value pairs, fast lookups
3. **Column-Family Stores (Cassandra, HBase):** Column-oriented, write-optimized
4. **Graph Databases (Neo4j, Neptune):** Nodes and edges, connected data queries

### Q6. Explain MapReduce with word count.

**Map:** Input (doc, text) -> for each word w: emit(w, 1)
**Reduce:** Input (word, [1,1,...]) -> emit(word, count)
Example: "cat dog cat" -> Map: (cat,1)(dog,1)(cat,1) -> Reduce: (cat,2)(dog,1)

### Q7. What is the difference between horizontal and vertical fragmentation?

| Horizontal | Vertical |
|------------|----------|
| Splits rows by condition | Splits columns into groups |
| Each fragment has all columns | Each fragment has subset of columns |
| Reconstruct by UNION | Reconstruct by JOIN on key |

### Q8. Explain precision and recall.

**Precision = TP/(TP+FP):** Of retrieved documents, how many are relevant?
**Recall = TP/(TP+FN):** Of relevant documents, how many were retrieved?

Example: Search returns 10 docs, 7 relevant. Total relevant = 15.
Precision = 7/10 = 0.70, Recall = 7/15 = 0.47, F1 = 0.56

### Q9. Compare hash join and sort-merge join.

| Aspect | Hash Join | Sort-Merge Join |
|--------|-----------|-----------------|
| Cost | 3(b_r + b_s) | b_r log b_r + b_s log b_s + b_r + b_s |
| Best For | Large unsorted | Already sorted |
| Result Order | Unsorted | Sorted |

### Q10. What is an inverted index and how is it constructed?

An inverted index maps terms to documents. Construction:
1. Tokenize documents -> (term, docID) pairs
2. Sort by term, then docID
3. Merge into posting lists
4. Add frequency/positions (optional)
Example: "cat database retrieval" -> cat:[1], database:[2,3], retrieval:[1,3]

## Long Answer Questions (10 marks each)

### Q11. Explain query processing pipeline with optimization.

**Step 1 - Parsing:** SQL parsed into parse tree
**Step 2 - Translation:** Convert to relational algebra
**Step 3 - Optimization:** Generate alternative plans considering:
- Different join orders (reorder for efficiency)
- Different join algorithms (hash, merge, nested-loop)
- Different access paths (index vs. full scan)
- Selection pushdown, projection pushdown

**Step 4 - Cost Estimation:** Using statistics (n_r, b_r, V(A,r), SC(A,r))
**Step 5 - Plan Selection:** Choose minimum cost plan
**Step 6 - Execution:** Execute with pipelining where possible

**Example:** SELECT e.name FROM employees e, departments d WHERE e.dept_id=d.dept_id AND d.location='Ktm' AND e.salary>50000
- Unoptimized: pi[name](sigma[conditions](employees x departments))
- Optimized: pi[name]((sigma[salary>50000](employees)) bowtie (sigma[location='Ktm'](departments)))

### Q12. Describe HDFS architecture with read/write operations.

**Architecture:** Master-slave with NameNode (metadata) and DataNodes (data blocks).
- **NameNode:** Manages file system namespace, metadata, block locations
- **DataNodes:** Store 128MB blocks, report via heartbeats
- **Replication Factor:** Default 3 for fault tolerance

**Write:** Client contacts NameNode for block locations -> writes to first DataNode -> pipeline replicates to second and third -> acknowledgments flow back -> NameNode updated

**Read:** Client contacts NameNode -> gets block locations -> reads from nearest DataNode (rack locality) -> data streamed directly

**Fault Tolerance:** Block replication, rack awareness, automatic re-replication, checksums

### Q13. Compare relational, NoSQL, and NewSQL databases.

| Aspect | RDBMS | NoSQL | NewSQL |
|--------|-------|-------|--------|
| Data Model | Tables | Document/KV/Column/Graph | Relational |
| Schema | Fixed | Schemaless | Fixed |
| ACID | Full | BASE | Full |
| Scalability | Vertical | Horizontal | Horizontal |
| Consistency | Strong | Eventual | Strong |
| Example | MySQL | MongoDB | CockroachDB |

### Q14. Explain distributed concurrency control and 2PC.

**Concurrency Control Challenges:** Data replication, network delays, distributed deadlocks
**Locking Approaches:** Centralized, Primary Copy, Distributed
**Timestamp Ordering:** Unique timestamps, older = higher priority
**MVCC:** Multiple versions, readers don't block writers

**2PC Protocol:**
Phase 1: Coordinator PREPARE -> participants vote YES/NO
Phase 2: If all YES -> COMMIT; any NO -> ABORT
Problem: Blocking if coordinator fails

**3PC:** Adds PreCommit phase, non-blocking

### Q15. Explain the complete workflow of MapReduce with word count.

**Input:** 3 documents: Doc1:"the cat sat", Doc2:"the dog sat", Doc3:"cat dog"

**Map Phase:** Each mapper emits (word,1) for each word
- M1: (the,1)(cat,1)(sat,1)
- M2: (the,1)(dog,1)(sat,1)
- M3: (cat,1)(dog,1)

**Combine (optional):** Local aggregation
- M1: (the,1)(cat,1)(sat,1)
- M2: (the,1)(dog,1)(sat,1)
- M3: (cat,1)(dog,1)

**Shuffle:** Partition by key, transfer to reducers
**Sort:** Each reducer sorts by key
**Reduce:** Sum counts: (cat,2)(dog,2)(sat,2)(the,2)

**Output:** Written to HDFS as part files

**Fault Tolerance:** Failed tasks re-executed, speculative execution for stragglers

## Numerical Problems (with Solutions)

### Problem 1: External Sorting Cost
**Given:** Relation with 500 blocks. Memory available: 5 blocks. Calculate total I/O cost for external merge sort.

**Solution:**
- Phase 1 (Run generation): 500/5 = 100 initial runs
- Merge degree d = M-1 = 4
- Merge passes: ceil(log_4(100)) = ceil(3.32) = 4 passes
- Each pass: 2N I/Os = 2 x 500 = 1000 I/Os
- Total: Phase 1 (2N) + 4 x (2N) = 1000 + 4000 = **5000 I/Os**

### Problem 2: Join Cost Calculation
**Given:** R has 1000 tuples, 50 blocks. S has 2000 tuples, 100 blocks. Memory: 10 blocks. Buffer for join: M-2 = 8 blocks.

**Calculate cost for Block Nested-Loop Join:**
- Cost = b_R + ceil(b_R/(M-2)) x b_S
- = 50 + ceil(50/8) x 100
- = 50 + 7 x 100
- = **750 I/Os**

**Calculate cost for Sort-Merge Join:**
- Sort cost for R: 2 x 50 x (1 + ceil(log_8(50/5))) = 100 x (1 + 1) = 200
- Sort cost for S: 2 x 100 x (1 + ceil(log_8(100/5))) = 200 x (1 + 1) = 400
- Merge cost: b_R + b_S = 50 + 100 = 150
- Total: 200 + 400 + 150 = **750 I/Os**

**Calculate cost for Hash Join:**
- Partition: 2(b_R + b_S) = 2(50 + 100) = 300 I/Os
- Probe: b_R + b_S = 150 I/Os
- Total: 300 + 150 = **450 I/Os** (most efficient for this case)

### Problem 3: Selection Cost Comparison
**Given:** employees relation: 10,000 tuples, 500 blocks. B+ tree index on salary with height 3. V(salary) = 500 distinct values.

**Query:** SELECT * FROM employees WHERE salary = 50000

**Plan 1 - Linear Scan:** 500 I/Os
**Plan 2 - B+ tree Index:** h_i + 1 = 3 + 1 = **4 I/Os** (if key) or 3 + (10000/500)/10 = 3 + 2 = **5 I/Os** (if non-key, assuming 10 tuples/block)
**Plan 3 - Hash Index:** ~2 I/Os (optimal)

### Problem 4: Distributed Query Cost
**Given:** Site A has relation R (100 blocks), Site B has relation S (200 blocks). Network transfer rate: 1ms per block. Local processing: 0.5ms per block for join.

**Calculate semi-join vs full join cost:**
**Full Join:** Send all of R to B (100 blocks) + Join at B (0.5ms x 200 blocks at B + 0.5ms x 100 blocks received) = 100ms + 150ms = **250ms**

**Semi-Join:** Send pi[join_attr](R) to B (~10 blocks) + Join at B + Send matching S tuples (~60 blocks) back to A + Join at A = 10ms + (10x0.5 + 60x0.5) + 60ms + (60x0.5 + 100x0.5) = 10 + 35 + 60 + 80 = **185ms** (better)

### Problem 5: Precision and Recall Calculation
**Given:** Search returns 20 documents. 12 are relevant. Total relevant documents in collection = 25.

**Calculate:**
- Precision = 12/20 = **0.60 (60%)**
- Recall = 12/25 = **0.48 (48%)**
- F1 = 2 x 0.60 x 0.48 / (0.60 + 0.48) = 0.576/1.08 = **0.533 (53.3%)**

---

# References

1. Silberschatz, A., Korth, H. F., & Sudarshan, S. (2019). *Database System Concepts* (7th ed.). McGraw-Hill.
2. Elmasri, R., & Navathe, S. (2015). *Fundamentals of Database Systems* (7th ed.). Pearson.
3. Sadalage, P. J., & Fowler, M. (2012). *NoSQL Distilled*. Addison-Wesley.
4. Lin, J., & Dyer, C. (2010). *Data-Intensive Text Processing with MapReduce*. Morgan & Claypool.
5. Manning, C. D., Raghavan, P., & Schutze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
6. White, T. (2015). *Hadoop: The Definitive Guide* (4th ed.). O'Reilly.
7. Date, C. J. (2003). *An Introduction to Database Systems* (8th ed.). Addison-Wesley.
8. Ozsu, M. T., & Valduriez, P. (2019). *Principles of Distributed Database Systems* (4th ed.). Springer.
9. Garcia-Molina, H., Ullman, J. D., & Widom, J. (2008). *Database Systems: The Complete Book* (2nd ed.). Pearson.
10. Ramakrishnan, R., & Gehrke, J. (2002). *Database Management Systems* (3rd ed.). McGraw-Hill.

---

*End of MIT502 - Advanced Database System Study Notes*

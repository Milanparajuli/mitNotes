# MIT559 - Advanced Programming - Elective Notes

## Course Overview

**Credits:** 3  
**Course Type:** Elective  
**Prerequisites:** Programming fundamentals in any language

This course covers advanced programming concepts including object-oriented programming, design patterns, concurrent programming, functional programming, database connectivity, and web programming.

---

## Unit 1: Object-Oriented Programming (OOP) Advanced Concepts

**Four Pillars of OOP:**

| Concept | Description | Example |
|---------|-------------|---------|
| **Encapsulation** | Bundle data + methods, hide internal state | Private fields, public getters/setters |
| **Inheritance** | Child class inherits from parent | extends, implements |
| **Polymorphism** | Same interface, different implementations | Method overriding, overloading |
| **Abstraction** | Hide complexity, show essential features | Abstract classes, interfaces |

**SOLID Principles:**
```
S - Single Responsibility: A class should have one reason to change
O - Open/Closed: Open for extension, closed for modification
L - Liskov Substitution: Subtypes must be substitutable for base types
I - Interface Segregation: Many specific interfaces > one general
D - Dependency Inversion: Depend on abstractions, not concretions
```

## Unit 2: Design Patterns

**Creational Patterns:**

| Pattern | Purpose | Example (Java) |
|---------|---------|----------------|
| **Singleton** | One instance globally | Runtime, Logger |
| **Factory Method** | Object creation delegated to subclasses | DocumentFactory |
| **Abstract Factory** | Families of related objects | GUI toolkit |
| **Builder** | Step-by-step construction | StringBuilder |
| **Prototype** | Clone existing objects | Cloneable |

**Structural Patterns:**

| Pattern | Purpose | Example |
|---------|---------|---------|
| **Adapter** | Convert interface to another | Legacy compatibility |
| **Decorator** | Add behavior dynamically | InputStream wrappers |
| **Proxy** | Surrogate for another object | Lazy loading, security |
| **Facade** | Simplified interface to complex system | Database interface |

**Behavioral Patterns:**

| Pattern | Purpose | Example |
|---------|---------|---------|
| **Observer** | Notify dependencies of state changes | Event listeners |
| **Strategy** | Interchangeable algorithms | Sorting strategies |
| **Command** | Encapsulate request as object | Undo/redo |
| **Iterator** | Sequential access to collection | for-each loops |
| **Template Method** | Algorithm skeleton with hooks | Abstract class methods |

## Unit 3: Concurrent Programming

**Thread Fundamentals:**
```
Creating threads:
- Java: extends Thread or implements Runnable
- Python: threading.Thread(target=func)
- C#: new Thread(ThreadStart)

Thread states: New → Runnable → Running → Blocked → Terminated
```

**Synchronization:**
- **Mutex:** Mutual exclusion lock
- **Semaphore:** Counting semaphore for resource pools
- **Monitor:** High-level synchronization (synchronized keyword)
- **Read-Write Lock:** Multiple readers, exclusive writer

**Concurrency Problems:**
- **Race Condition:** Two threads access shared data simultaneously
- **Deadlock:** Circular wait for resources
- **Starvation:** Thread never gets CPU time
- **Livelock:** Threads keep responding to each other

**Java Concurrency Utilities:**
```java
// Thread pool
ExecutorService pool = Executors.newFixedThreadPool(10);
Future<?> future = pool.submit(task);

// Concurrent collections
ConcurrentHashMap<String, Integer> map = new ConcurrentHashMap<>();

// Locks
Lock lock = new ReentrantLock();
lock.lock();
try { /* critical section */ } finally { lock.unlock(); }
```

## Unit 4: Database Connectivity

**JDBC (Java Database Connectivity):**
```java
Connection conn = DriverManager.getConnection(url, user, pass);
Statement stmt = conn.createStatement();
ResultSet rs = stmt.executeQuery("SELECT * FROM users");
while (rs.next()) {
    String name = rs.getString("name");
}
```

**ORM (Object-Relational Mapping):**
- **Hibernate/JPA:** Java ORM framework
- **Entity Framework:** .NET ORM
- **SQLAlchemy:** Python ORM
- **TypeORM:** TypeScript/JavaScript ORM

**N+1 Query Problem:** When ORM executes N additional queries for N items after the first query. Solved by eager loading (JOIN) or batch fetching.

## Unit 5: Web Programming

**Client-Side Technologies:**
- HTML5, CSS3, JavaScript/TypeScript
- React, Angular, Vue.js (frameworks)
- AJAX, Fetch API, WebSocket

**Server-Side Technologies:**
- Java: Spring Boot, Jakarta EE
- Python: Django, Flask, FastAPI
- C#: ASP.NET Core
- Node.js: Express.js, NestJS
- Go: Gin, Echo

**REST API Design:**
```
GET    /api/users        - List users
GET    /api/users/{id}   - Get user
POST   /api/users        - Create user
PUT    /api/users/{id}   - Update user
DELETE /api/users/{id}   - Delete user
```

**GraphQL:** Query language for APIs allowing clients to request exact data needed.

## Unit 6: Functional Programming

**Key Concepts:**
- **Pure Functions:** Same input → same output, no side effects
- **Immutability:** Objects cannot be modified after creation
- **First-Class Functions:** Functions as values
- **Higher-Order Functions:** Functions that take/return functions
- **Lazy Evaluation:** Defer computation until needed
- **Recursion:** Function that calls itself (instead of loops)

**Functional Operations:**
```javascript
// Map: Transform each element
const squared = [1,2,3].map(x => x*x);  // [1,4,9]

// Filter: Select elements
const even = [1,2,3,4].filter(x => x%2===0);  // [2,4]

// Reduce: Aggregate to single value
const sum = [1,2,3].reduce((acc, x) => acc + x, 0);  // 6

// FlatMap: Map then flatten
```

## Unit 7: Memory Management

| Language | Memory Model | Garbage Collection |
|----------|-------------|-------------------|
| Java | JVM heap/stack | Mark-Sweep, Generational, G1GC |
| C# | CLR managed heap | Generational, background |
| Python | Reference counting + GC | Cyclic reference collector |
| C/C++ | Manual allocation | None (malloc/free) |
| Rust | Ownership model | Compile-time (no runtime GC) |

**Memory Leaks:** Objects that are no longer needed but still referenced, preventing GC. Common causes: static collections, unclosed resources, listener registration.

---

## Important for TU Exams

**Common Programming Problems:**

1. **Singleton Pattern Implementation** (thread-safe, double-checked locking)
2. **Producer-Consumer** using threads and synchronization
3. **REST API Design** for CRUD operations
4. **Sorting Algorithm** implementations (QuickSort, MergeSort)
5. **Linked List Operations** (reversal, cycle detection)
6. **Database CRUD** using JDBC/JPA
7. **Observer Pattern** (event handling)
8. **Functional Programming** with map/filter/reduce

**Example: Singleton (Thread-Safe) - Java**
```java
public class Singleton {
    private static volatile Singleton instance;
    
    private Singleton() {}
    
    public static Singleton getInstance() {
        if (instance == null) {
            synchronized (Singleton.class) {
                if (instance == null) {
                    instance = new Singleton();
                }
            }
        }
        return instance;
    }
}
```

**Example: Producer-Consumer - Java**
```java
class SharedBuffer {
    private Queue<Integer> queue = new LinkedList<>();
    private int capacity;
    
    public synchronized void produce(int item) throws InterruptedException {
        while (queue.size() == capacity) wait();
        queue.add(item);
        notifyAll();
    }
    
    public synchronized int consume() throws InterruptedException {
        while (queue.isEmpty()) wait();
        int item = queue.poll();
        notifyAll();
        return item;
    }
}
```

---

## References

1. Gamma, E. et al. (1994). *Design Patterns: Elements of Reusable Object-Oriented Software*. Addison-Wesley.
2. Goetz, B. et al. (2006). *Java Concurrency in Practice*. Addison-Wesley.
3. Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley.
4. Martin, R.C. (2017). *Clean Architecture*. Prentice Hall.
5. Odersky, M. et al. (2016). *Programming in Scala*. Artima.
6. Bloch, J. (2018). *Effective Java*. Addison-Wesley.
7. Flanagan, D. (2020). *JavaScript: The Definitive Guide*. O'Reilly.
8. Richardson, L. & Ruby, S. (2007). *RESTful Web Services*. O'Reilly.

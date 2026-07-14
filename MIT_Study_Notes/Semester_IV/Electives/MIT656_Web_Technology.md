# MIT656 - Web Technology

## Course Overview
Web Technology covers the concepts, protocols, and technologies underlying the World Wide Web. It includes web architecture, front-end and back-end development, web standards, security, and modern web application frameworks.

## Course Objectives
- Understand web architecture and protocols (HTTP, HTTPS, DNS)
- Learn front-end technologies: HTML5, CSS3, JavaScript
- Explore server-side scripting and web frameworks
- Understand web services (REST, SOAP) and APIs
- Learn database integration with web applications
- Understand web security principles and best practices

---

## Topic 1: Web Fundamentals and Architecture

### Web Architecture Overview
- **Client-Server Model**: Browser (client) requests → Web server responds
- **Three-Tier Architecture**: Presentation (UI) → Logic (App) → Data (Database)
- **N-Tier Architecture**: Distributes across multiple servers

### Internet vs. World Wide Web
- **Internet**: Global network of interconnected computers
- **WWW**: Collection of hyperlinked documents accessed via Internet
- Web is an application running on the Internet

### Key Protocols

**HTTP (Hypertext Transfer Protocol)**
- Application layer protocol (TCP port 80)
- Stateless: Each request independent
- Request-Response cycle
- Methods: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS

**HTTPS (HTTP Secure)**
- HTTP over TLS/SSL (port 443)
- Provides encryption, integrity, authentication
- Uses digital certificates (X.509)

**HTTP Request Structure**
- Request Line: GET /index.html HTTP/1.1
- Headers: Host, User-Agent, Accept, Cookie, Authorization
- Body: (for POST/PUT)

**HTTP Response Structure**
- Status Line: HTTP/1.1 200 OK
- Headers: Content-Type, Content-Length, Set-Cookie, Cache-Control
- Body: HTML, JSON, XML, etc.

### HTTP Status Codes

| Code Range | Category | Example |
|------------|----------|---------|
| 1xx | Informational | 101 Switching Protocols |
| 2xx | Success | 200 OK, 201 Created |
| 3xx | Redirection | 301 Moved Permanently, 302 Found |
| 4xx | Client Error | 404 Not Found, 401 Unauthorized |
| 5xx | Server Error | 500 Internal Server Error, 503 Service Unavailable |

### URL Structure
```
scheme://domain:port/path?query#fragment
https://example.com:443/products?id=123#reviews
```

### Web Servers
- **Apache HTTP Server** - Most popular, modular, .htaccess
- **Nginx** - High performance, reverse proxy, load balancing
- **IIS (Internet Information Services)** - Windows, .NET integration
- **Node.js** - JavaScript-based server runtime
- **Tomcat** - Java servlet container

---

## Topic 2: Front-End Technologies

### HTML5 (HyperText Markup Language)

**Document Structure**
```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Page Title</title>
</head>
<body>
  <header>, <nav>, <main>, <section>, <article>, <aside>, <footer>
</body>
</html>
```

**New HTML5 Features**
- Semantic elements: `<header>`, `<nav>`, `<article>`, `<section>`, `<footer>`
- Form inputs: email, date, range, color, number
- Multimedia: `<video>`, `<audio>`, `<canvas>`, `<svg>`
- Local Storage, Session Storage
- Web Workers, Web Sockets, Geolocation API
- Drag and Drop API

### CSS3 (Cascading Style Sheets)

**CSS Selectors**
- Element: `p`, `h1`
- Class: `.class-name`
- ID: `#id-name`
- Attribute: `[type="text"]`
- Pseudo-class: `:hover`, `:nth-child()`, `:focus`
- Pseudo-element: `::before`, `::after`

**CSS Box Model**
- Content → Padding → Border → Margin
- `box-sizing: content-box` (default) vs `border-box`

**Layout Systems**
- **Flexbox** - One-dimensional layout (row/column)
  - `display: flex`, `justify-content`, `align-items`
- **CSS Grid** - Two-dimensional layout
  - `display: grid`, `grid-template-columns`, `grid-area`
- **Responsive Design** - Media queries, mobile-first approach

**CSS3 Features**
- Animations and transitions
- Gradients, shadows, rounded corners
- Transformations (rotate, scale, translate)
- Custom properties (CSS variables)
- Flexbox and Grid

### JavaScript (ES6+)

**Core Concepts**
- Variables: `var`, `let`, `const`
- Functions: arrow functions `() => {}`, callbacks, promises
- Objects and Arrays (destructuring, spread operator)
- Classes and inheritance
- Modules (import/export)
- Template literals

**DOM Manipulation**
- `document.getElementById()`, `querySelector()`
- `element.addEventListener()`
- `element.innerHTML`, `element.classList`
- Creating/appending nodes

**AJAX and Fetch API**
- Asynchronous JavaScript and XML
- `fetch(url)` with Promises
- `async/await` syntax
- XMLHttpRequest (older)

**ES6+ Features**
- Promises and async/await
- Map, Filter, Reduce
- Arrow functions
- Destructuring assignment
- Spread/rest operators
- Optional chaining (`?.`), nullish coalescing (`??`)

### Front-End Frameworks

| Framework | Type | Key Features |
|-----------|------|-------------|
| **React** | Library | Virtual DOM, JSX, Component-based, Hooks |
| **Vue.js** | Framework | Reactive data binding, Single-file components |
| **Angular** | Framework | TypeScript, Dependency injection, RxJS |
| **Svelte** | Compiler | No virtual DOM, Compiled, Reactive |

### Responsive Web Design
- **Mobile-first**: Design for mobile first, enhance for desktop
- **Media queries**: `@media (max-width: 768px) { ... }`
- **Fluid grids**: Percentage-based, `fr` units
- **Flexible images**: `max-width: 100%`
- **Viewport meta tag**: `<meta name="viewport" content="width=device-width, initial-scale=1">`

---

## Topic 3: Server-Side Technologies

### Server-Side Scripting Languages

| Language | Framework | Use Case |
|----------|-----------|----------|
| **PHP** | Laravel, Symfony, WordPress | CMS, e-commerce |
| **Node.js** | Express.js, Nest.js | Real-time apps, APIs |
| **Python** | Django, Flask, FastAPI | Data-driven apps |
| **Java** | Spring Boot, Java EE | Enterprise apps |
| **Ruby** | Ruby on Rails | Rapid prototyping |
| **ASP.NET** | .NET Core | Enterprise, Windows |

### RESTful Web Services

**REST Principles**
1. **Stateless** - Each request contains all needed info
2. **Client-Server** - Separation of concerns
3. **Cacheable** - Responses can be cached
4. **Uniform Interface** - Consistent resource naming
5. **Layered System** - Intermediary servers possible
6. **Code on Demand** (optional) - Server sends executable code

**REST API Design**
- Resources as nouns: `/users`, `/products/123`
- HTTP methods: GET (read), POST (create), PUT (update), DELETE (delete)
- Status codes for responses
- Versioning: `/api/v1/users`
- Pagination, filtering, sorting: `?page=1&limit=10&sort=name`

**Data Formats**
- **JSON**: Lightweight, preferred for APIs
- **XML**: Verbose, used in legacy/SOAP
- **YAML**: Human-readable, config files

### SOAP (Simple Object Access Protocol)
- XML-based message protocol
- WSDL (Web Services Description Language)
- Envelope, Header, Body structure
- Enterprise integrations, banking systems

### GraphQL
- Query language for APIs (Facebook)
- Client specifies exact data needs
- Single endpoint, no over-fetching
- Schema + Resolvers

### Session Management
- **Cookies**: Client-side storage, sent with every request
- **Server-side Sessions**: Store session data on server
- **JWT (JSON Web Tokens)**: Stateless authentication
- **OAuth / OpenID Connect**: Third-party auth

---

## Topic 4: Database Integration

### Database Connectivity

**Server-Side Database Access**
- **PHP**: MySQLi, PDO
- **Node.js**: MySQL2, Mongoose (MongoDB), Prisma
- **Python**: SQLAlchemy, Django ORM
- **Java**: JDBC, Hibernate, JPA

### SQL vs NoSQL

| Feature | SQL (Relational) | NoSQL (Non-relational) |
|---------|------------------|----------------------|
| Data Model | Tables (rows/columns) | Documents, key-value, graph, wide-column |
| Schema | Fixed schema | Dynamic schema |
| ACID | Strong ACID | BASE (Basically Available, Soft state, Eventually consistent) |
| Scaling | Vertical (scale up) | Horizontal (scale out) |
| Examples | MySQL, PostgreSQL, SQL Server | MongoDB, Redis, Cassandra, Neo4j |

### ORM (Object-Relational Mapping)
- Maps database tables to programming objects
- **Active Record** (Rails, Laravel): Model directly maps to table
- **Data Mapper** (Hibernate, SQLAlchemy): Separate persistence layer
- Benefits: CRUD operations, migrations, relationships

### Database Design for Web
- **Normalization**: Reduce redundancy (1NF, 2NF, 3NF)
- **Indexing**: Speed up queries
- **Connection Pooling**: Reuse database connections
- **Query Optimization**: Explain plans, avoid N+1 problem
- **Caching**: Reduce database load (Redis, Memcached)

---

## Topic 5: Web Security

### OWASP Top 10 (2021) - Web Focus

1. **Broken Access Control** - Users access unauthorized resources
   - Fix: Enforce role-based access, deny by default

2. **Cryptographic Failures** - Weak encryption, exposed data
   - Fix: Use HTTPS, encrypt sensitive data at rest

3. **Injection** - SQL, NoSQL, OS, LDAP injection
   - Fix: Parameterized queries, input validation, prepared statements

4. **Insecure Design** - Missing security controls in design
   - Fix: Threat modeling, security requirements

5. **Security Misconfiguration** - Default credentials, debug enabled
   - Fix: Hardening guides, automated scanning

6. **Vulnerable Components** - Outdated libraries
   - Fix: Regular updates, dependency scanning

7. **Authentication Failures** - Weak passwords, session hijacking
   - Fix: MFA, strong password policy, secure sessions

8. **Data Integrity Failures** - Deserialization attacks
   - Fix: Signed/encrypted serialized objects

9. **Logging/Monitoring Failures** - No detection of breaches
   - Fix: Centralized logging, alerting

10. **SSRF (Server Side Request Forgery)** - Server makes unintended requests
    - Fix: Validate/restrict server-side URLs

### Cross-Site Scripting (XSS)
- Attacker injects malicious scripts into web pages
- **Types**: Stored, Reflected, DOM-based
- **Prevention**: Output encoding, Content Security Policy (CSP), input validation

### Cross-Site Request Forgery (CSRF)
- Attacker tricks user into performing unwanted actions
- **Prevention**: CSRF tokens, SameSite cookies, Referer header checking

### HTTPS and SSL/TLS
- Certificate validation (CA-signed certificates)
- TLS handshake: Client Hello → Server Hello → Certificate → Key Exchange
- HSTS (HTTP Strict Transport Security)
- Let's Encrypt: Free automated certificates

### Authentication Best Practices
- **Password Hashing**: bcrypt, argon2, PBKDF2 (not MD5, SHA-1)
- **Multi-Factor Authentication (MFA)** - Require second factor
- **Session Management**: HTTP-only cookies, secure flag, timeout
- **JWT**: Short expiry, signature verification, refresh tokens
- **OAuth 2.0**: Authorization framework (Google login, Facebook login)

---

## Topic 6: Modern Web Development and Emerging Trends

### Progressive Web Apps (PWA)
- Web apps that behave like native apps
- Features: Offline support (Service Workers), Push notifications, Installable
- Manifest file for app-like installation

### Single Page Applications (SPA)
- Entire app loads in one page, dynamic content updates
- Frameworks: React, Vue, Angular
- Client-side routing (React Router, Vue Router)
- Challenges: SEO (use SSR), initial load time

### Server-Side Rendering (SSR)
- Pages rendered on server, sent as HTML
- Better SEO, faster initial load
- Frameworks: Next.js (React), Nuxt.js (Vue), Sapper (Svelte)

### Static Site Generators (SSG)
- Pre-build HTML pages at build time
- Fastest performance, easy deployment
- Tools: Gatsby, Hugo, Jekyll, 11ty

### JAMstack Architecture
- **J**avaScript + **A**PIs + **M**arkup
- Static assets served via CDN
- Dynamic functionality via APIs
- Better performance, security, scaling

### Web Components
- Custom reusable HTML elements
- Technologies: Custom Elements, Shadow DOM, HTML Templates
- Framework-agnostic, native browser support

### WebSockets
- Full-duplex communication over single TCP connection
- Real-time applications: chat, gaming, live feeds
- Socket.IO library for fallback support

### Web Assembly (Wasm)
- Binary instruction format for browser
- Near-native performance
- Languages: C, C++, Rust compiled to Wasm
- Use cases: games, video editing, scientific computing

### Microservices Architecture
- Small, independent services communicating via APIs
- Each service has its own database
- API Gateway pattern
- Containerized with Docker + Kubernetes

### DevOps and Deployment
- **CI/CD**: Continuous Integration/Continuous Deployment
- **Version Control**: Git, GitHub, GitLab
- **Containerization**: Docker, Docker Compose
- **Cloud Platforms**: AWS, Azure, Google Cloud, Vercel, Netlify
- **Monitoring**: Google Analytics, Sentry, New Relic

---

## Important Exam Questions

1. Explain HTTP request-response cycle with structure of request and response.
2. Compare HTTP and HTTPS. How does TLS handshake work?
3. Explain HTTP methods: GET, POST, PUT, DELETE, PATCH with use cases.
4. Describe the HTML5 document structure and new semantic elements.
5. Explain CSS Box Model and compare Flexbox vs Grid layout.
6. What is the DOM? How does JavaScript interact with it?
7. Explain AJAX, Fetch API, and async/await for asynchronous requests.
8. Compare React, Angular, and Vue.js front-end frameworks.
9. Explain RESTful API design principles with an example.
10. Compare SQL and NoSQL databases. When would you use each?
11. Describe the OWASP Top 10 vulnerabilities (focus on web: SQL injection, XSS, CSRF).
12. How does a three-tier web architecture work? Draw and explain.
13. Explain session management techniques: cookies, server sessions, JWT.
14. What is responsive web design? Explain mobile-first approach and media queries.
15. Compare Server-Side Rendering (SSR) vs Client-Side Rendering (CSR) vs Static Site Generation (SSG).
16. Explain WebSockets and their use in real-time applications.
17. What is the Same-Origin Policy? How does CORS work?
18. Describe Progressive Web Apps (PWAs) and their key features.
19. Explain OAuth 2.0 and JWT authentication flow.
20. What is the JAMstack? How does it differ from traditional web architecture?

---

## Key Definitions

| Term | Definition |
|------|------------|
| **URL** | Uniform Resource Locator |
| **URI** | Uniform Resource Identifier |
| **DNS** | Domain Name System resolves names to IPs |
| **HTTP** | Hypertext Transfer Protocol |
| **HTTPS** | HTTP over TLS/SSL |
| **DOM** | Document Object Model (browser's representation of HTML) |
| **AJAX** | Asynchronous JavaScript and XML |
| **JSON** | JavaScript Object Notation |
| **REST** | Representational State Transfer |
| **SOAP** | Simple Object Access Protocol |
| **API** | Application Programming Interface |
| **CORS** | Cross-Origin Resource Sharing |
| **CSRF** | Cross-Site Request Forgery |
| **XSS** | Cross-Site Scripting |
| **JWT** | JSON Web Token |
| **SSR** | Server-Side Rendering |
| **SPA** | Single Page Application |
| **PWA** | Progressive Web App |
| **CDN** | Content Delivery Network |
| **ORM** | Object-Relational Mapping |

---

## References

1. Flanagan, D. (2020). *JavaScript: The Definitive Guide*. 7th Ed., O'Reilly.
2. Duckett, J. (2014). *HTML and CSS: Design and Build Websites*. Wiley.
3. Duckett, J. (2015). *JavaScript and JQuery*. Wiley.
4. Fielding, R. (2000). *Architectural Styles and the Design of Network-based Software Architectures*. (REST dissertation)
5. MDN Web Docs. *HTML, CSS, JavaScript Reference* (developer.mozilla.org).
6. OWASP Foundation. *OWASP Top 10 - 2021*.
7. Haverbeke, M. (2018). *Eloquent JavaScript*. 3rd Ed., No Starch Press.
8. Resig, J. & Bibeault, B. (2016). *Secrets of the JavaScript Ninja*. 2nd Ed., Manning.
9. Fowler, M. (2002). *Patterns of Enterprise Application Architecture*. Addison-Wesley.
10. Bass, L., Weber, I. & Zhu, L. (2015). *DevOps: A Software Architect's Perspective*. Addison-Wesley.

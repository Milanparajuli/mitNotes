# MIT551 - Distributed and Cloud Computing

## Course Overview

**Credits:** 3  
**Total Hours:** 45  
**Course Type:** Core  
**Instructor:** [Faculty Name]  
**Prerequisites:** Computer Networks, Operating Systems

This course covers the fundamentals of distributed and cloud computing paradigms, including cloud architecture, virtualization, resource management, concurrency models, and emerging cloud technologies. Students will gain both theoretical understanding and practical knowledge of major cloud platforms and distributed computing concepts.

---

## Table of Contents

1. [Unit 1: Introduction to Cloud Computing](#unit-1-introduction-to-cloud-computing)
2. [Unit 2: Cloud Ecosystem](#unit-2-cloud-ecosystem)
3. [Unit 3: Parallel and Distributed Computing](#unit-3-parallel-and-distributed-computing)
4. [Unit 4: Cloud Access Networks](#unit-4-cloud-access-networks)
5. [Unit 5: Cloud Resource Management](#unit-5-cloud-resource-management)
6. [Unit 6: Concurrency](#unit-6-concurrency)
7. [Unit 7: Emerging Clouds](#unit-7-emerging-clouds)
8. [Important for TU Exams](#important-for-tu-exams)
9. [Numerical Problems](#numerical-problems)
10. [References](#references)

---

## Unit 1: Introduction to Cloud Computing (4 Hrs)

### 1.1 What is Cloud Computing?

Cloud computing is the on-demand delivery of computing resources—servers, storage, databases, networking, software, analytics, and intelligence—over the internet ("the cloud") on a pay-as-you-go basis.

**Key Characteristics (NIST Definition):**
- **On-demand self-service:** Users can provision resources automatically without human interaction
- **Broad network access:** Resources available over the network via standard mechanisms
- **Resource pooling:** Computing resources pooled to serve multiple consumers using multi-tenant model
- **Rapid elasticity:** Resources can be scaled rapidly outward and inward
- **Measured service:** Resource usage monitored, controlled, and reported providing transparency

**Deployment Models:**
```
┌─────────────────────────────────────────────────────┐
│                  Deployment Models                   │
├──────────────┬──────────────┬───────────────────────┤
│   Public     │   Private    │        Hybrid         │
│  Cloud       │   Cloud      │        Cloud          │
├──────────────┼──────────────┼───────────────────────┤
│ Third-party  │ Organization │ Combination of public │
│ provider     │ owned &      │ and private,         │
│ serves       │ operated     │ orchestrated         │
│ general      │ for internal │ together              │
│ public       │ use only     │                       │
└──────────────┴──────────────┴───────────────────────┘
```

**Service Models:**

```
┌──────────────────────────────────────────────────────────┐
│                     ON-PREMISES                           │
├──────────────────────────────────────────────────────────┤
│ Applications | Data | Runtime | Middleware | OS          │
├──────────────────────────────────────────────────────────┤
│ Virtualization | Servers | Storage | Networking          │
└──────────────────────────────────────────────────────────┘
                           ▼
┌──────────────────────────────────────────────────────────┐
│  IaaS (Infrastructure as a Service)                      │
├──────────────────────────────────────────────────────────┤
│ User manages: Applications, Data, Runtime, Middleware, OS│
│ Provider manages: Virtualization, Servers, Storage, Net  │
└──────────────────────────────────────────────────────────┘
                           ▼
┌──────────────────────────────────────────────────────────┐
│  PaaS (Platform as a Service)                            │
├──────────────────────────────────────────────────────────┤
│ User manages: Applications, Data                         │
│ Provider manages: Runtime, Middleware, OS, Virtualization│
│ Servers, Storage, Networking                              │
└──────────────────────────────────────────────────────────┘
                           ▼
┌──────────────────────────────────────────────────────────┐
│  SaaS (Software as a Service)                            │
├──────────────────────────────────────────────────────────┤
│ User manages: Nothing (uses application)                 │
│ Provider manages: Everything                             │
└──────────────────────────────────────────────────────────┘
```

### 1.2 Impact of Cloud Computing

| Area | Impact |
|------|--------|
| **Business** | Reduced CAPEX, faster time-to-market, global reach |
| **IT Operations** | Automated provisioning, reduced maintenance |
| **Innovation** | Access to advanced tech (AI, ML, Big Data) |
| **Cost Structure** | OPEX model instead of CAPEX |
| **Scalability** | Elastic resources matching demand |
| **Collaboration** | Global team collaboration enabled |

**Benefits:**
- Cost efficiency (pay only for what you use)
- Unlimited storage and compute capacity
- Automatic software updates
- Device and location independence
- Disaster recovery and business continuity
- Security (at provider's data centers)

**Challenges:**
- Internet connectivity dependency
- Limited control over infrastructure
- Vendor lock-in risks
- Data security and privacy concerns
- Regulatory compliance issues
- Downtime and service outages

### 1.3 Ethics in Cloud Computing

**Key Ethical Issues:**

1. **Data Privacy:** Who owns the data stored in the cloud? Under whose jurisdiction does it fall?
2. **Data Security:** Encryption standards, access controls, breach notification protocols
3. **Data Sovereignty:** Data stored in different countries with different laws (GDPR, CLOUD Act)
4. **Environmental Impact:** Energy consumption of massive data centers
5. **Digital Divide:** Unequal access to cloud resources between developed and developing nations
6. **Surveillance:** Cloud providers potentially accessing user data
7. **Intellectual Property:** Who owns AI models trained on cloud infrastructure?

**Ethical Principles for Cloud Computing:**
- **Transparency:** Clear communication about data handling practices
- **Accountability:** Providers must take responsibility for data protection
- **Fairness:** Equal access and non-discriminatory practices
- **Privacy by Design:** Privacy considerations integrated into system design
- **Sustainability:** Minimizing environmental footprint

### 1.4 Virtualization

**Definition:** Virtualization is the process of creating a virtual (rather than actual) version of something, including virtual computer hardware platforms, storage devices, and computer network resources.

**Types of Virtualization:**

```
TYPES OF VIRTUALIZATION
│
├── Server Virtualization
│   ├── Full Virtualization
│   │   └── Hypervisor simulates complete hardware
│   │   └── Guest OS is unaware of virtualization
│   │   └── Examples: VMware ESXi, Microsoft Hyper-V
│   │
│   ├── Para-Virtualization
│   │   └── Guest OS modified to interface with hypervisor
│   │   └── Better performance than full virtualization
│   │   └── Example: Xen
│   │
│   └── OS-Level Virtualization (Containers)
│       └── Shares host OS kernel
│       └── Lightweight, fast startup
│       └── Examples: Docker, LXC
│
├── Storage Virtualization
│   └── Pooling physical storage from multiple devices
│   └── Examples: SAN, NAS
│
├── Network Virtualization
│   └── Virtual LANs (VLANs), Virtual Private Networks (VPNs)
│   └── Software-Defined Networking (SDN)
│
└── Desktop Virtualization
    └── Remote desktop sessions hosted on servers
    └── VDI (Virtual Desktop Infrastructure)
```

**Hypervisor Types:**

| Type | Description | Example |
|------|-------------|---------|
| **Type 1 (Bare Metal)** | Runs directly on hardware | VMware ESXi, Xen, KVM |
| **Type 2 (Hosted)** | Runs on host OS | VirtualBox, VMware Workstation |

**Containerization vs Virtual Machines:**

```
┌─────────────────────┐  ┌─────────────────────┐
│      VM             │  │     Container        │
├─────────────────────┤  ├─────────────────────┤
│ App A  │ App B      │  │ App A │ App B        │
│ Guest  │ Guest      │  │───────│───────        │
│ OS     │ OS         │  │ Shared Host OS       │
│ Hypervisor          │  │ Container Engine     │
│ Host OS             │  │ Host OS              │
│ Hardware            │  │ Hardware             │
└─────────────────────┘  └─────────────────────┘
│ Heavy, GBs startup   │  │ Lightweight, MBs    │
│ Complete isolation   │  │ Process isolation   │
│ Slower boot (mins)   │  │ Instant boot (secs) │
```

---

## Unit 2: Cloud Ecosystem (6 Hrs)

### 2.1 Major Cloud Providers

#### Amazon Web Services (AWS)
- **Launched:** 2006
- **Market Share:** ~32% (largest)
- **Global Infrastructure:** 30+ regions, 96+ availability zones
- **Key Services:**
  - Compute: EC2 (Elastic Compute Cloud), Lambda (serverless)
  - Storage: S3 (Simple Storage Service), EBS, Glacier
  - Database: RDS, DynamoDB, Aurora
  - Networking: VPC, CloudFront (CDN), Route 53 (DNS)
  - AI/ML: SageMaker, Rekognition, Polly
  - Analytics: EMR, Redshift, Athena

**Pricing Model:** Pay-as-you-go, Reserved Instances (1-3 years), Spot Instances

#### Microsoft Azure
- **Launched:** 2010
- **Market Share:** ~23%
- **Global Infrastructure:** 60+ regions
- **Key Services:**
  - Compute: Virtual Machines, Azure Functions
  - Storage: Blob Storage, Azure Files
  - Database: Azure SQL Database, Cosmos DB
  - Networking: Virtual Network, Azure DNS
  - AI/ML: Azure Machine Learning, Cognitive Services

**Pricing Model:** Pay-as-you-go, Reserved VMs, Hybrid Benefit

#### Google Cloud Platform (GCP)
- **Launched:** 2008 (App Engine), 2011 (GCP)
- **Market Share:** ~11%
- **Global Infrastructure:** 30+ regions
- **Key Services:**
  - Compute: Compute Engine, Cloud Functions, GKE (Kubernetes)
  - Storage: Cloud Storage, Persistent Disk
  - Database: Cloud SQL, Bigtable, Firestore
  - Networking: VPC, Cloud CDN, Cloud DNS
  - AI/ML: Vertex AI, TensorFlow, AutoML
  - Big Data: BigQuery, Dataflow, Pub/Sub

**Pricing Model:** Pay-as-you-go, Committed Use Contracts, Preemptible VMs

```
CLOUD MARKET SHARE (as of 2025)
┌─────────────────────────────────────────────────────────┐
│ AWS ████████████████████████████████  32%               │
│ Azure ████████████████████████        23%               │
│ GCP ████████████                     11%               │
│ Alibaba ██████                        6%                │
│ Others ██████████                     28%               │
└─────────────────────────────────────────────────────────┘
```

### 2.2 Vendor Lock-in

**Definition:** Vendor lock-in occurs when a customer becomes dependent on a vendor's products and services and cannot migrate to another vendor without substantial costs, legal implications, or technical incompatibilities.

**Causes of Vendor Lock-in:**
- **Proprietary APIs:** Using vendor-specific APIs for cloud services
- **Data egress costs:** High charges for moving data out of the cloud
- **Managed services:** Platform-specific services like AWS DynamoDB, Azure Cosmos DB
- **Data format:** Using proprietary data formats or storage systems
- **Integration:** Deep integration with vendor-specific tools and services

**Mitigation Strategies:**
1. Use open standards and open-source technologies
2. Design for multi-cloud or hybrid cloud architecture
3. Containerize applications (Docker, Kubernetes)
4. Implement abstraction layers
5. Use portable database technologies
6. Negotiate data portability SLAs
7. Regular backup and export of data

### 2.3 Interoperability

**Definition:** Interoperability in cloud computing refers to the ability of different cloud systems, platforms, and services to work together, exchange information, and use each other's capabilities seamlessly.

**Levels of Interoperability:**

| Level | Description | Example |
|-------|-------------|---------|
| **Technical** | Network protocols, APIs, data formats | REST APIs, JSON, XML |
| **Syntactic** | Common data formats and languages | Cloud-init, Terraform |
| **Semantic** | Common meaning of exchanged data | Standardized metadata |
| **Organizational** | Business processes alignment | Federated identity management |

**Standards for Cloud Interoperability:**
- **OCCI (Open Cloud Computing Interface):** Standard API for management tasks
- **CIMI (Cloud Infrastructure Management Interface):** Standard for managing cloud infrastructure
- **TOSCA (Topology and Orchestration Specification for Cloud Applications):** Describes cloud applications
- **OpenStack:** Open-source cloud platform for interoperability
- **Terraform:** Infrastructure as Code for multi-cloud management
- **Kubernetes:** Container orchestration across clouds

### 2.4 Service Level Agreements (SLAs)

**Definition:** An SLA is a commitment between a cloud service provider and a customer that defines the level of service expected, including metrics, responsibilities, and remedies.

**Key SLA Components:**
- **Service Description:** Scope and nature of services
- **Performance Metrics:** Uptime, latency, throughput
- **Availability Guarantees:** Usually 99.9% to 99.999%
- **Credits/Remedies:** Compensation for SLA breaches
- **Exclusions:** Scheduled maintenance, force majeure
- **Monitoring and Reporting:** How performance is measured
- **Termination Conditions:** When the SLA can be terminated

**Typical Cloud SLAs:**

| Provider | Compute SLA | Storage SLA | Database SLA |
|----------|-------------|-------------|--------------|
| **AWS** | 99.99% (multi-AZ) | 99.99% (S3 Standard) | 99.95% (RDS single-AZ) |
| **Azure** | 99.95% (single VM) | 99.99% (RA-GRS) | 99.99% (SQL DB) |
| **GCP** | 99.99% (multi-zone) | 99.99% (Standard) | 99.95% (Cloud SQL) |

**SLA Calculation Example:**
```
Monthly Uptime % = (Total Minutes - Downtime Minutes) / Total Minutes × 100

If a service has SLA of 99.9%:
Annual Downtime = 365 × 24 × 60 × (1 - 0.999) = 525.6 minutes ≈ 8.76 hours
Monthly Downtime ≈ 43.8 minutes

Credit Structure (typical):
99.0% - 99.9% → 10% credit
95.0% - 99.0% → 25% credit
< 95.0% → 50% credit
```

---

## Unit 3: Parallel and Distributed Computing (5 Hrs)

### 3.1 Elements of Parallel Computing

**Definition:** Parallel computing uses multiple processing elements simultaneously to solve a computational problem faster.

**Flynn's Taxonomy:**

```
                    Single Instruction     Multiple Instruction
                    ────────────────────   ─────────────────────
Single Data Stream  │ SISD                 │ MISD               │
                    │ (Single-core CPU)    │ (Fault-tolerant)   │
                    ├──────────────────────┼─────────────────────┤
Multiple Data       │ SIMD                 │ MIMD               │
Streams             │ (GPU, Vector)        │ (Multi-core CPU)   │
                    └──────────────────────┴─────────────────────┘
```

**Parallel Computing Models:**

1. **Shared Memory Model:** Multiple processors share a common memory space
   - UMA (Uniform Memory Access): All memory access equally fast
   - NUMA (Non-Uniform Memory Access): Access time varies by memory location

2. **Distributed Memory Model:** Each processor has its own private memory
   - Communication via message passing (MPI)
   - No shared address space

3. **Hybrid Model:** Combination of shared and distributed memory

**Amdahl's Law:**
```
Speedup = 1 / ((1 - P) + P/N)

Where:
P = Proportion of program that can be parallelized
N = Number of processors
```

**Example:** If 80% of a program is parallelizable (P = 0.8):
```
With 4 processors: Speedup = 1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5x
With 16 processors: Speedup = 1 / (0.2 + 0.8/16) = 1 / 0.25 = 4x
```

**Gustafson's Law:**
```
Scaled Speedup = P × N + (1 - P)
Where problem size scales with number of processors
```

### 3.2 Elements of Distributed Computing

**Definition:** A distributed system is a collection of independent computers that appears to users as a single coherent system.

**Key Characteristics:**
- **Concurrency:** Multiple components run concurrently
- **No Global Clock:** Each node has its own clock
- **Independent Failures:** Components can fail independently
- **Heterogeneity:** Different hardware, OS, protocols
- **Transparency:** System hides distribution from users

**Types of Transparency (ISO Reference Model):**

| Transparency | Description |
|-------------|-------------|
| Access | Hide differences in data representation |
| Location | Hide where resource is located |
| Migration | Hide that resource may move |
| Relocation | Hide that resource may move while in use |
| Replication | Hide that resource is replicated |
| Concurrency | Hide that resource is shared |
| Failure | Hide failure and recovery of resource |
| Persistence | Hide whether resource is in memory/disk |

**Distributed System Models:**

```
TOPOLOGIES
│
├── Client-Server
│   └── Clients request, servers respond
│
├── Peer-to-Peer (P2P)
│   └── All nodes are equal, both client and server
│
├── Three-Tier
│   └── Presentation → Application → Database
│
├── N-Tier
│   └── Multiple layers for scalability
│
└── Microservices
    └── Small, independent, loosely coupled services
```

**CAP Theorem (Brewer's Theorem):**
```
In any distributed data store, only two of three guarantees can be achieved:
│
│   Consistency (C) ←→ Availability (A)
│         ↕                ↕
│       (CP)             (AP)
│         ↕                ↕
│   Partition Tolerance (P)
│
├── CP Systems: Bank transactions, distributed databases
├── AP Systems: DNS, CDN, Social media feeds
├── CA Systems: (Not realistic in distributed systems)
```

### 3.3 Communication in Distributed Systems

**Communication Paradigms:**

1. **Remote Procedure Call (RPC):**
   - Client calls remote function as if local
   - Marshaling/unmarshaling of parameters
   - Synchronous by nature

2. **Message Passing:**
   - Explicit send/receive operations
   - MPI (Message Passing Interface) standard
   - Supports point-to-point and collective operations

3. **Message Queuing:**
   - Asynchronous communication
   - Persistent messages
   - Examples: RabbitMQ, Apache Kafka, AWS SQS

4. **Shared Memory:**
   - Distributed Shared Memory (DSM)
   - Pages migrated across nodes

**Clock Synchronization:**
- **Lamport's Logical Clocks:** Captures happens-before relationship
- **Vector Clocks:** Captures causal relationships
- **Network Time Protocol (NTP):** Synchronizes real-time clocks
  - Accuracy: ~1-50ms on LAN
  - Stratum levels for hierarchy

### 3.4 Distributed System Architectures

**Architectural Styles:**

| Style | Description | Example |
|-------|-------------|---------|
| **Layered** | Organized in layers | OSI Model |
| **Object-based** | Objects communicate through ORB | CORBA |
| **Resource-based** | Resources identified by URIs | REST |
| **Event-based** | Components publish/subscribe | Kafka, MQTT |

---

## Unit 4: Cloud Access Networks (9 Hrs)

### 4.1 TCP Congestion Control

**Congestion:** Occurs when the load on the network exceeds its capacity, causing packet loss and degraded performance.

**TCP Congestion Control Algorithms:**

```
TCP Congestion Control State Machine:

┌─────────────────────┐
│       Slow Start    │
│   (cwnd doubles    │
│    every RTT)       │
└─────────┬───────────┘
          │ ssthresh reached
          ▼
┌─────────────────────┐
│  Congestion Avoidance│
│  (cwnd += 1/cwnd    │
│   per ACK)          │
└─────────┬───────────┘
          │ Packet loss detected
          ▼
┌─────────────────────┐
│ Fast Recovery       │
│ (ssthresh = cwnd/2 │
│  cwnd = ssthresh)   │
└─────────────────────┘
```

**Key Terms:**
- **cwnd:** Congestion window size (sender's window)
- **rwnd:** Receiver's advertised window
- **ssthresh:** Slow start threshold
- **RTT:** Round Trip Time
- **MSS:** Maximum Segment Size

**Phases of TCP Congestion Control:**

1. **Slow Start:**
   - cwnd starts at 1 MSS
   - cwnd doubles every RTT (exponential growth)
   - Until ssthresh is reached or packet loss occurs

2. **Congestion Avoidance:**
   - Linear growth: cwnd += 1 MSS per RTT
   - Additive Increase Multiplicative Decrease (AIMD)

3. **Fast Retransmit:**
   - After 3 duplicate ACKs, retransmit lost segment
   - Don't wait for timeout

4. **Fast Recovery:**
   - After fast retransmit, reduce cwnd but avoid slow start
   - ssthresh = cwnd/2, cwnd = ssthresh + 3

**TCP Variants:**

| Variant | Key Feature | Use Case |
|---------|-------------|----------|
| **TCP Reno** | Fast retransmit + recovery | Standard |
| **TCP NewReno** | Better multiple loss handling | Improved Reno |
| **TCP Cubic** | Cubic growth function, better for high-BW | Linux default |
| **TCP BBR** | Model-based, not loss-based | Google's algorithm |
| **TCP Vegas** | Uses RTT to predict congestion | Low-latency |

**Example TCP Throughput Calculation:**
```
TCP Throughput ≈ (MSS × √(3/2)) / (RTT × √(p))

Where p = packet loss rate

Example: MSS = 1460 bytes, RTT = 100ms, p = 0.01 (1% loss)
Throughput = (1460 × 1.225) / (0.1 × 0.1) = 1788.5 / 0.01 = 178,850 bytes/sec ≈ 1.43 Mbps
```

### 4.2 Software-Defined Networking (SDN)

**Definition:** SDN is an approach to networking that separates the control plane (decision-making) from the data plane (forwarding), enabling centralized network management and programmability.

**Traditional vs SDN Architecture:**

```
Traditional Network:
┌─────────────────────────────────────────────┐
│ Control Plane & Data Plane on each device   │
│                                             │
│ Router 1    Router 2    Router 3           │
│ [CP+DP]     [CP+DP]     [CP+DP]            │
│ Distributed decision-making                 │
└─────────────────────────────────────────────┘

SDN Architecture:
┌─────────────────────────────────────────────┐
│  SDN Controller (Centralized Control Plane) │
├─────────────────────────────────────────────┤
│  OpenFlow Protocol                          │
├──────────┬──────────┬───────────────────────┤
│ Switch 1 │ Switch 2 │ Switch 3             │
│ [DP only]│ [DP only]│ [DP only]            │
└──────────┴──────────┴───────────────────────┘
```

**Three Layers of SDN:**

1. **Application Layer:** Network applications (firewall, load balancer, monitoring)
2. **Control Layer:** SDN Controller (POX, OpenDaylight, Ryu, ONOS)
3. **Infrastructure Layer:** Physical/virtual switches (OpenFlow-enabled)

**OpenFlow Protocol:**
- Standard communication protocol between control and data plane
- Flow tables on switches match packets and specify actions
- Actions: Forward, Drop, Modify header, Send to controller

**Benefits of SDN:**
- Centralized network management
- Programmable network configuration
- Improved network utilization
- Faster innovation in networking
- Better security through centralized policy enforcement

### 4.3 Storage Area Networks (SAN)

**Definition:** A SAN is a dedicated, high-speed network that provides block-level storage access to servers.

**SAN Architecture:**

```
┌─────────────────────────────────────────────────────────┐
│                     SAN Network                          │
│                                                         │
│  ┌──────┐  ┌──────┐  ┌──────┐  ┌──────┐              │
│  │Server│  │Server│  │Server│  │Server│  (Servers)     │
│  └──┬───┘  └──┬───┘  └──┬───┘  └──┬───┘              │
│     │         │         │         │                    │
│     └─────────┴─────────┴─────────┘                    │
│                    │                                    │
│         ┌──────────┴──────────┐                        │
│         │   SAN Switch/Fabric  │                        │
│         └──────────┬──────────┘                        │
│                    │                                    │
│     ┌──────────────┼──────────────┐                    │
│     │              │              │                    │
│  ┌──┴───┐     ┌────┴────┐    ┌───┴───┐               │
│  │Storage│     │ Storage │    │Storage│  (Storage      │
│  │Array 1│     │ Array 2 │    │Array 3│   Arrays)      │
│  └───────┘     └─────────┘    └───────┘               │
└─────────────────────────────────────────────────────────┘
```

**SAN Protocols:**

| Protocol | Speed | Topology |
|----------|-------|----------|
| **Fibre Channel (FC)** | 2/4/8/16/32 Gbps | Switched fabric |
| **FCoE (FC over Ethernet)** | 10/40/100 Gbps | Converged network |
| **iSCSI** | 1/10/40 Gbps | IP network |
| **NVMe-oF** | 32/64/128 Gbps | RDMA network |

**SAN vs NAS vs DAS:**

| Feature | DAS | NAS | SAN |
|---------|-----|-----|-----|
| Access | Block | File | Block |
| Protocol | SATA, SAS | NFS, CIFS | FC, iSCSI |
| Sharing | Single server | Multiple clients | Multiple servers |
| Performance | High | Medium | Very High |
| Cost | Low | Medium | High |

### 4.4 Content Delivery Networks (CDN)

**Definition:** A CDN is a geographically distributed network of proxy servers and data centers that delivers content to users with high availability and performance.

**How CDN Works:**

```
User Request Flow:

① User requests content (e.g., video)
       │
       ▼
② DNS resolves to nearest CDN edge server
       │
       ▼
③ Edge server checks cache
   ├── Cache HIT → Serve from cache (fast)
   └── Cache MISS → 
        │
        ▼
    ④ Origin server → Cache content → Serve user
```

**CDN Components:**
- **Edge Servers:** Geographically distributed cache servers
- **Origin Server:** Source of the original content
- **DNS System:** Routes users to nearest edge server
- **Load Balancer:** Distributes traffic among edge servers
- **Cache Engine:** Stores and serves cached content

**CDN Caching Strategies:**
1. **Pull CDN:** Edge pulls content from origin on cache miss
2. **Push CDN:** Content pre-pushed to edge servers
3. **Dynamic Acceleration:** Optimizes routes for dynamic content

**Popular CDN Providers:**
- **CloudFront** (AWS)
- **Cloudflare**
- **Akamai**
- **Fastly**
- **Azure CDN**
- **Google Cloud CDN**

### 4.5 Vehicular Ad-hoc Networks (VANET)

**Definition:** VANET is a technology that uses moving vehicles as nodes in a network to create a mobile ad hoc network for communication among vehicles and roadside infrastructure.

**VANET Architecture:**
```
┌─────────────────────────────────────────────────────────┐
│                    VANET Architecture                     │
│                                                         │
│  ┌───┐    V2V     ┌───┐    V2V     ┌───┐              │
│  │V1 │◄─────────►│V2 │◄─────────►│V3 │  (V2V Comm)    │
│  └─┬─┘            └─┬─┘            └─┬─┘              │
│    │                │                │                  │
│    │    V2I         │    V2I         │    V2I           │
│    └────────────────┼────────────────┘                  │
│                     │                                   │
│              ┌──────┴──────┐                            │
│              │    RSU       │  (Roadside Unit)          │
│              │ (Gateway)    │                            │
│              └──────┬──────┘                            │
│                     │                                   │
│              ┌──────┴──────┐                            │
│              │  Cloud/     │                            │
│              │  Internet   │                            │
│              └─────────────┘                            │
└─────────────────────────────────────────────────────────┘
```

**Communication Types:**
- **V2V (Vehicle-to-Vehicle):** Direct communication between vehicles
- **V2I (Vehicle-to-Infrastructure):** Vehicle to roadside units
- **V2C (Vehicle-to-Cloud):** Vehicle to cloud servers
- **V2X (Vehicle-to-Everything):** All types combined

**VANET Characteristics:**
- Highly dynamic topology (high-speed vehicles)
- Predictable mobility patterns (roads, traffic)
- Short connection duration
- Variable network density
- Energy is not a constraint
- Safety-critical applications

**VANET Applications:**
- Collision warning systems
- Traffic management and optimization
- Emergency vehicle notification
- Infotainment and multimedia
- Autonomous driving support

---

## Unit 5: Cloud Resource Management (10 Hrs)

### 5.1 Resource Management Overview

**Definition:** Cloud resource management involves the efficient allocation, scheduling, and management of cloud computing resources (CPU, memory, storage, network) to meet service objectives while optimizing utilization.

**Resource Management Challenges:**
- Heterogeneous resources
- Dynamic workloads
- Multi-tenancy
- Performance isolation
- Energy efficiency
- SLA compliance

### 5.2 Scheduling Algorithms

**Definitions:**
- **Scheduling:** The process of assigning tasks to resources over time
- **Job:** A unit of work submitted by a user
- **Task:** A sub-unit of a job that can be scheduled
- **Node/Resource:** A machine that can execute tasks

**Scheduling Objectives:**
- Minimize makespan (total completion time)
- Maximize resource utilization
- Minimize response time
- Fairness among users/jobs
- Energy efficiency
- Meeting deadlines

**Common Scheduling Algorithms:**

| Algorithm | Description | Advantages | Disadvantages |
|-----------|-------------|------------|---------------|
| **FCFS** | First Come First Served | Simple, fair in order | Convoy effect |
| **SJF** | Shortest Job First | Minimizes avg. wait | Starvation of long jobs |
| **Round Robin** | Time quantum per job | Fair, no starvation | Context switching overhead |
| **Priority** | Higher priority first | Prioritizes critical jobs | Starvation possible |
| **Min-Min** | Assign smallest task to fastest resource | Good makespan | Biases small tasks |
| **Max-Min** | Assign largest task to fastest resource | Better for large tasks | Large tasks dominate |

**Min-Min and Max-Min Algorithms:**

```
Min-Min Algorithm:
1. For each task, find minimum completion time on any resource
2. Select task with overall minimum completion time
3. Assign it to corresponding resource
4. Update resource ready time
5. Repeat until all tasks scheduled

Max-Min Algorithm:
1. For each task, find minimum completion time on any resource
2. Select task with overall MAXIMUM completion time
3. Assign it to corresponding resource
4. Update resource ready time
5. Repeat until all tasks scheduled
```

### 5.3 Delay Scheduling

**Definition:** Delay scheduling is a technique used in data-intensive cluster computing (like Hadoop/Spark) where a job's task is delayed for a short time to improve data locality.

**Key Idea:** Instead of launching a task on any available slot, wait for a slot on a node that has local data, improving performance.

**Delay Scheduling Algorithm (Hadoop):**

```
For each job with pending tasks:
  If (node has local data for job):
    Launch task immediately
  Else:
    If (job's skip count < threshold):
      Skip this scheduling opportunity (wait)
      Increment skip count
    Else:
      Launch non-local task
```

**Benefits:**
- 2x-5x improvement in throughput
- Significantly better data locality
- Reduced network bandwidth usage

**Types of Locality:**
- **Node-local:** Data on same node
- **Rack-local:** Data on same rack (different node)
- **Off-rack:** Data on different rack

### 5.4 Resource Bundling

**Definition:** Resource bundling is the practice of grouping different types of resources (CPU, memory, storage, network) together into bundles for allocation, rather than allocating each resource independently.

**Strategies for Resource Bundling:**

1. **Static Bundling:** Fixed resource combinations (e.g., AWS instance types)
2. **Dynamic Bundling:** Resources combined based on workload requirements
3. **VM-based Bundling:** Resources allocated as VMs with predefined configurations

**Advantages:**
- Simplified resource management
- Guaranteed resource proportions
- Predictable performance

**Disadvantages:**
- Wastage due to imbalanced requirements
- Less flexibility

**Resource Bundling Formulation:**
```
Given: Resource types R₁, R₂, ..., Rₙ
A bundle B = (r₁, r₂, ..., rₙ) where rᵢ is amount of resource Rᵢ

Resource utilization:
U = (used resources) / (bundled resources)

Goal: Maximize U while meeting workload demands
```

### 5.5 Combinatorial Auctions for Resource Allocation

**Definition:** A combinatorial auction (CA) is a type of auction where participants can bid on combinations of items (packages) rather than individual items. In cloud computing, this is used for allocating bundles of resources.

**Characteristics:**
- Bidders bid on resource packages (e.g., 4 CPUs + 8GB RAM + 100GB storage)
- Winner determination finds the set of bids that maximizes revenue
- Allows bidders to express complementarity between resources

**Combinatorial Auction Process:**

```
① Bidders submit bids on resource packages
        │
        ▼
② Auctioneer collects all bids
        │
        ▼
③ Winner Determination Problem (WDP):
   - Select set of non-overlapping bids
   - Maximize total revenue/value
   - NP-hard problem
        │
        ▼
④ Compute payments (Vickrey-Clarke-Groves - VCG)
        │
        ▼
⑤ Allocate resources to winning bidders
```

**Winner Determination Problem (WDP):**
```
Maximize Σ bᵢ(S) × xᵢ
Subject to:
  Σ xᵢ ≤ 1 for each item (no double allocation)
  xᵢ ∈ {0, 1} for each bid i

Where: bᵢ(S) = bid value for package S, xᵢ = 1 if bid wins
```

**VCG Mechanism:**
- Payments based on opportunity cost
- Ensures truthful bidding (incentive compatible)
- Payment = (value of others without you) - (value of others with you)

**Applications in Cloud:**
- AWS EC2 Spot Instances
- Resource allocation in federated clouds
- VM placement optimization

---

## Unit 6: Concurrency (8 Hrs)

### 6.1 Communicating Sequential Processes (CSP)

**Definition:** CSP is a formal language for describing patterns of interaction in concurrent systems, developed by C.A.R. Hoare.

**Key Concepts:**
- **Processes:** Independent sequential components that communicate
- **Channels:** Communication medium between processes
- **Events:** Atomic interactions
- **Synchronization:** Communication is synchronous (both processes must be ready)

**CSP Notation:**
```
Process = Event₁ → Event₂ → Process              (Sequential composition)
Process = Event₁ → Process₁ □ Event₂ → Process₂  (Choice)
Process = P || Q                                  (Parallel composition)
Process = P ||| Q                                 (Interleaving)
Process = P \ Events                              (Hiding)

Example - Simple Buffer:
COPY = in?x → out!x → COPY
```

**Channel Operations:**
- **Send (1):** `channel!value` - Output to channel
- **Receive (?):** `channel?variable` - Input from channel

**Applications of CSP:**
- Formal verification of concurrent systems
- Designing deadlock-free protocols
- Model checking
- Go language goroutines and channels are inspired by CSP

**CSP Example: Producer-Consumer:**
```
PRODUCER = produce → buffer!item → PRODUCER
CONSUMER = buffer?item → consume → CONSUMER
BUFFER = (in?x → out!x → BUFFER) 
SYSTEM = PRODUCER || BUFFER || CONSUMER
```

### 6.2 Bulk Synchronous Parallel (BSP)

**Definition:** BSP is a parallel computing model proposed by Leslie Valiant, where computation proceeds in a series of supersteps, each consisting of parallel computation, communication, and barrier synchronization.

**BSP Structure:**

```
Superstep 1        Superstep 2        Superstep 3
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Computation   │  │ Computation   │  │ Computation   │
│ (local)       │  │ (local)       │  │ (local)       │
├──────────────┤  ├──────────────┤  ├──────────────┤
│ Communication │  │ Communication │  │ Communication │
│ (message      │  │ (message      │  │ (message      │
│  exchange)    │  │  exchange)    │  │  exchange)    │
├──────────────┤  ├──────────────┤  ├──────────────┤
│ Barrier Sync  │  │ Barrier Sync  │  │ Barrier Sync  │
└──────────────┘  └──────────────┘  └──────────────┘
```

**BSP Parameters:**
- **p:** Number of processors
- **g:** Communication bandwidth (ratio of computation to communication speed)
- **l:** Barrier synchronization latency
- **s:** Computation speed

**BSP Cost Model:**
```
Cost of a superstep = w + g × h + l

Where:
w = Maximum computation time across processors
h = Maximum number of words sent/received by any processor
g = Communication cost per word
l = Synchronization cost

Total cost = Σ(wᵢ + g × hᵢ + l) for all supersteps
```

**BSP Advantages:**
- Simple cost model
- Deadlock-free communication
- Easy to reason about
- Good for iterative algorithms

### 6.3 Petri Nets

**Definition:** A Petri net is a mathematical modeling language for the description of distributed systems, consisting of places, transitions, and arcs.

**Components:**

```
┌────────────────────────────────────────────────────────┐
│ Petri Net Elements                                      │
│                                                         │
│ Places (○) - Represent states/conditions               │
│ Transitions (■) - Represent events/actions             │
│ Arcs (→) - Connect places to transitions and vice      │
│ Tokens (●) - Mark places, represent current state      │
│                                                         │
│ Example: Simple Petri Net                               │
│                                                         │
│    ○───→■───→○                                         │
│    p1    t1   p2                                        │
│    [●]        [ ]                                       │
│                                                         │
│ Firing t1 moves token from p1 to p2                     │
└────────────────────────────────────────────────────────┘
```

**Formal Definition:**
```
Petri Net = (P, T, F, W, M₀)

P = Set of places
T = Set of transitions (P ∩ T = ∅)
F ⊆ (P × T) ∪ (T × P) = Flow relation (arcs)
W: F → ℕ⁺ = Weight function
M₀: P → ℕ = Initial marking
```

**Firing Rule:**
1. Transition t is enabled if each input place has at least W(p,t) tokens
2. Firing t consumes tokens from input places and produces tokens in output places

**Petri Net Properties:**
- **Reachability:** Can a given marking be reached?
- **Boundedness:** Is the number of tokens in each place limited?
- **Liveness:** Can every transition eventually fire?
- **Deadlock:** A state where no transition is enabled

**Types of Petri Nets:**
| Type | Feature |
|------|---------|
| Regular PN | All arcs have weight 1 |
| Colored PN | Tokens have data values |
| Timed PN | Transitions have time delays |
| Stochastic PN | Firing times are random |
| Hierarchical PN | Subnets for modularity |

**Petri Net Example - Dining Philosophers:**
```
Two philosophers, two forks:

    P1 (thinking) → T1 (hungry) → P2 (has left fork)
                                      │
                                      ├→ T2 (eat) ← P3 (has right fork)
                                      │
                                      P4 (eating) → T3 (done) → P1
```

### 6.4 Critical Sections

**Definition:** A critical section is a segment of code that accesses shared resources (variables, files, etc.) and must not be executed by more than one process at a time.

**Requirements for Critical Section Solutions:**
1. **Mutual Exclusion:** Only one process can execute in the critical section at a time
2. **Progress:** If no process is in the critical section, any process requesting entry must be able to proceed
3. **Bounded Waiting:** There must be a limit on how many times other processes can enter their critical sections after a process has made a request

**Software Solutions:**

**Dekker's Algorithm (Two Processes):**
```
flag[0] = false, flag[1] = false
turn = 0    // shared variable

Process 0:
  flag[0] = true
  while (flag[1]) {
    if (turn == 1) {
      flag[0] = false
      while (turn == 1) { }  // busy wait
      flag[0] = true
    }
  }
  // Critical Section
  turn = 1
  flag[0] = false
```

**Peterson's Algorithm (Two Processes):**
```
flag[0] = false, flag[1] = false
turn = 0    // shared variable

Process 0:
  flag[0] = true
  turn = 1
  while (flag[1] && turn == 1) { }  // busy wait
  // Critical Section
  flag[0] = false
```

**Hardware Solutions:**
- **Test-and-Set:** Atomic instruction that reads and writes a memory location
- **Compare-and-Swap:** Atomic compare and conditional swap
- **Mutual Exclusion Locks (Mutex):** OS-provided synchronization primitive
- **Semaphores:** Counting semaphores for resource management

**Semaphore Solution:**
```
semaphore mutex = 1

Process i:
  wait(mutex):    // P operation
    while (mutex ≤ 0) { }  // busy wait
    mutex--
  // Critical Section
  signal(mutex):  // V operation
    mutex++
```

### 6.5 Deadlocks

**Definition:** A deadlock is a situation where two or more competing processes are each waiting for the other to release a resource, causing all to be blocked indefinitely.

**Coffman Conditions (Necessary for Deadlock):**
1. **Mutual Exclusion:** Resources cannot be shared
2. **Hold and Wait:** Processes hold allocated resources while waiting for others
3. **No Preemption:** Resources cannot be forcibly taken away
4. **Circular Wait:** There exists a circular chain of processes, each waiting for a resource held by the next

**Deadlock Handling Strategies:**

| Strategy | Description | Example |
|----------|-------------|---------|
| **Prevention** | Ensure at least one Coffman condition fails | Ensure all resources requested at once |
| **Avoidance** | Predict and avoid deadlock states | Banker's Algorithm |
| **Detection** | Allow deadlock, then recover | Wait-for graph detection |
| **Ignore** | Assume deadlocks won't happen | Ostrich Algorithm (Used by most OS) |

**Banker's Algorithm (Deadlock Avoidance):**
```
Data structures:
- Available[m]: Available resources of each type
- Max[n][m]: Maximum demand of each process
- Allocation[n][m]: Currently allocated to each process
- Need[n][m] = Max[n][m] - Allocation[n][m]: Remaining need

Safety Algorithm:
1. Work = Available, Finish[i] = false for all i
2. Find i where Finish[i] == false && Need[i] ≤ Work
3. If found: Work = Work + Allocation[i], Finish[i] = true, go to 2
4. If all Finish[i] == true, system is safe
```

**Deadlock Detection using Wait-for Graph:**
```
A cycle in the wait-for graph indicates deadlock.

Wait-for Graph:
    P1 ──→ P2
     ↑     │
     │     │
     └─────┘
     
Cycle exists: P1 waiting for P2, P2 waiting for P1 → DEADLOCK
```

### 6.6 Consensus Protocol

**Definition:** Consensus is a fundamental problem in distributed computing where multiple processes must agree on a single value despite failures.

**Consensus Requirements:**
1. **Agreement:** All correct processes must agree on the same value
2. **Validity:** The agreed value must be proposed by some process
3. **Termination:** All correct processes eventually decide
4. **Integrity:** No process decides more than once

**FLP Impossibility Result:**
- In an asynchronous system, consensus is impossible to achieve deterministically if even one process can fail by crashing
- Practical systems overcome this using:
  - Failure detectors
  - Randomization
  - Timing assumptions (partially synchronous)

**Consensus Algorithms:**

```
┌─────────────────────────────────────────────────────────┐
│                 Consensus Algorithms                     │
├─────────────────────────────────────────────────────────┤
│                                                         │
│   Paxos (Lamport, 1989):                                │
│   - Roles: Proposer, Acceptor, Learner                  │
│   - Phases: Prepare/Promise, Accept/Accepted            │
│   - Handles crash failures                              │
│                                                         │
│   Raft (Ongaro, 2014):                                  │
│   - Leader-based consensus                              │
│   - Log replication with commit index                   │
│   - Understandable alternative to Paxos                 │
│                                                         │
│   PBFT (Practical Byzantine Fault Tolerance):           │
│   - Handles Byzantine failures (malicious nodes)        │
│   - Requires 3f + 1 nodes for f faulty nodes            │
│                                                         │
│   ZooKeeper Atomic Broadcast (ZAB):                     │
│   - Used in Apache ZooKeeper                            │
│   - Crash fault-tolerant                                │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Raft Consensus Algorithm - Detailed:**

```
Raft States:
┌────────────────┐
│   Follower     │──(timeout)──→┌────────────────┐
│ (default)      │              │   Candidate    │
│                │←────(higher term)─────────────│
└────────────────┘              └───────┬────────┘
       ↑                               │
       │                               │ (majority vote)
       │                               ▼
       └───(discover higher term)───┌────────────────┐
                                    │    Leader      │
                                    │                │
                                    └────────────────┘

Leader Responsibilities:
1. Handle all client requests
2. Replicate log entries to followers
3. Send heartbeats to maintain authority
```

### 6.7 Load Balancing

**Definition:** Load balancing is the process of distributing workloads across multiple computing resources to optimize resource utilization, maximize throughput, minimize response time, and avoid overload.

**Types of Load Balancers:**
1. **Hardware LB:** Dedicated devices (F5, Citrix)
2. **Software LB:** HAProxy, Nginx, Apache
3. **DNS-based:** Round-robin DNS
4. **Cloud-based:** AWS ELB, Google LB, Azure LB

**Load Balancing Algorithms:**

| Algorithm | Description | When to Use |
|-----------|-------------|-------------|
| **Round Robin** | Distributes requests sequentially | Simple, similar workloads |
| **Weighted RR** | More capable servers get more requests | Heterogeneous servers |
| **Least Connections** | Send to server with fewest active connections | Varying request durations |
| **Least Response Time** | Send to server with fastest response | Performance-critical |
| **IP Hash** | Client IP determines server | Session persistence |
| **Consistent Hashing** | Minimizes remapping when servers change | Caching, distributed systems |

**Load Balancing in Cloud:**
- **VM Load Balancing:** Distribute VMs across physical hosts
- **Service Load Balancing:** Distribute requests across service instances
- **Network Load Balancing:** Distribute network traffic

**Metrics for Load Balancing:**
- CPU utilization
- Memory usage
- Network bandwidth
- Response time
- Request count
- Connection count

---

## Unit 7: Emerging Clouds (3 Hrs)

### 7.1 Machine Learning on Cloud

**Definition:** ML on cloud refers to using cloud computing resources and services to develop, train, and deploy machine learning models at scale.

**ML Cloud Services:**

| Service Type | AWS | Azure | GCP |
|-------------|-----|-------|-----|
| **ML Platform** | SageMaker | Azure ML | Vertex AI |
| **Vision** | Rekognition | Computer Vision | Vision AI |
| **NLP** | Comprehend | Text Analytics | Natural Language |
| **Speech** | Polly, Transcribe | Speech Services | Speech-to-Text |
| **AutoML** | AutoML | Automated ML | AutoML |

**Cloud ML Workflow:**
```
Data Collection → Data Prep → Train Model → Deploy → Monitor
       │            │            │           │        │
       ▼            ▼            ▼           ▼        ▼
   Cloud Storage  ETL Jobs   GPU Clusters  API/GW   CloudWatch/
                               (Spot,       + LB     Stackdriver
                                TPUs)
```

**Benefits of ML on Cloud:**
- GPU/TPU access without capital investment
- Scalable training infrastructure
- Managed ML services (SageMaker, Vertex AI)
- Pre-trained models and APIs
- MLOps and model management

### 7.2 Quantum Computing

**Definition:** Quantum computing uses quantum-mechanical phenomena (superposition, entanglement, interference) to perform computations.

**Key Concepts:**

```
Classical Bit (0 or 1)    Quantum Bit (Qubit - superposition)
    ┌─────┐                    ┌─────┐
    │  0  │                    │ α│0⟩+β│1⟩│
    │  or  │                    │ α²+β²=1 │
    │  1  │                    │         │
    └─────┘                    └─────────┘
```

**Quantum Gates:**
- **Hadamard (H):** Creates superposition
- **Pauli-X:** Quantum NOT gate
- **CNOT:** Controlled NOT (entanglement)
- **Toffoli:** Controlled-controlled NOT

**Quantum Computing Models:**
1. **Gate Model:** Quantum circuits with qubits and gates
2. **Adiabatic:** Quantum annealing (D-Wave)
3. **Topological:** Braiding of anyons (Microsoft)

**Quantum Cloud Services:**
- **Amazon Braket** (AWS)
- **Azure Quantum** (Microsoft)
- **Quantum Engine** (GCP)
- **IBM Quantum Experience**

**Applications:**
- Cryptography (Shor's algorithm)
- Optimization problems
- Drug discovery and molecular simulation
- Financial modeling
- Machine learning

### 7.3 Vehicular Clouds

**Definition:** A vehicular cloud is a network of vehicles that share their computing, storage, and sensing resources to provide cloud-like services.

**Vehicular Cloud Architecture:**

```
┌─────────────────────────────────────────────────────────┐
│                  Vehicular Cloud                          │
│                                                         │
│  Service Layer: Traffic Mgmt, Safety, Infotainment      │
├─────────────────────────────────────────────────────────┤
│  Virtualization Layer: Resource Pooling, Orchestration  │
├─────────────────────────────────────────────────────────┤
│  Physical Layer: Vehicles, RSUs, Sensors                │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Vehicle 1  Vehicle 2  Vehicle 3  ...  Vehicle N        │
│  [CPU]      [CPU]      [CPU]            [CPU]           │
│  [Storage]  [Storage]  [Storage]        [Storage]       │
│  [Sensors]  [Sensors]  [Sensors]        [Sensors]       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

**Types of Vehicular Clouds:**
1. **Static VC:** Parked vehicles used as infrastructure
2. **Dynamic VC:** Moving vehicles form temporary cloud
3. **Hybrid VC:** Combination of static and dynamic

**Challenges:**
- High mobility and dynamic topology
- Short connection duration
- Variable resource availability
- Security and privacy
- Incentive mechanisms

---

## Important for TU Exams

### Short Answer Questions (2-4 marks)

**Q1. Define cloud computing and list its essential characteristics.**

Cloud computing is the on-demand delivery of computing resources over the internet on a pay-as-you-go basis. Essential characteristics (NIST): On-demand self-service, broad network access, resource pooling, rapid elasticity, and measured service.

**Q2. What is virtualization? Explain Type 1 and Type 2 hypervisors.**

Virtualization creates virtual versions of computing resources. Type 1 (Bare Metal) hypervisors run directly on hardware (VMware ESXi, Xen). Type 2 (Hosted) hypervisors run on a host operating system (VirtualBox, VMware Workstation). Type 1 offers better performance and is used in data centers.

**Q3. Explain vendor lock-in in cloud computing.**

Vendor lock-in occurs when a customer becomes dependent on a specific cloud provider's proprietary services, making migration to another provider costly or technically difficult. Causes include proprietary APIs, data egress costs, and managed services like AWS DynamoDB.

**Q4. What is CAP Theorem?**

CAP Theorem (Brewer's) states that in any distributed data store, only two of three guarantees can be achieved simultaneously: Consistency (all nodes see same data), Availability (every request receives a response), and Partition Tolerance (system continues despite network partitions). Distributed systems must choose between CP and AP.

**Q5. What is an SLA? What are typical uptime guarantees?**

A Service Level Agreement is a contract between provider and customer defining service quality. Typical guarantees: 99.9% ("three nines" = 8.76 hrs downtime/year), 99.99% ("four nines" = 52.56 min/year), 99.999% ("five nines" = 5.26 min/year).

**Q6. Define CSP and its key components.**

Communicating Sequential Processes (CSP) is a formal language for describing concurrent systems. Key components: Processes (independent sequential components), Channels (communication medium), Events (atomic interactions), and Synchronization (synchronous communication).

**Q7. What is a deadlock? List Coffman conditions.**

A deadlock is a state where processes are each waiting for others to release resources, causing all to be blocked. Coffman conditions: 1) Mutual Exclusion, 2) Hold and Wait, 3) No Preemption, 4) Circular Wait.

**Q8. Explain the concept of Petri Nets.**

A Petri Net is a mathematical modeling tool for distributed systems consisting of Places (states), Transitions (events), Arcs (connections), and Tokens (marking). Transitions fire when all input places have sufficient tokens, consuming and producing tokens.

**Q9. What is SDN and how does it differ from traditional networking?**

Software-Defined Networking separates the control plane from the data plane. In traditional networking, each device has both planes. In SDN, a centralized controller manages the control plane while switches handle only data forwarding using OpenFlow protocol.

**Q10. What is a CDN and how does it work?**

A Content Delivery Network is a geographically distributed network of proxy servers that delivers content with high availability. Users are routed to the nearest edge server. If content is cached, it's served directly; otherwise, it's fetched from origin and cached.

**Q11. Explain BSP model.**

Bulk Synchronous Parallel (BSP) is a parallel computing model where computation proceeds in supersteps. Each superstep consists of: 1) Local computation, 2) Communication, 3) Barrier synchronization. Cost = w + g×h + l per superstep.

**Q12. What is the FLP impossibility result?**

The FLP (Fischer, Lynch, Paterson) impossibility result proves that in an asynchronous distributed system, consensus cannot be achieved deterministically if even one process can crash. Practical systems overcome this using failure detectors or timing assumptions.

**Q13. Explain delay scheduling in Hadoop.**

Delay scheduling improves data locality by waiting for a node with local data rather than launching a task on any available slot. If a job's skip count exceeds a threshold, it launches a non-local task. This improves throughput by 2-5x.

**Q14. What are combinatorial auctions in cloud resource management?**

Combinatorial auctions allow bidders to bid on packages of resources (CPU, memory, storage) rather than individual items. The Winner Determination Problem selects bids to maximize revenue. VCG mechanism ensures truthful bidding.

**Q15. Explain Raft consensus.**

Raft is a consensus algorithm for managing replicated logs. It elects a leader who handles all client requests and replicates log entries. Nodes are in one of three states: Follower, Candidate, or Leader. Raft is more understandable than Paxos.

### Long Answer Questions (8-15 marks)

**Q16. Compare and contrast AWS, Azure, and GCP. Discuss their key services and pricing models.**

AWS (launched 2006, ~32% market share) offers EC2, S3, RDS, Lambda, and SageMaker. Pricing: pay-as-you-go, Reserved (1-3 years), Spot Instances.

Azure (launched 2010, ~23% market share) offers VMs, Blob Storage, SQL Database, Functions, ML. Pricing: pay-as-you-go, Reserved VMs, Hybrid Benefit for existing Microsoft licenses.

GCP (launched 2008/2011, ~11% market share) offers Compute Engine, Cloud Storage, BigQuery, GKE, Vertex AI. Pricing: pay-as-you-go, Committed Use Contracts, Preemptible VMs for batch workloads.

**Key differences:**
- AWS has the broadest service portfolio and global infrastructure (30+ regions)
- Azure has best integration with Microsoft enterprise tools
- GCP excels in data analytics (BigQuery) and Kubernetes (GKE)
- AWS pricing is most complex; GCP is most transparent
- Azure has the strongest hybrid cloud offering (Azure Stack)

**Q17. Explain the TCP congestion control mechanism in detail. Describe AIMD, Slow Start, and Fast Recovery.**

TCP congestion control uses a congestion window (cwnd) to control sending rate. The algorithm has four phases:

1. **Slow Start:** cwnd starts at 1 MSS and doubles every RTT (exponential growth) until ssthresh is reached or loss detected.

2. **Congestion Avoidance:** After reaching ssthresh, cwnd increases linearly (cwnd += 1/cwnd per ACK). This is AIMD phase.

3. **Fast Retransmit:** Upon receiving 3 duplicate ACKs, the sender retransmits the lost segment without waiting for timeout.

4. **Fast Recovery:** After Fast Retransmit, ssthresh is set to cwnd/2, and cwnd is set to ssthresh + 3. This avoids going back to Slow Start.

AIMD (Additive Increase Multiplicative Decrease): cwnd increases by 1 per RTT and decreases by half on loss. This ensures fairness and stability.

**Q18. Discuss the Banker's Algorithm for deadlock avoidance with an example.**

Banker's Algorithm prevents deadlock by ensuring the system remains in a safe state. It uses these data structures:
- Available[m]: Available resources of each type
- Max[n][m]: Maximum demand of each process
- Allocation[n][m]: Currently allocated resources
- Need[n][m] = Max - Allocation

**Example:**
5 processes P0-P4, 3 resource types A (10), B (5), C (7)

```
Allocation:    Max:          Need:          Available:
    A  B  C    A  B  C       A  B  C       A  B  C
P0  0  1  0    7  5  3       7  4  3       3  3  2
P1  2  0  0    3  2  2       1  2  2
P2  3  0  2    9  0  2       6  0  0
P3  2  1  1    2  2  2       0  1  1
P4  0  0  2    4  3  3       4  3  1
```

Safety check: P1 needs (1,2,2) ≤ Available (3,3,2) → allocate, release. P3 needs (0,1,1) ≤ Available (5,3,2) → allocate, release. Continue until all finish → safe state.

**Q19. Explain the major scheduling algorithms used in cloud computing. Compare Min-Min and Max-Min.**

Cloud scheduling algorithms:

1. **FCFS:** Jobs in order of arrival. Simple but causes convoy effect.
2. **SJF:** Shortest job first. Minimizes average wait time but causes starvation.
3. **Round Robin:** Time quantum per job. Fair with no starvation but high overhead.
4. **Priority:** Critical jobs first. May cause starvation of low-priority jobs.
5. **Min-Min:** For each task, find minimum completion time on any resource. Select the task with minimum overall completion time. Good makespan but biases small tasks.
6. **Max-Min:** Similar but selects the task with maximum completion time. Better for large tasks.

**Comparison:**
- Min-Min favors short tasks, leading to shorter makespan for mixed workloads
- Max-Min ensures large tasks don't starve
- Min-Min may leave large tasks waiting for fast resources
- Max-Min provides better load balancing overall

**Q20. Explain the concepts of Consistency, Availability, and Partition Tolerance. Give examples of CP, AP, and CA systems.**

**Consistency (C):** All nodes see the same data simultaneously. After a write, all reads return the updated value.

**Availability (A):** Every request receives a response (success or failure). The system remains operational even if some nodes fail.

**Partition Tolerance (P):** The system continues to function despite network partitions where nodes cannot communicate.

**System Types:**
- **CP System (Consistency + Partition Tolerance):** Prioritizes consistency over availability during partitions. Example: Traditional databases, HBase, ZooKeeper.
- **AP System (Availability + Partition Tolerance):** Prioritizes availability, may return stale data. Example: DNS, CDN, Cassandra, CouchDB.
- **CA System (Consistency + Availability):** Not realistic in distributed systems because partitions are inevitable. Example: Single-node databases.

**Q21. Discuss virtual machine scheduling in cloud data centers. Explain the concept of resource bundling.**

VM scheduling assigns virtual machines to physical machines (PMs) in data centers. Objectives: minimize active PMs, balance load, meet SLA requirements.

**VM Scheduling Approaches:**
- **Greedy First-Fit:** Assign VM to first PM with sufficient resources
- **Best-Fit:** Assign to PM that will have least remaining resources
- **Worst-Fit:** Assign to PM with most remaining resources
- **Constraint-based:** Multi-dimensional bin packing

**Resource Bundling:** Allocating fixed combinations of resources (CPU, memory, storage, network) as bundles rather than individually.

**Example:** AWS instance types are bundles:
- t2.micro: 1 vCPU, 1 GB RAM
- t2.medium: 2 vCPU, 4 GB RAM
- m5.large: 2 vCPU, 8 GB RAM

Benefits: Simplified management, predictable performance. Disadvantage: wastage if workload demands don't match bundle ratios.

**Q22. Explain Petri Nets with an example. How are they used for modeling concurrent systems?**

Petri Nets model concurrent systems using Places (states), Transitions (actions), Arcs, and Tokens (current state).

**Example: Producer-Consumer Model:**
```
Places: P1 (Producer ready), P2 (Buffer empty), P3 (Buffer full), P4 (Consumer ready)
Transitions: T1 (Produce), T2 (Consume)

Initial Marking: P1[●], P2[●], P4[●]

Firing Sequence:
- T1 fires if P1 and P2 have tokens → puts token in P3
- T2 fires if P3 and P4 have tokens → puts tokens in P1, P2, P4
```

**Properties Analyzed:**
- **Boundedness:** Buffer size is limited (no infinite tokens)
- **Liveness:** Transitions can always eventually fire
- **Reachability:** All states are reachable from initial state
- **Deadlock-freedom:** System cannot reach a dead state

**Q23. Discuss the ethical implications of cloud computing.**

Key ethical issues in cloud computing:

1. **Data Privacy and Consent:** Cloud providers may access, analyze, or share user data. Need transparent policies and user consent.

2. **Data Sovereignty:** Data stored across jurisdictions leads to conflicts between different legal regimes (GDPR vs CLOUD Act).

3. **Environmental Impact:** Cloud data centers consume massive energy. Ethical obligation to use renewable energy and efficient cooling.

4. **Digital Divide:** Cloud benefits may not reach developing regions with poor internet infrastructure, widening inequality.

5. **Lock-in and Monopoly:** Dominant providers create dependency, limiting customer freedom and competition.

6. **Surveillance Potential:** Government access to cloud data raises constitutional and human rights concerns.

7. **Algorithmic Bias:** ML models trained on cloud infrastructure can perpetuate societal biases.

**Mitigations:** Encryption, transparency reports, data localization, open standards, green computing initiatives.

**Q24. Explain the Raft consensus algorithm in detail.**

Raft is a consensus algorithm designed for understandability. It manages a replicated log across multiple servers.

**Server States:**
1. **Follower:** Default state, receives updates from leader
2. **Candidate:** Contends for leadership during elections
3. **Leader:** Handles all client requests, manages log replication

**Leader Election:**
- Followers have random election timeouts (150-300ms)
- Timeout → Candidate → requests votes from other nodes
- Wins if majority votes → becomes Leader
- Leader sends heartbeats to maintain authority

**Log Replication:**
1. Client sends request to Leader
2. Leader appends entry to its log
3. Leader sends AppendEntries RPC to Followers
4. Follower appends entry and acknowledges
5. Once majority acknowledges, Leader commits entry
6. Leader notifies Followers of commit

**Safety Properties:**
- **Election Safety:** At most one leader per term
- **Leader Append-Only:** Leader never overwrites entries
- **Log Matching:** If two logs have same index/term, they are identical
- **Leader Completeness:** Committed entries in previous terms survive

---

## Numerical Problems

### Problem 1: TCP Throughput Calculation

**Problem:** Calculate TCP throughput for the following scenario:
- MSS = 1460 bytes
- RTT = 150ms
- Packet loss rate = 0.001 (0.1%)

**Solution:**
```
TCP Throughput = (MSS × √(3/2)) / (RTT × √(p))
 = (1460 × 1.225) / (0.15 × √0.001)
 = 1788.5 / (0.15 × 0.0316)
 = 1788.5 / 0.00474
 = 377,342 bytes/sec
 = 377,342 × 8 / 10⁶ = 3.02 Mbps
```

### Problem 2: Amdahl's Law

**Problem:** A program takes 100 seconds to run on a single processor. 70% of the program can be parallelized. Calculate the speedup with 4, 8, and 16 processors.

**Solution:**
```
P = 0.7 (parallelizable fraction)

4 processors: Speedup = 1 / ((1-0.7) + 0.7/4) = 1 / (0.3 + 0.175) = 1 / 0.475 = 2.1x
8 processors: Speedup = 1 / (0.3 + 0.7/8) = 1 / (0.3 + 0.0875) = 1 / 0.3875 = 2.58x
16 processors: Speedup = 1 / (0.3 + 0.7/16) = 1 / (0.3 + 0.04375) = 1 / 0.34375 = 2.91x

Maximum possible speedup = 1 / 0.3 = 3.33x (infinite processors)
```

### Problem 3: SLA Uptime Calculation

**Problem:** A cloud provider offers 99.95% uptime SLA. Calculate maximum allowed downtime per month (30 days) and per year.

**Solution:**
```
Monthly: (30 × 24 × 60) = 43,200 minutes
Allowed downtime = 43200 × (1 - 0.9995) = 43200 × 0.0005 = 21.6 minutes

Yearly: (365 × 24 × 60) = 525,600 minutes
Allowed downtime = 525600 × 0.0005 = 262.8 minutes (≈4.38 hours)
```

### Problem 4: BSP Cost Calculation

**Problem:** A BSP program runs with p = 64 processors. Each superstep has computation time w = 100ms, maximum communication h = 1000 words. Given g = 0.01ms/word and l = 0.5ms. Calculate the cost of one superstep and the total cost for 100 supersteps.

**Solution:**
```
Cost per superstep = w + g × h + l
= 100 + 0.01 × 1000 + 0.5
= 100 + 10 + 0.5
= 110.5 ms

Total cost for 100 supersteps = 100 × 110.5 = 11050 ms = 11.05 seconds
```

### Problem 5: Resource Allocation using Min-Min

**Problem:** Three tasks (T1, T2, T3) and two resources (R1, R2). Execution time matrix:

| Task | R1 | R2 |
|------|----|----|
| T1 | 5 | 10 |
| T2 | 8 | 6 |
| T3 | 12 | 15 |

Current load: R1 ready at time 0, R2 ready at time 0.

**Solution (Min-Min):**
```
Step 1: Calculate completion times
  T1: R1=5, R2=10 → min = 5 (R1)
  T2: R1=8, R2=6 → min = 6 (R2)
  T3: R1=12, R2=15 → min = 12 (R1)

Minimum of minimums = 5 (T1 on R1)
Schedule T1 on R1. R1 now ready at time 5.

Step 2: Recalculate
  T2: R1=5+8=13, R2=6 → min = 6 (R2)
  T3: R1=5+12=17, R2=15 → min = 15 (R2)

Minimum of minimums = 6 (T2 on R2)
Schedule T2 on R2. R2 now ready at time 6.

Step 3: Final task
  T3: R1=17, R2=6+15=21 → min = 17 (R1)
Schedule T3 on R1.

Makespan = max(5+12, 6+15) = max(17, 21) = 21
```

### Problem 6: Banker's Algorithm Safety Check

**Problem:** Check if the following system is in a safe state.

Resources: A=10, B=5, C=7

```
Process | Allocation | Max | Available
        | A  B  C   | A B C | A  B  C
P0      | 0  1  0   | 7 5 3 | 3  3  2
P1      | 2  0  0   | 3 2 2 |
P2      | 3  0  2   | 9 0 2 |
P3      | 2  1  1   | 2 2 2 |
P4      | 0  0  2   | 4 3 3 |
```

**Solution:**
```
Calculate Need = Max - Allocation:

Process | Need
        | A  B  C
P0      | 7  4  3
P1      | 1  2  2
P2      | 6  0  0
P3      | 0  1  1
P4      | 4  3  1

Work = Available = (3, 3, 2)
Finish = [false, false, false, false, false]

Iteration 1: P1: Need(1,2,2) ≤ Work(3,3,2) ✓
  → Work = (3,3,2) + (2,0,0) = (5,3,2)
  → Finish[1] = true

Iteration 2: P3: Need(0,1,1) ≤ Work(5,3,2) ✓
  → Work = (5,3,2) + (2,1,1) = (7,4,3)
  → Finish[3] = true

Iteration 3: P0: Need(7,4,3) ≤ Work(7,4,3) ✓
  → Work = (7,4,3) + (0,1,0) = (7,5,3)
  → Finish[0] = true

Iteration 4: P2: Need(6,0,0) ≤ Work(7,5,3) ✓
  → Work = (7,5,3) + (3,0,2) = (10,5,5)
  → Finish[2] = true

Iteration 5: P4: Need(4,3,1) ≤ Work(10,5,5) ✓
  → Work = (10,5,5) + (0,0,2) = (10,5,7)
  → Finish[4] = true

All Finish = true → System is in SAFE state
Safe sequence: P1 → P3 → P0 → P2 → P4
```

### Problem 7: Load Balancing - Round Robin

**Problem:** 12 requests arrive at a load balancer with 3 servers. How does Round Robin distribute them?

**Solution:**
```
Server 1: Requests 1, 4, 7, 10 → 4 requests
Server 2: Requests 2, 5, 8, 11 → 4 requests
Server 3: Requests 3, 6, 9, 12 → 4 requests

Equal distribution. For weighted RR with weights (2:1:1):
Server 1: Requests 1, 2, 4, 6, 8, 10 → 6 requests (50%)
Server 2: Requests 3, 7, 11 → 3 requests (25%)
Server 3: Requests 5, 9, 12 → 3 requests (25%)
```

---

## References

1. Tanenbaum, A.S. & Van Steen, M. (2017). *Distributed Systems: Principles and Paradigms*. Pearson.
2. Coulouris, G., Dollimore, J., Kindberg, T. & Blair, G. (2012). *Distributed Systems: Concepts and Design*. Addison-Wesley.
3. Buyya, R., Broberg, J. & Goscinski, A. (2011). *Cloud Computing: Principles and Paradigms*. Wiley.
4. Mell, P. & Grance, T. (2011). *The NIST Definition of Cloud Computing*. NIST.
5. Hoare, C.A.R. (1978). "Communicating Sequential Processes". *Communications of the ACM*.
6. Valiant, L.G. (1990). "A Bridging Model for Parallel Computation". *Communications of the ACM*.
7. Lamport, L. (1998). "The Part-Time Parliament". *ACM Transactions on Computer Systems*.
8. Ongaro, D. & Ousterhout, J. (2014). "In Search of an Understandable Consensus Algorithm". *USENIX ATC*.
9. Peterson, J.L. (1981). *Petri Net Theory and the Modeling of Systems*. Prentice-Hall.
10. AWS Documentation. *Amazon Web Services*. https://aws.amazon.com/documentation/
11. Azure Documentation. *Microsoft Azure*. https://docs.microsoft.com/en-us/azure/
12. Google Cloud Documentation. *Google Cloud Platform*. https://cloud.google.com/docs
13. Open Networking Foundation. *Software-Defined Networking*. https://opennetworking.org/sdn-definition/
14. Floyd, S. & Jacobson, V. (1993). "Random Early Detection Gateways for Congestion Avoidance". *IEEE/ACM Transactions on Networking*.

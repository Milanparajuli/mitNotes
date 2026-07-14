# MIT608 - Database Administration

## Course Overview
Database Administration covers the principles and practices of managing database systems. It focuses on installation, configuration, backup and recovery, performance tuning, security management, and troubleshooting of enterprise database systems.

## Course Objectives
- Understand database administrator roles and responsibilities
- Learn database installation, configuration, and maintenance
- Implement backup and recovery strategies
- Monitor and tune database performance
- Manage database security, users, and access control
- Troubleshoot common database issues

---

## Topic 1: DBA Roles and Responsibilities

### Types of DBAs
1. **Production DBA** - Manages live databases, performance, availability
2. **Development DBA** - Works with developers on schema design, SQL optimization
3. **Data Architect** - Creates enterprise data models, standards
4. **Database Analyst** - Data analysis, reporting, warehouse management
5. **Cloud DBA** - Manages cloud databases (AWS RDS, Azure SQL, Google Cloud SQL)

### Key Responsibilities
- **Installation and Configuration** - Set up DBMS software
- **Performance Monitoring** - Track and optimize performance
- **Backup and Recovery** - Ensure data can be restored
- **Security Management** - Control access, encrypt data
- **Capacity Planning** - Plan for future storage needs
- **Patch Management** - Apply updates and fixes
- **Data Migration** - Move data between systems
- **Troubleshooting** - Diagnose and resolve issues

### DBA Skill Set
- SQL expertise (DDL, DML, DCL, TCL)
- Operating system knowledge (Linux, Windows)
- Networking fundamentals
- Storage and backup technologies
- Scripting (Shell, Python, PowerShell)
- Understanding of business processes

### Database Documentation
- Data dictionary and metadata repository
- Standard operating procedures (SOPs)
- Runbooks for common tasks
- Architecture diagrams
- SLA requirements and commitments

---

## Topic 2: Database Architecture and Installation

### DBMS Architecture Types

**Single-Tier Architecture**
- Database and application on same machine
- Suitable for personal/small-scale use

**Two-Tier Architecture**
- Client connects directly to database server
- ODBC/JDBC connections
- Security concerns with direct access

**Three-Tier Architecture**
- Client → Application Server → Database Server
- Web applications commonly use this
- Better security, scalability, manageability

### Database Instance vs. Database
- **Instance**: Memory structures + background processes (Oracle)
  - SGA (System Global Area), PGA (Program Global Area)
  - Background processes: SMON, PMON, DBWn, LGWR, CKPT
- **Database**: Physical files (data files, control files, redo logs)

### Key Memory Structures
- **Buffer Cache** - Caches data blocks
- **Shared Pool** - Caches SQL, execution plans
- **Redo Log Buffer** - Circular buffer for redo entries
- **Dictionary Cache** - Metadata cache

### Installation Steps (General)
1. Pre-installation checks (OS, hardware, dependencies)
2. Install DBMS software
3. Configure environment variables
4. Create initial database
5. Configure network connectivity (listener)
6. Apply patches/updates
7. Set up monitoring tools
8. Verify installation

---

## Topic 3: Backup and Recovery

### Why Backup?
- Hardware failures (disk crashes)
- Human errors (accidental deletion)
- Software corruption
- Natural disasters
- Security breaches (ransomware)

### Backup Types

| Backup Type | Description | Recovery Speed | Space Usage |
|-------------|-------------|----------------|-------------|
| Full | Complete database copy | Fastest | Most |
| Incremental | Changes since last backup | Medium | Moderate |
| Differential | Changes since last full backup | Medium-Fast | Variable |
| Transaction Log | All log transactions since last log backup | Slowest | Least |

### Backup Strategies

**RPO (Recovery Point Objective)**
- Maximum acceptable data loss (in time)
- 15 min = lose at most 15 min of data

**RTO (Recovery Time Objective)**
- Maximum acceptable downtime
- 4 hours = system must be back in 4 hours

### Recovery Models (SQL Server)
- **Simple** - No log backups, point-in-time not possible
- **Full** - Full logging, point-in-time recovery, log backups needed
- **Bulk-Logged** - Minimally logs bulk operations

### Recovery Phases
1. **Restore** - Copy backup files to destination
2. **Recover** - Apply transaction logs to bring to desired state
3. **Open** - Make database available

### Oracle Recovery: RMAN (Recovery Manager)
- Comprehensive backup/recovery tool
- Supports full, incremental, and tablespace-level backups
- Automatic corruption detection
- Block-level recovery

### Disaster Recovery Solutions
- **Hot Standby** - Standby database in sync, instant failover
- **Warm Standby** - Standby with some delay
- **Cold Standby** - Standby requires activation
- **Data Guard** (Oracle) - Physical/logical standby
- **Always On Availability Groups** (SQL Server)

---

## Topic 4: Performance Monitoring and Tuning

### Performance Monitoring Areas
1. **CPU utilization** - Query execution, background processes
2. **Memory usage** - Buffer cache hit ratio, shared pool
3. **I/O subsystem** - Disk throughput, latency
4. **Network** - Bandwidth, latency, packet loss
5. **Locking/Blocking** - Concurrency issues

### Key Performance Metrics

| Metric | Description | Target |
|--------|-------------|--------|
| Buffer Cache Hit Ratio | % of blocks found in memory | > 95% |
| Disk Reads/Sec | Read operations per second | Minimize |
| Log File Sync Wait | Time to write redo to disk | Minimize |
| Latch Contention | Internal lock contention | < 1% |
| Active Sessions | Currently executing sessions | Monitor trend |
| Wait Events | Time waiting for resources | Identify bottlenecks |

### SQL Tuning
- Use EXPLAIN PLAN / execution plan analysis
- Index strategy: Bitmap, B-tree, clustered, non-clustered
- Avoid SELECT * (retrieve only needed columns)
- Use appropriate JOIN types (INNER, LEFT, etc.)
- Optimize subqueries (EXISTS vs IN)
- Partition large tables
- Use bind variables to avoid hard parsing

### Indexing Strategies
- **B-tree Index** - Default, good for high cardinality
- **Bitmap Index** - Low cardinality columns
- **Clustered Index** - Physical order of data (SQL Server)
- **Covering Index** - Includes all columns for query
- **Function-Based Index** - Index on expression
- **Composite Index** - Multiple columns (column order matters)

### Database Tuning Steps
1. Identify problem (monitoring, alerts)
2. Gather data (AWR reports, wait events)
3. Analyze root cause (SQL, configuration, hardware)
4. Implement fix (index, rewrite query, change parameter)
5. Verify improvement

---

## Topic 5: Security and User Management

### Security Layers
1. **Physical Security** - Data center access
2. **Network Security** - Firewalls, VPNs, encryption in transit
3. **OS Security** - File permissions, OS hardening
4. **Database Security** - Authentication, authorization, encryption
5. **Application Security** - SQL injection prevention, input validation

### Authentication Methods
- **Database Authentication** - Username/password in DB
- **OS Authentication** - Uses OS credentials
- **Directory Services** - LDAP, Active Directory
- **Multi-Factor Authentication** - Extra security layers

### Authorization: Privilege Management

**System Privileges**
- CREATE TABLE, CREATE VIEW, CREATE SESSION
- ALTER DATABASE, DROP USER, etc.

**Object Privileges**
- SELECT, INSERT, UPDATE, DELETE on tables/views
- EXECUTE on procedures
- REFERENCES (foreign keys)

**Role-Based Access Control (RBAC)**
- Create roles: DBA, READ_ONLY, APP_USER
- Grant privileges to roles
- Assign roles to users
- Easier management than individual grants

### Encryption
- **Data at Rest** - Transparent Data Encryption (TDE)
- **Data in Transit** - TLS/SSL for network connections
- **Column-Level Encryption** - Sensitive data columns
- **Key Management** - Hardware Security Modules (HSM)

### Auditing
- **Standard Auditing** - Log specific operations
- **Fine-Grained Auditing (FGA)** - Audit based on data content
- **Unified Auditing** (Oracle 12c+) - Consolidated audit trail
- Review audit logs regularly

### SQL Injection Prevention
- Use prepared statements (parameterized queries)
- Validate input data
- Least privilege principle
- Escape special characters

---

## Topic 6: Automation, Cloud, and Emerging Trends

### Automation with Scripts
- **Shell Scripts** - Automate repetitive tasks (backups, monitoring)
- **Cron Jobs/Windows Scheduler** - Scheduled tasks
- **Database Jobs** - DBMS_SCHEDULER (Oracle), SQL Agent (SQL Server)
- **Ansible/Puppet/Chef** - Infrastructure as Code

### Monitoring Tools
- **Oracle Enterprise Manager (OEM)** - Comprehensive monitoring
- **SQL Server Management Studio (SSMS)** - Built-in monitoring
- **Performance Schema + MySQL Workbench** - MySQL monitoring
- **pgAdmin + pg_stat_statements** - PostgreSQL monitoring
- **Third-party**: Nagios, Zabbix, Datadog, SolarWinds

### Cloud Database Administration

**Cloud Database Models**
- **IaaS** - Virtual machines with DB software (EC2 + self-managed)
- **PaaS** - Managed database service (RDS, Azure SQL, Cloud SQL)
- **DBaaS** - Fully managed (Amazon Aurora, Azure Cosmos DB)

**Cloud DBA Responsibilities**
- Choose right instance type and storage
- Configure auto-scaling
- Manage backups (automated by cloud)
- Monitor costs (reserved instances, storage tiering)
- Configure read replicas for scaling
- Set up cross-region disaster recovery

### Emerging Trends
- **Automated Database Tuning** - AI/ML-driven optimization (Oracle Autonomous DB)
- **NewSQL Databases** - CockroachDB, Yugabyte (distributed SQL)
- **Multi-Model Databases** - Support multiple data models (document, graph, relational)
- **Database DevOps** - CI/CD for database changes (Liquibase, Flyway)
- **Immutable Databases** - Append-only, blockchain-inspired
- **Serverless Databases** - Auto-scaling, pay-per-query (Aurora Serverless)

### Common Database Issues and Resolutions

| Issue | Possible Cause | Resolution |
|-------|---------------|------------|
| Slow queries | Missing index, outdated stats | Add index, update statistics |
| Connection failures | Listener down, max connections reached | Restart listener, increase max_connections |
| Space full | Data growth, no auto-extend | Add space, enable auto-extend, archive old data |
| Database hanging | Lock contention, deadlock | Kill blocking session, implement timeout |
| Corruption | Hardware failure, bug | Restore from backup, run DBCC CHECKDB |
| High CPU | Bad query, insufficient resources | Tune query, add CPU resources |

---

## Important Exam Questions

1. Explain the roles and responsibilities of a Database Administrator.
2. Compare full, incremental, differential, and transaction log backups with use cases.
3. What is RPO and RTO? Explain with examples how they affect backup strategy.
4. Describe the Oracle database architecture (memory structures and background processes).
5. Explain buffer cache hit ratio and how to improve it.
6. What are the different authentication methods in database systems? Compare them.
7. Explain role-based access control (RBAC) and its advantages.
8. How does SQL injection occur? Explain prevention techniques.
9. Discuss performance monitoring: key metrics and tools.
10. Explain indexing strategies: B-tree, bitmap, clustered, and covering indexes.
11. Compare cloud database models: IaaS vs PaaS vs DBaaS.
12. What is the difference between system privileges and object privileges?
13. Explain the SQL tuning process with EXPLAIN PLAN.
14. Describe disaster recovery solutions: hot, warm, and cold standby.
15. How does Transparent Data Encryption (TDE) work? Why is key management important?
16. Compare Oracle RMAN with SQL Server backup methods.
17. Discuss automation in database administration with examples.
18. What are wait events? How do they help in performance diagnosis?
19. Explain the three-tier database architecture and its benefits.
20. How do you handle a corrupted database? Describe the recovery process.

---

## Key Definitions

| Term | Definition |
|------|------------|
| **Instance** | Memory structures + background processes that manage database |
| **Database** | Physical files storing data (data files, redo logs, control files) |
| **SGA** | System Global Area (shared memory) |
| **Buffer Cache** | Caches data blocks for faster access |
| **RMAN** | Recovery Manager (Oracle backup/recovery tool) |
| **RPO** | Recovery Point Objective (max data loss) |
| **RTO** | Recovery Time Objective (max downtime) |
| **TDE** | Transparent Data Encryption |
| **AWR** | Automatic Workload Repository (Oracle performance) |
| **ADDM** | Automatic Database Diagnostic Monitor |
| **DDL** | Data Definition Language (CREATE, ALTER, DROP) |
| **DML** | Data Manipulation Language (SELECT, INSERT, UPDATE, DELETE) |
| **DCL** | Data Control Language (GRANT, REVOKE) |
| **TCL** | Transaction Control Language (COMMIT, ROLLBACK) |
| **ETL** | Extract, Transform, Load |

---

## References

1. Loney, K. (2018). *Oracle Database 12c: The Complete Reference*. McGraw Hill.
2. Velpuri, R. (2010). *Oracle Backup and Recovery*. Oracle Press.
3. Alapati, S. (2018). *Expert Oracle Database Administrator*. 2nd Ed., Apress.
4. Nield, T. (2016). *Getting Started with SQL*. O'Reilly.
5. Henderson, K. (2012). *The Guru's Guide to SQL Server*. Addison-Wesley.
6. Celko, J. (2005). *SQL for Smarties*. Morgan Kaufmann.
7. Oracle Corporation. *Oracle Database Administrator's Guide*.
8. Microsoft. *SQL Server DBA Documentation*.
9. MySQL. *MySQL Administrator's Guide*.

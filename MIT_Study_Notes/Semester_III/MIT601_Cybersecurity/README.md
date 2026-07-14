# MIT601 - Cybersecurity and Digital Forensics

## Course Overview

| Detail | Information |
|--------|-------------|
| **Course Code** | MIT601 |
| **Credit Hours** | 3 |
| **Prerequisite** | MIT504 (Fundamentals of Cybersecurity) |
| **Course Type** | Core |
| **Evaluation** | Internal: 40% + External: 60% |

This course builds upon MIT504 fundamentals, diving deep into advanced cyber threats, digital forensics frameworks, incident response methodologies, and forensic analysis tools. Students will learn to investigate cybercrimes, collect and preserve digital evidence, and respond to security incidents professionally.

---

## Unit 1: Advanced Cyber Threats and Attack Vectors

### 1.1 Advanced Persistent Threats (APTs)

**Definition:** APTs are sophisticated, long-term cyber attacks where an intruder establishes an undetected presence in a network to steal sensitive data over an extended period.

**Characteristics:**
- **Targeted:** Specific organizations or individuals
- **Stealthy:** Avoid detection by using advanced evasion techniques
- **Persistent:** Maintain access over months or years
- **Well-resourced:** Often state-sponsored or organized crime

**APT Lifecycle:**

```mermaid
graph TD
    A[Reconnaissance] --> B[Weaponization]
    B --> C[Delivery]
    C --> D[Exploitation]
    D --> E[Installation]
    E --> F[Command & Control]
    F --> G[Lateral Movement]
    G --> H[Data Exfiltration]
    H --> I[Cover Tracks]
    I -.-> A
```

**Phase Details:**

| Phase | Description | Example Activities |
|-------|-------------|-------------------|
| Reconnaissance | Target research | OSINT gathering, social media analysis |
| Weaponization | Malware creation | Custom exploits, payload development |
| Delivery | Initial compromise | Spear-phishing, water holing |
| Exploitation | Vulnerability exploitation | Zero-day exploits, SQL injection |
| Installation | Backdoor installation | Remote access trojans (RATs) |
| C2 | Command channel establishment | Encrypted C2 channels, domain flux |
| Lateral Movement | Network penetration | Pass-the-hash, credential dumping |
| Exfiltration | Data theft | Encrypted data transfer, steganography |

**Notable APT Groups:**
- **APT1** (China) - Targeted US defense contractors
- **Lazarus Group** (North Korea) - Sony Pictures attack, WannaCry
- **Fancy Bear/APT28** (Russia) - DNC hack
- **Equation Group** (USA) - Advanced cyber weapons

### 1.2 Ransomware and Modern Malware

**Ransomware Evolution:**
- **1989:** AIDS Trojan (first known ransomware)
- **2005-2013:** Police-themed ransomware
- **2013:** CryptoLocker (first modern crypto-ransomware)
- **2017:** WannaCry, NotPetya
- **2020+:** Ransomware-as-a-Service (RaaS), double extortion

**Double Extortion Model:**
1. Encrypt victim data
2. Exfiltrate sensitive data
3. Demand ransom for decryption key
4. Threaten to publish data if not paid

**Malware Types:**
- **Virus:** Self-replicating, attaches to host files
- **Worm:** Self-propagating across networks
- **Trojan:** Disguised as legitimate software
- **Rootkit:** Hides in OS kernel for stealth
- **Spyware:** Covert monitoring and data collection
- **RAT:** Remote administration capabilities

### 1.3 Zero-Day Exploits

**Definition:** Previously unknown vulnerabilities for which no patch exists.

**Zero-Day Lifecycle:**
1. Vulnerability discovery (by attacker or researcher)
2. Exploit development
3. Weaponization
4. Deployment in attacks
5. Discovery by vendor
6. Patch development
7. Patch deployment

**Famous Zero-Day Attacks:**
- **Stuxnet** (2010) - 4 zero-days targeting Siemens SCADA
- **Heartbleed** (2014) - OpenSSL vulnerability
- **EternalBlue** (2017) - SMB vulnerability used by WannaCry
- **Log4j** (2021) - Remote code execution in Apache Log4j

### 1.4 Social Engineering Attacks

**Types:**
- **Phishing:** Mass email campaigns
- **Spear Phishing:** Targeted email attacks
- **Whaling:** Targeting senior executives
- **Vishing:** Voice-based phishing
- **Smishing:** SMS-based phishing
- **Pretexting:** Creating false scenarios
- **Baiting:** Offering something enticing
- **Tailgating:** Physical access following authorized person

**Social Engineering Attack Cycle:**

```mermaid
graph LR
    A[Information Gathering] --> B[Relationship Development]
    B --> C[Exploitation]
    C --> D[Execution]
    D --> E[Exit]
    E -.-> A
```

---

## Unit 2: Digital Forensics Frameworks and Methodologies

### 2.1 Digital Forensics Fundamentals

**Definition:** The application of scientific methods to identify, collect, preserve, analyze, and present digital evidence in a manner that is legally admissible.

**Branches of Digital Forensics:**
- **Computer Forensics:** Desktop/laptop systems
- **Mobile Forensics:** Smartphones, tablets
- **Network Forensics:** Network traffic analysis
- **Cloud Forensics:** Cloud computing environments
- **Database Forensics:** Database systems
- **Memory Forensics:** RAM analysis
- **Malware Forensics:** Malicious software analysis

### 2.2 Digital Forensics Process Model

**Standard Phases:**

```mermaid
graph TD
    subgraph "Phase 1"
        A1[Identification]
        A2[Preservation]
    end
    subgraph "Phase 2"
        B1[Collection]
        B2[Examination]
    end
    subgraph "Phase 3"
        C1[Analysis]
        C2[Documentation]
    end
    A1 --> A2
    A2 --> B1
    B1 --> B2
    B2 --> C1
    C1 --> C2
    C2 --> D[Presentation]
```

**Detailed Phase Breakdown:**

| Phase | Activities | Output |
|-------|-----------|--------|
| **Identification** | Incident detection, scope assessment, legal authorization | Investigation plan |
| **Preservation** | Chain of custody, forensic imaging, write-blockers | Bit-for-bit images |
| **Collection** | Data acquisition, evidence packaging | Evidence bags/containers |
| **Examination** | File system analysis, hidden data discovery | Recovered artifacts |
| **Analysis** | Timeline analysis, correlation, pattern detection | Analysis report |
| **Documentation** | Detailed notes, evidence logs, photo/video | Case documentation |
| **Presentation** | Expert testimony, technical report | Court-ready report |

### 2.3 Forensic Frameworks

**1. NIST SP 800-86 Framework:**
- Collection
- Examination
- Analysis
- Reporting

**2. DFRWS Framework (Digital Forensic Research Workshop):**
- Identification
- Preservation
- Collection
- Examination
- Analysis
- Presentation
- Decision

**3. SANS Investigative Forensic Toolkit (SIFT):**
- Pre-Incident Preparation
- Detection
- Initial Response
- Formulate Response Strategy
- Investigate
- Reporting
- Resolution

**4. ACPO (Association of Chief Police Officers) Principles:**

| Principle | Description |
|-----------|-------------|
| **Principle 1** | No action should change data held on device |
| **Principle 2** | Only competent persons should access original data |
| **Principle 3** | Chain of custody must be maintained |
| **Principle 4** | Lead investigator is responsible for all actions |

### 2.4 Chain of Custody

**Definition:** A documented chronological record of evidence handling.

**Chain of Custody Form Elements:**
- Case number
- Item description
- Unique evidence identifier
- Collection date/time
- Collector name and signature
- Custodian name and signature
- Transfer date/time
- Purpose of transfer
- Receiving party name and signature
- Condition of evidence
- Storage location

### 2.5 Legal and Ethical Considerations

**Laws Governing Digital Forensics:**
- **IT Act 2000 (Nepal):** Cyber crimes and digital evidence
- **Electronic Transaction Act:** Digital signatures and records
- **Data Protection Act:** Personal data protection
- **Mutual Legal Assistance Treaties (MLATs):** Cross-border investigations

**Key Legal Concepts:**
- **Fourth Amendment (US):** Search and seizure requirements
- **Warrant Requirements:** Probable cause, specificity
- **Consent Searches:** Voluntary agreement
- **Corporate Policies:** Acceptable use, monitoring
- **Attorney-Client Privilege:** Legal communications protection

---

## Unit 3: Incident Response and Management

### 3.1 Incident Response Lifecycle

**NIST SP 800-61 Incident Response Lifecycle:**

```mermaid
graph TD
    A[Preparation] --> B[Detection & Analysis]
    B --> C[Containment, Eradication & Recovery]
    C --> D[Post-Incident Activity]
    D -.-> B
    D -.-> A
```

### 3.2 Preparation Phase

**Key Activities:**
- **IR Policy Development:** Define scope, roles, responsibilities
- **IR Team Formation:** CSIRT/SOC team structure
- **Tool Acquisition:** Forensic tools, malware analysis sandbox
- **Communication Plans:** Internal/external stakeholders
- **Training:** Regular drills and tabletop exercises
- **Documentation:** Playbooks, runbooks

**Incident Response Team Roles:**

| Role | Responsibilities |
|------|-----------------|
| **Incident Manager** | Overall coordination, decision making |
| **Technical Lead** | Technical investigation direction |
| **Forensic Analyst** | Evidence collection, analysis |
| **Malware Analyst** | Malware reverse engineering |
| **Legal Counsel** | Legal guidance, compliance |
| **Communications Lead** | Internal/external communications |
| **HR Representative** | Employee-related incidents |

### 3.3 Detection and Analysis Phase

**Sources of Detection:**
- **IDS/IPS Alerts:** Snort, Suricata
- **SIEM Correlations:** Splunk, ELK Stack
- **Antivirus/EDR Alerts:** CrowdStrike, SentinelOne
- **Log Analysis:** Windows Event Logs, syslog
- **User Reports:** Phishing reports
- **Threat Intelligence Feeds:** OSINT, commercial feeds
- **Network Flow Analysis:** NetFlow, sFlow

**Triage Process:**
1. Verify alert validity
2. Assess severity and impact
3. Gather initial evidence
4. Document findings
5. Escalate if necessary

**Indicators of Compromise (IOCs):**
- **Network:** IP addresses, URLs, domains
- **Host:** File hashes, registry keys, process names
- **Behavioral:** Unusual outbound connections, privilege escalation

### 3.4 Containment, Eradication, and Recovery

**Containment Strategies:**

| Strategy | Description | When to Use |
|----------|-------------|-------------|
| **Short-term** | Disconnect affected systems | Immediate threat |
| **Long-term** | Network segmentation, ACLs | Ongoing attacks |
| **Full containment** | Shut down entire system | Widespread infection |

**Eradication:**
- Malware removal
- Vulnerability patching
- Account credential rotation
- Backdoor removal
- System reimaging

**Recovery:**
- Restore from clean backups
- System validation
- Monitoring for re-infection
- Gradual service restoration

### 3.5 Post-Incident Activity

**Post-Mortem Analysis:**
- Timeline reconstruction
- Root cause analysis
- Lessons learned
- Recommendation implementation

**Incident Report Structure:**

| Section | Content |
|---------|---------|
| **Executive Summary** | High-level overview for management |
| **Timeline** | Chronological incident sequence |
| **Technical Details** | IOCs, attack vector, affected systems |
| **Evidence Collected** | List of evidence items |
| **Actions Taken** | Containment, eradication, recovery steps |
| **Root Cause** | Underlying vulnerability |
| **Recommendations** | Preventive measures |

### 3.6 Disaster Recovery and Business Continuity

**Key Metrics:**
- **RTO (Recovery Time Objective):** Maximum acceptable downtime
- **RPO (Recovery Point Objective):** Maximum acceptable data loss
- **MTD (Maximum Tolerable Downtime):** Total outage limit
- **MTTR (Mean Time to Recover):** Average recovery time

**Backup Strategies:**

| Strategy | Description | RPO | Restoration Time |
|----------|-------------|-----|------------------|
| **Full Backup** | Complete data copy | Full data | Longest |
| **Incremental Backup** | Changes since last backup | High | Moderate |
| **Differential Backup** | Changes since last full backup | Moderate | Moderate |
| **Mirror Backup** | Real-time duplication | Zero | Immediate |

---

## Unit 4: Forensic Analysis Tools and Techniques

### 4.1 Disk Forensics

**File System Analysis:**
- **NTFS:** Master File Table (MFT), $LogFile, $UsnJrnl
- **FAT32:** File Allocation Table, directory entries
- **ext4:** Inode table, journal, superblock
- **APFS:** Snapshots, clones, encryption

**Key Artifacts:**

| Artifact | Location | Forensic Value |
|----------|----------|----------------|
| **Prefetch Files** | C:\Windows\Prefetch | Application execution history |
| **Jump Lists** | %APPDATA%\Microsoft\Windows\Recent | Recently accessed files |
| **Registry** | C:\Windows\System32\config | System configuration, MRU lists |
| **Event Logs** | C:\Windows\System32\winevt\Logs | Security, system, application events |
| **Recycle Bin** | $Recycle.Bin | Deleted file records |
| **USN Journal** | $Extend\$UsnJrnl | File change history |
| **Scheduled Tasks** | C:\Windows\Tasks | Persistence mechanisms |

**Deleted File Recovery:**
- **Quick Format:** Data remains, MFT/Allocation table cleared
- **Full Format:** Sectors overwritten (partially)
- **SSD:** TRIM command makes recovery difficult
- **Secure Deletion:** Overwritten multiple times

### 4.2 Memory Forensics

**Memory Acquisition Tools:**
- **FTK Imager:** Windows memory capture
- **LiME:** Linux memory acquisition
- **DumpIt:** Simple Windows memory capture
- **WinPmem:** Open-source memory acquisition

**Memory Analysis with Volatility:**

Common Volatility Commands:

| Command | Purpose |
|---------|---------|
| `volatility -f memory.dump imageinfo` | Identify OS profile |
| `volatility -f memory.dump pslist` | List running processes |
| `volatility -f memory.dump pstree` | Process hierarchy |
| `volatility -f memory.dump netscan` | Network connections |
| `volatility -f memory.dump cmdscan` | Command history |
| `volatility -f memory.dump dlllist` | Loaded DLLs |
| `volatility -f memory.dump malfind` | Find injected code |
| `volatility -f memory.dump hivelist` | Registry hives in memory |

**What Can Be Found in Memory:**
- Running processes and hidden processes
- Network connections and sockets
- Open files and registry handles
- Encryption keys and passwords
- Malware code injection artifacts
- Command-line arguments
- DLL injection evidence

### 4.3 Network Forensics

**Network Traffic Analysis Tools:**
- **Wireshark/TShark:** Packet capture and analysis
- **tcpdump:** Command-line packet capture
- **NetworkMiner:** Network forensic analysis
- **Xplico:** Network forensic application
- **Bro/Zeek:** Network monitoring framework

**Network Forensics Artifacts:**

| Artifact | Source | Evidence |
|----------|--------|----------|
| **Full PCAP** | Network tap/span | Complete traffic |
| **NetFlow Records** | Routers/switches | Flow metadata |
| **DNS Logs** | DNS server | Domain resolution history |
| **Proxy Logs** | Proxy server | Web request history |
| **DHCP Logs** | DHCP server | IP address assignments |
| **Firewall Logs** | Firewall | Allowed/blocked connections |

**PCAP Analysis Workflow:**
1. Capture traffic
2. Filter relevant traffic (display filters)
3. Follow TCP streams
4. Extract objects (files, images)
5. Identify protocols and suspicious patterns
6. Export evidence

### 4.4 Mobile Forensics

**Mobile Forensic Acquisition Methods:**

| Method | Description | Data Retrieved |
|--------|-------------|----------------|
| **Manual** | Manual phone examination | Basic UI data |
| **Logical** | Software-based extraction | SQLite DBs, media |
| **Physical** | Bit-for-bit flash memory image | All data including deleted |
| **Chip-off** | Physical chip removal | Complete flash dump |
| **JTAG** | Hardware debugging interface | Full memory access |

**Mobile Forensic Artifacts:**
- Call logs and contacts
- SMS/MMS messages
- App data (WhatsApp, Facebook, etc.)
- GPS location data
- Browser history
- Photos and videos (with EXIF data)
- Application database files (SQLite)
- Cloud service data (iCloud, Google)

### 4.5 Cloud Forensics

**Challenges:**
- **Jurisdiction:** Data across multiple countries
- **Multi-tenancy:** Data co-mingling
- **Volatility:** Dynamic resource allocation
- **Lack of Physical Access:** No direct forensic acquisition
- **Legal:** Access and privacy restrictions

**Cloud Forensic Approaches:**
- **Client-side:** Collect from user devices
- **Server-side:** Provider API access, logs
- **Forensic-as-a-Service:** Automated cloud investigation

### 4.6 Email Forensics

**Email Header Analysis:**
```
From: attacker@example.com
To: victim@target.com
Subject: Urgent Invoice
Date: Mon, 31 Jan 2024 10:15:30 +0530
Received: from mail.attacker.com (192.168.1.100)
         by mail.target.com with ESMTP id abc123
         for <victim@target.com>;
         Mon, 31 Jan 2024 10:15:31 +0530
Received-SPF: fail (domain does not designate 192.168.1.100 as sender)
Authentication-Results: mx.google.com;
       spf=fail smtp.mailfrom=attacker.com;
       dkim=fail header.d=attacker.com
```

**Email Forensics Artifacts:**
- **Headers:** SPF, DKIM, DMARC authentication
- **Attachments:** Malware analysis
- **Phishing URLs:** URL analysis
- **Reply-to address:** Redirect detection

---

## Unit 5: Cryptography for Forensics

### 5.1 Cryptographic Concepts

**Symmetric Encryption: AES-256**

```mermaid
graph TD
    subgraph "AES Encryption"
        A1[Plaintext] --> A2[Round 1: SubBytes, ShiftRows, MixColumns, AddRoundKey]
        A2 --> A3[Round 2-14...]
        A3 --> A4[Final Round: SubBytes, ShiftRows, AddRoundKey]
        A4 --> A5[Ciphertext]
    end
    subgraph "AES Decryption"
        B1[Ciphertext] --> B2[Inverse Rounds]
        B2 --> B3[Plaintext]
    end
```

**Asymmetric Cryptography: RSA**

Key Generation:
1. Select primes p, q
2. Compute n = p × q
3. Compute φ(n) = (p-1)(q-1)
4. Select e where 1 < e < φ(n) and gcd(e, φ(n)) = 1
5. Compute d ≡ e⁻¹ mod φ(n)
6. Public Key: (e, n), Private Key: (d, n)

Encryption: C = M^e mod n
Decryption: M = C^d mod n

**Hash Functions:**
- **MD5:** 128-bit (broken)
- **SHA-1:** 160-bit (deprecated)
- **SHA-256:** 256-bit (recommended)
- **SHA-3:** Latest standard

### 5.2 Password Cracking and Forensic Analysis

**Password Storage Methods:**

| Method | Security | Description |
|--------|----------|-------------|
| **Plaintext** | None | Cleartext storage |
| **LM Hash** | Very Weak | Windows legacy |
| **NTLM Hash** | Weak | Windows authentication |
| **SHA-1** | Weak | Fast to crack |
| **SHA-256** | Moderate | Slow hash |
| **bcrypt** | Strong | Adaptive, salted |
| **scrypt** | Strong | Memory-hard |
| **Argon2** | Very Strong | Memory-hard, winner of PHC |

**Cracking Tools:**
- **Hashcat:** GPU-accelerated password recovery
- **John the Ripper:** CPU-based cracking
- **ophcrack:** Windows password cracking

**Attack Types:**
- **Brute-force:** Try all possible combinations
- **Dictionary:** Word list matching
- **Hybrid:** Dictionary with substitutions
- **Rainbow Tables:** Pre-computed hash chains
- **Mask Attack:** Pattern-based (uppercase, digits, etc.)

### 5.3 Disk Encryption Forensics

**Full Disk Encryption:**
- **BitLocker:** Windows, uses TPM
- **FileVault:** macOS
- **LUKS:** Linux
- **VeraCrypt:** Cross-platform

**Forensic Access Methods:**
- **Live acquisition:** Before system shutdown
- **Cold boot attack:** Memory remanence
- **DMA attacks:** FireWire, Thunderbolt
- **RAM dumping:** From hibernation file (hiberfil.sys)
- **Key escrow:** Recovery keys, AD backup

---

## Unit 6: Malware Analysis

### 6.1 Static Analysis

**File Fingerprinting:**
```bash
# Calculate file hash
md5sum malware.exe
sha256sum malware.exe

# File type identification
file malware.exe

# Extract strings
strings malware.exe

# List shared libraries (Linux)
objdump -T malware.so
```

**PE File Structure:**

```mermaid
graph TD
    subgraph "PE File Format"
        A[DOS Header] --> B[DOS Stub]
        B --> C[PE Header]
        C --> D[Section Headers]
        D --> E[.text Section - Code]
        D --> F[.data Section - Data]
        D --> G[.rdata Section - Read-only Data]
        D --> H[.reloc Section - Relocations]
        D --> I[Import Table - IAT]
        D --> J[Export Table - EAT]
    end
```

**Static Analysis Tools:**
- **PEStudio:** PE file analysis
- **Detect It Easy (DIE):** Packer detection
- **IDA Pro:** Disassembler
- **Ghidra:** Open-source reverse engineering
- **x64dbg:** Debugger

### 6.2 Dynamic Analysis

**Sandbox Analysis:**

| Behavior | Indicator |
|----------|-----------|
| **Registry Modification** | Run/RunOnce keys |
| **File Creation** | Malware files in %TEMP% |
| **Network Connections** | C2 server communication |
| **Process Injection** | CreateRemoteThread |
| **Service Installation** | New services |
| **Persistence** | Scheduled tasks, startup folder |

**Dynamic Analysis Tools:**
- **Cuckoo Sandbox:** Automated malware analysis
- **Process Monitor:** Registry, file, process activity
- **Process Explorer:** Process details
- **Wireshark:** Network traffic capture
- **API Monitor:** API call interception

### 6.3 Anti-Forensics Techniques

**Techniques Used by Attackers:**

| Technique | Description | Countermeasure |
|-----------|-------------|----------------|
| **Timestomping** | Modify file timestamps | USN journal comparison |
| **File Wiping** | Overwrite deleted files | Memory analysis |
| **Log Clearing** | Delete event logs | Forward logs to SIEM |
| **Steganography** | Hide data in media | Statistical analysis |
| **Encryption** | Encrypt malicious data | Memory dump analysis |
| **Packer/Protector** | Obfuscate malware | Unpacking, emulation |
| **Rootkit** | Kernel-level hiding | Boot forensics |

---

## Unit 7: Legal Framework and Cyber Law (Nepal Context)

### 7.1 Electronic Transaction Act 2063 (2008)

**Key Provisions:**
- **Section 3:** Legal recognition of digital signatures
- **Section 4:** Electronic records as evidence
- **Section 44-47:** Cyber offenses and penalties
- **Section 48:** Unauthorized access to computer system
- **Section 49:** Damage to computer system
- **Section 50:** Publication of illegal content
- **Section 52:** Offenses related to cryptography

### 7.2 IT Act 2000 (Amendments)

**Offenses Covered:**

| Offense | Section | Penalty |
|---------|---------|---------|
| **Unauthorized Access** | Section 43 | 3 years imprisonment or Rs. 2 lakh fine |
| **Data Theft** | Section 43(b) | 3 years imprisonment or Rs. 2 lakh fine |
| **System Damage** | Section 43(c) | 3-5 years imprisonment |
| **Identity Theft** | Section 66C | 3 years imprisonment, Rs. 1 lakh fine |
| **Cyber Terrorism** | Section 66F | Life imprisonment |

### 7.3 Digital Evidence Admissibility

**Requirements for Digital Evidence:**
1. **Relevance:** Must be relevant to the case
2. **Authentication:** Must be proven authentic
3. **Reliability:** Process must be reliable
4. **Integrity:** Must not be tampered with
5. **Best Evidence Rule:** Original preferred over copy

**Expert Witness Requirements:**
- Technical qualifications
- Experience in digital forensics
- Impartiality
- Clear communication skills
- Methodology documentation

---

## Unit 8: Case Studies and Practical Exercises

### 8.1 Case Study: WannaCry Ransomware Attack (2017)

**Timeline:**
- **May 12, 2017:** Attack begins
- **150+ countries affected**
- **200,000+ systems infected**
- **Total damages:** $4+ billion

**Attack Vector:**
1. EternalBlue exploit (MS17-010) - leaked from NSA
2. SMB vulnerability on unpatched Windows systems
3. DoublePulsar backdoor installation
4. WannaCry ransomware deployment
5. SMB worm propagation

**Forensic Analysis:**
- Malware used custom domain (kill switch)
- Attribution to Lazarus Group (North Korea)
- Recovery: Kill switch domain registration slowed spread

### 8.2 Case Study: SolarWinds Attack (2020)

**Attack Summary:**
- Supply chain attack on SolarWinds Orion platform
- 18,000 customers received trojanized update
- FireEye, Microsoft, US government agencies affected

**Forensic Investigation:**
- Malicious code: SUNBURST backdoor
- Dwell time: 8-14 months before discovery
- C2 communication via HTTP disguised as API calls
- Evidence of data exfiltration via legitimate cloud services

### 8.3 Practical Exercise: Forensic Investigation Workflow

**Scenario:** Employee suspected of data theft

**Steps:**
1. Secure the workstation (photograph, disconnect network)
2. Create forensic image using FTK Imager
3. Verify image hash integrity
4. Analyze file system for deleted files
5. Check USB device history in registry
6. Analyze browser history for cloud uploads
7. Check email for data exfiltration
8. Examine prefetch files for external drive use
9. Document chain of custody
10. Prepare forensic report

### 8.4 Incident Response Simulation

**Scenario:** Ransomware detected on domain controller

**Response:**
1. **Triage:** Isolate affected system from network
2. **Containment:** Disable domain admin accounts, block RDP
3. **Evidence Collection:** Memory dump, disk image
4. **Analysis:** Identify ransomware variant, entry point
5. **Eradication:** Cleanup malware, patch vulnerability
6. **Recovery:** Restore from backup, reset credentials
7. **Post-mortem:** Root cause analysis, lessons learned

---

## Important TU Exam Questions with Answers

### Short Answer Questions (2-3 marks)

**Q1: Define APT and list its characteristics.**

**A:** An Advanced Persistent Threat (APT) is a sophisticated, long-term cyber attack targeting specific organizations. Characteristics include: targeted approach, stealthy operation, extended persistence, well-resourced attackers, and multi-phase attack lifecycle.

**Q2: What is chain of custody?**

**A:** Chain of custody is the documented chronological record of evidence handling from collection to court presentation. It ensures evidence integrity and admissibility by documenting who handled evidence, when, for what purpose, and any changes in custody.

**Q3: Differentiate between static and dynamic malware analysis.**

**A:** Static analysis examines malware without execution (file structure, strings, headers). Dynamic analysis executes malware in a sandbox to observe behavior (network connections, process creation, file modifications).

**Q4: What is the difference between RTO and RPO?**

**A:** RTO (Recovery Time Objective) is the maximum acceptable downtime after an incident. RPO (Recovery Point Objective) is the maximum acceptable data loss measured in time.

**Q5: Name four branches of digital forensics.**

**A:** 1) Computer Forensics, 2) Mobile Forensics, 3) Network Forensics, 4) Memory Forensics. (Also: Cloud Forensics, Database Forensics)

**Q6: What are Indicators of Compromise (IOCs)?**

**A:** IOCs are forensic artifacts that indicate a system may be compromised. Examples include: suspicious IP addresses, file hashes, registry modifications, unusual network connections, and domain names associated with malware.

**Q7: Define steganography in the context of anti-forensics.**

**A:** Steganography is hiding data within other data (images, audio, video) to conceal its existence. In anti-forensics, it is used to hide exfiltrated data or malicious payloads in plain sight.

**Q8: What is the purpose of the USN Journal in NTFS forensics?**

**A:** The USN Journal ($UsnJrnl) records all file changes on an NTFS volume, including file creation, deletion, modification, and renaming. It is valuable for timeline analysis and identifying attacker activities.

### Long Answer Questions (8-10 marks)

**Q9: Explain the complete digital forensics process with a diagram.**

**A:** The digital forensics process follows seven phases:

1. **Identification:** Detect incident, assess scope, obtain legal authorization
2. **Preservation:** Create forensic images, maintain chain of custody
3. **Collection:** Acquire evidence using forensically sound methods
4. **Examination:** Extract hidden/deleted data using forensic tools
5. **Analysis:** Correlate findings, timeline reconstruction
6. **Documentation:** Detailed records of all actions and findings
7. **Presentation:** Expert testimony, technical report

[See Unit 2 for Mermaid diagram]

Each phase must follow ACPO principles: do not alter original data, only competent persons handle evidence, maintain chain of custody, and lead investigator bears responsibility.

**Q10: Describe the incident response lifecycle according to NIST SP 800-61.**

**A:** The NIST incident response lifecycle has four phases:

1. **Preparation:** IR team formation, tool acquisition, training, documentation
2. **Detection & Analysis:** Monitor systems, identify incidents, triage, assess impact
3. **Containment, Eradication & Recovery:** Isolate systems, remove threats, restore operations
4. **Post-Incident Activity:** Root cause analysis, lessons learned, report generation

Each phase feeds back into others for continuous improvement. Preparation is crucial for effective response.

**Q11: Explain RSA algorithm with a numerical example.**

**A:** RSA Algorithm:
1. Select p = 17, q = 11
2. n = p × q = 17 × 11 = 187
3. φ(n) = (17-1)(11-1) = 160
4. Choose e = 7 (gcd(7, 160) = 1)
5. Compute d = e⁻¹ mod φ(n) = 7⁻¹ mod 160

   Using Extended Euclidean Algorithm:
   160 = 7 × 22 + 6
   7 = 6 × 1 + 1
   6 = 1 × 6 + 0

   Back substitution:
   1 = 7 - 6 × 1
   1 = 7 - (160 - 7 × 22) × 1
   1 = 7 × 23 - 160 × 1
   So d = 23

   Check: e × d mod φ(n) = 7 × 23 mod 160 = 161 mod 160 = 1 ✓

6. Public Key: (e=7, n=187), Private Key: (d=23, n=187)

Encrypt M = 88:
C = 88⁷ mod 187 = 11

Decrypt C = 11:
M = 11²³ mod 187 = 88 ✓

**Q12: What is memory forensics? Explain the Volatility framework with key commands.**

**A:** Memory forensics analyzes volatile memory (RAM) to capture live system state. It reveals running processes, network connections, open handles, encryption keys, and malware artifacts that disappear on shutdown.

Volatility is the leading open-source memory forensic framework.

Volatility Workflow:
1. `imageinfo` - Identify OS profile
2. `pslist` / `pstree` - List processes
3. `netscan` - Network connections
4. `cmdscan` / `consoles` - Command execution
5. `malfind` - Detect injected code
6. `dumpfiles` - Extract files from memory
7. `hivelist` - Registry hive locations
8. `hashdump` - Extract password hashes

Example: To investigate malware, run `pslist` to find suspicious processes, `malfind` to detect injected code sections, `netscan` to find C2 connections, and `dumpfiles` to extract artifacts.

**Q13: Explain the ACPO principles for digital evidence handling.**

**A:** ACPO (Association of Chief Police Officers) Principles:

**Principle 1:** No action taken by law enforcement should change data on a computer or storage media. Action: Use write-blockers for all forensic acquisitions.

**Principle 2:** Only competent persons with appropriate authority should access original data. Action: Certified forensic examiners, documented authorization.

**Principle 3:** An audit trail (chain of custody) must be created for all digital evidence. Action: Detailed logs of who, when, why handled evidence.

**Principle 4:** The lead investigator is responsible for ensuring compliance with these principles. Action: Case-level supervision, methodology approval.

**Q14: Discuss various types of social engineering attacks.**

**A:** Social engineering attacks manipulate human psychology:

1. **Phishing:** Mass deceptive emails to steal information
2. **Spear Phishing:** Targeted emails to specific individuals
3. **Whaling:** Targeting senior executives
4. **Vishing:** Voice calls impersonating authority figures
5. **Smishing:** SMS-based phishing
6. **Pretexting:** Creating false scenarios to extract info
7. **Baiting:** Leaving malware-infected devices as bait
8. **Tailgating:** Following authorized persons into secure areas
9. **Quid Pro Quo:** Offering service for information
10. **Water Holing:** Compromising sites target group visits

Prevention: Security awareness training, multi-factor authentication, email filtering, verification protocols.

### Numerical Problems

**Q15: Calculate and verify RSA parameters.**

**Problem:** Choose p=5, q=13. Calculate n, φ(n), choose appropriate e, find d, and encrypt M=28, then decrypt.

**Solution:**
- p=5, q=13
- n=5×13=65
- φ(n)=(5-1)(13-1)=4×12=48
- Choose e=5 (gcd(5,48)=1)
- d = e⁻¹ mod 48 = 5⁻¹ mod 48 = 29 (5×29=145, 145 mod 48 = 1)
- Public: (5,65), Private: (29,65)
- Encrypt M=28: C=28⁵ mod 65
  28²=784, 784 mod 65 = 4
  28⁴ = 4² = 16
  28⁵ = 16×28 = 448, 448 mod 65 = 58
  C = 58
- Decrypt C=58: M=58²⁹ mod 65 = 28 ✓

---

## References

1. NIST SP 800-61 Rev. 2: Computer Security Incident Handling Guide
2. NIST SP 800-86: Guide to Integrating Forensic Techniques into Incident Response
3. Casey, E. (2011). *Digital Evidence and Computer Crime.* Academic Press.
4. Carrier, B. (2005). *File System Forensic Analysis.* Addison-Wesley.
5. Ligh, M.H., et al. (2014). *The Art of Memory Forensics.* Wiley.
6. Electronic Transaction Act 2063 (2008), Government of Nepal
7. IT Act 2000 (Amendments), Government of India/Nepal
8. SANS Institute. (2024). *Forensic Investigation and Incident Response.*
9. OWASP. (2024). *Web Security Testing Guide.*
10. MITRE ATT&CK Framework. (2024). *Enterprise Matrix.*

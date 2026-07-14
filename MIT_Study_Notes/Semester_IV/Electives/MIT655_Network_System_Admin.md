# MIT655 - Network System Administration

## Course Overview
Network System Administration covers the principles and practices of managing networked computer systems and servers. It includes network configuration, server administration, security, monitoring, troubleshooting, and automation in enterprise environments.

## Course Objectives
- Understand system administrator roles and responsibilities
- Learn network configuration and services management
- Administer user accounts, file systems, and processes
- Implement network security and firewall management
- Automate administrative tasks using scripts
- Troubleshoot network and system issues

---

## Topic 1: System Administration Fundamentals

### Roles and Responsibilities
- **User Management** - Create, modify, delete accounts
- **System Configuration** - Install, configure, update OS/software
- **Network Services** - DNS, DHCP, web, mail, file servers
- **Backup and Recovery** - Data protection and disaster recovery
- **Security** - Firewalls, patching, access control, auditing
- **Performance Monitoring** - Track resource usage, capacity planning
- **Troubleshooting** - Diagnose hardware, software, network issues

### SysAdmin Models

| Model | Description | Example |
|-------|-------------|---------|
| **Lone Admin** | Single person manages all systems | Small business |
| **Tiered Support** | Help Desk (L1) → Engineering (L2) → Specialists (L3) | Enterprise |
| **DevOps** | Dev + Ops integrated, automation focus | Modern companies |
| **SRE (Site Reliability)** | Software engineering applied to operations | Google, large-scale |

### Operating Systems
- **Linux** - Red Hat, Ubuntu/Debian, CentOS, SUSE
- **Windows Server** - MS Active Directory, Exchange, IIS
- **Unix** - FreeBSD, Solaris, AIX

### Linux vs Windows Server Administration

| Aspect | Linux | Windows Server |
|--------|-------|---------------|
| Shell | Bash, Zsh | PowerShell, CMD |
| Package Manager | apt, yum, dnf | MSI, Chocolatey |
| Directory Services | OpenLDAP, FreeIPA | Active Directory |
| File System | ext4, XFS, Btrfs | NTFS, ReFS |
| Remote Admin | SSH | RDP, WinRM |
| Scripting | Bash, Python | PowerShell |

### Basic Command Categories
- **File operations**: ls, cp, mv, rm, chmod, chown
- **Process management**: ps, top, kill, systemctl
- **Network**: ip, ifconfig, netstat, ss, ping, traceroute
- **Storage**: df, du, mount, fdisk, lvm
- **Users**: useradd, usermod, passwd, groupadd
- **Logging**: journalctl, tail -f, /var/log/

---

## Topic 2: Network Configuration and Services

### TCP/IP Fundamentals
- **Application Layer**: HTTP, DNS, DHCP, SMTP, FTP, SSH
- **Transport Layer**: TCP (connection-oriented), UDP (connectionless)
- **Internet Layer**: IP, ICMP, ARP, routing protocols
- **Network Access Layer**: Ethernet, Wi-Fi, ARP

### IP Addressing and Subnetting
- **IPv4**: 32-bit, dotted decimal (192.168.1.0/24)
- **IPv6**: 128-bit, hexadecimal (fe80::1)
- **Subnet Mask**: Defines network vs. host portion
- **CIDR Notation**: /n (e.g., /24 = 255.255.255.0)
- **Private IP Ranges**: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16

### Network Services

**DNS (Domain Name System)**
- Resolves hostnames to IP addresses
- Records: A, AAAA, CNAME, MX, NS, TXT
- Tools: nslookup, dig, host
- Config: BIND, dnsmasq, Windows DNS Server

**DHCP (Dynamic Host Configuration Protocol)**
- Automatically assigns IP, subnet, gateway, DNS
- Lease time, DHCP relay
- Config: dhcpd (Linux), Windows DHCP Server
- Reservation: static mapping of MAC to IP

**NAT (Network Address Translation)**
- Masquerade private IP behind public IP
- Types: SNAT, DNAT, PAT (Port Address Translation)
- Implemented via iptables/nftables (Linux), RRAS (Windows)

**Web Servers**
- **Apache** - Modular, .htaccess, virtual hosts
- **Nginx** - High performance, reverse proxy, load balancing
- **IIS** - Windows, integrates with .NET

**File Servers**
- **Samba** - SMB/CIFS for Linux-Windows file sharing
- **NFS** - Network File System (Unix/Linux)
- **FTP/SFTP** - File transfer, vsftpd, ProFTPD

### Network Troubleshooting Tools
- **ping** - Test reachability, round-trip time
- **traceroute/tracert** - Path to destination, hop latency
- **nslookup/dig** - DNS resolution testing
- **tcpdump/Wireshark** - Packet capture and analysis
- **netstat/ss** - Active connections, listening ports
- **nmap** - Port scanning, service detection
- **curl/wget** - HTTP/HTTPS testing

---

## Topic 3: User and File System Administration

### User Account Management
- **Linux**: /etc/passwd, /etc/shadow, /etc/group
- **Windows**: Active Directory Users and Computers (ADUC)
- **UID/GID** - Numeric user/group identifiers
- **UMASK** - Default file creation permissions
- **Password Policy**: Complexity, expiration, lockout

### File Permissions (Linux)
- **Owner / Group / Others**: rwx (read=4, write=2, execute=1)
- **chmod**: Change mode (chmod 755 file)
- **chown**: Change owner (chown user:group file)
- **SUID/SGID**: Special permissions for elevated access
- **Sticky Bit**: Only owner can delete files in directory

### Access Control Lists (ACL)
- Fine-grained permissions beyond ugo/rwx
- **setfacl** - Set ACL (setfacl -m u:user:rwx file)
- **getfacl** - View ACL

### File System Types and Management

| FS Type | Max Size | Features | Use Case |
|---------|----------|----------|----------|
| **ext4** | 1 EB | Journaling, extents | Standard Linux |
| **XFS** | 8 EB | High performance, online resize | Large files/media |
| **NTFS** | 256 TB | Journaling, encryption, compression | Windows |
| **ZFS** | 256 ZB | Pool storage, snapshots, checksum | Data integrity |
| **Btrfs** | 16 EB | Copy-on-write, snapshots, RAID | Advanced Linux |

### LVM (Logical Volume Manager)
- **PV (Physical Volume)** - Physical disk or partition
- **VG (Volume Group)** - Pool of physical volumes
- **LV (Logical Volume)** - Virtual partition from VG
- Benefits: Resize, snapshots, striping, mirroring

### Disk Management Commands
- **fdisk/gdisk** - Partition table management
- **mkfs** - Create file system
- **mount/umount** - Attach/detach file systems
- **df -h** - Disk free space
- **du -sh** - Directory space usage
- **fsck** - File system check and repair

### Backup Strategies
- Full, Incremental, Differential
- **rsync** - Sync files locally/remotely
- **tar** - Archive files
- **dd** - Block-level copy
- **dump/restore** - ext2/3/4 backup
- **Bare-metal restore** - Complete system recovery

---

## Topic 4: System Monitoring and Performance

### Monitoring Areas
- **CPU** - Utilization, load average, processes
- **Memory** - Used, free, swap, cache, buffers
- **Disk** - I/O operations, latency, capacity
- **Network** - Bandwidth, errors, connections
- **Processes** - Zombie, hung, resource consumption

### Linux Monitoring Commands

| Command | What It Shows |
|---------|---------------|
| **top/htop** | Real-time process/CPU/memory |
| **vmstat** | System: processes, memory, paging, CPU |
| **iostat** | Disk I/O statistics |
| **netstat/ss** | Network connections, sockets |
| **sar** | Historical performance data (sysstat) |
| **df/du** | Disk usage |
| **free** | Memory usage |
| **ps** | Process snapshot |
| **lsof** | Open files by process |

### Windows Monitoring
- **Task Manager** - Basic monitoring
- **Performance Monitor** - Detailed counters
- **Resource Monitor** - CPU, memory, disk, network graphs
- **Event Viewer** - System logs and errors
- **PerfMon** - Custom data collector sets

### Alerting and Logging
- **syslog/rsyslog** - Linux logging (facility, severity)
- **journald** - Systemd logging, binary format
- **Log rotation** - logrotate to manage log files
- **Centralized logging** - ELK Stack (Elasticsearch, Logstash, Kibana)

### Capacity Planning
- Monitor trends over weeks/months
- Identify growth rates
- Plan for peak usage
- Threshold-based auto-scaling (cloud)

---

## Topic 5: Security Administration

### Defense in Depth
1. Physical security
2. Network security (firewalls, VPN)
3. Host security (hardening, patching)
4. Application security (access control, input validation)
5. Data security (encryption, backup)

### Firewall Management

**Linux iptables/nftables**
- Chains: INPUT, OUTPUT, FORWARD
- Targets: ACCEPT, DROP, REJECT, LOG
- Rules match: source IP, destination port, protocol
- **nftables** is modern replacement for iptables

**Windows Firewall**
- GUI (wf.msc) and command-line (netsh advfirewall)
- Inbound/Outbound rules
- Profile-specific: Domain, Private, Public

### SSH Hardening
- Disable root login (PermitRootLogin no)
- Use key authentication (disable password auth)
- Change default port
- Use fail2ban for brute-force protection
- Allow specific users only (AllowUsers)

### Patch Management
- **Linux**: apt update && apt upgrade (Debian/Ubuntu)
  - yum update (RHEL/CentOS)
- **Windows**: WSUS, Windows Update, SCCM
- Automated patching with maintenance windows
- Test patches in staging first

### Authentication and Authorization

**PAM (Pluggable Authentication Modules)**
- Modular authentication framework
- Modules: pam_unix, pam_ldap, pam_sss
- Config files: /etc/pam.d/ (Linux)

**Active Directory (Windows)**
- Domain controller, LDAP, Kerberos
- Group Policy Objects (GPOs) for configuration management
- Organizational Units (OUs) for structure

**LDAP (Lightweight Directory Access Protocol)**
- OpenLDAP, 389 Directory Server
- Hierarchical directory structure
- Distinguished Name (DN), Common Name (CN)

### Log Auditing
- **auditd** (Linux) - Audit system calls, file access
- **Windows Event Log** - Security, Application, System
- Regular review of auth logs (/var/log/auth.log, /var/log/secure)
- SIEM integration (Splunk, ELK, Wazuh)

### Encryption
- **SSL/TLS** - Encrypt network traffic (OpenSSL, certbot)
- **GPG** - File/email encryption
- **LUKS** - Full disk encryption (Linux)
- **BitLocker** - Full disk encryption (Windows)
- **SSH** - Secure remote access (OpenSSH)

---

## Topic 6: Automation, Cloud, and Emerging Trends

### Scripting for Automation

**Bash Scripting**
- Variables, conditionals, loops
- Functions, error handling with exit codes
- Cron scheduling for periodic tasks
- Common tasks: backup, log rotation, health checks

**PowerShell (Windows)**
- Object-oriented pipeline
- Cmdlets: Get-Service, Set-ADUser, New-Item
- WMI/CIM integration for system management
- Desired State Configuration (DSC)

**Python**
- Cross-platform, extensive libraries
- Paramiko (SSH), Boto3 (AWS), pywinrm (Windows)
- Config management: Ansible (Python-based)

### Configuration Management Tools

| Tool | Language | Architecture | Idempotent |
|------|----------|-------------|------------|
| **Ansible** | YAML/Python | Agentless (SSH) | Yes |
| **Puppet** | DSL/Ruby | Master-agent (pull) | Yes |
| **Chef** | Ruby | Master-agent (pull) | Yes |
| **SaltStack** | YAML/Python | Master-agent + SSH | Yes |
| **Terraform** | HCL | Infrastructure provisioning | Yes |

### Infrastructure as Code (IaC)
- Define infrastructure in code (version-controlled)
- Terraform: Provision cloud resources
- Ansible/Puppet: Configure servers
- Docker: Application containers
- Kubernetes: Container orchestration

### Cloud Administration

**Cloud Models**
- **IaaS** - VMs, storage, networking (AWS EC2, Azure VM)
- **PaaS** - Managed runtime (Heroku, AWS Elastic Beanstalk)
- **SaaS** - Software as service (Office 365, Salesforce)

**Cloud SysAdmin Skills**
- Virtual machines and images (AMI, snapshots)
- Storage: S3, EBS, Blob Storage
- Networking: VPC, subnets, security groups
- IAM: Users, roles, policies
- Load balancers, auto-scaling groups
- Monitoring: CloudWatch, Azure Monitor

### Virtualization

**Hypervisor Types**
- **Type 1 (Bare-metal)** - VMware ESXi, Hyper-V, KVM
- **Type 2 (Hosted)** - VirtualBox, VMware Workstation

**Containerization**
- **Docker** - Application containers
  - Images, containers, volumes, networks
  - Dockerfile to build images
- **Containerd** - Container runtime
- **Podman** - Daemonless alternative to Docker

### Disaster Recovery
- **RPO/RTO** - Recovery Point/Time Objective
- **Backup strategies** - 3-2-1 rule (3 copies, 2 media, 1 offsite)
- **Failover** - Automatic switch to standby system
- **High Availability (HA)** - Clustering, load balancing
- **Business Continuity Plan (BCP)** - Comprehensive DR planning

---

## Important Exam Questions

1. Explain the roles and responsibilities of a system administrator.
2. Compare Linux and Windows Server administration.
3. Explain DNS resolution process. What are different DNS record types?
4. How does DHCP work? Explain DORA process.
5. Describe Linux file permissions: owner, group, others, and special permissions (SUID, SGID, Sticky bit).
6. What is LVM? Explain PV, VG, LV concepts and benefits.
7. Compare ext4, XFS, and ZFS file systems.
8. Explain firewall configuration with iptables/nftables (Linux) or Windows Firewall.
9. How does SSH hardening improve security? List key measures.
10. Describe PAM architecture and its role in Linux authentication.
11. Explain monitoring with top, vmstat, iostat, and sar commands.
12. Compare Ansible, Puppet, and Chef for configuration management.
13. What is Infrastructure as Code? Explain Terraform and its use.
14. Explain the 3-2-1 backup rule and disaster recovery planning.
15. Discuss virtualization types (Type 1 vs Type 2 hypervisors).
16. Compare Docker containers and virtual machines.
17. Explain Active Directory: domain controllers, OUs, GPOs.
18. How does load balancing work? Explain round-robin, least connections.
19. Describe the troubleshooting process for a server that is unreachable on the network.
20. What are the differences between IaaS, PaaS, and SaaS cloud models?

---

## Key Definitions

| Term | Definition |
|------|------------|
| **UID/GID** | User/Group Identifier (numeric) |
| **PID** | Process Identifier |
| **NIC** | Network Interface Card |
| **DNS** | Domain Name System |
| **DHCP** | Dynamic Host Configuration Protocol |
| **NAT** | Network Address Translation |
| **LVM** | Logical Volume Manager |
| **RAID** | Redundant Array of Independent Disks |
| **PAM** | Pluggable Authentication Modules |
| **LDAP** | Lightweight Directory Access Protocol |
| **GPO** | Group Policy Object |
| **SIEM** | Security Information and Event Management |
| **IDS/IPS** | Intrusion Detection/Prevention System |
| **VPN** | Virtual Private Network |
| **CLI** | Command Line Interface |
| **SLA** | Service Level Agreement |
| **IaC** | Infrastructure as Code |

---

## References

1. Limoncelli, T. et al. (2016). *The Practice of System and Network Administration*. 3rd Ed., Addison-Wesley.
2. Nemeth, E. et al. (2017). *UNIX and Linux System Administration Handbook*. 5th Ed., Addison-Wesley.
3. Soyinka, W. (2012). *Linux Administration: A Beginner's Guide*. 6th Ed., McGraw Hill.
4. Stanek, W. (2012). *Windows Server 2012 Administrator's Pocket Consultant*. Microsoft Press.
5. Shotts, W. (2019). *The Linux Command Line*. 2nd Ed., No Starch Press.
6. Chacon, S. & Straub, B. (2014). *Pro Git*. 2nd Ed., Apress.
7. Morris, R. (2016). *Infrastructure as Code*. O'Reilly.
8. Turnbull, J. (2014). *The Docker Book*. Turnbull Press.

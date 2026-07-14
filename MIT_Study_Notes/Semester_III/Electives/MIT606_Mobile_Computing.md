# MIT606 - Mobile Computing

## Course Overview
Mobile Computing covers the principles, technologies, and applications of mobile and wireless systems. It includes mobile architecture, wireless communication protocols, mobile OS, location-based services, and mobile app development.

## Course Objectives
- Understand mobile computing architecture and infrastructure
- Learn wireless communication technologies and standards
- Explore mobile operating systems and development platforms
- Understand location-based services and context-aware computing
- Analyze security challenges in mobile environments

---

## Topic 1: Mobile Computing Fundamentals

### Definition and Scope
- Mobile Computing: Human-computer interaction where the computer is expected to be transported during normal usage
- Enables wireless access to information anytime, anywhere
- Combines mobile communication, mobile hardware, and mobile software

### Key Characteristics
1. **Mobility** - User moves with device across locations
2. **Portability** - Device can be carried easily
3. **Connectivity** - Continuous network connection while moving
4. **Context Awareness** - Adapts to user environment and situation
5. **Constrained Resources** - Limited battery, processing, memory

### Challenges in Mobile Computing
- **Battery Life** - Power management is critical
- **Wireless Interference** - Signal degradation, fading, handoff
- **Security** - Eavesdropping, device theft, malware (increase)
- **Limited Bandwidth** - Lower and variable compared to wired
- **Heterogeneity** - Diverse devices, OS, screen sizes
- **Disconnection** - Intermittent connectivity common

### Mobile Computing vs. Pervasive Computing
- Mobile: User moves with device
- Pervasive: Computing embedded in environment

---

## Topic 2: Wireless Communication Technologies

### Cellular Networks Evolution

| Generation | Technology | Speed | Features |
|------------|-----------|-------|----------|
| 1G | AMPS, NMT | ~2.4 Kbps | Analog voice only |
| 2G | GSM, CDMA | 64-144 Kbps | Digital voice, SMS |
| 2.5G | GPRS, EDGE | 170-384 Kbps | Packet data, MMS |
| 3G | UMTS, WCDMA | 384 Kbps-2 Mbps | Mobile broadband, video calls |
| 4G | LTE, LTE-A | 100 Mbps-1 Gbps | All-IP network, HD streaming |
| 5G | NR (New Radio) | 1-20 Gbps | Ultra-low latency, massive IoT, mmWave |

### Key Wireless Technologies

**Wi-Fi (IEEE 802.11)**
- Standards: a/b/g/n/ac/ax (Wi-Fi 6)
- Range: ~30-100m indoors
- Uses CSMA/CA for medium access
- Modes: Infrastructure (AP-based), Ad-hoc, Mesh

**Bluetooth (IEEE 802.15.1)**
- Short-range (10-100m), low power
- Classic Bluetooth vs. BLE (Bluetooth Low Energy)
- Uses FHSS (Frequency Hopping Spread Spectrum)
- Applications: headsets, wearables, IoT devices

**ZigBee (IEEE 802.15.4)**
- Low-power, low-data rate (250 Kbps)
- Range: 10-100m
- Used in home automation, sensor networks

**NFC (Near Field Communication)**
- Very short range (~10cm)
- Used for contactless payments, ticketing
- Data rate: 106-424 Kbps

### Comparisons

| Technology | Range | Data Rate | Power | Application |
|------------|-------|-----------|-------|-------------|
| Cellular | 10-35 km | Up to 20 Gbps | High | WAN connectivity |
| Wi-Fi | 30-100 m | Up to 9.6 Gbps | Medium | LAN, internet access |
| Bluetooth | 10-100 m | 1-3 Mbps | Low | Device pairing |
| ZigBee | 10-100 m | 250 Kbps | Very low | IoT, sensors |
| NFC | <10 cm | 424 Kbps | Passive | Payments, ID |

---

## Topic 3: Mobile Network Architecture

### GSM Architecture
1. **MS (Mobile Station)** - Mobile device + SIM card
2. **BSS (Base Station Subsystem)**
   - BTS (Base Transceiver Station) - Radio interface
   - BSC (Base Station Controller) - Manages BTS resources
3. **NSS (Network Subsystem)**
   - MSC (Mobile Switching Center) - Call routing
   - HLR (Home Location Register) - Permanent subscriber data
   - VLR (Visitor Location Register) - Temporary visitor data
   - AuC (Authentication Center) - Security
   - EIR (Equipment Identity Register) - Device blacklist
4. **OSS (Operation Support System)** - Network management

### 4G/5G Architecture (All-IP)
- **E-UTRAN** - Evolved UMTS Terrestrial Radio Access Network
- **EPC (Evolved Packet Core)** - All-IP core network
- MME (Mobility Management Entity) - Control plane
- S-GW (Serving Gateway) - Data plane
- P-GW (Packet Data Network Gateway) - External connectivity
- **5G Core** - Service-based architecture, network slicing

### Mobility Management
- **Location Update** - Device registers with new location area
- **Handoff/Handover** - Seamless transition between base stations
  - Hard handoff: Break before make (GSM)
  - Soft handoff: Make before break (CDMA)
- **Roaming** - Using network outside home coverage area

### Location Management Techniques
- **HLR/VLR** architecture tracks current location
- **Location Areas** - Groups of cells for efficient paging
- **Paging** - Network searches for mobile within location area
- **TMSI (Temporary Mobile Subscriber Identity)** - Privacy protection

---

## Topic 4: Mobile Operating Systems

### Android Architecture
1. **Linux Kernel** - Hardware abstraction, drivers, power management
2. **Hardware Abstraction Layer (HAL)** - Interface between hardware and framework
3. **Android Runtime (ART)** - Application execution environment
4. **Native C/C++ Libraries** - WebKit, OpenGL, SQLite, etc.
5. **Java API Framework** - Content providers, activity manager, etc.
6. **System Apps** - Phone, contacts, browser, etc.

### iOS Architecture
1. **Core OS** - Darwin kernel, BSD sockets, file system
2. **Core Services** - Core Foundation, CFNetwork, SQLite
3. **Media Layer** - Graphics (Core Graphics, OpenGL ES), Audio, Video
4. **Cocoa Touch** - UIKit, Foundation Framework
5. **Applications** - Native apps, App Store

### Comparison: Android vs iOS

| Feature | Android | iOS |
|---------|---------|-----|
| Kernel | Linux | Darwin (XNU) |
| Development | Java/Kotlin | Swift/Objective-C |
| Distribution | Google Play, sideloading | App Store only |
| Fragmentation | High (many devices/versions) | Low (limited devices) |
| Open Source | Yes (AOSP) | No (open source core only) |
| Customization | Extensive | Limited |

### Mobile Application Models
- **Native Apps** - Platform-specific (fastest, full access)
- **Web Apps** - Browser-based (cross-platform, limited hardware access)
- **Hybrid Apps** - Web in native container (PhoneGap, Cordova)
- **Cross-Platform Frameworks** - Flutter, React Native, Xamarin

---

## Topic 5: Context-Aware and Location-Based Services

### Context Awareness
- **Definition**: System that adapts to user's context without explicit intervention
- **Context Types**:
  - Computing context (network, bandwidth, device)
  - User context (profile, location, social situation)
  - Physical context (lighting, noise, temperature)
  - Temporal context (time of day, season)

### Location-Based Services (LBS)
- Services that use geographical position to provide information
- **Components**: Mobile device, positioning system, communication network, service provider

### Positioning Technologies

| Technology | Accuracy | Indoor/Outdoor | Method |
|------------|----------|----------------|--------|
| GPS | 5-15m | Outdoor | Satellite trilateration |
| A-GPS | 5-15m | Both | Assisted GPS (network help) |
| Wi-Fi Positioning | 10-50m | Both | RSSI fingerprinting |
| Cell ID | 50m-10km | Both | Cell tower location |
| Bluetooth Beacons | 0.1-5m | Both | Proximity detection |
| Dead Reckoning | Variable | Both | Sensors + last known position |

### Context-Aware Applications
- Smart advertising (location-based offers)
- Navigation and mapping (Google Maps)
- Social networking (friend finder)
- Healthcare (patient monitoring)
- Smart homes (automated settings)
- Mobile learning (location-based education)

### Context Lifecycle
1. **Sensing** - Raw data from sensors
2. **Interpretation** - Raw data to meaningful context
3. **Aggregation** - Combine multiple context sources
4. **Application** - Use context to adapt behavior

---

## Topic 6: Mobile Security and Future Trends

### Mobile Security Threats

**Device-level**
- Device theft/loss
- Malware and ransomware
- Jailbreaking/rooting risks
- Side-loading malicious apps

**Network-level**
- Man-in-the-middle attacks
- Wi-Fi eavesdropping
- Fake base stations (IMSI catchers)
- SIM swapping

**Application-level**
- Permission abuse
- Data leakage
- Insecure data storage
- Reverse engineering

### Security Mechanisms
- **Device Encryption** - Full disk encryption (FDE), file-based encryption (FBE)
- **Secure Boot** - Verified boot chain
- **App Sandboxing** - Isolation between apps
- **Biometric Authentication** - Fingerprint, face, iris
- **Secure Element (SE)** - Hardware security for payments (TEE)
- **MDM (Mobile Device Management)** - Enterprise device control

### Future Trends

**5G and Beyond**
- Enhanced Mobile Broadband (eMBB)
- Ultra-Reliable Low-Latency (URLLC)
- Massive Machine-Type Communications (mMTC)
- Network Slicing, Edge Computing

**Edge Computing**
- Processing at network edge, reducing latency
- Mobile Edge Computing (MEC)
- Fog computing

**AI in Mobile**
- On-device ML (TensorFlow Lite, Core ML)
- Intelligent assistants (Siri, Google Assistant)
- Predictive text, smart camera features

**Foldable and Wearable Devices**
- New form factors
- Wearable health monitoring
- AR/VR headsets

---

## Important Exam Questions

1. Explain the architecture of GSM mobile network with all subsystems.
2. Compare 4G LTE and 5G NR in terms of architecture, speed, and latency.
3. Discuss the challenges in mobile computing and their solutions.
4. Explain the differences between Android and iOS architectures.
5. What is context-aware computing? Explain with examples of context types.
6. How do location-based services work? Explain positioning technologies.
7. Describe the handoff process in cellular networks (hard vs. soft).
8. Compare Wi-Fi, Bluetooth, and ZigBee for IoT applications.
9. Discuss mobile security threats at device, network, and application levels.
10. What is the role of HLR and VLR in GSM mobility management?
11. Explain the mobile application development models (native, web, hybrid, cross-platform).
12. How does context lifecycle work from sensing to application?
13. Discuss the challenges of mobile database management.
14. Explain network slicing in 5G and its applications.
15. What is mobile edge computing and how does it improve performance?

---

## Key Definitions

| Term | Definition |
|------|------------|
| **Handoff** | Process of transferring connection between cells |
| **Roaming** | Using mobile services outside home network |
| **APN** | Access Point Name (gateway to packet network) |
| **IMSI** | International Mobile Subscriber Identity |
| **IMEI** | International Mobile Equipment Identity |
| **MAC** | Medium Access Control protocol for channel sharing |
| **CDMA** | Code Division Multiple Access |
| **OFDMA** | Orthogonal Frequency Division Multiple Access |
| **MIMO** | Multiple Input Multiple Output antennas |
| **QoS** | Quality of Service (bandwidth, delay, jitter) |
| **SLA** | Service Level Agreement |
| **GPS** | Global Positioning System |
| **LBS** | Location-Based Service |
| **RSSI** | Received Signal Strength Indicator |
| **API** | Application Programming Interface |

---

## References

1. Schiller, J. (2003). *Mobile Communications*. 2nd Ed., Addison-Wesley.
2. Stallings, W. (2014). *Wireless Communications & Networks*. 2nd Ed., Pearson.
3. Talukder, A. & Yavagal, D. (2010). *Mobile Computing*. 2nd Ed., McGraw Hill.
4. Rappaport, T. (2009). *Wireless Communications: Principles and Practice*. 2nd Ed., Pearson.
5. Dye, M. et al. (2007). *Mobile Application Development*. O'Reilly.
6. Android Developer Documentation. *Platform Architecture*.
7. 3GPP Specifications for 5G (Release 15-17).
8. Satyanarayanan, M. (2001). "Pervasive Computing: Vision and Challenges." *IEEE Personal Communications*.

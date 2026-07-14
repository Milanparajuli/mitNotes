# MIT556 - Internet of Things (IoT) - Elective Notes

## Course Overview

**Credits:** 3  
**Course Type:** Elective

This course covers the fundamentals of IoT including architecture, communication protocols, sensor networks, cloud integration, security, and application development.

---

## Unit 1: Introduction to IoT

**Definition:** IoT is a network of interconnected physical devices embedded with sensors, software, and connectivity to exchange data over the internet.

**Key Characteristics:**
- Interconnectivity (anytime, anywhere, anything)
- Heterogeneous devices and protocols
- Dynamic changes (devices join/leave)
- Scalability
- Self-configuration
- Interoperability

**IoT Architecture (4-Layer Model):**
```
Application Layer (Smart home, healthcare, industry)
         ↑
Processing/Analytics Layer (Cloud, edge computing)
         ↑
Network/Communication Layer (WiFi, BLE, LoRaWAN, 5G)
         ↑
Perception/Sensing Layer (Sensors, actuators, devices)
```

## Unit 2: IoT Protocols

| Layer | Protocols |
|-------|-----------|
| Application | MQTT, CoAP, HTTP, AMQP, WebSocket |
| Network | IPv6, 6LoWPAN, RPL |
| Physical/Link | IEEE 802.15.4, BLE, WiFi, LoRaWAN, Zigbee, Z-Wave |

**MQTT (Message Queue Telemetry Transport):**
- Publish/subscribe model
- Broker-based communication
- Lightweight, minimal bandwidth
- QoS levels: 0 (at most once), 1 (at least once), 2 (exactly once)

**CoAP (Constrained Application Protocol):**
- UDP-based, RESTful
- Request/response model
- Designed for constrained devices

## Unit 3: IoT Communication Models

- **Device-to-Device:** Direct communication
- **Device-to-Cloud:** Device connects to cloud service
- **Device-to-Gateway:** Device through gateway to cloud
- **Back-end Data Sharing:** Cloud-to-cloud data exchange

## Unit 4: IoT Sensors and Actuators

- **Sensors:** Temperature, humidity, pressure, motion, light, proximity, gas, accelerometer
- **Actuators:** Motors, relays, valves, solenoids, LEDs, buzzers

## Unit 5: IoT and Cloud Integration

- **AWS IoT Core:** Device gateway, device shadow, rules engine
- **Azure IoT Hub:** Device management, telemetry, twin
- **Google Cloud IoT:** Device manager, Pub/Sub, Edge

## Unit 6: IoT Security

| Challenge | Solution |
|-----------|----------|
| Weak authentication | PKI, certificates, secure boot |
| Data encryption | TLS/DTLS, AES |
| Firmware updates | Secure OTA updates |
| Device identity | X.509 certificates, TPM |
| Privacy | Data minimization, anonymization |

---

## References

1. Buyya, R. & Dastjerdi, A.V. (2016). *Internet of Things: Principles and Paradigms*. Morgan Kaufmann.
2. McEwen, A. & Cassimally, H. (2013). *Designing the Internet of Things*. Wiley.
3. AWS IoT Documentation. https://aws.amazon.com/iot/
4. MQTT Specification. https://mqtt.org/

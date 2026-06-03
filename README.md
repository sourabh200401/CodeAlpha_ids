# 🛡️ Smart Network Intrusion Detection and Threat Monitoring System

## 📌 Project Overview

This project was developed as part of the **CodeAlpha Cyber Security Internship Program**.

The **Smart Network Intrusion Detection and Threat Monitoring System** is a cybersecurity solution designed to monitor network traffic, detect suspicious activities, identify potential threats, and generate security alerts in real time.

The system combines an **Old PC as a Security Operations Center (SOC) Server**, a **Raspberry Pi 5 as an Edge Security Gateway**, and **ESP32/Arduino-based IoT devices** to simulate a real-world enterprise and IoT security environment.

The primary goal of this project is to demonstrate how intrusion detection systems can monitor network traffic, detect attacks, and improve overall network security.

---

# 🎯 Objectives

* Monitor network traffic continuously
* Detect suspicious activities and malicious behavior
* Generate real-time alerts
* Log security events
* Simulate an enterprise-grade security monitoring environment
* Understand network intrusion detection concepts
* Build a practical cybersecurity lab environment

---

# 🏗️ System Architecture

```text
                    Internet
                        │
                        ▼
                 Home Router
                        │
        ┌───────────────┼───────────────┐
        │                               │
        ▼                               ▼
    Old PC                        Raspberry Pi 5
 (SOC Server)                   (Security Gateway)
        │                               │
        ▼                               ▼
 Python IDS                     ESP32 Devices
 Alert Engine                   IoT Sensors
 Dashboard                      Smart Devices
        │
        ▼
 Security Logs
```

---

# 🖥️ Hardware Components

## Old PC

Used as the central Security Operations Center (SOC).

### Responsibilities

* Monitor network activity
* Process alerts
* Store logs
* Run dashboard
* Analyze threats

---

## Raspberry Pi 5

Acts as an Edge Security Gateway.

### Responsibilities

* Collect network data
* Forward traffic information
* Monitor IoT devices
* Generate security events

---

## ESP32 Devices

Used to simulate smart IoT devices.

### Examples

* Smart Camera
* Smart Plug
* Temperature Sensor
* Door Lock

---

## Arduino Uno + NRF24L01

Used to simulate wireless sensor communications.

### Examples

* Environmental Sensors
* Wireless Monitoring Nodes
* Sensor Data Collection

---

# ⚙️ Technologies Used

* Python 3
* Socket Programming
* Threading
* Raspberry Pi OS
* Ubuntu Server
* ESP32
* Arduino
* Network Security Concepts
* Intrusion Detection Techniques

---

# 🚀 Features

## Real-Time Network Monitoring

Continuously monitors incoming network activity and connection attempts.

### Information Collected

* Source IP Address
* Destination IP Address
* Connection Attempts
* Traffic Statistics

---

## Port Scan Detection

Detects suspicious scanning activities.

### Example

```text
Nmap Scan
Masscan Scan
```

Alert Generated:

```text
PORT SCAN DETECTED
```

---

## Brute Force Detection

Monitors repeated login attempts.

### Detection Logic

```text
Multiple failed login attempts
within a short period of time
```

Alert Generated:

```text
BRUTE FORCE ATTACK DETECTED
```

---

## IoT Device Monitoring

Tracks behavior of connected IoT devices.

### Normal Activity

```text
ESP32 sends sensor data
every 10 seconds
```

### Suspicious Activity

```text
ESP32 suddenly starts sending
hundreds of requests per second
```

Alert Generated:

```text
ANOMALY DETECTED
```

---

## Security Logging

All suspicious activities are stored in log files.

### Logged Information

* Timestamp
* Source IP
* Alert Type
* Threat Level
* Event Description

---

## Threat Dashboard

Provides a simple dashboard for monitoring system status.

### Dashboard Information

```text
NETWORK IDS DASHBOARD

Active Devices : 8
Threats Today  : 3
Blocked IPs    : 2
Port Scans     : 1
Anomalies      : 2
```

---

# 🔍 Detection Modules

## Module 1: Port Scan Detection

Detects repeated connection attempts from a single source.

---

## Module 2: Brute Force Detection

Detects multiple failed login attempts.

---

## Module 3: DDoS Detection

Identifies unusually high traffic rates.

---

## Module 4: IoT Anomaly Detection

Detects abnormal behavior from IoT devices.

---

# 📂 Project Structure

```text
CodeAlpha_SmartNetworkIDS

│
├── ids_server.py
├── packet_monitor.py
├── alert_engine.py
├── dashboard.py
│
├── logs
│   └── alerts.log
│
├── esp32
│   └── sensor_node.ino
│
├── raspberrypi
│   └── gateway.py
│
├── screenshots
│
└── README.md
```

---

# ▶️ How to Run

## Clone Repository

```bash
git clone https://github.com/yourusername/CodeAlpha_SmartNetworkIDS.git
```

## Navigate to Project Folder

```bash
cd CodeAlpha_SmartNetworkIDS
```

## Run IDS Server

```bash
python3 ids_server.py
```

## Start Monitoring

The IDS will begin monitoring incoming network connections and generating alerts for suspicious activities.

---

# 📈 Learning Outcomes

Through this project, I learned:

* Network Security Fundamentals
* Intrusion Detection Concepts
* Threat Monitoring Techniques
* Port Scan Detection
* Brute Force Detection
* IoT Security Monitoring
* Security Logging and Alerting
* Python Socket Programming
* Security Operations Center (SOC) Concepts

---

# 📖 Internship Task Mapping

✔ Set up a Network-Based Intrusion Detection System

✔ Configure detection rules and alerts

✔ Monitor network traffic continuously

✔ Detect suspicious activities

✔ Implement response mechanisms

✔ Generate security logs

✔ Visualize threat statistics

---

# 👨‍💻 Author

**Sourabh Dey**

BCA Student

Assam down town University

Cyber Security Intern @ CodeAlpha

---

# 🙏 Acknowledgement

Special thanks to **CodeAlpha** for providing the opportunity to gain practical experience in cybersecurity, network monitoring, and intrusion detection through hands-on projects.

---

# 🔐 Cyber Security | Network Security | IDS | Python | Raspberry Pi | ESP32 | IoT Security | CodeAlpha

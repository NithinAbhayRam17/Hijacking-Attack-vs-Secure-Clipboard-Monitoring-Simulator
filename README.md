GITHUB – README.me
# Clipboard Attack vs Defense Simulator
## Description
This project is a GUI-based Cyber Range simulation developed in Python using Tkinter. It demonstrates a **clipboard hijacking attack** along with multiple **defense mechanisms**, including detection and attack blocking.
The application shows how malicious software can modify clipboard data and how a system can detect, alert, and prevent such tampering.
## Objective
- Simulate clipboard hijacking attacks
- Detect unauthorized data modification
- Provide real-time alerts and monitoring
- Implement attack blocking as a defense
- Visualize attack activity
## Attack Simulation
When **Attack Mode is ON**, the system behaves like simulated malware:
1. User copies text
2. Clipboard data is intercepted
3. Data is modified before pasting
## Defense Mechanisms
### 1. Detection
- Compares original and pasted data
- Detects mismatch (tampering)
- Generates:
- Alert message
- Sound alert
- Log entry
### 2. Attack Blocking
- When blocking is enabled, the system prevents malicious modification
- Clipboard retains original data even if attack mode is ON
- Ensures safe output during paste
## Features
- Clipboard Copy/Paste Simulation
- Attack Mode Toggle (ON/OFF)
- **Attack Blocking Feature (Defense Layer)**
- Real-time Tampering Detection
- Activity Logging System
- Live Statistics Dashboard:
- Total Copies
- Attack Count
- Detection Alerts
- Graph Visualization (Safe vs Attacks)
- Alert Sound on Detection
- Reset Statistics Option
- Clear Logs Functionality
- Dark-Themed GUI Interface
- Visual Status Indicator (Secure / Attack Mode)
## Technologies Used
- Python
- Tkinter
- Matplotlib
## How to Run
1. Install required library:
pip install matplotlib
2. Run the program:
python clipboard_simulator.py
## Working Process
1. User enters text and clicks **Copy**
2. If Attack Mode is:
- OFF → Normal behavior
- ON → Data may be modified
3. If **Block Attack is enabled**:
- Original data is preserved
- Attack is prevented
4. User clicks **Paste**
5. System:
- Displays output
- Detects tampering (if any)
- Plays alert sound
- Updates logs and statistics
## Output
- Logs show all activities in real time
- Dashboard tracks:
- Copies
- Attacks
- Alerts
- Graph shows Safe vs Attack operations
## Real-World Relevance
This simulates **clipboard hijacking malware**, commonly used in:
- Cryptocurrency attacks
- Data manipulation attacks
It also demonstrates how **defensive mechanisms like blocking and monitoring** can prevent such threats.

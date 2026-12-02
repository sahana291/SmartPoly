# 🌱 SmartPoly
### Intelligent Microclimate Monitoring and Predictive Ventilation for Precision Polyhouse Farming

**Problem Statement:** EYICPS#56 – Real-Time Polyhouse Environmental Monitoring for Precision Farming

SmartPoly is an IoT-based polyhouse environmental monitoring system designed to monitor temperature, humidity and light conditions. It aims to help farmers identify unfavourable environmental conditions and support better ventilation decisions through sensor-based monitoring and a web dashboard.

---

## 📌 1. Problem Statement

Polyhouse environments can experience uneven temperature and humidity across different zones. These variations may create localized hotspots and unfavourable growing conditions.

Conventional manual monitoring may not identify these changes early enough.

SmartPoly aims to provide continuous environmental monitoring and support timely intervention.

## 💡 2. Proposed Solution

SmartPoly combines IoT sensors, Python-based data processing, an SQLite database and a Streamlit dashboard.

The system is designed to:

- Monitor temperature and humidity.
- Measure light levels.
- Store environmental readings.
- Display live sensor information.
- Generate environmental alerts.
- Support future crop-aware stress assessment.
- Support future automated ventilation.

## 🏗️ 3. System Architecture

### Current Sprint 01 Architecture

```text
ESP32 + DHT22 + LDR
         |
         v
   Sensor Readings
         |
         v
  Python Simulator
         |
         v
   SQLite Database
         |
         v
  Streamlit Dashboard
         |
         v
 Environmental Monitoring
```

**Note:** Sprint 01 currently uses a Wokwi virtual sensor prototype and Python-generated simulated readings for dashboard testing.

## 🔧 4. Hardware Components

| Component | Purpose |
|---|---|
| ESP32 | Microcontroller |
| DHT22 | Temperature and humidity monitoring |
| LDR | Light-level monitoring |
| Breadboard | Circuit connections |
| Jumper wires | Component connections |

The virtual prototype uses DHT22 and LDR as substitutes for the planned SHT31 and BH1750 sensors.

## 💻 5. Technologies Used

| Technology | Purpose |
|---|---|
| Arduino IDE | ESP32 programming |
| Wokwi | Virtual circuit simulation |
| Python | Backend processing |
| SQLite | Sensor data storage |
| Streamlit | Web dashboard |
| Pandas | Data handling |
| Git & GitHub | Version control |

## 📊 6. Dashboard Features

The current dashboard provides:

- Temperature monitoring.
- Humidity monitoring.
- Light-level monitoring.
- Automatic dashboard refresh.
- Temperature trend graph.
- Humidity trend graph.
- Light-level trend graph.
- Recent sensor readings table.
- Preliminary temperature alert.

## 🧠 7. Future Enhancements

The following features are planned for subsequent development stages:

- Integration with physical ESP32 hardware.
- Three-zone environmental monitoring.
- Crop-specific environmental profiles.
- SmartPoly Stress Index (SSI).
- Polyhouse Uniformity Index (PUI).
- Predictive hotspot warnings.
- Automated exhaust fan control.
- Farmer-friendly environmental alerts.

## 📁 8. Project Structure

```text
SmartPoly/
│
├── esp32/
│   └── sketch.ino
│
├── backend/
│   ├── database.py
│   ├── receiver.py
│   └── sensor_simulator.py
│
├── dashboard/
│   └── app.py
│
├── .gitignore
└── README.md
```

The SQLite database is generated locally and excluded from Git tracking.

## ⚙️ 9. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/sahana291/SmartPoly.git
```

### Step 2: Open the project folder

```bash
cd SmartPoly
```

### Step 3: Install dependencies

```bash
python -m pip install streamlit pandas pyserial
```

### Step 4: Initialize the database

```bash
python backend/database.py
```

### Step 5: Start the sensor simulator and receiver

```bash
python backend/receiver.py
```

### Step 6: Launch the dashboard

Open another terminal:

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open in your browser.

## 🌾 10. Expected Impact

SmartPoly aims to support small and medium-scale polyhouse farmers through affordable environmental monitoring, early identification of unfavourable conditions and future ventilation automation.

Its effectiveness will be evaluated through prototype testing and environmental measurements.

## 👩‍💻 11. Project Status

**Sprint 01 – Virtual Prototype Development**

| Module | Status |
|---|---|
| ESP32 virtual simulation | Completed |
| DHT22 integration | Completed |
| LDR integration | Completed |
| Python sensor simulator | Completed |
| SQLite database | Completed |
| Streamlit dashboard | Completed |
| Physical hardware validation | Pending |
| Three-zone monitoring | Planned |
| SSI and PUI implementation | Planned |
| Predictive ventilation | Planned |

## 📌 12. Repository

GitHub: https://github.com/sahana291/SmartPoly

---

**SmartPoly – Towards smarter and more efficient polyhouse environmental monitoring.** 🌱

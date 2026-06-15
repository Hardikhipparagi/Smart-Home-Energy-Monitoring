# Smart Home Energy Monitoring System

## Overview

The Smart Home Energy Monitoring System is an IoT-inspired project that monitors electrical energy consumption, estimates electricity cost, generates alerts for high power usage, and visualizes energy trends through an interactive dashboard.

## Problem Statement

Many households are unaware of how much electricity individual appliances consume. This leads to higher electricity bills and energy wastage. This project provides real-time monitoring and analytics to improve energy efficiency.

## Features

* Real-time energy monitoring
* Voltage and current simulation
* Power consumption calculation
* Energy usage calculation
* Cost estimation
* High consumption alerts
* Interactive Streamlit dashboard
* CSV data logging
* PDF report generation

## Technologies Used

* Python
* Streamlit
* Pandas
* Plotly
* ReportLab

## Project Architecture

Current Sensor / Simulator

↓

Data Collection

↓

Power Calculation

↓

Energy Calculation

↓

CSV Storage

↓

Dashboard Visualization

↓

Alerts & Reports

## Installation

```bash
pip install -r requirements.txt
```

## Run Simulator

```bash
python python_simulation/energy_simulator.py
```

## Run Dashboard

```bash
streamlit run dashboard/app.py
```

## Outputs

* Real-time dashboard
* Energy consumption logs
* Cost estimation
* High usage alerts
* PDF reports

## Future Improvements

* ESP32 integration
* MQTT communication
* ThingSpeak dashboard
* Home Assistant integration
* AI-based energy forecasting
* Appliance-level monitoring

## Author

Hardik Hipparagi
Final Year Engineering Student
IoT and AI Enthusiast

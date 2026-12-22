# 🌱 PLANT ATM – Smart Plant Monitoring System

**Monitor. Detect. Respond.**

## 1. Introduction

PLANT ATM is an Arduino-based smart plant monitoring system designed to monitor soil moisture and help users identify when their plants require watering.

The system uses a soil moisture sensor connected to an Arduino UNO. The sensor collects soil moisture readings and sends the data to a Python application. A Flask web server processes and provides the readings to a web dashboard for real-time monitoring.

## 2. Problem Statement

Plants often suffer because of irregular watering and the lack of proper soil moisture monitoring. People may forget to water their plants or may not know when watering is required.

PLANT ATM aims to address this problem through a simple, affordable and technology-based monitoring solution.

## 3. Objectives

- Monitor soil moisture levels.
- Identify dry and moist soil conditions.
- Provide visual alerts using LEDs.
- Display live sensor readings on a web dashboard.
- Identify when watering is required.
- Develop a foundation for future automatic watering.

## 4. Hardware Requirements

| Component | Purpose |
|---|---|
| Arduino UNO R3 | Main microcontroller |
| Soil Moisture Sensor | Measures soil moisture |
| Red LEDs | Indicate dry soil |
| Green LEDs | Indicate moist soil |
| Resistors | LED current limiting |
| Breadboard | Circuit connections |
| Jumper Wires | Electrical connections |
| USB Cable | Arduino communication |

## 5. Software Requirements

- Arduino IDE
- Python
- PySerial
- Flask
- HTML
- CSS
- JavaScript

## 6. System Architecture

Soil Moisture Sensor  
↓  
Arduino UNO  
↓  
Serial Communication (USB)  
↓  
Python + PySerial  
↓  
Flask Web Server  
↓  
Web Dashboard

## 7. Working Methodology

1. The soil moisture sensor measures the moisture level in the soil.
2. The Arduino UNO reads the sensor value through its analog input.
3. The Arduino identifies whether the soil is dry or moist using a threshold.
4. Red LEDs turn ON when dry soil is detected.
5. Green LEDs turn ON when moist soil is detected.
6. The readings are transmitted to the computer through serial communication.
7. Python receives the readings and the Flask server makes the latest data available.
8. The web dashboard displays the soil moisture reading and its condition.

## 8. Prototype Features

- Live soil moisture monitoring.
- Dry and moist soil detection.
- Dual-colour LED indication.
- Python-based serial communication.
- Flask-powered web dashboard.
- Visual representation of watering requirements.

## 9. Testing

The prototype was tested under dry and moist soil conditions.

- Dry soil: Sensor readings were approximately 1023.
- Moist soil: Sensor readings varied approximately between 307 and 403 during observed tests.
- Dry condition: Red LEDs turned ON.
- Moist condition: Green LEDs turned ON.
- Dashboard: Live readings and soil status were displayed.

These are observed prototype readings, not universal sensor calibration values.

## 10. Current Limitations

- Physical water pump automation is not yet connected.
- The system currently detects watering requirements but does not physically water the plant.
- Sensor readings may vary depending on soil type and sensor placement.

## 11. Future Enhancements

- Integration of a suitable automatic water pump driver and power supply.
- Physical automatic watering.
- Mobile application integration.
- Cloud-based monitoring.
- Multiple plant monitoring.
- Improved sensor calibration and monitoring.

## 12. Demonstration Video

[https://drive.google.com/drive/folders/1NP8_a78F4qjN7PJ_pdpCDJvLx9f1fISC?usp=sharing]

## 13. Project Documentation

The complete project report is available in the root directory of this repository.

## 14. Project Repository

GitHub: [https://github.com/iblamejayaditya/PLANT-ATM.git]

---

**PLANT ATM – Making Plant Care Smarter Through Technology.**

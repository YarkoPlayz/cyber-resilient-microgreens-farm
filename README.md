# Cyber-Resilient Microgreens Farm

A microgreens growing system designed around local control, environmental sensing, and fault-tolerant operation using an ESP32-S3 and Raspberry Pi.

## Project Goals

- Automate environmental monitoring and control
- Keep critical control local to the ESP32
- Use the Raspberry Pi for higher-level monitoring, logging, and analysis
- Design the system with cybersecurity and resilience in mind
- Document the engineering process, testing, and failures

## Current Progress

- ESP32-S3 development environment configured
- Onboard RGB LED diagnostic completed
- GPIO38 confirmed for the onboard RGB LED
- GitHub repository and version-control workflow established

## Planned System Architecture

ESP32-S3:
- Reads sensors
- Controls local actuators
- Maintains critical operation if network services fail

Raspberry Pi:
- Stores data
- Hosts monitoring services
- Performs higher-level analysis
- Provides network-connected functionality

## Status

Early prototype stage.

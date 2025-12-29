# Azure NSG Flow Log Analyzer (Python)

A Python-based security analysis tool that parses Azure Network Security Group (NSG) Flow Logs (v4) exported in JSON format, normalizes raw flow data, and generates actionable security insights such as denied traffic analysis, top source IPs, port scanning behavior, and rule effectiveness.

This project simulates real-world network monitoring and SOC-style analysis workflows using cloud-native log data.

### Project Overview

Azure NSG Flow Logs capture network traffic flowing to and from Azure resources at the NSG level. While the raw logs are valuable, they are difficult to interpret directly due to nested JSON structures and compact flow tuple formats.

This tool ingests NSG Flow Log JSON exports, parses and normalizes raw flowTuple data, analyzes allowed versus denied traffic, identifies suspicious network behavior, and produces clean, human-readable reports.

### Key Features

- JSON Log Ingestion: Supports Azure NSG Flow Logs (v4) and handles deeply nested flow structures.

- Flow Normalization: Extracts timestamps, IP addresses, ports, protocol, direction, action, and NSG rule names. Converts raw flow tuples into structured Python objects.

- Security Analytics: Provides an allowed versus denied traffic breakdown, identifies top source IPs targeting the VM, highlights commonly probed destination ports, analyzes NSG rule effectiveness, and detects basic scanning behavior such as high-volume denied traffic or multi-port access attempts.

- Reporting: Generates summary statistics and alert-style findings for suspicious activity with exportable output formats such as JSON and CSV.

### High-Level Processing Flow

1. Load NSG Flow Log JSON file(s)

2. Traverse flow records and extract flow tuples

3. Normalize raw flow data into structured fields

4. Perform security-focused analysis

5. Generate summary and alert reports

### Technologies Used

- Python 3

- JSON parsing

### Security Focus

This project emphasizes detection and visibility, complementing preventive security controls. It mirrors real-world SOC concepts such as network telemetry analysis, perimeter defense validation, threat signal extraction from logs, and log normalization and enrichment.

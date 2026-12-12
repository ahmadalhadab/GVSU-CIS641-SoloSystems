# Software Requirements Specification

**Project:** Cargo Logistics System
**Student:** Ahmad Alhadab
**Team:** Solo Systems
**Course:** CIS 641 – Systems Analysis and Design
**Version:** Final
**Date:** December 11, 2026

# Overview

This document describes the final software requirements for the Cargo Logistics System. The system helps small transportation companies manage shipments, drivers, vehicles, delivery status, payments, and expenses. The application uses Python and SQLite to provide a simple command-line interface and persistent data storage.

# Software Requirements

The requirements are divided into functional and non-functional requirements. Each requirement has a unique identifier to support testing and traceability.

## Functional Requirements

### Shipment and Delivery Management

| ID | Requirement |
|---|---|
| FR1 | The system shall allow an authenticated user to create a shipment with pickup and delivery locations. |
| FR2 | The system shall allow an authenticated user to assign an available driver and vehicle to a shipment. |
| FR3 | The system shall allow an authenticated user to update shipment status from Assigned to Picked Up and from Picked Up to Delivered. |
| FR4 | The system shall display shipment details, assigned drivers, assigned vehicles, and current shipment status. |
| FR5 | The system shall reject shipment creation when either the pickup or delivery location is empty. |

### Resource and Financial Management

| ID | Requirement |
|---|---|
| FR6 | The system shall allow an authenticated user to register a driver by entering the driver's name. |
| FR7 | The system shall allow an authenticated user to register a vehicle using a unique license plate number. |
| FR8 | The system shall prevent a driver or vehicle from being assigned to multiple active shipments. |
| FR9 | The system shall allow an authenticated user to record non-negative shipment payments and trip expenses. |
| FR10 | The system shall generate a report showing total shipments, delivered shipments, revenue, expenses, and net income. |

## Non-Functional Requirements

### Security and Data Integrity

| ID | Requirement |
|---|---|
| NFR1 | The system shall require successful authentication before displaying the main application menu. |
| NFR2 | The system shall require an administrator password containing at least eight characters during initial account creation. |
| NFR3 | The system shall store passwords using salted PBKDF2-SHA256 hashes rather than plain text. |
| NFR4 | The system shall use parameterized SQL statements when processing user-provided database values. |
| NFR5 | The system shall enforce foreign key constraints to prevent invalid driver and vehicle references. |

### Performance, Reliability, and Usability

| ID | Requirement |
|---|---|
| NFR6 | The system shall display shipment records within three seconds under normal operating conditions with up to 1,000 shipments. |
| NFR7 | The system shall preserve committed shipment records after the application is closed and restarted. |
| NFR8 | The system shall display an error message for invalid numeric input or database constraint violations and return the user to the main menu. |
| NFR9 | The system shall provide a numbered menu that allows users to select available operations and exit the application. |
| NFR10 | The system shall run on Windows, macOS, and Linux with Python 3.10 or later without requiring third-party Python packages. |

## Scope and Limitations

The final prototype uses a local SQLite database and a single administrator account. Separate dispatcher and driver accounts, mobile access, and real-time GPS tracking are outside the current implementation scope. These features may be considered for future releases.

The performance and cross-platform requirements are acceptance targets that require verification through testing.

# Change Management Plan

## Purpose

The purpose of this change management plan is to introduce the Cargo Logistics System into a small transportation company's daily operations while minimizing disruption and helping employees adapt to the new system.

## 1. Stakeholder Communication

Before implementation, the company manager will meet with dispatchers, drivers, and administrative employees to explain the purpose of the application. The meeting will describe how the system can improve shipment organization, reduce assignment conflicts, and simplify financial reporting.

Employees will have an opportunity to ask questions and identify concerns about replacing existing manual processes.

## 2. Employee Training

Dispatchers and administrative employees will participate in a practical training session using sample shipment records. The training will demonstrate account creation, shipment creation, driver and vehicle registration, shipment assignment, delivery status updates, and financial reporting.

Employees will receive written instructions explaining each menu option. Drivers will initially communicate pickup and delivery updates to the authorized operator because the current prototype does not provide separate driver accounts.

Training will be considered successful when the designated operator can complete a sample shipment from creation through delivery without assistance.

## 3. System Integration

The application will initially operate on a designated company computer with Python installed. Existing shipment, driver, and vehicle information will be reviewed and entered manually into the system.

During the transition, the company will continue using its existing dispatch process while comparing the new system's records with existing records.

The SQLite database will be backed up regularly when the application is closed. Integration with external dispatch platforms and accounting software may be considered in future releases.

## 4. Pilot Implementation

The company will conduct a one-week pilot using a small number of shipments. During this period, the designated operator will create shipments, assign resources, update delivery status, and record financial information.

The manager will review shipment records and financial reports daily. Any differences between existing records and the new system will be documented and investigated.

Full adoption will occur after the pilot demonstrates that the required business operations can be completed successfully.

## 5. Issue Reporting and Resolution

Employees will report software problems to the designated system administrator. Each issue will be documented with a description, date, steps to reproduce, and priority level.

Critical issues, such as data loss or authentication failures, will receive immediate attention. Other issues will be prioritized according to their impact on daily operations.

The developer will use GitHub Issues to track reported problems, document corrections, and verify that each issue has been resolved before closing it.

## 6. Change Control

Requests for new features or modifications will be reviewed by the company manager and developer. Each request will be evaluated based on business value, implementation effort, security, and potential operational impact.

Approved changes will be implemented and tested before deployment. The software requirements specification and related diagrams will be updated when necessary.

## 7. Backup and Recovery

Before deploying a software update, the administrator will create a backup of the SQLite database and retain a copy of the previous application version.

If an update causes a critical failure, the administrator will stop the application, restore the previous version and database backup when appropriate, and review any transactions that occurred after the backup.

## 8. Evaluation and Continuous Improvement

After implementation, the manager will review employee feedback, shipment accuracy, assignment conflicts, and financial reporting accuracy.

The results will be used to identify improvements for future versions, including role-based access, mobile interfaces, and integration with external logistics platforms.

# Traceability Links

This section connects software requirements with design artifacts. The mappings identify the requirements supported by each artifact. TBD indicates that a corresponding artifact has not yet been established.

## Use Case Diagram Traceability

| Artifact ID | Artifact Name | Requirement ID |
|---|---|---|
| UC1 | Create Load | FR1, FR5 |
| UC2 | Assign Driver | FR2, FR8 |
| UC3 | Track Delivery Status | FR4 |
| UC4 | Update Load Status | FR3 |
| UC5 | Record Load Payment | FR9 |
| UC6 | Record Trip Expenses | FR9 |
| UC7 | View Payment Summary | FR10 |
| UC8 | Generate Delivery Report | FR10 |

## Class Diagram Traceability

| Artifact Name | Requirement ID |
|---|---|
| Shipment | FR1, FR2, FR3, FR4, FR5, FR9 |
| Driver | FR2, FR6, FR8 |
| Vehicle | FR2, FR7, FR8 |

## Activity Diagram Traceability

| Artifact ID | Artifact Name | Requirement ID |
|---|---|---|
| AD1 | Assign a Cargo Load | FR1, FR2, FR8 |
| AD2 | Pickup and Delivery | FR3, FR4 |

## Requirements Pending Artifact Mapping

| Requirement ID | Artifact |
|---|---|
| NFR1 | TBD |
| NFR2 | TBD |
| NFR3 | TBD |
| NFR4 | TBD |
| NFR5 | TBD |
| NFR6 | TBD |
| NFR7 | TBD |
| NFR8 | TBD |
| NFR9 | TBD |
| NFR10 | TBD |

# Software Artifacts

This section provides access to the project documentation, design diagrams, and application source code.

- [Original Software Requirements Specification](software_requirements_specification.md)
- [Project Proposal](proposal-template.md)
- [Application Source Code](../src/main.py)
- [Project README](../README.md)
- [Project Website](index.html)
- [Activity Diagram](../artifacts/activity_diagram.md)
- [Class Diagram](../artifacts/class_diagram.md)
- [Sequence Diagram](../artifacts/sequence_diagram.md)
- [Use Case Diagram](../artifacts/use_case_diagram.md)

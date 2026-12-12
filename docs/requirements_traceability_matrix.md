# Requirements Traceability Matrix

## Cargo Logistics System

**Course:** CIS 641
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## Purpose

This matrix connects the software requirements to system design components and planned verification activities to ensure complete requirements coverage.

## Functional Requirements Traceability

| ID | Requirement | Design / Implementation Component | Test Case | Expected Result |
|---|---|---|---|---|
| FR1 | Create shipment | Shipment Management | TC01 | Shipment is created successfully |
| FR2 | Assign driver and vehicle | Resource Assignment | TC02 | Available resources are assigned |
| FR3 | Update shipment status | Shipment Management | TC03 | Valid status transitions are accepted |
| FR4 | Display shipment details | Shipment Tracking | TC04 | Shipment details and status are displayed |
| FR5 | Validate shipment locations | Input Validation | TC05 | Empty locations are rejected |
| FR6 | Register driver | Driver Management | TC06 | Driver record is created |
| FR7 | Register vehicle | Vehicle Management | TC07 | Unique license plate is accepted and duplicates are rejected |
| FR8 | Prevent duplicate assignments | Resource Management | TC08 | Conflicting assignments are rejected |
| FR9 | Record payments and expenses | Financial Management | TC09 | Non-negative amounts are accepted and negative amounts are rejected |
| FR10 | Generate financial report | Reporting Module | TC10 | Shipment totals, revenue, expenses, and net income are calculated correctly |

## Non-Functional Requirements Traceability

| ID | Requirement | Design / Implementation Component | Test Case | Expected Result |
|---|---|---|---|---|
| NFR1 | User authentication | Authentication Module | TC11 | Main menu is inaccessible before authentication |
| NFR2 | Minimum password length | Account Management | TC12 | Passwords shorter than eight characters are rejected |
| NFR3 | Secure password storage | Password Hashing | TC13 | Passwords are stored using salted PBKDF2-SHA256 hashes |
| NFR4 | Parameterized SQL statements | Database Access | TC14 | User input is processed safely using SQL parameters |
| NFR5 | Foreign key constraints | SQLite Database | TC15 | Invalid resource references are rejected |
| NFR6 | Response time | Database Queries | TC16 | Up to 1,000 shipment records are displayed within three seconds |
| NFR7 | Persistent data storage | SQLite Database | TC17 | Committed records remain available after restarting |
| NFR8 | Error handling | Input Validation | TC18 | Invalid numeric input and constraint violations produce an error and return the user to the main menu |
| NFR9 | Numbered application menu | Command-Line Interface | TC19 | Users can select operations and exit |
| NFR10 | Cross-platform compatibility | Python Runtime | TC20 | Application runs on Windows, macOS, and Linux with Python 3.10 or later without third-party packages |

## Requirements Coverage

- Functional requirements: 10
- Non-functional requirements: 10
- Total requirements: 20
- Planned test cases: 20
- Requirements mapped to test cases: 100%

## Verification Status

The test cases represent planned verification activities. Actual test results must be documented after execution. Requirements coverage does not imply that all tests have passed.

## Related Documentation

- [Final Software Requirements Specification](software_requirements_specification_final.md)
- [Use Case Diagram](../artifacts/use_case_diagram.md)
- [Class Diagram](../artifacts/class_diagram.md)
- [Sequence Diagram](../artifacts/sequence_diagram.md)
- [Activity Diagram](../artifacts/activity_diagram.md)

# Activity Diagram

**Project:** Cargo Logistics System
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## Overview

This activity diagram illustrates the shipment management workflow, including user authentication, shipment creation, driver and vehicle assignment, delivery tracking, and financial reporting.

## System Activity Diagram

```mermaid
flowchart TD
A((Start)) --> B[Sign In]
B --> C{Valid Credentials?}
C -->|No| D[Display Login Error]
D --> B
C -->|Yes| E[Display Main Menu]
E --> F[Create Shipment]
F --> G[Enter Shipment Details]
G --> H[Save Shipment]
H --> I[Select Driver and Vehicle]
I --> J{Resources Available?}
J -->|No| K[Select Different Resources]
K --> I
J -->|Yes| L[Assign Driver and Vehicle]
L --> M[Update Status to Picked Up]
M --> N[Track Shipment Status]
N --> O{Shipment Delivered?}
O -->|No| N
O -->|Yes| P[Update Status to Delivered]
P --> Q[Record Load Payment]
Q --> R[Record Trip Expenses]
R --> S[View Payment Summary]
S --> T[Generate Delivery Report]
T --> U[Sign Out]
U --> V((End))
```

## Activity Description

1. The authorized user signs in to the system.
2. The system validates the user credentials.
3. The user creates a shipment and enters its details.
4. An available driver and vehicle are assigned.
5. The shipment status is updated and monitored.
6. The shipment is marked as delivered.
7. Payments and trip expenses are recorded.
8. The system generates financial and delivery reports.
9. The user signs out.

## Requirements Traceability

| Activity | Requirement ID |
|---|---|
| User authentication | NFR2 |
| Shipment creation | FR1, FR5 |
| Driver and vehicle assignment | FR2, FR8 |
| Shipment status update | FR3 |
| Shipment tracking | FR4 |
| Payment and expense recording | FR9 |
| Financial and delivery reporting | FR10 |

## Related Documentation

- [Final Software Requirements Specification](../docs/software_requirements_specification_final.md)
- [Use Case Diagram](use_case_diagram.md)
- [Class Diagram](class_diagram.md)
- [Sequence Diagram](sequence_diagram.md)
- [Application Source Code](../src/main.py)

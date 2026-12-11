# Sequence Diagram

**Project:** Cargo Logistics System
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## Overview

This sequence diagram illustrates the interactions between the authorized user, the Cargo Logistics System, and the database during shipment management.

## Shipment Management Sequence

```mermaid
sequenceDiagram
actor U as Authorized User
participant S as Cargo Logistics System
participant DB as Database

U->>S: Sign in
S->>DB: Validate credentials
DB-->>S: Authentication result

alt Valid credentials
S-->>U: Display main menu

U->>S: Create shipment
S->>DB: Save shipment details
DB-->>S: Shipment created
S-->>U: Display confirmation

U->>S: Assign driver and vehicle
S->>DB: Check availability
DB-->>S: Availability result

alt Resources available
S->>DB: Save assignment
S-->>U: Assignment successful
else Resources unavailable
S-->>U: Display error message
end

U->>S: Update shipment status
S->>DB: Save new status
DB-->>S: Update confirmed
S-->>U: Display updated status

U->>S: View shipment details
S->>DB: Retrieve shipment information
DB-->>S: Shipment information
S-->>U: Display shipment details

else Invalid credentials
S-->>U: Display login error
end
```

## Requirements Traceability

| Interaction | Requirement ID |
|---|---|
| User authentication | NFR2 |
| Create shipment | FR1 |
| Assign driver and vehicle | FR2, FR8 |
| Update shipment status | FR3 |
| View shipment details | FR4 |

## Related Documentation

- [Final Software Requirements Specification](../docs/software_requirements_specification_final.md)
- [Use Case Diagram](use_case_diagram.md)
- [Class Diagram](class_diagram.md)
- [Application Source Code](../src/main.py)

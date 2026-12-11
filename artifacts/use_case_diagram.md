# Use Case Diagram

**Project:** Cargo Logistics System
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## Overview

This diagram represents the interactions between the authorized user and the Cargo Logistics System. It describes shipment management, resource assignment, delivery tracking, and financial reporting.

## System Use Cases

```mermaid
flowchart LR
User["Authorized User"]

subgraph CLS["Cargo Logistics System"]
UC0([Sign In])
UC1([Create Load])
UC2([Assign Driver and Vehicle])
UC3([Track Delivery Status])
UC4([Update Load Status])
UC5([Record Load Payment])
UC6([Record Trip Expenses])
UC7([View Payment Summary])
UC8([Generate Delivery Report])
UC9([Register Driver])
UC10([Register Vehicle])
end

User --- UC0
User --- UC1
User --- UC2
User --- UC3
User --- UC4
User --- UC5
User --- UC6
User --- UC7
User --- UC8
User --- UC9
User --- UC10
```

## Actor Description

The authorized user manages shipments, registers drivers and vehicles, assigns available resources, updates delivery status, and records financial information.

The current prototype uses a single administrator account.

## Requirements Traceability

| Use Case ID | Use Case | Requirement ID |
|---|---|---|
| UC0 | Sign In | NFR1, NFR2 |
| UC1 | Create Load | FR1, FR5 |
| UC2 | Assign Driver and Vehicle | FR2, FR8 |
| UC3 | Track Delivery Status | FR4 |
| UC4 | Update Load Status | FR3 |
| UC5 | Record Load Payment | FR9 |
| UC6 | Record Trip Expenses | FR9 |
| UC7 | View Payment Summary | FR10 |
| UC8 | Generate Delivery Report | FR10 |
| UC9 | Register Driver | FR6 |
| UC10 | Register Vehicle | FR7 |

## Related Documentation

- [Final Software Requirements Specification](../docs/software_requirements_specification_final.md)
- [Application Source Code](../src/main.py)

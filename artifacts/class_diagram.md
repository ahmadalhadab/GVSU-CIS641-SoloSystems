# Class Diagram

**Project:** Cargo Logistics System
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## Overview

This class diagram describes the main entities and relationships in the Cargo Logistics System.

## System Class Diagram

```mermaid
classDiagram
class User {
+int userId
+string username
+string passwordHash
+signIn()
+signOut()
}

class Shipment {
+int shipmentId
+string pickupLocation
+string deliveryLocation
+string status
+createShipment()
+updateStatus()
+assignResources()
}

class Driver {
+int driverId
+string name
+string phone
+string availability
}

class Vehicle {
+int vehicleId
+string vehicleNumber
+string vehicleType
+string availability
}

class Payment {
+int paymentId
+float amount
+string paymentDate
+recordPayment()
}

class Expense {
+int expenseId
+string description
+float amount
+recordExpense()
}

class Report {
+int reportId
+generateDeliveryReport()
+generatePaymentSummary()
}

User "1" --> "0..*" Shipment : manages
Driver "0..1" -- "0..*" Shipment : delivers
Vehicle "0..1" -- "0..*" Shipment : transports
Shipment "1" -- "0..*" Payment : receives
Shipment "1" -- "0..*" Expense : incurs
Report ..> Shipment : analyzes
Report ..> Payment : summarizes
Report ..> Expense : summarizes
```

## Class Description

| Class | Responsibility |
|---|---|
| User | Authentication and system access |
| Shipment | Shipment creation and status management |
| Driver | Driver information and availability |
| Vehicle | Vehicle information and availability |
| Payment | Recording shipment payments |
| Expense | Recording trip expenses |
| Report | Generating operational and financial reports |

## Related Documentation

- [Use Case Diagram](use_case_diagram.md)
- [Application Source Code](../src/main.py)

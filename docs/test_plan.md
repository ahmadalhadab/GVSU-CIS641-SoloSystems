# Test Plan and Test Cases

## Cargo Logistics System

**Course:** CIS 641
**Student:** Ahmad Alhadab
**Team:** Solo Systems

## 1. Test Objectives

The purpose of this test plan is to verify that the Cargo Logistics System satisfies its functional and non-functional requirements.

Testing focuses on shipment management, resource assignment, financial reporting, security, data integrity, and usability.

## 2. Test Environment

- Programming Language: Python 3.10 or later
- Database: SQLite
- Interface: Command-Line Interface (CLI)
- Target Platforms: Windows, macOS, and Linux
- Test Data: Sample shipments, drivers, vehicles, payments, and expenses

Testing should use a separate test database to protect operational data.

## 3. Testing Strategy

- Functional Testing
- Integration Testing
- System Testing
- Security Testing
- Performance Testing
- Usability Testing
- Data Persistence Testing

Both valid and invalid inputs will be used to verify system behavior.

## 4. Functional Test Cases

| Test ID | Requirement | Test Procedure | Expected Result | Status |
|---|---|---|---|---|
| TC01 | FR1 | Log in and create a shipment with valid pickup and delivery locations | Shipment is saved successfully | Pending |
| TC02 | FR2 | Select a shipment and assign an available driver and vehicle | Resources are assigned successfully | Pending |
| TC03 | FR3 | Change shipment status from Assigned to Picked Up and then Delivered | Valid status transitions are accepted | Pending |
| TC04 | FR4 | Display an existing shipment | Shipment details, assigned resources, and status are displayed | Pending |
| TC05 | FR5 | Attempt to create a shipment with an empty pickup or delivery location | Invalid shipment is rejected | Pending |
| TC06 | FR6 | Register a driver using a valid name | Driver record is created | Pending |
| TC07 | FR7 | Register a vehicle and attempt to reuse its license plate | First registration succeeds and duplicate is rejected | Pending |
| TC08 | FR8 | Assign a driver or vehicle already assigned to an active shipment | Conflicting assignment is rejected | Pending |
| TC09 | FR9 | Enter valid payment and expense amounts, then enter negative amounts | Valid amounts are saved and negative amounts are rejected | Pending |
| TC10 | FR10 | Generate a report using known shipment and financial records | Shipment counts, revenue, expenses, and net income are correct | Pending |

## 5. Non-Functional Test Cases

| Test ID | Requirement | Test Procedure | Expected Result | Status |
|---|---|---|---|---|
| TC11 | NFR1 | Attempt to access the main menu without valid credentials | Access is denied until authentication succeeds | Pending |
| TC12 | NFR2 | Create an administrator account using a seven-character password and then an eight-character password | Short password is rejected and valid password is accepted | Pending |
| TC13 | NFR3 | Inspect password storage and hashing implementation | Salted PBKDF2-SHA256 hashes are used instead of plain text | Pending |
| TC14 | NFR4 | Review SQL statements and test inputs containing SQL special characters | Parameterized queries are used and inputs do not alter SQL behavior | Pending |
| TC15 | NFR5 | Attempt to insert invalid driver and vehicle references into the database | Foreign key constraints reject invalid references | Pending |
| TC16 | NFR6 | Populate the test database with 1,000 shipments and measure display time | Records are displayed within three seconds | Pending |
| TC17 | NFR7 | Save a shipment, close the application, and restart it | Previously committed data remains available | Pending |
| TC18 | NFR8 | Enter invalid numeric values and trigger database constraint violations | Error message appears and user returns to the main menu | Pending |
| TC19 | NFR9 | Navigate the numbered menu and select the exit option | Available operations and exit function correctly | Pending |
| TC20 | NFR10 | Run the application on Windows, macOS, and Linux using Python 3.10 or later | Application runs without third-party packages | Pending |

## 6. Integration Testing

The following workflows will be evaluated:

1. Authentication and main menu access.
2. Shipment creation and database storage.
3. Driver and vehicle registration and assignment.
4. Shipment status updates and delivery completion.
5. Payment and expense recording.
6. Financial report generation.
7. Application restart and data recovery.

## 7. Acceptance Criteria

The system will be considered acceptable when:

- All functional requirements are verified.
- All non-functional acceptance targets are satisfied.
- Invalid inputs are handled appropriately.
- Shipment and financial records remain consistent.
- Unauthorized access is prevented.
- No unresolved critical defects remain.

## 8. Defect Management

Any identified defect will be documented with:

- Defect ID
- Related test case
- Description
- Steps to reproduce
- Expected result
- Actual result
- Severity
- Resolution status

Resolved defects will be retested.

## 9. Test Execution Summary

| Metric | Count |
|---|---:|
| Total Planned Test Cases | 20 |
| Functional Test Cases | 10 |
| Non-Functional Test Cases | 10 |
| Executed | 0 |
| Passed | 0 |
| Failed | 0 |
| Pending | 20 |

## 10. Conclusion

This test plan provides planned verification coverage for all 20 documented software requirements. Actual results will be recorded after test execution.

Performance and cross-platform compatibility remain acceptance targets until verified through testing.

## 11. Related Documentation

- [Final Software Requirements Specification](software_requirements_specification_final.md)
- [Requirements Traceability Matrix](requirements_traceability_matrix.md)
- [Design Artifacts](../artifacts/README.md)

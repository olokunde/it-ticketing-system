# IT Ticketing System

## Overview

The IT Ticketing System is a Python-based help desk application used to manage IT support requests and service tickets.

The system allows administrators and support teams to create, assign, update, track, and report on support tickets while maintaining a structured workflow.

---

## Features

- Create new support tickets
- View all tickets
- Search tickets by Ticket ID
- Assign tickets to support staff
- Update ticket status
- Add resolution notes
- Generate ticket summary reports
- Store ticket data in CSV format

---

## Technologies Used

- Python
- CSV File Storage
- Collections Module

---

## Ticket Fields

Each ticket contains:

- Ticket ID
- Title
- Category
- Priority
- Status
- Assigned To
- Date Created
- Resolution Notes

---

## Menu Options

1. Create Ticket
2. View Tickets
3. Search Ticket
4. Update Ticket Status
5. Assign Ticket
6. Add Resolution Note
7. Ticket Summary Report
8. Exit

---

## Example Ticket

| Field | Value |
|---------|---------|
| Ticket ID | TCK001 |
| Title | Laptop not connecting to Wi-Fi |
| Category | Network |
| Priority | High |
| Status | Open |
| Assigned To | John Smith |
| Date Created | 2026-06-18 |
| Resolution Notes | Pending |

---

## Sample Report

### By Status

Open: 3

Resolved: 5

Closed: 2

### By Priority

Critical: 1

High: 4

Medium: 3

Low: 2

---

## How to Run

```bash
python ticket_system.py
```

---

## Skills Demonstrated

- Python Programming
- File Handling
- CSV Data Management
- IT Service Management Concepts
- Data Reporting
- Menu-Driven Applications
- Help Desk Workflow Automation

---

## Future Improvements

- SQLite Database Integration
- User Authentication
- Email Notifications
- Web Dashboard (Flask)
- SLA Tracking
- Ticket Escalation Workflow
- Excel Export Functionality
- Technician Performance Metrics

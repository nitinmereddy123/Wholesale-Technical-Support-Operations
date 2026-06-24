# Wholesale Technical Support and Customer Service Operations Project

## Project Screenshots

### Excel Ticket Tracker
![Excel Ticket Tracker](screenshots/excel_ticket_tracker.png)

### Excel SLA Dashboard
![Excel SLA Dashboard](screenshots/excel_dashboard.png)


## Project Overview

This project simulates a **Wholesale Technical Support and Retail IT Support environment** designed to manage incidents, fulfill service requests, provide remote support, track Service Level Agreements (SLAs), document troubleshooting activities, maintain a structured knowledge base, and improve customer service operations.

The project represents a fast-paced technical support environment where customers, sales representatives, and office staff report technical issues, service requests, access problems, order-related concerns, pricing issues, system errors, and vendor-dependent support cases.

The main purpose of this project is to demonstrate practical experience in technical support operations, customer service workflows, incident management, SLA monitoring, SQL reporting, support documentation, and knowledge base management.

---

## Business Problem

Wholesale customers, sales representatives, and office staff require timely and accurate technical support. Without a structured support process, incidents may be delayed, service requests may be missed, SLA targets may be breached, and customer satisfaction may decrease.

This project addresses those challenges by creating a structured support operations workflow that improves ticket visibility, documentation quality, SLA monitoring, troubleshooting consistency, stakeholder communication, vendor escalation tracking, and operational support performance.

---

## Project Objectives

The main objectives of this project are to:

- Design a simulated Wholesale Technical Support and Retail IT Support environment.
- Provide remote support tracking for customers, sales representatives, and office staff.
- Manage incidents and service requests using structured support logs.
- Track ticket status, priority, assigned team, escalation, and resolution details.
- Monitor Service Level Agreements using SLA due dates and SLA status.
- Document troubleshooting activities and resolution notes.
- Maintain a structured knowledge base for recurring technical issues.
- Identify knowledge-sharing opportunities from repeated support issues.
- Generate SQL-based operational reports for service quality analysis.
- Improve simulated customer satisfaction, service delivery quality, information integrity, and support process visibility.

---

## Tools and Technologies Used

- Microsoft Excel
- SQL
- SQLite Database
- Python
- Pandas
- CSV Files
- SLA Tracking
- Support Logs
- Service Tracking Workflows
- Knowledge Base Documentation
- Customer Support Operations
- Simulated SAP Support Scenarios
- Simulated Salesforce Support Scenarios

---

## Dataset

The project includes a simulated technical support dataset with:

- 150 incident and service request records
- 8 knowledge base records
- Multiple user types including customers, sales representatives, and office staff
- Multiple contact channels including phone, email, and portal
- Multiple issue categories such as access, order issue, pricing, system error, service request, and vendor issue
- Ticket priority levels including low, medium, high, and critical
- SLA tracking fields
- Escalation and vendor involvement fields
- Customer satisfaction ratings
- Resolution notes and knowledge base references

---

## Database Design

The project uses a SQLite database named:

```text
wholesale_support_database.db
```

The database contains the following tables:

```text
incidents
knowledge_base
```

### Incidents Table

The `incidents` table stores support tickets, service requests, user details, contact channel, issue category, issue description, ticket priority, ticket status, assigned team, SLA due date, resolution date, SLA status, escalation details, vendor involvement, customer satisfaction rating, resolution notes, and knowledge base reference.

### Knowledge Base Table

The `knowledge_base` table stores recurring technical issues, symptoms, troubleshooting steps, resolutions, escalation requirements, related support teams, and last updated dates.

---

## Project Workflow

The simulated support workflow follows these steps:

1. Receive support request through phone, email, or portal.
2. Log the ticket in the support tracking system.
3. Categorize the issue by ticket type, user type, issue category, and priority.
4. Assign the ticket to the appropriate support team.
5. Track first response and resolution timeline against SLA rules.
6. Review the knowledge base for known solutions.
7. Troubleshoot the issue and document investigation steps.
8. Escalate to internal teams or external vendors when required.
9. Communicate ticket status and progress updates to stakeholders.
10. Record resolution notes and close the ticket.
11. Update the knowledge base when new learning opportunities are identified.

---

## Key Features

- Incident management
- Service request fulfillment
- Remote support tracking
- SLA monitoring
- Ticket prioritization
- Troubleshooting documentation
- Vendor escalation tracking
- Internal support team collaboration
- Customer satisfaction monitoring
- Knowledge base management
- SQL reporting and analysis
- Support process documentation
- Service delivery quality tracking

---

## SQL Reports Created

The project includes SQL reports for:

- Total tickets by status
- Tickets by priority
- SLA performance
- Tickets by issue category
- Tickets by user type
- Vendor escalated tickets
- Customer satisfaction by issue category
- SLA breaches by priority
- Open and active tickets
- Knowledge base usage

---

## Key Metrics Tracked

The project tracks the following operational support metrics:

- Total tickets
- Open tickets
- Resolved tickets
- Escalated tickets
- Vendor-involved tickets
- SLA met percentage
- SLA breached percentage
- Average customer satisfaction
- Recurring issue categories
- Ticket volume by priority
- Ticket volume by user type
- Knowledge base usage count

---

## Project Files

```text
Wholesale-Technical-Support-Operations/
│
├── data/
│   ├── incidents.csv
│   └── knowledge_base.csv
│
├── database/
│   └── wholesale_support_database.db
│
├── excel/
│   └── support_ticket_tracker.xlsx
│
├── reports/
│   ├── tickets_by_status.csv
│   ├── tickets_by_priority.csv
│   ├── sla_performance.csv
│   ├── tickets_by_issue_category.csv
│   ├── tickets_by_user_type.csv
│   ├── vendor_escalated_tickets.csv
│   ├── customer_satisfaction_by_issue.csv
│   ├── sla_breaches_by_priority.csv
│   ├── open_active_tickets.csv
│   └── knowledge_base_usage.csv
│
├── sql/
│   ├── create_tables.sql
│   ├── insert_sample_data.sql
│   └── reporting_queries.sql
│
├── documentation/
│
├── screenshots/
│
├── create_database.py
├── run_reports.py
└── README.md
```

---

## How to Run the Project

### 1. Clone or Download the Project

Download the project folder and open it in VS Code.

### 2. Install Required Python Library

```bash
pip install pandas
```

### 3. Create the SQLite Database

Run the following command:

```bash
python create_database.py
```

This script imports the CSV files from the `data` folder and creates the SQLite database inside the `database` folder.

Expected output:

```text
Database created successfully!
Incidents imported: 150
Knowledge base records imported: 8
Database saved at: database/wholesale_support_database.db
```

### 4. Run SQL Reports

Run the following command:

```bash
python run_reports.py
```

This script runs SQL reporting queries and exports the results into the `reports` folder.

Expected output:

```text
All reports created successfully!
Reports saved in: reports
```

---

## Sample SQL Reports

### Tickets by Status

This report shows the number of tickets grouped by status, such as Open, In Progress, Escalated, Resolved, and Closed.

### SLA Performance

This report shows whether tickets met, breached, or are at risk of breaching defined Service Level Agreements.

### Tickets by Issue Category

This report identifies the most common issue categories such as access problems, pricing issues, order issues, system errors, service requests, and vendor-related problems.

### Vendor Escalated Tickets

This report tracks tickets that required external vendor involvement or escalation.

### Customer Satisfaction by Issue Category

This report calculates the average customer satisfaction rating for each issue category.

### Knowledge Base Usage

This report identifies how often each knowledge base article was used during ticket resolution.

---

## Support Scenario Examples

Examples of simulated support issues included in the project:

- Customer unable to access the wholesale ordering portal.
- Sales representative reported incorrect bulk pricing for a customer account.
- Office staff requested new user access to the internal support system.
- Customer order status not updating in the wholesale system.
- Vendor system delay affecting invoice processing.
- Product availability mismatch between retail and wholesale systems.
- Customer account information requiring verification and update.
- Portal timeout issue requiring internal IT support investigation.

---

## Project Outcome

This project successfully demonstrates how a technical support analyst can manage wholesale customer support operations using structured incident tracking, SLA monitoring, troubleshooting documentation, SQL reporting, and knowledge base management.

The project improved simulated support visibility, service delivery quality, information integrity, customer satisfaction tracking, vendor escalation tracking, documentation accuracy, and operational support processes in a fast-paced customer service environment.

---

## Skills Demonstrated

- Technical Support
- Customer Service Operations
- Incident Management
- Service Request Fulfillment
- SLA Tracking
- Troubleshooting
- SQL Reporting
- SQLite Database Management
- Microsoft Excel Reporting
- Data Validation
- Support Documentation
- Knowledge Base Management
- Vendor Escalation Tracking
- Stakeholder Communication
- Customer Satisfaction Analysis
- Operational Process Improvement

---

## Resume Summary

Designed and implemented a simulated Wholesale Technical Support and Retail IT Support environment to provide remote support for customers, sales representatives, and office staff by managing incidents, fulfilling service requests, performing troubleshooting, and supporting issue resolution within defined Service Level Agreements using Microsoft Excel, SQL, SQLite database, support logs, and service tracking workflows.

Investigated technical issues, documented support activities, prepared technical documentation, maintained a structured knowledge base, identified knowledge-sharing opportunities, communicated incident status and progress updates to stakeholders, collaborated with internal support teams and external vendors, and improved customer satisfaction, service delivery quality, information integrity, and operational support processes while gaining exposure to SAP, Salesforce, customer support operations, and fast-paced support environments.

# Technical Documentation: Wholesale Technical Support and Customer Service Operations Project

## 1. Technical Overview

This project uses Microsoft Excel, CSV files, Python, Pandas, SQL, and SQLite to simulate a Wholesale Technical Support and Retail IT Support operations environment.

The system is designed to store support tickets, manage incident and service request data, track SLA performance, document troubleshooting activities, maintain knowledge base records, and generate operational support reports.

---

## 2. System Components

The project contains the following main components:

### Excel Ticket Tracker

The Excel workbook stores the main support ticket data and includes:

- Incident and service request records
- Ticket priority
- Ticket status
- Assigned support team
- SLA due date
- SLA status
- Escalation status
- Vendor involvement
- Customer satisfaction rating
- Resolution notes
- Knowledge base article reference

### CSV Data Files

CSV files are used as structured input files for database creation.

Files used:

```text
data/incidents.csv
data/knowledge_base.csv

## SQLite Database

The SQLite database stores the imported support ticket and knowledge base records.

Database file:

```text
database/wholesale_support_database.db
```

Tables included:

```text
incidents
knowledge_base
```

---

## Python Scripts

Two Python scripts are used in the project:

```text
create_database.py
run_reports.py
```

`create_database.py` imports the CSV files and creates the SQLite database.

`run_reports.py` connects to the SQLite database, runs SQL reporting queries, and exports report results as CSV files.

---

## 3. Data Model

### Incidents Table

The `incidents` table contains ticket-level support data.

Key fields include:

| Field Name | Description |
|---|---|
| Ticket_ID | Unique ticket identifier |
| Ticket_Type | Incident or Service Request |
| User_Type | Customer, Sales Representative, or Office Staff |
| User_Name | Name of the user reporting the issue |
| Contact_Channel | Phone, Email, or Portal |
| Issue_Category | Access, Order Issue, Pricing, System Error, Request, or Vendor Issue |
| Issue_Description | Short description of the issue |
| Priority | Low, Medium, High, or Critical |
| Status | Open, In Progress, Escalated, Resolved, or Closed |
| Assigned_Team | IT Support, Customer Service, Business Support, or Vendor |
| Created_Date | Date and time ticket was created |
| First_Response_Date | Date and time first response was provided |
| SLA_Due_Date | Target resolution deadline |
| Resolution_Date | Date and time ticket was resolved |
| SLA_Status | Met, At Risk, or Breached |
| Escalated | Yes or No |
| Vendor_Involved | Yes or No |
| Customer_Satisfaction | Customer satisfaction rating from 1 to 5 |
| Resolution_Notes | Final resolution or troubleshooting notes |
| KB_Article_Used | Knowledge base article reference |

---

### Knowledge Base Table

The `knowledge_base` table stores recurring support issue documentation.

Key fields include:

| Field Name | Description |
|---|---|
| KB_ID | Unique knowledge base article ID |
| Issue_Category | Support issue category |
| Common_Issue | Common recurring issue title |
| Symptoms | Symptoms reported by the user |
| Troubleshooting_Steps | Steps used to investigate the issue |
| Resolution | Final fix or recommended action |
| Escalation_Required | Yes or No |
| Related_Team | Team responsible for issue resolution |
| Last_Updated | Date the article was last updated |

---

## 4. Database Creation Process

The database is created using the `create_database.py` script.

The script performs the following steps:

1. Reads the incidents CSV file.
2. Reads the knowledge base CSV file.
3. Creates a SQLite database inside the database folder.
4. Imports the incident records into the incidents table.
5. Imports the knowledge base records into the knowledge_base table.
6. Prints the number of records imported.

Command used:

```bash
python create_database.py
```

Expected output:

```text
Database created successfully!
Incidents imported: 150
Knowledge base records imported: 8
Database saved at: database/wholesale_support_database.db
```

---

## 5. Reporting Process

The SQL reports are generated using the `run_reports.py` script.

The script performs the following steps:

1. Connects to the SQLite database.
2. Runs predefined SQL queries.
3. Displays query results in the terminal.
4. Exports each report as a CSV file into the reports folder.

Command used:

```bash
python run_reports.py
```

Expected output:

```text
All reports created successfully!
Reports saved in: reports
```

---

## 6. SQL Reports

The following SQL reports were created:

### Tickets by Status

Shows how many tickets are Open, In Progress, Escalated, Resolved, or Closed.

### Tickets by Priority

Shows support volume across Low, Medium, High, and Critical priority levels.

### SLA Performance

Shows the number and percentage of tickets that met, breached, or are at risk of breaching SLA targets.

### Tickets by Issue Category

Identifies common issue categories such as Access, Order Issue, Pricing, System Error, Request, and Vendor Issue.

### Tickets by User Type

Shows how many tickets were created by Customers, Sales Representatives, and Office Staff.

### Vendor Escalated Tickets

Shows issue categories that required vendor involvement.

### Customer Satisfaction by Issue Category

Shows average customer satisfaction rating by issue category.

### SLA Breaches by Priority

Identifies which priority levels had SLA breaches.

### Open and Active Tickets

Lists active tickets requiring follow-up.

### Knowledge Base Usage

Shows how often each knowledge base article was used in ticket resolution.

---

## 7. SLA Logic

The project uses SLA due dates and SLA status to monitor support performance.

Ticket SLA status can be:

```text
Met
At Risk
Breached
```

General SLA rules used in the project:

| Priority | First Response SLA | Resolution SLA |
|---|---:|---:|
| Critical | 1 hour | 4 hours |
| High | 2 hours | 8 hours |
| Medium | 4 hours | 24 hours |
| Low | 8 hours | 48 hours |

Tickets are marked as:

- `Met` when resolved before the SLA due date.
- `Breached` when resolved after the SLA due date or overdue.
- `At Risk` when the ticket is still active and approaching the SLA due date.

---

## 8. Support Operations Logic

The simulated support process follows this logic:

1. A customer, sales representative, or office staff member reports an issue.
2. A ticket is created in the support tracking system.
3. The ticket is categorized by issue type, priority, and user type.
4. The ticket is assigned to the correct support team.
5. The analyst reviews available knowledge base articles.
6. The analyst investigates and troubleshoots the issue.
7. If needed, the ticket is escalated to an internal team or external vendor.
8. The analyst communicates ticket progress to stakeholders.
9. Resolution notes are documented.
10. The ticket is closed after validation.
11. Repeated issues are reviewed for knowledge base improvement.

---

## 9. Technical Skills Demonstrated

This project demonstrates practical experience with:

- SQL querying
- SQLite database creation
- Python automation
- Pandas data import/export
- CSV data handling
- Microsoft Excel tracking
- SLA monitoring
- Support operations reporting
- Ticket management
- Troubleshooting documentation
- Knowledge base management
- Customer service analytics
- Vendor escalation tracking
- Data validation and information integrity

---

## 10. Conclusion

This technical documentation explains how the simulated Wholesale Technical Support and Customer Service Operations project was designed and implemented.

The project demonstrates how support data can be organized, stored, analyzed, and reported using Excel, CSV files, SQL, SQLite, Python, and structured documentation. It also reflects practical support analyst responsibilities such as incident tracking, service request fulfillment, SLA monitoring, troubleshooting, stakeholder communication, knowledge base maintenance, and customer satisfaction improvement.

CREATE TABLE customers_users (
    user_id INT PRIMARY KEY,
    user_name VARCHAR(100),
    user_type VARCHAR(50),
    email VARCHAR(100),
    phone VARCHAR(30),
    location VARCHAR(100)
);

CREATE TABLE support_teams (
    team_id INT PRIMARY KEY,
    team_name VARCHAR(100),
    team_type VARCHAR(50)
);

CREATE TABLE vendors (
    vendor_id INT PRIMARY KEY,
    vendor_name VARCHAR(100),
    support_contact VARCHAR(100),
    service_area VARCHAR(100)
);

CREATE TABLE knowledge_base (
    kb_id VARCHAR(20) PRIMARY KEY,
    issue_category VARCHAR(100),
    common_issue VARCHAR(255),
    symptoms TEXT,
    troubleshooting_steps TEXT,
    resolution TEXT,
    escalation_required VARCHAR(10),
    related_team VARCHAR(100),
    last_updated DATE
);

CREATE TABLE incidents (
    ticket_id VARCHAR(20) PRIMARY KEY,
    ticket_type VARCHAR(50),
    user_type VARCHAR(50),
    user_name VARCHAR(100),
    contact_channel VARCHAR(50),
    issue_category VARCHAR(100),
    issue_description TEXT,
    priority VARCHAR(20),
    status VARCHAR(50),
    assigned_team VARCHAR(100),
    created_date DATETIME,
    first_response_date DATETIME,
    sla_due_date DATETIME,
    resolution_date DATETIME,
    sla_status VARCHAR(50),
    escalated VARCHAR(10),
    vendor_involved VARCHAR(10),
    customer_satisfaction INT,
    resolution_notes TEXT,
    kb_article_used VARCHAR(20)
);
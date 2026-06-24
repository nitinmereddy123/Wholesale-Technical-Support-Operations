import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
project_folder = Path(__file__).parent
database_file = project_folder / "database" / "wholesale_support_database.db"
reports_folder = project_folder / "reports"

reports_folder.mkdir(exist_ok=True)

# Connect to database
conn = sqlite3.connect(database_file)

queries = {
    "tickets_by_status": """
        SELECT 
            Status,
            COUNT(*) AS Total_Tickets
        FROM incidents
        GROUP BY Status
        ORDER BY Total_Tickets DESC;
    """,

    "tickets_by_priority": """
        SELECT 
            Priority,
            COUNT(*) AS Total_Tickets
        FROM incidents
        GROUP BY Priority
        ORDER BY Total_Tickets DESC;
    """,

    "sla_performance": """
        SELECT 
            SLA_Status,
            COUNT(*) AS Ticket_Count,
            ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM incidents), 2) AS Percentage
        FROM incidents
        GROUP BY SLA_Status
        ORDER BY Ticket_Count DESC;
    """,

    "tickets_by_issue_category": """
        SELECT 
            Issue_Category,
            COUNT(*) AS Total_Issues
        FROM incidents
        GROUP BY Issue_Category
        ORDER BY Total_Issues DESC;
    """,

    "tickets_by_user_type": """
        SELECT 
            User_Type,
            COUNT(*) AS Total_Tickets
        FROM incidents
        GROUP BY User_Type
        ORDER BY Total_Tickets DESC;
    """,

    "vendor_escalated_tickets": """
        SELECT 
            Issue_Category,
            COUNT(*) AS Vendor_Escalations
        FROM incidents
        WHERE Vendor_Involved = 'Yes'
        GROUP BY Issue_Category
        ORDER BY Vendor_Escalations DESC;
    """,

    "customer_satisfaction_by_issue": """
        SELECT 
            Issue_Category,
            ROUND(AVG(Customer_Satisfaction), 2) AS Avg_Customer_Satisfaction
        FROM incidents
        WHERE Customer_Satisfaction IS NOT NULL
        GROUP BY Issue_Category
        ORDER BY Avg_Customer_Satisfaction DESC;
    """,

    "sla_breaches_by_priority": """
        SELECT 
            Priority,
            COUNT(*) AS Breached_Tickets
        FROM incidents
        WHERE SLA_Status = 'Breached'
        GROUP BY Priority
        ORDER BY Breached_Tickets DESC;
    """,

    "open_active_tickets": """
        SELECT 
            Ticket_ID,
            User_Type,
            User_Name,
            Issue_Category,
            Priority,
            Status,
            Assigned_Team,
            SLA_Due_Date
        FROM incidents
        WHERE Status IN ('Open', 'In Progress', 'Escalated')
        ORDER BY SLA_Due_Date ASC;
    """,

    "knowledge_base_usage": """
        SELECT 
            KB_Article_Used,
            COUNT(*) AS Usage_Count
        FROM incidents
        WHERE KB_Article_Used IS NOT NULL
        GROUP BY KB_Article_Used
        ORDER BY Usage_Count DESC;
    """
}

for report_name, query in queries.items():
    df = pd.read_sql_query(query, conn)

    print("\n" + "=" * 60)
    print(report_name.upper())
    print("=" * 60)
    print(df)

    output_file = reports_folder / f"{report_name}.csv"
    df.to_csv(output_file, index=False)

conn.close()

print("\nAll reports created successfully!")
print(f"Reports saved in: {reports_folder}")
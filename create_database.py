import sqlite3
import pandas as pd
from pathlib import Path

# Project paths
project_folder = Path(__file__).parent
data_folder = project_folder / "data"
database_folder = project_folder / "database"

database_folder.mkdir(exist_ok=True)

incidents_file = data_folder / "incidents.csv"
knowledge_base_file = data_folder / "knowledge_base.csv"
database_file = database_folder / "wholesale_support_database.db"

# Read CSV files
incidents_df = pd.read_csv(incidents_file)
knowledge_base_df = pd.read_csv(knowledge_base_file)

# Create SQLite connection
conn = sqlite3.connect(database_file)

# Save data into database tables
incidents_df.to_sql("incidents", conn, if_exists="replace", index=False)
knowledge_base_df.to_sql("knowledge_base", conn, if_exists="replace", index=False)

# Check imported records
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM incidents")
incident_count = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM knowledge_base")
kb_count = cursor.fetchone()[0]

conn.close()

print("Database created successfully!")
print(f"Incidents imported: {incident_count}")
print(f"Knowledge base records imported: {kb_count}")
print(f"Database saved at: {database_file}")
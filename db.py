# import mysql.connector
# connection = mysql.connector.connect(
#     user=
#     host=
#     password=
#     port=
#     database=
# )

import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


connection = psycopg2.connect(
    user=os.getenv("DB_USER"),
    host=os.getenv("DB_HOST"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_DATABASE"),
    sslmode=os.getenv("DB_SSLMODE")
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER NOT NULL,
    name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    salary NUMERIC(10,2) NOT NULL,
    mob VARCHAR(15) PRIMARY KEY
)
""")

connection.commit()

print("Employees table created successfully!")

# cursor.close()
# connection.close()
#commited

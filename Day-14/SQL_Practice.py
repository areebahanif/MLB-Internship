import sqlite3

# Connect to SQLite database
connection = sqlite3.connect("practice.db")
cursor = connection.cursor()

# 1. Create database table
cursor.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        job_id TEXT PRIMARY KEY,
        filename TEXT NOT NULL,
        status TEXT NOT NULL,
        processing_time REAL,
        total_detections INTEGER,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP
    )
""")

print("Database table created successfully!")

# 2. CREATE - Insert a record
cursor.execute("""
    INSERT OR IGNORE INTO jobs
    (job_id, filename, status, processing_time, total_detections)
    VALUES (?, ?, ?, ?, ?)
""", ("JOB001", "traffic.mp4", "pending", 0, 0))

connection.commit()
print("\nJob record created successfully!")

# 3. READ - Retrieve all records
cursor.execute("SELECT * FROM jobs")

print("\nAll Job Records:")
for record in cursor.fetchall():
    print(record)

# 4. UPDATE - Update processing status and results
cursor.execute("""
    UPDATE jobs
    SET status = ?, processing_time = ?, total_detections = ?
    WHERE job_id = ?
""", ("completed", 12.5, 150, "JOB001"))

connection.commit()
print("\nJob record updated successfully!")

# 5. SEARCH - Find a specific job by Job ID
cursor.execute(
    "SELECT * FROM jobs WHERE job_id = ?",
    ("JOB001",)
)

print("\nSearch Result:")
print(cursor.fetchone())

# 6. DELETE - Delete a record
cursor.execute(
    "DELETE FROM jobs WHERE job_id = ?",
    ("JOB001",)
)

connection.commit()
print("\nJob record deleted successfully!")

# 7. Verify deletion
cursor.execute("SELECT * FROM jobs")
print("\nRemaining Records:", cursor.fetchall())

# Close database connection
connection.close()
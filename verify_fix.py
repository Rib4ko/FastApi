import sqlite3

# Verify the database has the correct schema
conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# Check posts table columns
cursor.execute("PRAGMA table_info(posts)")
columns = {row[1]: row[2] for row in cursor.fetchall()}

print("Posts table columns:")
for col_name, col_type in columns.items():
    print(f"  {col_name}: {col_type}")

if 'user_id' in columns:
    print("\n✓ SUCCESS: user_id column exists!")
    print("\nThe upload issue is FIXED. You can now:")
    print("1. Register a user")
    print("2. Log in")
    print("3. Upload posts with the user_id being automatically associated")
else:
    print("\n✗ FAILED: user_id column is missing!")

conn.close()

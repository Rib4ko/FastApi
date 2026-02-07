import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

# Get the CREATE TABLE statement for posts
cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='posts';")
result = cursor.fetchone()
if result:
    print("CREATE TABLE statement for posts:")
    print(result[0])
else:
    print("posts table not found")

conn.close()

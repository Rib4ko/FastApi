import sqlite3

conn = sqlite3.connect('test.db')
cursor = conn.cursor()

try:
    # Check if user_idcolumn already exists
    cursor.execute("PRAGMA table_info(posts)")
    columns = {row[1] for row in cursor.fetchall()}
    
    if 'user_id' not in columns:
        print("Adding user_id column to posts table...")
        cursor.execute('''
            ALTER TABLE posts 
            ADD COLUMN user_id VARCHAR(36)
        ''')
        conn.commit()
        print("Column added successfully")
    else:
        print("user_id column already exists")
        
    # Show the updated schema
    cursor.execute("SELECT sql FROM sqlite_master WHERE type='table' AND name='posts'")
    result = cursor.fetchone()
    if result:
        print("\nCREATE TABLE statement for posts:")
        print(result[0])
        
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()

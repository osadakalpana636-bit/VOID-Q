import sqlite3

def view_logs():
    # Connect to the database file you created
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    
    # Pull everything from the logs table
    cursor.execute("SELECT * FROM qr_logs")
    rows = cursor.fetchall()
    
    print("\n--- VOID Q DATABASE LOGS ---")
    for row in rows:
        print(f"ID: {row[0]} | Time: {row[1]} | Content: {row[2]} | File: {row[3]}")
    
    conn.close()

if __name__ == "__main__":
    view_logs()
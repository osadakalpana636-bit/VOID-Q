import qrcode
import sqlite3
from datetime import datetime
from qrcode.constants import ERROR_CORRECT_H

# 1. Database Setup
def init_db():
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS qr_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            content TEXT,
            filename TEXT
        )
    ''')
    conn.commit()
    conn.close()

def generate_void_q():
    init_db() # Ensure the DB exists
    
    data = input("Enter message for VOID Q: ")
    
    # Generate timestamp for unique filenames
    time_stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"qr_{time_stamp}.png"
    
    # 2. Generate QR
    vq = qrcode.QRCode(version=1, error_correction=ERROR_CORRECT_H, box_size=10, border=4)
    vq.add_data(data)
    vq.make(fit=True)
    img = vq.make_image(fill_color="black", back_color="white")
    img.save(filename)

    # 3. Store in SQL Database
    conn = sqlite3.connect('vault.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO qr_logs (timestamp, content, filename) VALUES (?, ?, ?)", 
                   (time_stamp, data, filename))
    conn.commit()
    conn.close()
    
    print(f"\n[+] VOID Q saved to file: {filename}")
    print("[+] Entry logged in vault.db")

if __name__ == "__main__":
    generate_void_q()
from database import engine

try:
    conn = engine.connect()
    print("✅ Connected to MySQL Successfully!")
    conn.close()
except Exception as e:
    print("❌ Connection Failed")
    print(e)
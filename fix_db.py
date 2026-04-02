import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="ai_assistant",
    user="postgres",
    password="legend"
)

cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS ai_queries CASCADE;")
cursor.execute("DROP TABLE IF EXISTS users CASCADE;")
conn.commit()

cursor.close()
conn.close()

print("Tables dropped. Restart server.")

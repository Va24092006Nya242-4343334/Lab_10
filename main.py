import psycopg2
from tabulate import tabulate

conn = psycopg2.connect(
    host="localhost",
    database="rent_db",
    user="korzhenetskyi",
    password="12345",
    port=5432
)

cur = conn.cursor()

print("Підключення успішне")

# Таблиці
tables = ["Tenants", "Premises", "Rent"]

for table in tables:

    cur.execute(f"SELECT * FROM {table}")

    print(f"\nTABLE: {table}")

    print(tabulate(
        cur.fetchall(),
        headers=[desc[0] for desc in cur.description],
        tablefmt="grid"
    ))

# Запит
print("\n--- Орендарі складів ---")

cur.execute("""
SELECT t.company_name
FROM Rent r
JOIN Tenants t
ON t.tenant_id = r.tenant_id
WHERE r.purpose = 'склад'
""")

print(tabulate(
    cur.fetchall(),
    headers=[desc[0] for desc in cur.description],
    tablefmt="grid"
))

cur.close()
conn.close()

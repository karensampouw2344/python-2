# 1️⃣ Data Customers & Orders
customers = [
    {'CustomerID': 1, 'Name': 'Alice', 'City': 'Jakarta'},
    {'CustomerID': 2, 'Name': 'Bob', 'City': 'Bandung'},
    {'CustomerID': 3, 'Name': 'Carol', 'City': 'Jakarta'}
]

orders = [
    {'OrderID': 101, 'CustomerID': 1, 'Amount': 250, 'OrderDate': '2025-10-20'},
    {'OrderID': 102, 'CustomerID': 2, 'Amount': 150, 'OrderDate': '2025-10-21'},
    {'OrderID': 103, 'CustomerID': 1, 'Amount': 300, 'OrderDate': '2025-10-22'},
    {'OrderID': 104, 'CustomerID': 3, 'Amount': 200, 'OrderDate': '2025-10-23'}
]

# 2️⃣ Filter pelanggan di Jakarta
jakarta_customers = [c for c in customers if c['City'] == 'Jakarta']
print("=== Customers di Jakarta ===")
for c in jakarta_customers:
    print(c)

# 3️⃣ JOIN Customers + Orders
merged = []
for c in customers:
    for o in orders:
        if c['CustomerID'] == o['CustomerID']:
            merged.append({**c, **o})

print("\n=== JOIN Customers + Orders ===")
for m in merged:
    print(m)

# 4️⃣ Total belanja per pelanggan
total_belanja = {}
for m in merged:
    name = m['Name']
    total_belanja[name] = total_belanja.get(name, 0) + m['Amount']

print("\n=== Total Belanja Per Pelanggan ===")
for name, amount in total_belanja.items():
    print(f"{name}: {amount}")

# 5️⃣ Pelanggan dengan total belanja > 200
big_spenders = {name: amt for name, amt in total_belanja.items() if amt > 200}
print("\n=== Pelanggan Total Belanja > 200 ===")
for name, amount in big_spenders.items():
    print(f"{name}: {amount}")

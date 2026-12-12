import sqlite3
import hashlib
import secrets
import getpass
from pathlib import Path

DB_PATH = Path(__file__).with_name("cargo.db")
db = sqlite3.connect(DB_PATH)
db.row_factory = sqlite3.Row
db.execute("PRAGMA foreign_keys = ON")

db.executescript("""
CREATE TABLE IF NOT EXISTS users (
username TEXT PRIMARY KEY,
salt TEXT NOT NULL,
password TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS drivers (
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS vehicles (
id INTEGER PRIMARY KEY AUTOINCREMENT,
plate TEXT NOT NULL UNIQUE
);
CREATE TABLE IF NOT EXISTS shipments (
id INTEGER PRIMARY KEY AUTOINCREMENT,
pickup TEXT NOT NULL,
delivery TEXT NOT NULL,
driver_id INTEGER REFERENCES drivers(id),
vehicle_id INTEGER REFERENCES vehicles(id),
status TEXT NOT NULL DEFAULT 'Pending',
payment REAL NOT NULL DEFAULT 0,
expenses REAL NOT NULL DEFAULT 0
);
""")


def password_hash(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256", password.encode(),
        bytes.fromhex(salt), 600000
    ).hex()


def login():
    if not db.execute("SELECT 1 FROM users").fetchone():
        print("Create your administrator account.")
        username = required("Username: ")
        password = getpass.getpass("Password: ")
        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return False
        salt = secrets.token_hex(16)
        with db:
            db.execute(
                "INSERT INTO users VALUES (?, ?, ?)",
                (username, salt, password_hash(password, salt))
            )
    username = input("Username: ").strip()
    password = getpass.getpass("Password: ")
    user = db.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()
    return bool(user and secrets.compare_digest(
        user["password"], password_hash(password, user["salt"])
    ))


def required(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("This field cannot be empty.")
    return value


def create_shipment():
    pickup = required("Pickup location: ")
    delivery = required("Delivery location: ")
    with db:
        db.execute(
            "INSERT INTO shipments (pickup, delivery) VALUES (?, ?)",
            (pickup, delivery)
        )
    print("Shipment created successfully.")


def view_shipments():
    rows = db.execute("""
SELECT s.*, d.name AS driver, v.plate AS vehicle
FROM shipments s
LEFT JOIN drivers d ON s.driver_id = d.id
LEFT JOIN vehicles v ON s.vehicle_id = v.id
ORDER BY s.id
""").fetchall()
    if not rows:
        print("No shipments found.")
    for row in rows:
        print(dict(row))


def add_driver():
    name = required("Driver name: ")
    with db:
        db.execute("INSERT INTO drivers (name) VALUES (?)", (name,))
    print("Driver added successfully.")


def add_vehicle():
    plate = required("Vehicle plate number: ")
    with db:
        db.execute("INSERT INTO vehicles (plate) VALUES (?)", (plate,))
    print("Vehicle added successfully.")


def view_resources():
    print("\nDrivers:")
    for row in db.execute("SELECT * FROM drivers"):
        print(dict(row))
    print("\nVehicles:")
    for row in db.execute("SELECT * FROM vehicles"):
        print(dict(row))


def assign_shipment():
    view_shipments()
    view_resources()
    shipment = int(input("Shipment ID: "))
    driver = int(input("Driver ID: "))
    vehicle = int(input("Vehicle ID: "))
    busy = db.execute("""
SELECT id FROM shipments
WHERE status IN ('Assigned', 'Picked Up')
AND id != ?
AND (driver_id = ? OR vehicle_id = ?)
""", (shipment, driver, vehicle)).fetchone()
    if busy:
        print("Driver or vehicle is unavailable.")
        return
    with db:
        result = db.execute("""
UPDATE shipments
SET driver_id = ?, vehicle_id = ?, status = 'Assigned'
WHERE id = ? AND status IN ('Pending', 'Assigned')
""", (driver, vehicle, shipment))
    print("Shipment assigned." if result.rowcount
          else "Shipment cannot be assigned.")


def update_status():
    shipment = int(input("Shipment ID: "))
    row = db.execute(
        "SELECT status FROM shipments WHERE id = ?", (shipment,)
    ).fetchone()
    transitions = {"Assigned": "Picked Up", "Picked Up": "Delivered"}
    if not row or row["status"] not in transitions:
        print("No valid status update available.")
        return
    status = transitions[row["status"]]
    with db:
        db.execute("UPDATE shipments SET status = ? WHERE id = ?", (status, shipment))
    print("Shipment status:", status)


def record_payment():
    shipment = int(input("Shipment ID: "))
    payment = float(input("Payment amount: $"))
    expenses = float(input("Trip expenses: $"))
    if payment < 0 or expenses < 0:
        raise ValueError("Amounts cannot be negative.")
    with db:
        result = db.execute("""
UPDATE shipments SET payment = ?, expenses = ?
WHERE id = ?
""", (payment, expenses, shipment))
    print("Payment saved." if result.rowcount else "Shipment not found.")


def generate_report():
    row = db.execute("""
SELECT COUNT(*) AS total,
COALESCE(SUM(CASE WHEN status = 'Delivered'
THEN 1 ELSE 0 END), 0) AS delivered,
COALESCE(SUM(payment), 0) AS revenue,
COALESCE(SUM(expenses), 0) AS expenses
FROM shipments
""").fetchone()
    print("\n--- Delivery Report ---")
    print("Total shipments:", row["total"])
    print("Delivered shipments:", row["delivered"])
    print(f"Revenue: ${row['revenue']:.2f}")
    print(f"Expenses: ${row['expenses']:.2f}")
    print(f"Net income: ${row['revenue'] - row['expenses']:.2f}")


def main():
    print("Welcome to Cargo Logistics System")
    if not login():
        print("Access denied.")
        return
    actions = {
        "1": create_shipment,
        "2": view_shipments,
        "3": add_driver,
        "4": add_vehicle,
        "5": view_resources,
        "6": assign_shipment,
        "7": update_status,
        "8": record_payment,
        "9": generate_report
    }
    while True:
        print("""
--- Cargo Logistics System ---
1. Create shipment
2. View shipments
3. Add driver
4. Add vehicle
5. View drivers and vehicles
6. Assign shipment
7. Update shipment status
8. Record payment and expenses
9. Generate report
0. Exit
""")
        choice = input("Select an option: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        if choice not in actions:
            print("Invalid option.")
            continue
        try:
            actions[choice]()
        except (ValueError, sqlite3.Error) as error:
            print("Error:", error)


if __name__ == "__main__":
    try:
        main()
    finally:
        db.close()

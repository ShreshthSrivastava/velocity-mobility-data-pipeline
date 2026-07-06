import mysql.connector
from faker import Faker
import random

fake = Faker()

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="shreshth",
        database="micro_mobility"
    )
    cursor = db.cursor()
    print("Successfully connected to the database!")
except mysql.connector.Error as err:
    print(f"Error: {err}")
    exit()

NUM_USERS = 1000
NUM_VEHICLES = 500

print(f"Generating {NUM_USERS} Users...")
for _ in range(NUM_USERS):
    first_name = fake.first_name()
    last_name = fake.last_name()
    if random.random() < 0.05:
        email = None
    else:
        email = fake.unique.email()
    reg_date = fake.date_between(start_date='-2y', end_date='today')
    sql = "INSERT INTO Users (first_name, last_name, email, registration_date) VALUES (%s, %s, %s, %s)"
    values = (first_name, last_name, email, reg_date)
    cursor.execute(sql, values)

print(f"Generating {NUM_VEHICLES} Vehicles...")
vehicle_types = ['Scooter', 'E-Bike']
statuses = ['Available', 'In-Use', 'Maintenance', 'Lost']
for _ in range(NUM_VEHICLES):
    v_type = random.choice(vehicle_types)
    model = "Velocita V1" if v_type == 'Scooter' else "Cruiser Pro"
    status = random.choices(statuses, weights=[50, 35, 10, 5], k=1)[0]
    purchase_date = fake.date_between(start_date='-2y', end_date='today')
    sql = "INSERT INTO Vehicles (vehicle_type, model, current_status, purchase_date) VALUES (%s, %s, %s, %s)"
    values = (v_type, model, status, purchase_date)
    cursor.execute(sql, values)

db.commit()
cursor.close()
db.close()

print("Data generation complete! Thousands of rows successfully injected.")
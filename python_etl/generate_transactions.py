import mysql.connector
from faker import Faker
import random
import numpy as np
from datetime import datetime, timedelta

fake = Faker()

try:
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="shreshth",
        database="micro_mobility"
    )
    cursor = db.cursor()
    print("Connected to database successfully!")
except mysql.connector.Error as err:
    print(f"Error: {err}")
    exit()

NUM_RIDES = 5000
NUM_MAINTENANCE = 300

print("Calculating realistic commuter demand curves...")
hours_pool = []
for _ in range(NUM_RIDES):
    scenario = random.choices(['baseline', 'morning', 'evening'], weights=[15, 40, 45], k=1)[0]

    if scenario == 'baseline':
        hour = random.randint(0, 23)
    elif scenario == 'morning':
        hour = int(np.random.normal(loc=8.0, scale=1.2))
    else:
        hour = int(np.random.normal(loc=17.0, scale=1.5))

    hour = max(0, min(23, hour))
    hours_pool.append(hour)

print(f"Generating {NUM_RIDES} realistic, spatially clustered rides...")

for i in range(NUM_RIDES):
    user_id = random.randint(1, 1000)
    vehicle_id = random.randint(1, 500)

    selected_hour = hours_pool[i]
    selected_minute = random.randint(0, 59)
    selected_second = random.randint(0, 59)

    base_date = fake.date_between(start_date='-1y', end_date='today')
    start_time = datetime(
        base_date.year, base_date.month, base_date.day,
        selected_hour, selected_minute, selected_second
    )

    duration_minutes = random.randint(5, 45)
    end_time = start_time + timedelta(minutes=duration_minutes)

    if random.random() < 0.03:
        end_time = None

    ride_cost = round(random.uniform(2.0, 15.0), 2)
    if random.random() < 0.01:
        ride_cost = ride_cost * -1
    downtown_center = (26.842, 80.944)
    university_center = (26.865, 80.915)
    loc_scenario = random.choices(['downtown', 'university', 'suburbs'], weights=[50, 35, 15], k=1)[0]

    if loc_scenario == 'downtown':
        start_lat = np.random.normal(loc=downtown_center[0], scale=0.008)
        start_lon = np.random.normal(loc=downtown_center[1], scale=0.008)
    elif loc_scenario == 'university':
        start_lat = np.random.normal(loc=university_center[0], scale=0.012)
        start_lon = np.random.normal(loc=university_center[1], scale=0.012)
    else:
        start_lat = 26.84 + random.uniform(-0.05, 0.05)
        start_lon = 80.94 + random.uniform(-0.05, 0.05)


    end_lat = start_lat + np.random.normal(loc=0.0, scale=0.006)
    end_lon = start_lon + np.random.normal(loc=0.0, scale=0.006)

    sql = """INSERT INTO Rides
             (user_id, vehicle_id, start_time, end_time, start_lat, start_lon, end_lat, end_lon, ride_cost)
             VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
    values = (user_id, vehicle_id, start_time, end_time, start_lat, start_lon, end_lat, end_lon, ride_cost)
    cursor.execute(sql, values)

print(f"Generating {NUM_MAINTENANCE} Maintenance Logs...")

issues = ['Flat Tire', 'Dead Battery', 'Brake Malfunction', 'Vandalism/Graffiti', 'Software Glitch']

for _ in range(NUM_MAINTENANCE):
    vehicle_id = random.randint(1, 500)
    issue = random.choice(issues)
    reported_time = fake.date_time_between(start_date='-1y', end_date='now')

    repair_hours = random.randint(1, 48)
    resolved_time = reported_time + timedelta(hours=repair_hours)
    repair_cost = round(random.uniform(15.0, 150.0), 2)

    sql = """INSERT INTO Maintenance_Logs
             (vehicle_id, issue_description, reported_time, resolved_time, repair_cost)
             VALUES (%s, %s, %s, %s, %s)"""
    values = (vehicle_id, issue, reported_time, resolved_time, repair_cost)
    cursor.execute(sql, values)

db.commit()
cursor.close()
db.close()

print("Transactional data successfully injected! Database refreshed.")
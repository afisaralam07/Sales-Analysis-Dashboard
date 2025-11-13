import mysql.connector
import random
from datetime import datetime, timedelta
import faker

fake = faker.Faker()

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    port=3308, 
    user="root",
    password="root",  
    database="sales_dashboard"
)
cursor = conn.cursor()

# Existing product IDs
product_ids = [1, 2, 3, 4]
channels = [ "Flipkart"]
regions = ["North", "South", "East", "West"]
cities = {
    "North": ["Delhi", "Noida", "Lucknow"],
    "South": ["Bangalore", "Chennai", "Hyderabad"],
    "East": ["Kolkata", "Bhubaneswar", "Guwahati"],
    "West": ["Mumbai", "Pune", "Ahmedabad"]
}
statuses = ["Completed", "Pending", "Cancelled"]

for _ in range(150):
    order_date = fake.date_between(start_date='-6M', end_date='today')
    customer_name = fake.name()
    product_id = random.choice(product_ids)
    quantity = random.randint(1, 5)
    discount = random.choice([0, 5, 10, 15])
    region = random.choice(regions)
    city = random.choice(cities[region])
    channel = random.choice(channels)
    status = random.choices(statuses, weights=[0.8, 0.1, 0.1])[0]

    cursor.execute("""
        INSERT INTO sales (order_date, customer_name, product_id, quantity, discount, region, city, channel, order_status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """, (order_date, customer_name, product_id, quantity, discount, region, city, channel, status))

conn.commit()
cursor.close()
conn.close()

print("150 simulated iPhone sales inserted into MySQL.")

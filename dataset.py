import pandas as pd
import random
from datetime import datetime, timedelta

users = [f"U{i}" for i in range(1, 51)]
devices = ["Mobile", "Desktop", "Tablet"]
pages = ["/home", "/product/shoes", "/product/bag", "/product/watch"]

data = []
start_time = datetime(2024, 1, 1, 9, 0, 0)

for i in range(200):
    user = random.choice(users)
    session = f"S{i}"
    device = random.choice(devices)
    time = start_time + timedelta(minutes=i*5)

    # View event
    data.append([user, session, "/home", "view", time, device])

    product_page = random.choice(pages)
    data.append([user, session, product_page, "view", time + timedelta(minutes=1), device])

    # Add to cart (70% chance)
    if random.random() < 0.7:
        data.append([user, session, product_page, "add_to_cart", time + timedelta(minutes=2), device])

        # Purchase (50% chance)
        if random.random() < 0.5:
            data.append([user, session, "/checkout", "purchase", time + timedelta(minutes=4), device])

df = pd.DataFrame(data, columns=[
    "user_id", "session_id", "page_url", "event_type", "timestamp", "device"
])

df.to_csv("ecommerce_data.csv", index=False)

print("Dataset created successfully!")

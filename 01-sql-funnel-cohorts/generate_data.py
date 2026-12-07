"""Generates a synthetic e-commerce database in SQLite.
The data is artificial: replace it with a real open dataset if you have one."""
import random
import sqlite3
from datetime import date, timedelta

random.seed(42)
conn = sqlite3.connect("shop.db")
cur = conn.cursor()
cur.executescript("""
DROP TABLE IF EXISTS users; DROP TABLE IF EXISTS events; DROP TABLE IF EXISTS orders;
CREATE TABLE users (user_id INTEGER PRIMARY KEY, signup_date TEXT, channel TEXT);
CREATE TABLE events (user_id INTEGER, event_date TEXT, event_type TEXT);
CREATE TABLE orders (order_id INTEGER PRIMARY KEY, user_id INTEGER, order_date TEXT, amount REAL);
""")

channels = {"organic": 0.10, "ads": 0.06, "email": 0.14, "social": 0.05}  # purchase propensity
start = date(2024, 1, 1)
order_id = 1
for uid in range(1, 5001):
    signup = start + timedelta(days=random.randint(0, 179))
    ch = random.choices(list(channels), weights=[40, 30, 15, 15])[0]
    cur.execute("INSERT INTO users VALUES (?,?,?)", (uid, signup.isoformat(), ch))
    cur.execute("INSERT INTO events VALUES (?,?,?)", (uid, signup.isoformat(), "visit"))
    if random.random() < 0.45:
        cur.execute("INSERT INTO events VALUES (?,?,?)", (uid, signup.isoformat(), "add_to_cart"))
        if random.random() < 0.55:
            cur.execute("INSERT INTO events VALUES (?,?,?)", (uid, signup.isoformat(), "checkout"))
            if random.random() < min(1, channels[ch] * 5):
                cur.execute("INSERT INTO events VALUES (?,?,?)", (uid, signup.isoformat(), "purchase"))
    # repeat orders in following months (for retention and LTV)
    if random.random() < channels[ch] * 2:
        for m in range(random.randint(1, 4)):
            d = signup + timedelta(days=30 * m + random.randint(0, 20))
            if d <= date(2024, 12, 31):
                cur.execute("INSERT INTO orders VALUES (?,?,?,?)",
                            (order_id, uid, d.isoformat(), round(random.uniform(20, 150), 2)))
                order_id += 1
conn.commit()
conn.close()
print("Done: shop.db")

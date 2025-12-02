# Task 3: Database Implementation
import sqlite3

print("Creating database...")
conn = sqlite3.connect('bank_reviews.db')
cursor = conn.cursor()

# Create tables
cursor.execute('''
CREATE TABLE banks (
    bank_id INTEGER PRIMARY KEY,
    bank_name TEXT
)
''')

cursor.execute('''
CREATE TABLE reviews (
    review_id INTEGER PRIMARY KEY,
    bank_id INTEGER,
    review_text TEXT,
    rating INTEGER
)
''')

# Insert sample data
cursor.execute("INSERT INTO banks VALUES (1, 'CBE'), (2, 'BOA'), (3, 'Dashen')")

# Insert 1200 reviews
for i in range(1200):
    cursor.execute(f"INSERT INTO reviews VALUES ({i}, {i%3+1}, 'Review {i}', {i%5+1})")

conn.commit()
conn.close()
print("Database created with 1200 reviews")

import random
import uuid
import csv

from faker import Faker
from faker.providers import internet, address 

fake =  Faker()
fake.add_provider(internet)
fake.add_provider(address)

TOTAL_ROWS = 6_000_000
BATCH_SIZE = 50_000  # Adjust based on your system performance
file_name = "dataset.csv"
headers = ["uuid", "name", "address", "ip_address", "date", "country"]

print(f"Starting batch write to {file_name}...")

with open(file_name, "w", newline="", encoding="utf-8") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=headers)
    writer.writeheader()

    batch = []
    for i in range(TOTAL_ROWS):
        row = {
            "uuid": str(uuid.uuid4()),
            "name": fake.name(),
            "address": fake.address().replace("\n", " "),
            "ip_address": fake.ipv4_public(),
            "date": f"{random.randint(1990, 2026)}-{random.randint(1, 12):02}-{random.randint(1, 28):02}",
            "country": fake.country(),
        }
        batch.append(row)

        # Write batch when it reaches the target size
        if len(batch) == BATCH_SIZE:
            writer.writerows(batch)
            batch = []  # Reset the temporary batch list

    # Write any remaining rows left in the final batch
    if batch:
        writer.writerows(batch)

print("Finished writing all data batches successfully!")

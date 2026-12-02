import json
import time
from sensor_simulator import generate_sensor_data
from database import create_table, insert_reading

print("SmartPoly Data Receiver Started")

create_table()

while True:
    try:
        # Generate sensor data
        raw_data = generate_sensor_data()

        # Convert dictionary to JSON
        json_data = json.dumps(raw_data)

        # Read JSON data
        sensor_data = json.loads(json_data)

        # Store in SQLite
        insert_reading(sensor_data)

        print("Data Saved:", sensor_data)

        time.sleep(2)

    except KeyboardInterrupt:
        print("\nSmartPoly Receiver Stopped")
        break

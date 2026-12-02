import random

def generate_sensor_data():

    temperature = round(random.uniform(24, 38), 2)
    humidity = round(random.uniform(40, 85), 2)
    light = random.randint(500, 3000)

    data = {
        "node_id": "ZONE_01",
        "temperature": temperature,
        "humidity": humidity,
        "light": light
    }

    return data


if __name__ == "__main__":
    import json
    import time

    print("SmartPoly Sensor Simulator Started")

    while True:
        print(json.dumps(generate_sensor_data()))
        time.sleep(2)

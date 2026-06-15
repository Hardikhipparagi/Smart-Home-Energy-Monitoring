import pandas as pd
import random
from datetime import datetime
import os

CSV_FILE = "data/energy_data.csv"

def generate_data():

    voltage = random.randint(220, 240)

    current = round(random.uniform(0.5, 10.0), 2)

    power = round(voltage * current, 2)

    energy = round(power / 1000, 3)

    cost = round(energy * 8, 2)

    alert = "Normal"

    if power > 1800:
        alert = "High Consumption"

    row = {
        "Timestamp": datetime.now(),
        "Voltage": voltage,
        "Current": current,
        "Power": power,
        "Energy": energy,
        "Cost": cost,
        "Alert": alert
    }

    df = pd.DataFrame([row])

    if os.path.exists(CSV_FILE):
        df.to_csv(CSV_FILE, mode='a', header=False, index=False)
    else:
        df.to_csv(CSV_FILE, index=False)

    print(row)

if __name__ == "__main__":
    generate_data()
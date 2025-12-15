# main.py - All-in-One Water Monitoring & Drone Simulation with Layer-3 Features

import random
import time
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

print("✅ Running the upgraded main.py with Layer-3 features")

# ---------------- SENSOR SIMULATOR ----------------
def get_sensor_data():
    return {
        "water_level": round(random.uniform(1.0, 4.5), 2),
        "rainfall": round(random.uniform(0, 60), 2),
        "turbidity": round(random.uniform(10, 120), 2),
        "fish_population": round(random.uniform(50, 500), 2)  # Layer-3
    }

# ---------------- AI LOGIC ----------------
def assess_risk(water_level, rainfall, turbidity):
    if water_level > 3.5 or rainfall > 40 or turbidity > 80:
        return "HIGH"
    elif water_level > 2.5 or rainfall > 25:
        return "MEDIUM"
    else:
        return "LOW"

def system_decision(risk_level, predicted_level):
    if risk_level == "HIGH" or predicted_level > 3.8:
        return "🚨 FLOOD ALERT | DRONE DEPLOY | IRRIGATION STOP"
    elif risk_level == "MEDIUM":
        return "⚠️ WARNING | MONITOR CLOSELY"
    else:
        return "✅ SAFE | NORMAL OPERATION"

# ---------------- FUTURE WATER PREDICTION ----------------
def predict_future_level(levels, steps_ahead=3):
    X = np.arange(len(levels)).reshape(-1,1)
    y = np.array(levels)
    model = LinearRegression()
    model.fit(X, y)
    future = model.predict([[len(levels) + steps_ahead]])
    return round(future[0], 2)

# ---------------- DRONE LOGIC ----------------
def drone_decision(water_level, risk):
    if risk == "HIGH":
        return "Drone deployed for water level mitigation & cloud seeding"
    elif risk == "MEDIUM":
        return "Drone monitoring only"
    else:
        return "Drone standby"

# ---------------- FARMER ALERT ----------------
def send_farmer_alert(message):
    print("🌾 FARMER ALERT SYSTEM")
    print(f"📢 MESSAGE: {message}")
    print("✅ Alert sent successfully\n")

# ---------------- CLOUD SEEDING ----------------
def cloud_seeding_decision(rainfall, water_level):
    if rainfall < 15 and water_level < 2.5:
        return "Cloud seeding recommended"
    else:
        return "Cloud seeding not needed"

# ---------------- LAYER-3 FEATURES ----------------

# Nearest River Detection (simulated)
def nearest_river():
    rivers = ["Ganga", "Yamuna", "Saraswati", "Godavari"]
    return random.choice(rivers)

# Rain Forecast Alert (simulated)
def rain_forecast():
    chance = random.randint(0, 100)
    if chance > 70:
        return "Rain expected in next few hours 🌧️"
    else:
        return "No rain soon ☀️"

# Fishery Monitoring
def fishery_alert(fish_population):
    if fish_population < 100:
        return "⚠️ Fish population low! Check water quality or food supply."
    else:
        return "✅ Fish population healthy"

# ---------------- REAL-TIME SIMULATION ----------------
def main():
    water_history = []
    plt.ion()
    fig, ax = plt.subplots()
    ax.set_title("Water Level Simulation")
    ax.set_xlabel("Time step")
    ax.set_ylabel("Water Level (m)")

    for t in range(20):  # 20 simulation steps
        data = get_sensor_data()
        water_history.append(data["water_level"])

        # AI & prediction
        risk = assess_risk(data["water_level"], data["rainfall"], data["turbidity"])
        future_level = predict_future_level(water_history)
        decision = system_decision(risk, future_level)

        # Drone & farmer
        drone_action = drone_decision(data["water_level"], risk)
        send_farmer_alert(f"{decision} | {drone_action}")
        cloud_action = cloud_seeding_decision(data["rainfall"], data["water_level"])
        print(f"☁️  Cloud Seeding: {cloud_action}")

        # Layer-3 outputs
        river = nearest_river()
        rain_msg = rain_forecast()
        fish_msg = fishery_alert(data["fish_population"])
        print(f"🌊 Nearest River: {river}")
        print(f"🌧️ Rain Forecast: {rain_msg}")
        print(f"🐟 Fishery Status: {fish_msg}\n")

        # Plot
        ax.clear()
        ax.plot(range(len(water_history)), water_history, marker='o', color='b')
        ax.set_ylim(0,5)
        ax.set_title(f"Water Level Simulation | Risk: {risk}")
        ax.set_xlabel("Time step")
        ax.set_ylabel("Water Level (m)")
        plt.pause(0.5)

        time.sleep(0.5)

    plt.ioff()
    plt.show()

if __name__ == "__main__":
    main()
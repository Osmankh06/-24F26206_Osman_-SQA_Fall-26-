patient1 = {"name": "Ali",    "Oxygen_Level": 97, "Temperature(C)": 36.8, "Heart_Rate": 78,  "Blood_Pressure": 120, "Life_threatening": False, "priority": None}
patient2 = {"name": "Fatma",  "Oxygen_Level": 88, "Temperature(C)": 38.5, "Heart_Rate": 105, "Blood_Pressure": 95,  "Life_threatening": False, "priority": None}
patient3 = {"name": "Salim",  "Oxygen_Level": 95, "Temperature(C)": 39.4, "Heart_Rate": 120, "Blood_Pressure": 150, "Life_threatening": False, "priority": None}
patient4 = {"name": "Mariam", "Oxygen_Level": 99, "Temperature(C)": 37.0, "Heart_Rate": 72,  "Blood_Pressure": 118, "Life_threatening": True,  "priority": None}
queue = []
queue.append(patient1)
queue.append(patient2)
queue.append(patient3)
queue.append(patient4)
for p in queue:
    if p["Life_threatening"]==True:
        p["priority"] = 0          # Life_threatening
    elif p["Oxygen_Level"] < 90:
        p["priority"] = 1          # Critical
    elif p["Heart_Rate"] > 130:
        p["priority"] = 1
    elif p["Blood_Pressure"] < 90:
        p["priority"] = 1
    elif p["Temperature(C)"] >= 39:
        p["priority"] = 2          # Urgent
    elif p["Heart_Rate"] > 110:
        p["priority"] = 2
    else:
        p["priority"] = 3          # Non-urgent

queue.sort(key=lambda p: p["priority"])
for p in queue:
    print(p["name"], "-> Level", p["priority"])
print(f"Next in Queue: {queue[0]}")
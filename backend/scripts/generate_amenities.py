import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

amenities = {

    "Security":[
        "24x7 Security",
        "CCTV Surveillance",
        "Video Door Phone",
        "Fire Safety System",
        "Intercom"
    ],

    "Fitness":[
        "Gym",
        "Yoga Deck",
        "Swimming Pool",
        "Jogging Track",
        "Cycling Track"
    ],

    "Sports":[
        "Tennis Court",
        "Badminton Court",
        "Basketball Court",
        "Cricket Practice Net",
        "Indoor Games"
    ],

    "Children":[
        "Kids Play Area",
        "Day Care",
        "Sand Pit",
        "Activity Zone"
    ],

    "Lifestyle":[
        "Clubhouse",
        "Mini Theatre",
        "Banquet Hall",
        "Library",
        "Cafe"
    ],

    "Green":[
        "Landscaped Garden",
        "Rainwater Harvesting",
        "Solar Lighting",
        "Organic Garden",
        "Open Green Spaces"
    ],

    "Convenience":[
        "Covered Parking",
        "EV Charging",
        "Visitor Parking",
        "High Speed Lift",
        "Power Backup"
    ]
}

master = []

counter = 1

for category, items in amenities.items():

    for amenity in items:

        master.append({

            "amenity_id": f"AMN{counter:03}",

            "name": amenity,

            "category": category,

            "description":
                f"{amenity} facility available for residents."
        })

        counter += 1

output = KNOWLEDGE_BASE_DIR / "amenities.json"

with open(output,"w") as f:
    json.dump(master,f,indent=4)

print(f"Generated {len(master)} amenities.")
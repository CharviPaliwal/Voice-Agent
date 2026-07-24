import json
from pathlib import Path
import random

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

CITY_DATA = {
    "Jaipur": {
        "airport": "Jaipur International Airport",
        "localities": [
            ("C-Scheme", "Luxury", 18000),
            ("Vaishali Nagar", "Premium", 12000),
            ("Malviya Nagar", "Premium", 11500),
            ("Jagatpura", "Mid", 7000),
            ("Mansarovar", "Mid", 7500),
            ("Vidyadhar Nagar", "Mid", 8000),
            ("Tonk Road", "Premium", 11000),
            ("Ajmer Road", "Mid", 7000),
            ("Sodala", "Mid", 7800),
            ("Civil Lines", "Luxury", 19000),
            ("Kalwar Road", "Budget", 5500),
            ("Sirsi Road", "Budget", 6000),
            ("Pratap Nagar", "Mid", 7200),
            ("Gopalpura", "Premium", 10000),
            ("Jhotwara", "Budget", 5200)
        ]
    },

    "Udaipur": {
        "airport": "Maharana Pratap Airport",
        "localities": [
            ("Fatehpura", "Premium", 10500),
            ("Shobhagpura", "Premium", 9800),
            ("Hiran Magri", "Mid", 6500),
            ("Sukher", "Mid", 6200),
            ("Bhuwana", "Premium", 9000),
            ("Goverdhan Vilas", "Mid", 7000),
            ("Pratap Nagar", "Budget", 5500),
            ("Sector 14", "Mid", 6800)
        ]
    },

    "Jodhpur": {
        "airport": "Jodhpur Airport",
        "localities": [
            ("Sardarpura", "Luxury", 14000),
            ("Ratanada", "Premium", 10000),
            ("Paota", "Mid", 7000),
            ("Shastri Nagar", "Mid", 7600),
            ("Basni", "Budget", 5200),
            ("Chopasni", "Budget", 5000),
            ("Pal Road", "Mid", 6900)
        ]
    },

    "Kota": {
        "airport": "Kota Airport",
        "localities": [
            ("Talwandi", "Mid", 6800),
            ("Mahaveer Nagar", "Mid", 7200),
            ("Kunhari", "Budget", 5000),
            ("Vigyan Nagar", "Premium", 8500),
            ("Rajeev Gandhi Nagar", "Mid", 6700),
            ("Dadabari", "Premium", 9000)
        ]
    },

    "Ajmer": {
        "airport": "Kishangarh Airport",
        "localities": [
            ("Vaishali Nagar", "Premium", 8500),
            ("Civil Lines", "Premium", 9000),
            ("Panchsheel Nagar", "Mid", 6500),
            ("Kotra", "Budget", 4800),
            ("Adarsh Nagar", "Mid", 6200),
            ("Haribhau Upadhyay Nagar", "Budget", 5000)
        ]
    }
}

locations = []
counter = 1

for city, info in CITY_DATA.items():

    for locality, category, avg_price in info["localities"]:

        if category == "Luxury":
            metro = False
            schools = random.randint(8, 15)
            hospitals = random.randint(6, 10)
            crime = random.randint(5, 20)
            traffic = random.randint(60, 90)

        elif category == "Premium":
            metro = random.choice([True, False])
            schools = random.randint(6, 12)
            hospitals = random.randint(4, 8)
            crime = random.randint(10, 30)
            traffic = random.randint(50, 80)

        elif category == "Mid":
            metro = random.choice([True, False])
            schools = random.randint(4, 8)
            hospitals = random.randint(2, 6)
            crime = random.randint(15, 40)
            traffic = random.randint(35, 70)

        else:
            metro = False
            schools = random.randint(2, 5)
            hospitals = random.randint(1, 3)
            crime = random.randint(20, 50)
            traffic = random.randint(20, 60)

        livability = round(random.uniform(7.0, 9.8), 1)

        locations.append({

            "location_id": f"LOC{counter:03}",

            "city": city,

            "locality": locality,

            "category": category,

            "average_price_per_sqft": avg_price,

            "airport": info["airport"],

            "airport_distance_km": random.randint(6, 28),

            "metro_available": metro,

            "schools_nearby": schools,

            "hospitals_nearby": hospitals,

            "shopping_malls": random.randint(1, 6),

            "parks": random.randint(2, 8),

            "traffic_score": traffic,

            "crime_index": crime,

            "livability_score": livability,

            "future_growth_score": random.randint(70, 98),

            "popular_for": random.choice([
                "Families",
                "Working Professionals",
                "Luxury Living",
                "Students",
                "Retired Couples",
                "Investment"
            ])
        })

        counter += 1

output = KNOWLEDGE_BASE_DIR / "locations" / "locations.json"
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w") as f:
    json.dump(locations, f, indent=4)

print(f"Generated {len(locations)} locations.")
import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

# ----------------------------
# Load Projects
# ----------------------------

with open(KNOWLEDGE_BASE_DIR / "projects.json") as f:
    projects = json.load(f)

# ----------------------------
# Configuration
# ----------------------------

CONFIGURATIONS = {

    "Apartment": [
        (2, 2, 950, 1250),
        (3, 2, 1350, 1800),
        (4, 3, 1900, 2600)
    ],

    "Luxury Apartments": [
        (3, 3, 1800, 2500),
        (4, 4, 2500, 3600),
        (5, 5, 3600, 5200)
    ],

    "Villa": [
        (3, 3, 2200, 3000),
        (4, 4, 3000, 4500),
        (5, 5, 4500, 6500)
    ],

    "Mixed Development": [
        (2, 2, 950, 1300),
        (3, 3, 1500, 2100),
        (4, 4, 2200, 3200)
    ]
}

PRICE_PER_SQFT = {
    "Luxury": (14000, 22000),
    "Premium": (9000, 14000),
    "Mid": (6000, 9000),
    "Budget": (4000, 6500)
}

FURNISHING = [
    "Unfurnished",
    "Semi Furnished",
    "Fully Furnished"
]

FACING = [
    "East",
    "West",
    "North",
    "South"
]

AMENITIES = [
    "Swimming Pool",
    "Gym",
    "Clubhouse",
    "Children Park",
    "Jogging Track",
    "Power Backup",
    "24x7 Security",
    "Indoor Games",
    "Mini Theatre",
    "Yoga Deck",
    "EV Charging",
    "Garden",
    "Lift",
    "Covered Parking",
    "CCTV"
]

properties = []
counter = 1

# ----------------------------
# Generate
# ----------------------------

for project in projects:

    # each project has 10–20 unit types
    units = random.randint(10, 20)

    configs = CONFIGURATIONS[project["property_type"]]

    min_pps, max_pps = PRICE_PER_SQFT[project["category"]]

    for _ in range(units):

        bedrooms, bathrooms, min_area, max_area = random.choice(configs)

        area = random.randint(min_area, max_area)

        price = area * random.randint(min_pps, max_pps)

        property_data = {

            "property_id": f"PROP{counter:05}",

            "project_id": project["project_id"],

            "project_name": project["project_name"],

            "builder_id": project["builder_id"],

            "builder_name": project["builder_name"],

            "city": project["city"],

            "locality": project["locality"],

            "category": project["category"],

            "property_type": project["property_type"],

            "title": f"{bedrooms} BHK {project['property_type']}",

            "bedrooms": bedrooms,

            "bathrooms": bathrooms,

            "area_sqft": area,

            "price": price,

            "price_per_sqft": round(price / area),

            "floor": random.randint(1, 25),

            "tower": random.randint(1, project["towers"]),

            "status": random.choice([
                "Available",
                "Booked",
                "Reserved"
            ]),

            "furnishing": random.choice(FURNISHING),

            "facing": random.choice(FACING),

            "parking": random.choice([True, True, True, False]),

            "loan_available": True,

            "bank_partners": random.sample(
                ["HDFC", "SBI", "ICICI", "Axis"],
                random.randint(2, 4)
            ),

            "rera_number": project["rera_number"],

            "amenities": random.sample(
                AMENITIES,
                random.randint(6, 10)
            ),

            "description":
                f"A {bedrooms} BHK {project['property_type']} in "
                f"{project['project_name']} located at "
                f"{project['locality']}, {project['city']}."
        }

        properties.append(property_data)

        counter += 1

# ----------------------------
# Save
# ----------------------------

output = KNOWLEDGE_BASE_DIR / "properties" / "properties.json"
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w") as f:
    json.dump(properties, f, indent=4)

print(f"Generated {len(properties)} properties.")
import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

# -----------------------------
# Load builders
# -----------------------------

with open(KNOWLEDGE_BASE_DIR / "builders" / "builders.json", "r") as f:
    builders = json.load(f)

# -----------------------------
# Load locations
# -----------------------------

with open(KNOWLEDGE_BASE_DIR / "locations" / "locations.json", "r") as f:
    locations = json.load(f)

# -----------------------------
# Project Name Components
# -----------------------------

PREFIXES = [
    "Elite",
    "Royal",
    "Sky",
    "Palm",
    "Green",
    "Urban",
    "Emerald",
    "Silver",
    "Golden",
    "Harmony",
    "Imperial",
    "Grand",
    "Lake",
    "Central",
    "Signature"
]

SUFFIXES = [
    "Heights",
    "Residency",
    "Greens",
    "Homes",
    "Enclave",
    "Gardens",
    "Tower",
    "Plaza",
    "County",
    "Villas",
    "Estate",
    "Park",
    "Square",
    "Oasis",
    "Retreat"
]

PROPERTY_TYPES = [
    "Apartment",
    "Villa",
    "Mixed Development",
    "Luxury Apartments"
]

projects = []

used_names = set()

# -----------------------------
# Generate Projects
# -----------------------------

for i in range(1, 71):

    builder = random.choice(builders)

    city = random.choice(builder["cities"])

    city_locations = [
        loc for loc in locations
        if loc["city"] == city
    ]

    location = random.choice(city_locations)

    # unique project name
    while True:
        project_name = (
            builder["name"].split()[0]
            + " "
            + random.choice(PREFIXES)
            + " "
            + random.choice(SUFFIXES)
        )

        if project_name not in used_names:
            used_names.add(project_name)
            break

    launch_year = random.randint(2020, 2026)

    possession_year = launch_year + random.randint(2, 5)

    towers = random.randint(2, 10)

    total_units = towers * random.randint(40, 120)

    projects.append({

        "project_id": f"PROJ{i:03}",

        "project_name": project_name,

        "builder_id": builder["builder_id"],

        "builder_name": builder["name"],

        "city": city,

        "locality": location["locality"],

        "category": location["category"],

        "property_type": random.choice(PROPERTY_TYPES),

        "launch_year": launch_year,

        "possession": f"December {possession_year}",

        "towers": towers,

        "total_units": total_units,

        "available_units": random.randint(10, total_units),

        "starting_price": random.randint(35, 250) * 100000,

        "rating": round(random.uniform(4.0, 4.9), 1),

        "rera_registered": True,

        "rera_number": f"RAJ-{random.randint(100000,999999)}",

        "clubhouse": random.choice([True, False]),

        "swimming_pool": random.choice([True, False]),

        "gym": random.choice([True, False]),

        "children_play_area": random.choice([True, False]),

        "parking": True,

        "security": "24x7",

        "description":
            f"{project_name} is a premium residential project located in "
            f"{location['locality']}, {city}. "
            f"It offers modern amenities and excellent connectivity."
    })

# -----------------------------
# Save
# -----------------------------

output = KNOWLEDGE_BASE_DIR / "projects.json"

with open(output, "w") as f:
    json.dump(projects, f, indent=4)

print(f"Generated {len(projects)} projects.")
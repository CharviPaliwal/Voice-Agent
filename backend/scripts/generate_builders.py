import json
from pathlib import Path
import random

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

BUILDERS = [
    {
        "name": "Mahima Group",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Ajmer"],
        "speciality": "Luxury Apartments"
    },
    {
        "name": "Ashiana Housing",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Jodhpur"],
        "speciality": "Residential Apartments"
    },
    {
        "name": "Manglam Group",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Udaipur"],
        "speciality": "Premium Housing"
    },
    {
        "name": "Unique Dream Builders",
        "headquarters": "Jaipur",
        "cities": ["Jaipur"],
        "speciality": "Affordable Housing"
    },
    {
        "name": "Arihant Builders",
        "headquarters": "Jodhpur",
        "cities": ["Jodhpur"],
        "speciality": "Residential Projects"
    },
    {
        "name": "Vatika Group",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Kota"],
        "speciality": "Integrated Townships"
    },
    {
        "name": "Apex Buildcon",
        "headquarters": "Udaipur",
        "cities": ["Udaipur"],
        "speciality": "Luxury Villas"
    },
    {
        "name": "Sunshine Developers",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Kota"],
        "speciality": "Modern Apartments"
    },
    {
        "name": "Skyline Infra",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Ajmer"],
        "speciality": "High Rise Towers"
    },
    {
        "name": "Royal Homes",
        "headquarters": "Udaipur",
        "cities": ["Udaipur"],
        "speciality": "Luxury Homes"
    },
    {
        "name": "UrbanNest Developers",
        "headquarters": "Jaipur",
        "cities": ["Jaipur"],
        "speciality": "Smart Homes"
    },
    {
        "name": "SilverStone Realty",
        "headquarters": "Kota",
        "cities": ["Kota"],
        "speciality": "Affordable Housing"
    },
    {
        "name": "GreenField Projects",
        "headquarters": "Jaipur",
        "cities": ["Jaipur", "Udaipur"],
        "speciality": "Eco Friendly Communities"
    },
    {
        "name": "Elite Spaces",
        "headquarters": "Jaipur",
        "cities": ["Jaipur"],
        "speciality": "Luxury Penthouses"
    },
    {
        "name": "Blue Horizon Realty",
        "headquarters": "Ajmer",
        "cities": ["Ajmer"],
        "speciality": "Premium Villas"
    }
]

builders = []

for i, builder in enumerate(BUILDERS, start=1):
    builders.append({
        "builder_id": f"BLD{i:03}",
        "name": builder["name"],
        "experience_years": random.randint(10, 40),
        "headquarters": builder["headquarters"],
        "cities": builder["cities"],
        "completed_projects": random.randint(15, 120),
        "ongoing_projects": random.randint(2, 20),
        "total_properties": 0,
        "rating": round(random.uniform(4.0, 4.9), 1),
        "speciality": builder["speciality"],
        "rera_registered": True,
        "website": f"https://www.{builder['name'].lower().replace(' ','').replace('&','and')}.com"
    })

output = KNOWLEDGE_BASE_DIR / "builders" / "builders.json"
output.parent.mkdir(parents=True, exist_ok=True)

with open(output, "w") as f:
    json.dump(builders, f, indent=4)

print(f"Generated {len(builders)} builders.")
import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

# -------------------------
# Load Projects
# -------------------------

with open(KNOWLEDGE_BASE_DIR / "projects.json", "r") as f:
    projects = json.load(f)

# -------------------------
# Agent Names
# -------------------------

FIRST_NAMES = [
    "Aarav","Vivaan","Aditya","Arjun","Kabir","Vihaan","Rohan",
    "Karan","Aryan","Yash","Rahul","Harsh","Dev","Siddharth",
    "Ankit","Manav","Rajat","Mohit","Priya","Ananya","Sneha",
    "Riya","Neha","Aditi","Ishita","Simran","Pooja","Kavya",
    "Nikita","Meera","Shruti","Khushi","Diya","Tanvi","Sakshi"
]

LAST_NAMES = [
    "Sharma","Gupta","Agarwal","Singh","Jain","Joshi",
    "Mehta","Verma","Kapoor","Choudhary","Bansal",
    "Mathur","Patel","Soni","Arora"
]

LANGUAGES = [
    "Hindi",
    "English",
    "Marwari",
    "Gujarati"
]

SPECIALIZATIONS = [
    "Luxury Homes",
    "Apartments",
    "Villas",
    "Investment Properties",
    "First Time Buyers",
    "Premium Projects"
]

DAYS_OFF = [
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday"
]

# -------------------------
# Group Projects by City
# -------------------------

city_projects = {}

for p in projects:
    city_projects.setdefault(p["city"], []).append(p)

cities = list(city_projects.keys())

agents = []

# -------------------------
# Generate Agents
# -------------------------

for i in range(1,31):

    city = random.choice(cities)

    assigned_projects = random.sample(
        city_projects[city],
        min(random.randint(2,5), len(city_projects[city]))
    )

    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)

    agent = {

        "agent_id": f"AGT{i:03}",

        "employee_code": f"HH{i:04}",

        "name": f"{first} {last}",

        "designation": random.choice([
            "Property Consultant",
            "Senior Property Consultant",
            "Sales Manager",
            "Relationship Manager"
        ]),

        "city": city,

        "phone": f"+91 9{random.randint(100000000,999999999)}",

        "email": f"{first.lower()}.{last.lower()}@haveliandhouses.com",

        "experience_years": random.randint(1,15),

        "languages": random.sample(
            LANGUAGES,
            random.randint(2,4)
        ),

        "specialization": random.choice(SPECIALIZATIONS),

        "assigned_projects":[
            {
                "project_id": p["project_id"],
                "project_name": p["project_name"]
            }
            for p in assigned_projects
        ],

        "rating": round(random.uniform(4.2,5.0),1),

        "available": random.choice([True,True,True,False]),

        "weekly_off": random.choice(DAYS_OFF)
    }

    agents.append(agent)

# -------------------------
# Save
# -------------------------

output = KNOWLEDGE_BASE_DIR / "data" / "agents.json"
output.parent.mkdir(parents=True, exist_ok=True)

with open(output,"w") as f:
    json.dump(agents,f,indent=4)

print(f"Generated {len(agents)} agents.")
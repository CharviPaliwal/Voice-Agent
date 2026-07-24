import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

# -------------------------
# Load Locations
# -------------------------

with open(KNOWLEDGE_BASE_DIR / "locations" / "locations.json", "r") as f:
    locations = json.load(f)

cities = sorted(list(set(loc["city"] for loc in locations)))

# -------------------------
# Sample Data
# -------------------------

FIRST_NAMES = [
    "Aarav","Vivaan","Aditya","Arjun","Kabir","Vihaan","Rohan","Karan",
    "Aryan","Rahul","Harsh","Dev","Siddharth","Ankit","Manav","Rajat",
    "Mohit","Priya","Ananya","Sneha","Riya","Neha","Aditi","Ishita",
    "Simran","Pooja","Kavya","Nikita","Meera","Shruti","Khushi","Diya",
    "Tanvi","Sakshi","Aman","Nitin","Sonal","Pallavi","Akash","Ritika"
]

LAST_NAMES = [
    "Sharma","Gupta","Agarwal","Jain","Singh","Joshi","Verma",
    "Patel","Soni","Kapoor","Mathur","Arora","Choudhary","Bansal",
    "Mehta","Yadav","Khandelwal","Mittal","Goyal","Maheshwari"
]

OCCUPATIONS = [
    "Software Engineer",
    "Doctor",
    "Business Owner",
    "Teacher",
    "Government Officer",
    "CA",
    "Lawyer",
    "Architect",
    "Bank Manager",
    "Marketing Manager",
    "Entrepreneur",
    "Professor",
    "Civil Engineer",
    "Consultant",
    "Retired"
]

PROPERTY_TYPES = [
    "Apartment",
    "Villa",
    "Luxury Apartments",
    "Mixed Development"
]

PURPOSE = [
    "Self Use",
    "Investment",
    "Rental Income",
    "Vacation Home"
]

STATUSES = [
    "New Lead",
    "Contacted",
    "Site Visit Scheduled",
    "Negotiating",
    "Booked"
]

SOURCE = [
    "Website",
    "Facebook",
    "Instagram",
    "Google",
    "Referral",
    "Walk-in"
]

customers = []

# -------------------------
# Generate Customers
# -------------------------

for i in range(1, 201):

    first = random.choice(FIRST_NAMES)
    last = random.choice(LAST_NAMES)

    city = random.choice(cities)

    budget = random.choice([
        3000000,
        4000000,
        5000000,
        6000000,
        7500000,
        9000000,
        12000000,
        15000000,
        20000000,
        30000000
    ])

    customers.append({

        "customer_id": f"CUST{i:04}",

        "name": f"{first} {last}",

        "phone": f"+91 9{random.randint(100000000,999999999)}",

        "email": f"{first.lower()}.{last.lower()}{i}@gmail.com",

        "city": city,

        "occupation": random.choice(OCCUPATIONS),

        "annual_income": random.randint(600000,5000000),

        "budget": budget,

        "preferred_city": city,

        "preferred_property_type": random.choice(PROPERTY_TYPES),

        "preferred_bhk": random.choice([2,3,4,5]),

        "purchase_purpose": random.choice(PURPOSE),

        "loan_required": random.choice([True, False]),

        "status": random.choice(STATUSES),

        "lead_source": random.choice(SOURCE),

        "preferred_contact_time": random.choice([
            "Morning",
            "Afternoon",
            "Evening"
        ]),

        "notes": random.choice([
            "Looking for immediate possession.",
            "Interested in premium amenities.",
            "Needs bank loan assistance.",
            "Comparing multiple projects.",
            "Wants a gated community.",
            "Looking for investment opportunity."
        ])
    })

# -------------------------
# Save
# -------------------------

output = KNOWLEDGE_BASE_DIR / "customers.json"

with open(output, "w") as f:
    json.dump(customers, f, indent=4)

print(f"Generated {len(customers)} customers.")
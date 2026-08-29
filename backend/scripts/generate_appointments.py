import json
import random
from pathlib import Path
from datetime import datetime, timedelta

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

# -------------------------
# Load Data
# -------------------------

with open(KNOWLEDGE_BASE_DIR / "customers.json", "r") as f:
    customers = json.load(f)

with open(KNOWLEDGE_BASE_DIR / "data" / "agents.json", "r") as f:
    agents = json.load(f)

with open(KNOWLEDGE_BASE_DIR / "properties" / "properties.json", "r") as f:
    properties = json.load(f)

# -------------------------
# Appointment Config
# -------------------------

PURPOSES = [
    "Site Visit",
    "Property Consultation",
    "Document Verification",
    "Price Negotiation",
    "Loan Discussion",
    "Final Booking Discussion"
]

STATUS = [
    "Scheduled",
    "Completed",
    "Cancelled",
    "Rescheduled"
]

appointments = []

# -------------------------
# Generate Appointments
# -------------------------

for i in range(1, 151):

    customer = random.choice(customers)

    # Find agents in the customer's preferred city
    city_agents = [
        a for a in agents
        if a["city"] == customer["preferred_city"]
    ]

    if not city_agents:
        city_agents = agents

    agent = random.choice(city_agents)

    # Find properties in the same city
    city_properties = [
        p for p in properties
        if p["city"] == customer["preferred_city"]
    ]

    if not city_properties:
        city_properties = properties

    property_data = random.choice(city_properties)

    appointment_date = datetime.now() + timedelta(
        days=random.randint(-30, 30)
    )

    appointments.append({

        "appointment_id": f"APT{i:04}",

        "customer_id": customer["customer_id"],
        "customer_name": customer["name"],

        "agent_id": agent["agent_id"],
        "agent_name": agent["name"],

        "property_id": property_data["property_id"],

        "project_id": property_data["project_id"],
        "project_name": property_data["project_name"],

        "city": property_data["city"],
        "locality": property_data["locality"],

        "appointment_date": appointment_date.strftime("%Y-%m-%d"),

        "appointment_time": random.choice([
            "10:00 AM",
            "11:00 AM",
            "12:00 PM",
            "02:00 PM",
            "03:30 PM",
            "05:00 PM"
        ]),

        "purpose": random.choice(PURPOSES),

        "status": random.choice(STATUS),

        "meeting_type": random.choice([
            "On Site",
            "Office",
            "Virtual"
        ]),

        "notes": random.choice([
            "Customer requested brochure.",
            "Bring floor plans.",
            "Interested in loan assistance.",
            "Family will accompany.",
            "Discuss payment plans.",
            "First property visit."
        ])
    })

# -------------------------
# Save
# -------------------------

output = KNOWLEDGE_BASE_DIR / "appointments.json"

with open(output, "w") as f:
    json.dump(appointments, f, indent=4)

print(f"Generated {len(appointments)} appointments.")
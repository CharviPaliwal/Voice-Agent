import json
from pathlib import Path
import random

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

BANKS = [
    {
        "name": "State Bank of India",
        "short_name": "SBI",
        "interest_range": (8.25, 9.10),
        "max_tenure": 30
    },
    {
        "name": "HDFC Bank",
        "short_name": "HDFC",
        "interest_range": (8.40, 9.30),
        "max_tenure": 30
    },
    {
        "name": "ICICI Bank",
        "short_name": "ICICI",
        "interest_range": (8.50, 9.40),
        "max_tenure": 30
    },
    {
        "name": "Axis Bank",
        "short_name": "Axis",
        "interest_range": (8.60, 9.50),
        "max_tenure": 30
    },
    {
        "name": "Punjab National Bank",
        "short_name": "PNB",
        "interest_range": (8.35, 9.15),
        "max_tenure": 30
    },
    {
        "name": "Bank of Baroda",
        "short_name": "BOB",
        "interest_range": (8.30, 9.20),
        "max_tenure": 30
    },
    {
        "name": "Kotak Mahindra Bank",
        "short_name": "Kotak",
        "interest_range": (8.55, 9.45),
        "max_tenure": 25
    },
    {
        "name": "Canara Bank",
        "short_name": "Canara",
        "interest_range": (8.20, 9.05),
        "max_tenure": 30
    }
]

banks = []

for i, bank in enumerate(BANKS, start=1):

    minimum, maximum = bank["interest_range"]

    banks.append({

        "bank_id": f"BNK{i:03}",

        "bank_name": bank["name"],

        "short_name": bank["short_name"],

        "home_loan_interest": round(random.uniform(minimum, maximum), 2),

        "maximum_tenure_years": bank["max_tenure"],

        "maximum_ltv_percent": random.choice([75,80,85,90]),

        "processing_fee_percent": round(random.uniform(0.25,1.0),2),

        "prepayment_allowed": True,

        "balance_transfer": random.choice([True,True,False]),

        "customer_rating": round(random.uniform(4.0,4.9),1)
    })

output = KNOWLEDGE_BASE_DIR / "banks.json"

with open(output,"w") as f:
    json.dump(banks,f,indent=4)

print(f"Generated {len(banks)} banks.")
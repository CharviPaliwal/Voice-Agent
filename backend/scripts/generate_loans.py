import json
import random
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

with open(KNOWLEDGE_BASE_DIR / "banks.json") as f:
    banks = json.load(f)

SCHEMES = [
    "Regular Home Loan",
    "First Time Home Buyer",
    "Women Home Buyer",
    "Luxury Home Loan",
    "Balance Transfer",
    "NRI Home Loan",
    "Construction Loan",
    "Ready To Move Home Loan"
]

loans = []

counter = 1

for bank in banks:

    for scheme in random.sample(SCHEMES, random.randint(4,6)):

        loans.append({

            "loan_id": f"LOAN{counter:03}",

            "bank_id": bank["bank_id"],

            "bank_name": bank["bank_name"],

            "scheme_name": scheme,

            "minimum_income": random.choice([
                300000,
                500000,
                700000,
                1000000
            ]),

            "minimum_credit_score": random.choice([
                650,
                700,
                750
            ]),

            "maximum_financing_percent": random.choice([
                75,
                80,
                85,
                90
            ]),

            "processing_days": random.randint(3,10),

            "insurance_required": random.choice([
                True,
                False
            ])
        })

        counter += 1

output = KNOWLEDGE_BASE_DIR / "loans.json"

with open(output,"w") as f:
    json.dump(loans,f,indent=4)

print(f"Generated {len(loans)} loan schemes.")
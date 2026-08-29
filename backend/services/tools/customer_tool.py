import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
FILE = BASE_DIR / "knowledge_base" / "customers.json"

def load_customers():

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_customers(customers):

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(customers, f, indent=4)


def find_customer_by_phone(phone):

    customers = load_customers()

    for customer in customers:

        if customer["phone"] == phone:
            return customer

    return None

def find_customer(customer_id):

    customers = load_customers()

    for customer in customers:

        if customer["customer_id"] == customer_id:
            return customer

    return None

def find_customer_by_email(email):

    customers = load_customers()

    for customer in customers:

        if customer["email"] == email:
            return customer

    return None


def create_customer(customer_data):

    customers = load_customers()

    next_id = len(customers) + 1

    customer_data["customer_id"] = f"CUST{next_id:04}"

    customers.append(customer_data)

    save_customers(customers)

    return customer_data

def update_customer(customer_id, updates):

    customers = load_customers()

    for customer in customers:

        if customer["customer_id"] == customer_id:

            customer.update(updates)

            save_customers(customers)

            return customer

    return None

def search_customers(city=None, status=None):

    customers = load_customers()

    results = []

    for customer in customers:

        if city and customer["city"] != city:
            continue

        if status and customer["status"] != status:
            continue

        results.append(customer)

    return results


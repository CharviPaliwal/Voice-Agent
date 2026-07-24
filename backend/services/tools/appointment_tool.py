import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[2]
FILE = BASE_DIR / "knowledge_base" / "appointments.json"

def load_appointments():

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)
    

def save_appointments(data):

    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)



def get_appointment(appointment_id):

    appointments = load_appointments()

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:
            return appointment

    return None  


def get_customer_appointments(customer_id):

    appointments = load_appointments()

    return [

        appointment

        for appointment in appointments

        if appointment["customer_id"] == customer_id

    ]

def get_agent_appointments(agent_id):

    appointments = load_appointments()

    return [

        appointment

        for appointment in appointments

        if appointment["agent_id"] == agent_id

    ]

def is_agent_available(agent_id, date, time):

    appointments = load_appointments()

    for appointment in appointments:

        if appointment["agent_id"] != agent_id:
            continue

        if appointment["status"] == "Cancelled":
            continue

        if appointment["appointment_date"] == date and \
           appointment["appointment_time"] == time:

            return False

    return True

def create_appointment(data):

    appointments = load_appointments()

    next_id = len(appointments) + 1

    data["appointment_id"] = f"APT{next_id:04}"

    appointments.append(data)

    save_appointments(appointments)

    return data


def reschedule_appointment(

    appointment_id,

    new_date,

    new_time

):

    appointments = load_appointments()

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:

            appointment["appointment_date"] = new_date

            appointment["appointment_time"] = new_time

            appointment["status"] = "Rescheduled"

            save_appointments(appointments)

            return appointment

    return None

def cancel_appointment(

    appointment_id,

    reason="Cancelled by customer"

):

    appointments = load_appointments()

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:

            appointment["status"] = "Cancelled"

            appointment["notes"] += f"\nReason: {reason}"

            save_appointments(appointments)

            return appointment

    return None

def complete_appointment(appointment_id):

    appointments = load_appointments()

    for appointment in appointments:

        if appointment["appointment_id"] == appointment_id:

            appointment["status"] = "Completed"

            save_appointments(appointments)

            return appointment

    return None
"""
Central Tool Router

Every tool used by Batey is registered here.

The LLM never imports tools directly.

It only calls

execute_tool(tool_name, arguments)

which finds the correct tool and executes it.
"""

from backend.services.tools.search_properties import (
    search_properties,
    get_property,
    similar_properties,
    cheapest,
    most_expensive,
    luxury_properties,
    under_budget,
)

from backend.services.tools.customer_tool import (
    find_customer,
    find_customer_by_phone,
    find_customer_by_email,
    create_customer,
    update_customer,
    search_customers,
)

from backend.services.tools.appointment_tool import (
    create_appointment,
    get_appointment,
    get_customer_appointments,
    get_agent_appointments,
    is_agent_available,
    reschedule_appointment,
    cancel_appointment,
    complete_appointment,
)


TOOLS = {

    # -----------------------
    # PROPERTY TOOLS
    # -----------------------

    "search_properties": search_properties,

    "get_property": get_property,

    "similar_properties": similar_properties,

    "cheapest_property": cheapest,

    "most_expensive_property": most_expensive,

    "luxury_properties": luxury_properties,

    "under_budget": under_budget,


    # -----------------------
    # CUSTOMER TOOLS
    # -----------------------

    "find_customer": find_customer,

    "find_customer_by_phone": find_customer_by_phone,

    "find_customer_by_email": find_customer_by_email,

    "create_customer": create_customer,

    "update_customer": update_customer,

    "search_customers": search_customers,


    # -----------------------
    # APPOINTMENT TOOLS
    # -----------------------

    "create_appointment": create_appointment,

    "get_appointment": get_appointment,

    "get_customer_appointments": get_customer_appointments,

    "get_agent_appointments": get_agent_appointments,

    "is_agent_available": is_agent_available,

    "reschedule_appointment": reschedule_appointment,

    "cancel_appointment": cancel_appointment,

    "complete_appointment": complete_appointment,
}

def execute_tool(tool_name: str, arguments: dict):
    print("\n==============================")
    print(f"TOOL: {tool_name}")
    print(f"ARGS: {arguments}")
    print("==============================\n")

    tool = TOOLS.get(tool_name)

    if tool is None:
        raise ValueError(f"Unknown tool: {tool_name}")

    result = tool(**arguments)

    print("RESULT:")
    print(result)
    print()

    return result

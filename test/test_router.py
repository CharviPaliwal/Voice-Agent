from backend.services.tools.router import execute_tool

result = execute_tool(

    "search_properties",

    {
        "city": "Jaipur",
        "bedrooms": 3,
        "max_budget": 8000000
    }

)

print(result)
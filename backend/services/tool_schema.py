TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_properties",
            "description": (
                "Search residential properties using only the information "
                "explicitly provided by the customer. "
                "Do not invent filter values. Omit a filter completely when "
                "the customer says they have no preference, are flexible, or "
                "say anything/either is okay."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City where the customer wants to buy."
                    },
                    "locality": {
                        "type": "string",
                        "description": "Preferred locality."
                    },
                    "builder_name": {
                        "type": "string",
                        "description": "Builder name."
                    },
                    "project_name": {
                        "type": "string",
                        "description": "Project name."
                    },
                    "property_type": {
                        "type": "string",
                        "enum": [
                            "Apartment",
                            "Villa",
                            "Independent House"
                        ],
                        "description": "Property type."
                    },
                    "bedrooms": {
                        "type": "integer",
                        "description": "Number of bedrooms."
                    },
                    "bathrooms": {
                        "type": "integer",
                        "description": "Number of bathrooms ONLY if specified."
                    },
                    "min_budget": {
                        "type": "integer",
                        "description": "Minimum budget in rupees."
                    },
                    "max_budget": {
                        "type": "integer",
                        "description": "Maximum budget in rupees."
                    },
                    "furnishing": {
                        "type": "string",
                        "enum": [
                            "Furnished",
                            "Semi Furnished",
                            "Unfurnished"
                        ],
                        "description": "Include only for an explicit furnishing preference; omit for no preference."
                    },
                    "loan_available": {
                        "type": "boolean",
                        "description": (
                            "Only include this if the customer explicitly asks "
                            "for loan-eligible properties."
                        )
                    },
                    "min_area": {
                        "type": "integer",
                        "description": "Minimum area in square feet."
                    },
                    "max_area": {
                        "type": "integer",
                        "description": "Maximum area in square feet."
                    },
                    "facing": {
                        "type": "string",
                        "description": "Preferred facing direction."
                    },
                    "amenities": {
                        "type": "array",
                        "items": {
                            "type": "string"
                        },
                        "description": (
                            "Amenities explicitly requested by the customer."
                        )
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Maximum number of properties to return."
                    }
                },
                "required": []
            }
        }
    }
]

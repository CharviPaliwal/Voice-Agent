"""
Property Ranking Engine

This module assigns a relevance score to a property based on
the customer's search filters.

Higher score = Better match.
"""


def score_property(property_data: dict, filters: dict) -> int:
    score = 0

    # ---------------------------------------
    # City
    # ---------------------------------------
    city = filters.get("city")
    if city:
        if property_data["city"].lower() == city.lower():
            score += 25
        else:
            return -1  # Wrong city -> reject immediately

    # ---------------------------------------
    # Locality
    # ---------------------------------------
    locality = filters.get("locality")
    if locality:
        if property_data["locality"].lower() == locality.lower():
            score += 20

    # ---------------------------------------
    # Builder
    # ---------------------------------------
    builder = filters.get("builder_name")
    if builder:
        if property_data["builder_name"].lower() == builder.lower():
            score += 15

    # ---------------------------------------
    # Project
    # ---------------------------------------
    project = filters.get("project_name")
    if project:
        if property_data["project_name"].lower() == project.lower():
            score += 20

    # ---------------------------------------
    # Property Type
    # ---------------------------------------
    property_type = filters.get("property_type")
    if property_type:
        available_type = property_data["property_type"].lower()
        requested_type = property_type.lower()
        if requested_type in available_type or available_type in requested_type:
            score += 15

    # ---------------------------------------
    # Bedrooms
    # ---------------------------------------
    bedrooms = filters.get("bedrooms")
    if bedrooms is not None:

        difference = abs(property_data["bedrooms"] - bedrooms)

        if difference == 0:
            score += 30

        elif difference == 1:
            score += 10

        else:
            return -1

    # ---------------------------------------
    # Bathrooms
    # ---------------------------------------
    bathrooms = filters.get("bathrooms")
    if bathrooms is not None:

        difference = abs(property_data["bathrooms"] - bathrooms)

        if difference == 0:
            score += 12

        elif difference == 1:
            score += 5

    # ---------------------------------------
    # Budget
    # ---------------------------------------
    max_budget = filters.get("max_budget")

    if max_budget:

        if property_data["price"] <= max_budget:

            score += 25

            remaining = max_budget - property_data["price"]

            if remaining < 500000:
                score += 15

            elif remaining < 1000000:
                score += 10

            elif remaining < 2000000:
                score += 6

        else:
            over = property_data["price"] - max_budget

            if over <= 500000:
                score += 8

            elif over <= 1000000:
                score += 4

            else:
                return -1

    # ---------------------------------------
    # Minimum Budget
    # ---------------------------------------
    min_budget = filters.get("min_budget")

    if min_budget:

        if property_data["price"] >= min_budget:
            score += 10

    # ---------------------------------------
    # Area
    # ---------------------------------------
    min_area = filters.get("min_area")

    if min_area:

        if property_data["area_sqft"] >= min_area:
            score += 8

    max_area = filters.get("max_area")

    if max_area:

        if property_data["area_sqft"] <= max_area:
            score += 8

    # ---------------------------------------
    # Furnishing
    # ---------------------------------------
    furnishing = filters.get("furnishing")

    if furnishing:

        if property_data["furnishing"].lower() == furnishing.lower():
            score += 10

    # ---------------------------------------
    # Facing
    # ---------------------------------------
    facing = filters.get("facing")

    if facing:

        if property_data["facing"].lower() == facing.lower():
            score += 6

    # ---------------------------------------
    # Loan Available
    # ---------------------------------------
    loan = filters.get("loan_available")

    if loan is not None:

        if property_data["loan_available"] == loan:
            score += 8

    # ---------------------------------------
    # Status
    # ---------------------------------------
    status = filters.get("status")

    if status:

        if property_data["status"].lower() == status.lower():
            score += 15
        else:
            return -1

    # ---------------------------------------
    # Amenities
    # ---------------------------------------
    amenities = filters.get("amenities")

    if amenities:

        available = property_data.get("amenities", [])

        matches = 0

        for amenity in amenities:

            if amenity in available:
                matches += 1

        score += matches * 6

    # ---------------------------------------
    # Parking
    # ---------------------------------------
    parking = filters.get("parking")

    if parking is not None:

        if property_data["parking"] == parking:
            score += 5

    # ---------------------------------------
    # Bonus for Available Inventory
    # ---------------------------------------
    if property_data["status"] == "Available":
        score += 10

    # ---------------------------------------
    # Bonus for Premium Categories
    # ---------------------------------------
    if property_data.get("category") == "Luxury":
        score += 4

    elif property_data.get("category") == "Premium":
        score += 2

    return score

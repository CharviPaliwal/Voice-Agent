import json
from pathlib import Path

from backend.services.tools.property_ranker import score_property

FILE = (
    Path(__file__)
    .resolve()
    .parents[2]
    / "knowledge_base"
    / "properties"
    / "properties.json"
)


def load_properties():
    """Load all properties from the knowledge base."""

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _normalize(text):
    if text is None:
        return None
    return str(text).strip().lower()


def search_properties(
    city=None,
    locality=None,
    builder_name=None,
    project_name=None,
    property_type=None,
    bedrooms=None,
    bathrooms=None,
    min_budget=None,
    max_budget=None,
    furnishing=None,
    status="Available",
    loan_available=None,
    min_area=None,
    max_area=None,
    amenities=None,
    facing=None,
    limit=10,
):

    properties = load_properties()

    print(f"\nLoaded {len(properties)} properties\n")

    if properties:
        print("Sample Properties:")
        for p in properties[:5]:
            print(
                f"{p['city']} | "
                f"{p['property_type']} | "
                f"{p['bedrooms']} BHK | "
                f"₹{p['price']} | "
                f"Loan={p['loan_available']}"
            )
        print()

    results = []

    for property in properties:

        if city:
            if _normalize(property["city"]) != _normalize(city):
                continue

        if locality:
            if _normalize(property["locality"]) != _normalize(locality):
                continue

        if builder_name:
            if _normalize(property["builder_name"]) != _normalize(builder_name):
                continue

        if project_name:
            if _normalize(property["project_name"]) != _normalize(project_name):
                continue

        if property_type:
            if _normalize(property["property_type"]) != _normalize(property_type):
                continue

        if bedrooms is not None and bedrooms > 0:
            if property["bedrooms"] != bedrooms:
                continue

        if bathrooms is not None and bathrooms > 0:
            if property["bathrooms"] != bathrooms:
                continue

        if furnishing:
            if _normalize(property["furnishing"]) != _normalize(furnishing):
                continue

        if status:
            if _normalize(property["status"]) != _normalize(status):
                continue

        if loan_available is not None:
            if property["loan_available"] != loan_available:
                continue

        if min_budget is not None and min_budget > 0:
            if property["price"] < min_budget:
                continue

        if max_budget is not None and max_budget > 0:
            if property["price"] > max_budget:
                continue

        if min_area is not None and min_area > 0:
            if property["area_sqft"] < min_area:
                continue

        if max_area is not None and max_area > 0:
            if property["area_sqft"] > max_area:
                continue

        if facing:
            if _normalize(property["facing"]) != _normalize(facing):
                continue

        if amenities:

            property_amenities = {
                a.lower() for a in property["amenities"]
            }

            requested = {
                a.lower() for a in amenities
            }

            if not requested.issubset(property_amenities):
                continue

        results.append(property)

    if results:
        results = sorted(
            results,
            key=score_property,
            reverse=True,
        )

    print(f"Found {len(results)} matching properties\n")

    return results[:limit]


def get_property(property_id):

    for property in load_properties():

        if property["property_id"] == property_id:
            return property

    return None


def similar_properties(property_id, limit=5):

    target = get_property(property_id)

    if target is None:
        return []

    return search_properties(
        city=target["city"],
        bedrooms=target["bedrooms"],
        property_type=target["property_type"],
        min_budget=int(target["price"] * 0.85),
        max_budget=int(target["price"] * 1.15),
        limit=limit,
    )


def cheapest(city=None):

    properties = search_properties(
        city=city,
        limit=1000,
    )

    if not properties:
        return None

    return min(properties, key=lambda p: p["price"])


def most_expensive(city=None):

    properties = search_properties(
        city=city,
        limit=1000,
    )

    if not properties:
        return None

    return max(properties, key=lambda p: p["price"])


def luxury_properties(city=None):

    return search_properties(
        city=city,
        min_budget=20_000_000,
        limit=20,
    )


def under_budget(city, budget):

    return search_properties(
        city=city,
        max_budget=budget,
    )
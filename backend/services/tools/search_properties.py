import json
from functools import lru_cache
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


@lru_cache(maxsize=1)
def load_properties():
    """Load all properties from the knowledge base."""

    with open(FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _normalize(text):
    if text is None:
        return None
    return str(text).strip().lower()


UNCONSTRAINED_VALUES = {
    "any",
    "anything",
    "either",
    "all",
    "no preference",
    "no preferences",
    "does not matter",
    "doesn't matter",
    "i don't mind",
    "i dont mind",
    "dont mind",
    "don't mind",
    "flexible",
    "anything is okay",
    "anything is ok",
    "either works",
    "whichever is better",
    "none",
    "na",
    "n/a",
}


def _is_unconstrained(value):
    """Return true for conversational values that must not become filters."""
    normalized = _normalize(value)
    if not normalized or normalized in UNCONSTRAINED_VALUES:
        return True
    return any(
        phrase in normalized
        for phrase in ("no preference", "don't mind", "dont mind", "anything is okay", "anything is ok")
    )


def _matches(property_data, filters):
    """Apply the supplied filters without making assumptions about preferences."""
    for field in ("city", "locality", "builder_name", "project_name", "facing"):
        requested = filters.get(field)
        if requested and _normalize(property_data.get(field)) != _normalize(requested):
            return False

    property_type = filters.get("property_type")
    if property_type and not _property_type_matches(property_data.get("property_type"), property_type):
        return False

    for field in ("bedrooms", "bathrooms"):
        requested = filters.get(field)
        if requested is not None and requested > 0 and property_data.get(field) != requested:
            return False

    furnishing = filters.get("furnishing")
    if furnishing and _normalize(property_data.get("furnishing")) != _normalize(furnishing):
        return False

    status = filters.get("status")
    if status and _normalize(property_data.get("status")) != _normalize(status):
        return False

    loan_available = filters.get("loan_available")
    if loan_available is not None and property_data.get("loan_available") != loan_available:
        return False

    price = property_data.get("price", 0)
    min_budget = filters.get("min_budget")
    max_budget = filters.get("max_budget")
    if min_budget is not None and min_budget > 0 and price < min_budget:
        return False
    if max_budget is not None and max_budget > 0 and price > max_budget:
        return False

    area = property_data.get("area_sqft", 0)
    min_area = filters.get("min_area")
    max_area = filters.get("max_area")
    if min_area is not None and min_area > 0 and area < min_area:
        return False
    if max_area is not None and max_area > 0 and area > max_area:
        return False

    amenities = filters.get("amenities")
    if amenities:
        available = {_normalize(amenity) for amenity in property_data.get("amenities", [])}
        if not {_normalize(amenity) for amenity in amenities}.issubset(available):
            return False

    return True


def _flexible_budget_filters(filters):
    """Expand a stated budget modestly only after no exact inventory matches.

    A customer saying "around one crore" should see sensible near-budget options,
    not be silently restricted to an artificial exact ceiling.
    """
    expanded = dict(filters)
    if expanded.get("min_budget"):
        expanded["min_budget"] = int(expanded["min_budget"] * 0.9)
    if expanded.get("max_budget"):
        expanded["max_budget"] = int(expanded["max_budget"] * 1.1)
    return expanded


def _rank(results, filters):
    return sorted(
        results,
        key=lambda property_data: score_property(property_data, filters),
        reverse=True,
    )


def _property_type_matches(available, requested):
    """Allow conversational values such as 'apartment' to match inventory labels."""
    available_normalized = _normalize(available) or ""
    requested_normalized = _normalize(requested) or ""
    return requested_normalized in available_normalized or available_normalized in requested_normalized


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
    filters = {
        "city": None if _is_unconstrained(city) else city,
        "locality": None if _is_unconstrained(locality) else locality,
        "builder_name": None if _is_unconstrained(builder_name) else builder_name,
        "project_name": None if _is_unconstrained(project_name) else project_name,
        "property_type": None if _is_unconstrained(property_type) else property_type,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "min_budget": min_budget,
        "max_budget": max_budget,
        "furnishing": None if _is_unconstrained(furnishing) else furnishing,
        "status": status,
        "loan_available": loan_available,
        "min_area": min_area,
        "max_area": max_area,
        "amenities": amenities or None,
        "facing": None if _is_unconstrained(facing) else facing,
    }
    results = [property_data for property_data in properties if _matches(property_data, filters)]
    ranking_filters = filters

    # A small budget band is a fallback, never a replacement for an exact match.
    # This preserves explicit requirements while supporting natural language such
    # as "around one crore" or a customer who is flexible by a small amount.
    if not results and (filters.get("min_budget") or filters.get("max_budget")):
        ranking_filters = _flexible_budget_filters(filters)
        results = [property_data for property_data in properties if _matches(property_data, ranking_filters)]

    # We do not have geographic-distance data, so a non-exact locality fallback
    # stays inside the requested city. The assistant receives each actual locality
    # and is instructed to describe it honestly rather than claiming it is nearby.
    if not results and filters.get("locality") and filters.get("city"):
        ranking_filters = dict(_flexible_budget_filters(filters))
        ranking_filters["locality"] = None
        results = [property_data for property_data in properties if _matches(property_data, ranking_filters)]

    return _rank(results, ranking_filters)[:max(1, min(int(limit or 10), 20))]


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

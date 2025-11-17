# day2/tools.py
"""
Day 2 Tools Module
These are mock tools the agent can call.
They include input/output validation using JSON Schema.
"""

from typing import Dict, Any
import jsonschema
import random
import datetime


def validate(schema: Dict[str, Any], data: Dict[str, Any]):
    jsonschema.validate(instance=data, schema=schema)


# ─────────────────────────────
# 1) GET WEATHER (MOCK TOOL)
# ─────────────────────────────

GET_WEATHER_INPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "location": {"type": "string"},
        "units": {"type": "string", "enum": ["metric", "imperial"], "default": "metric"}
    },
    "required": ["location"]
}

GET_WEATHER_OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "location": {"type": "string"},
        "temperature": {"type": "number"},
        "units": {"type": "string"},
        "condition": {"type": "string"},
        "fetched_at": {"type": "string"}
    },
    "required": ["location", "temperature", "units", "condition", "fetched_at"]
}


def get_weather(params: Dict[str, Any]) -> Dict[str, Any]:
    validate(GET_WEATHER_INPUT_SCHEMA, params)

    base_temp = sum(ord(c) for c in params["location"]) % 30
    temp = round(base_temp + random.random() * 5, 1)

    result = {
        "location": params["location"],
        "temperature": temp,
        "units": params.get("units", "metric"),
        "condition": random.choice(["Sunny", "Cloudy", "Rain", "Partly cloudy"]),
        "fetched_at": datetime.datetime.utcnow().isoformat() + "Z"
    }

    validate(GET_WEATHER_OUTPUT_SCHEMA, result)
    return result


# ─────────────────────────────
# 2) CREATE TICKET (MOCK TOOL)
# ─────────────────────────────

CREATE_TICKET_INPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "description": {"type": "string"},
        "priority": {"type": "string", "enum": ["low", "medium", "high"], "default": "medium"}
    },
    "required": ["title", "description"]
}

CREATE_TICKET_OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "ticket_id": {"type": "string"},
        "status": {"type": "string"},
        "message": {"type": "string"}
    },
    "required": ["ticket_id", "status", "message"]
}


def create_ticket(params: Dict[str, Any]) -> Dict[str, Any]:
    validate(CREATE_TICKET_INPUT_SCHEMA, params)

    ticket_id = "TCKT-" + str(abs(hash(params["title"])) % 100000)

    result = {
        "ticket_id": ticket_id,
        "status": "created",
        "message": "Ticket created successfully (mock)"
    }

    validate(CREATE_TICKET_OUTPUT_SCHEMA, result)
    return result


TOOLS = {
    "get_weather": {
        "fn": get_weather,
        "description": "Get a simple weather summary for a location."
    },
    "create_ticket": {
        "fn": create_ticket,
        "description": "Create a support ticket."
    }
}


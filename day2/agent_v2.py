# day2/agent_v2.py
"""
Day 2 Agent - Uses real tools with schema validation.
"""

import json
from .tools import TOOLS


def run_agent_v2(mission: str):
    print(f"\n=== Day 2 Agent Running: {mission} ===")

    # Planner logic → chooses a tool based on mission keywords
    mission_l = mission.lower()

    if "weather" in mission_l:
        tool_name = "get_weather"
        params = {"location": "Kochi,IN", "units": "metric"}

    elif "ticket" in mission_l:
        tool_name = "create_ticket"
        params = {"title": "Bug Report", "description": "Login crash"}

    else:
        return {"error": "No matching tool for mission"}

    tool = TOOLS[tool_name]

    print(f"\n→ Using tool: {tool_name}")
    print(f"→ Params: {params}")

    # Execute tool function
    result = tool["fn"](params)

    print("\n=== Tool Output ===")
    print(json.dumps(result, indent=2))

    return result


if __name__ == "__main__":
    mission = input("Enter mission: ").strip() or "Check the weather"
    run_agent_v2(mission)

import re
from tools.weather_tool import get_weather
from tools.github_tool import search_github


def extract_city(user_task: str) -> str:
    match = re.search(
        r"weather in ([A-Za-z ]+?)(?:\?|,|\.| and|$)",
        user_task,
        re.IGNORECASE
    )
    if match:
        return match.group(1).strip()
    return user_task.strip()


def extract_github_keyword(user_task: str) -> str:
    task_lower = user_task.lower()

    if "monsoon" in task_lower:
        return "monsoon"

    if "fastapi" in task_lower:
        return "fastapi"

    words = re.findall(r"[a-zA-Z]+", task_lower)
    return " ".join(words[:3])


def execute_plan(plan: dict, user_task: str) -> dict:
    results = {}

    for step in plan.get("steps", []):
        tool = step.get("tool_name")

        if tool == "weather":
            city = extract_city(user_task)
            try:
                results["weather"] = get_weather(city)
            except Exception as e:
                results["weather"] = f"Error: {str(e)}"

        elif tool == "github":
            keyword = extract_github_keyword(user_task)
            try:
                results["github"] = search_github(keyword)
            except Exception as e:
                results["github"] = f"Error: {str(e)}"

    return results

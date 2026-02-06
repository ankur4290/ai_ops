def create_plan(user_task: str) -> dict:
    """
    Simple deterministic planner.
    Chooses tools based on keywords in the user task.
    """

    task_lower = user_task.lower()
    steps = []

    if "weather" in task_lower:
        steps.append({
            "step_id": 1,
            "description": "Get weather information",
            "tool_name": "weather"
        })

    if "github" in task_lower or "repository" in task_lower or "repo" in task_lower:
        steps.append({
            "step_id": len(steps) + 1,
            "description": "Search GitHub repositories",
            "tool_name": "github"
        })

    # If no tool matched, fallback to reasoning-only step
    if not steps:
        steps.append({
            "step_id": 1,
            "description": "Handle task using LLM reasoning",
            "tool_name": None
        })

    return {"steps": steps}

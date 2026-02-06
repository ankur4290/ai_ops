def verify_result(user_task: str, result: dict) -> bool:
    """
    Simple deterministic verifier.
    If required outputs exist, consider the task successful.
    """

    if not result:
        return False

    # If weather was requested, ensure weather data exists
    if "weather" in user_task.lower():
        return "weather" in result and isinstance(result["weather"], dict)

    # If github was requested, ensure github results exist
    if "github" in user_task.lower():
        return "github" in result

    # Default: consider successful if any result exists
    return True

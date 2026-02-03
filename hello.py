def get_greeting(name: str = "User") -> str:
    """
    Generates a greeting message.

    Args:
        name (str): The name of the person to greet. Defaults to "User".

    Returns:
        str: The greeting message.
    """
    return f"Hello, {name}! Welcome to Antigravity."

if __name__ == "__main__":
    print(get_greeting())

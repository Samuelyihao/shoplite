def greet(name : str) -> str:
    name = name.strip()
    if not name:
        name = "World"
    return f"Hello, {name}!"
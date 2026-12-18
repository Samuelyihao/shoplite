from hello import greet


def test_greet_with_name():
    assert greet("Samuel") == "Hello, Samuel!"

def test_greet_with_name_2():
    assert greet("  Samuel  ") == "Hello, Samuel!"


def test_greet_returns_string():
    assert isinstance(greet("QA"), str)

def test_greet_empty_name_returns_world():
    assert greet("") == "Hello, World!"

def test_greet_empty_name_returns_world_2():
    assert greet("   ") == "Hello, World!"
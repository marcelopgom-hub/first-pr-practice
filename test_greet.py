from greet import greet


def test_greet_includes_name():
    assert "world" in greet("world")


def test_greet_format():
    assert greet("Marcelo") == "Hello, Marcelo! Welcome to your first PR."

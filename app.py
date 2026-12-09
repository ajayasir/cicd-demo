def greet(name: str) -> str:
    return f"Hello, {name}! Welcome to CI/CD."

def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    print(greet("Developer"))
    assert add(2, 3) == 5
    print("All inline checks passed!")

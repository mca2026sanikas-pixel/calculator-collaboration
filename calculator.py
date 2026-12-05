def add(a, b):
    """Return the sum of two numbers."""
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError("Inputs must be numbers")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError("Inputs must be numbers")
    return a + b


def subtract(a, b):
    """Return the difference between two numbers."""
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError("Inputs must be numbers")
    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError("Inputs must be numbers")
    return a - b


if __name__ == "__main__":
    print("Addition:", add(10, 5))
    print("Subtraction:", subtract(10, 5))

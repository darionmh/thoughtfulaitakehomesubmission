def sort(width: int, height: int, length: int, mass: int) -> str:
    volume = width * height * length
    is_bulky = volume >= 1000000 or any(dimension >= 150 for dimension in [width, height, length])
    is_heavy = mass >= 20

    if any(val <= 0 for val in [width, height, length, mass]):
        return "INVALID"

    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"

def assert_sort(width: int, height: int, length: int, mass: int, expected: str):
    result = sort(width, height, length, mass) == expected
    assert result, f"sort({width}, {height}, {length}, {mass}) == {result} != {expected}"
    if result:
        print(f"sort({width}, {height}, {length}, {mass}): passed")

# volume and mass below limits
assert_sort(10, 10, 10, 10, "STANDARD")

# volume above limit, mass below limit
assert_sort(100, 100, 100, 10, "SPECIAL")

# volume below limit, mass above limit
assert_sort(100, 100, 10, 20, "SPECIAL")

# volume above limit, mass above limit
assert_sort(1000000, 100, 100, 20, "REJECTED")

# invalid input
assert_sort(0, 0, 0, 0, "INVALID")
assert_sort(10, 10, 10, -1, "INVALID")
assert_sort(10, 10, -1, 10, "INVALID")
assert_sort(-1, 10, 10, 10, "INVALID")
assert_sort(10, -1, 10, 10, "INVALID")
assert_sort(10, 10, 10, -1, "INVALID")
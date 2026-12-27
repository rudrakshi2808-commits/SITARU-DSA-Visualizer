def linear_search(values, target):
    """Return the first index of target, or -1 if it is not present."""
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1

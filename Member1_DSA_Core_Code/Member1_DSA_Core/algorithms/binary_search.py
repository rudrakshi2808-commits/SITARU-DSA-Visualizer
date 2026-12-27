def binary_search(values, target):
    """
    Return the index of target in a sorted list, or -1 if absent.
    The input list must be sorted in ascending order.
    """
    low = 0
    high = len(values) - 1

    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

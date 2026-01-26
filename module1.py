def find_two_smallest(numbers):
    """
    The function receives a list of integers as a parameter
    and returns (not prints!) two smallest list values.
    """
    smallest = min(numbers)
    numbers_copy = numbers.copy()
    numbers_copy.remove(smallest)
    second_smallest = min(numbers_copy)
    return smallest, second_smallest
    #dfdsfs
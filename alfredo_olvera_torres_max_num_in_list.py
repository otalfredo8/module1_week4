# This function returns the maximum value in a list of numbers.
def find_max(numbers: list[int | float]) -> int | float:
    """Finds the max number in a list of numbers
    Args:
        numbers (list): the list of numbers
    Returns:
        float | int: the max number found in the list.
    """
    max_temp = numbers[0]
    for i in numbers:
        if i > max_temp:
            max_temp = i

    return max_temp

# print(find_max([4, 9, 1, 17, 2]))
# print(find_max([4, 9, 1, 17, 17.4, 2.5]))
# print(find_max([-5, -9, -2, -12]))
# print(find_max([42]))

# This function returns the maximum value in a list of numbers.
# Strech ideas: it returns message if list is empty.
def find_max(numbers: list[int | float]) -> int | float:
    """Finds the max number in a list of numbers
    Args:
        numbers (list): the list of numbers
    Returns:
        float | int: the max number found in the list.
    """
    if len(numbers) == 0:
        return "List must cotain a value(s)."
    max_temp = numbers[0]
    for i in numbers:
        if i > max_temp:
            max_temp = i

    return max_temp

# print(find_max([4, 9, 1, 17, 2]))
# print(find_max([]))
# print(find_max([4, 9, 1, 17, 17.4, 2.5]))
# print(find_max([-5, -9, -2, -12]))
# print(find_max([42]))

# This function returns the maximum value in a list of numbers.
# Strech ideas: Add error handling for empty lists.
def find_max(numbers: list[int | float]) -> int | float:
    """Finds the max number in a list of numbers
    Args:
        numbers (list): the list of numbers
    Returns:
        float | int: the max number found in the list.
    """
    try:
        max_temp = numbers[0]
        for i in numbers:
            if i > max_temp:
                max_temp = i
    except IndexError:
        print("Error: List must cotain a value(s).")
        return None
    
    return max_temp

# print(find_max([4, 9, 1, 17, 2]))
# print(find_max([]))
# print(find_max([4, 9, 1, 17, 17.4, 2.5]))
# print(find_max([-5, -9, -2, -12]))
# print(find_max([42]))

# This function returns the maximum value in a list of numbers.
# Strech ideas: Return both the max value and its index in the list.
def find_max(numbers: list[int | float]) -> int | float:
    """Finds the max number in a list of numbers and its index
    Args:
        numbers (list): the list of numbers
    Returns:
        float | int: the max number found in the list.
    """
    try:
        max_temp = numbers[0]
        index = 0
        for i, v in enumerate(numbers):
            if v > max_temp:
                max_temp = v
                index = i
    except IndexError:
        print("Error: List must cotain a value(s).")
        return None
    
    return f"Max number is: {max_temp}, at index {index}"

# print(find_max([4, 17, 9, 1, 17, 2]))
# print(find_max([]))
# print(find_max([4, 9, 9, 1, 17, 17.4, 2.5]))
# print(find_max([-5, -9, -2, -12, -2]))
# print(find_max([42]))

# This function returns the maximum value in a list of numbers.
# Strech ideas: Rewrite it using a while loop instead of a for loop.
def find_max(numbers: list[int | float]) -> int | float:
    """Finds the max number in a list of numbers and its index
    Args:
        numbers (list): the list of numbers
    Returns:
        float | int: the max number found in the list.
    """
    try:
        incremental = -1
        max_temp = numbers[0]
        conditional = numbers.index(numbers[-1])
        index = 0
        while conditional >= 0:
            incremental += 1
            if numbers[incremental] > max_temp:
                max_temp = numbers[incremental]
                index = incremental
            conditional -= 1

    except IndexError:
        print("Error: List must cotain a value(s).")
        return None
    
    return f"Max number is: {max_temp}, first max number at index {index}"

print(find_max([4, 17, 9, 1, 17, 2]))
print(find_max([]))
print(find_max([4, 9, 9, 1, 17, 17.4, 2.5]))
print(find_max([-5, -9, -2, -12, -2]))
print(find_max([42]))
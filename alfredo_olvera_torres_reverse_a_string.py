def slice_reverse_string(string: str):
    """Reverses a string while slicing
    Args:
        string (str): The string to be reversed.
    Returns:
        str: The reversed string.
    """
    return string[::-1]

print(slice_reverse_string("abc"))

def loop_reverse_string(string: str):
    """Reverses a string while looping
    Args:
        string (str): the string to be reversed.
    Returns:
        str: The reversed string.
    """
    reversed = ""
    for letter in string:
        reversed = letter + reversed
    return reversed

print(loop_reverse_string("abc"))

def range_reverse_string(string: str):
    """Reverses a string while looping inside a range object
    Args:
        string (str): the string to be reversed.
    Returns:
        str: The reversed string.
    """
    reversed = ""
    for i in range(len(string)-1, -1, -1):
        reversed += string[i] 
    return reversed

print(range_reverse_string("abc"))

# *******************************************************
# Updated functions to ignore white space and punctuation.
# *******************************************************

def slice_reverse_string_v2(string: str): # Skiped - Update requires import re
    """Reverses a string while slicing
    Args:
        string (str): The string to be reversed.
    Returns:
        str: The reversed string.
    """
    return string[::-1]

print(slice_reverse_string_v2("abc"))

def loop_reverse_string_v2(string: str):
    """Reverses a string while looping
    Args:
        string (str): the string to be reversed.
    Returns:
        str: The reversed string.
    """
    reversed = ""
    for letter in string:
        if letter.isalpha():
            reversed = letter + reversed
    return reversed

print(loop_reverse_string_v2("Hello! How are you doing?"))

def range_reverse_string_v2(string: str):
    """Reverses a string while looping inside a range object
    Args:
        string (str): the string to be reversed.
    Returns:
        str: The reversed string.
    """
    reversed = ""
    for i in range(len(string)-1, -1, -1):
        if string[i].isalpha():
            reversed += string[i] 
    return reversed

print(range_reverse_string_v2("Hello! How are you doing?"))

# *******************************************************
# Updated functions to work for lists as well as strings.
# *******************************************************

def loop_reverse_string_v3(data):
    """Reverses a string or list of strings while looping
    Args:
        data (str or list[str]): The string or list of strings to be reversed.
    Returns:
        str or list[str]: The reversed string or list of strings.
    """
    def reverse_string_helper(string: str):
        reversed = ""
        for letter_number in string:
            if letter_number.isalnum():
                reversed = letter_number + reversed
        return reversed
    
    if isinstance(data, str):
        return reverse_string_helper(data)
    elif isinstance(data, list):
        reversed_list = []
        for item in data: # where data is a list
            item_string = str(item) # where item is turned into a string
            reversed_list.append(reverse_string_helper(item_string))
        return reversed_list

print(loop_reverse_string_v3("Hello! How are you doing?"))
list_tobe_reversed = ["marbel", "heat", "Hello! How are you doing?", 3.1416]
print(loop_reverse_string_v3(list_tobe_reversed))

def range_reverse_string_v3(data):
    """Reverses a string or list of strings while looping inside a range object
    Args:
        data (str or list[str]): The string or list of strings to be reversed.
    Returns:
        str or list[str]: The reversed string or list of strings.
    """
    def revese_string_helper(string: str):
        reversed = ""
        for i in range(len(string)-1, -1, -1):
            if string[i].isalnum():
                reversed += string[i] 
        return reversed
    
    if isinstance(data, str):
        return revese_string_helper(data)
    elif isinstance(data, list):
        reversed = []
        for item in data:
            item_string = str(item) # item to string (floats or ints)
            reversed.append(revese_string_helper(item_string))
        return reversed

print(range_reverse_string_v3("Hello! How are you doing?"))
list_tobe_reversed = ["marbel", "heat", "Hello! How are you doing?", 3.1416]
print(range_reverse_string_v3(list_tobe_reversed))
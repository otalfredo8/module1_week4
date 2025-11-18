
import re

# is_palindrome to check palindromes using replace()
def is_palindrome(text: str):    
    """Checks if a given string is a palindrome, ignoring case and non-alphabetic characters.
    String is normalized to lower and removes all whitespaces and punctuation.

    Args:
        text (str): The input string to check.
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    def reverse_str(string):
        reversed = ""
        for i in range(len(string) -1, -1, -1):
            reversed += string[i]
        return reversed
    
    def normalize_str(text: str):
        normalized_text = ""
        for letter in text.lower().replace(" ", ""):
            if letter.isalpha():
                normalized_text += letter
        return normalized_text

    actual_str = normalize_str(text)
    reversed_str = reverse_str(normalize_str(text))
    
    return actual_str == reversed_str

# print (is_palindrome("A man a plan a canal Panama!"))
# print (is_palindrome("A man"))


# Streach Ideas: is_palindrome to check palindromes using regular expression
def is_palindrome_v2(text: str):    
    """Checks if a given string is a palindrome, ignoring case and non-alphabetic characters.
    String is normalized to lower case, whitespaces and punctuation are removed, and reversed and compared.

    Args:
        text (str): The input string to check.
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    def reverse_str(string):
        reversed = ""
        for i in range(len(string) -1, -1, -1):
            reversed += string[i]
        return reversed
    
    def normalize_str(text: str):
        text_re = re.findall(r"[a-zA-Z]", text.lower()) 
        normalized_text = ""
        for letter in text_re:
            normalized_text += letter
        return normalized_text

    actual_str = normalize_str(text)
    reversed_str = reverse_str(normalize_str(text))

    return actual_str == reversed_str

# print (is_palindrome_v2("A man a plan a canal Panama 2!"))
# print (is_palindrome_v2("A man"))


# Streach Ideas: is_palindrome_number to check palindromes in numbers
def is_palindrome_number(number: int):    
    """Checks if a given number is a palindrome, converting the number to string, reversed and compared.

    Args:
        number (int): The input number to check.
    Returns:
        bool: True if the number is a palindrome, False otherwise.
    """
    text = str(number)

    def reverse_str(string):
        reversed = ""
        for i in range(len(string) -1, -1, -1):
            reversed += string[i]
        return reversed

    actual_str = text
    reversed_str = reverse_str(text)

    return actual_str == reversed_str

# print (is_palindrome_number("234.432"))
# print (is_palindrome_number("2332"))
# print (is_palindrome_number("1234"))


# Streach Ideas: is_palindrome function returning a message (e.g., "Yes, it's a palindrome!")
def is_palindrome_v3(text: str):    
    """Checks if a given string is a palindrome, ignoring case and non-alphabetic characters.
    String is normalized to lower case, whitespaces and punctuation are removed, and reversed and compared.

    Args:
        text (str): The input string to check.
    Returns:
        bool: True if the string is a palindrome, False otherwise.
    """
    def reverse_str(string):
        reversed = ""
        for i in range(len(string) -1, -1, -1):
            reversed += string[i]
        return reversed
    
    def normalize_str(text: str):
        text_re = re.findall(r"[a-zA-Z]", text.lower()) 
        normalized_text = ""
        for letter in text_re:
            normalized_text += letter
        return normalized_text

    actual_str = normalize_str(text)
    reversed_str = reverse_str(normalize_str(text))

    if actual_str == reversed_str:
        return "Yes, it's a palindrome!"
    else:
        return "No, it's a palindrome!"

# print (is_palindrome_v3("A man a plan a canal Panama 2!"))
# print (is_palindrome_v3("A man"))
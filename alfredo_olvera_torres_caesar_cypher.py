# Function: Caesar Cipher Encoder -- ASCII
def caesar_cipher(text: str, leap: int):
    """Converts a given string to a cipher string based on a given leap number.
    Args:
        text (str): the given text
        leap (int): the given leap number
    return:
        str: the converted cipher text"""
    cipher_text = ""
    for i in text:
        if i.isalpha():
            cipher_text += chr(ord(i) + leap)
        else:
            cipher_text += i
    return cipher_text

# print(caesar_cipher("abc", 3)) #Output:  "def"  
# print(caesar_cipher("xyz", 2)) #Output:  "zab"  
# print(caesar_cipher("Hello, World!", 5)) #Output:  "Mjqqt, Btwqi!"

# Function: Caesar Cipher Encoder -- ASCII
# Stretch Ideas: Add a second function to decode messages by shifting in the opposite direction.
def caesar_cipher_decoder(text: str, leap: int):
    """Converts a given cipher string to a decoded string based on a given leap number.
    Args:
        text (str): the given text
        leap (int): the given leap number
    return:
        str: the decoded text"""
    cipher_text = ""
    for i in text:
        if i.isalpha():
            cipher_text += chr(ord(i) - leap)
        else:
            cipher_text += i
    return cipher_text

# print(caesar_cipher_decoder("def", 3)) #Output:  "abc"  WRONG - CORRECTED IN caesar_cipher_codeyou()
# print(caesar_cipher_decoder("zab", 2)) #Output:  "xyz"  WRONG - CORRECTED IN caesar_cipher_codeyou()
# print(caesar_cipher_decoder("Mjqqt, Btwqi!", 5)) #Output:  "Hello, World!"  WRONG - CORRECTED IN caesar_cipher_codeyou()

# Function: Caesar Cipher Encoder -- CodeYou Style
def caesar_cipher_codeYou(text: str, leap: int):
    """Converts a given string to a cipher string based on a given leap number.
    Args:
        text (str): the given text
        leap (int): the given leap number
    return:
        str: the converted cipher text
    """
    def leap_character(character: str, leap: int):
            lowers = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", 
                "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
            uppers = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", 
                    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
            if character.isalpha() and character.islower():
                i = get_looped_index(lowers.index(character), leap)
                return lowers[i]
            elif character.isalpha() and character.isupper():
                i = get_looped_index(uppers.index(character), leap)
                return uppers[i]
            else:
                return character

    def get_looped_index(index, leap):
        return (index + leap) % 26   

    ciphered_text = ""
    for character in text:
        ciphered_text += leap_character(character, leap)
    return ciphered_text

# print(caesar_cipher_codeYou("abc", 3))
# print(caesar_cipher_codeYou("xyz", 2))
# print(caesar_cipher_codeYou("Hello, World!", 5))

# Function: Caesar Cipher Decoder -- CodeYou Style
def caesar_cipher_codeYou_decoder(text: str, leap: int):
    """Converts a given cipher string to a decoded string based on a given leap number.
    Args:
        text (str): the given text
        leap (int): the given leap number
    return:
        str: the converted cipher text
    """
    def leap_character(character: str, leap: int):
            lowers = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", 
                "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
            uppers = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", 
                    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
            if character.isalpha() and character.islower():
                i = get_looped_index(lowers.index(character), leap)
                return lowers[i]
            elif character.isalpha() and character.isupper():
                i = get_looped_index(uppers.index(character), leap)
                return uppers[i]
            else:
                return character

    def get_looped_index(index, leap):
            if index - leap < 0:         
                return (index - leap) + 26     
            else:         
                 return index - leap  

    ciphered_text = ""
    for character in text:
        ciphered_text += leap_character(character, leap)
    return ciphered_text

# print(caesar_cipher_codeYou_decoder("def", 3))
# print(caesar_cipher_codeYou_decoder("zab", 2))
# print(caesar_cipher_codeYou_decoder("Mjqqt, Btwqi!", 5))

# Function: Caesar Cipher Encoder -- CodeYou Style
# Stretch Ideas: Save the encoded message to a file
def caesar_cipher_codeYou_toFile(file_name: str, leap: int):
    """Converts a given string to a cipher string based on a given leap number.
    Args:
        text (str): the given text
        leap (int): the given leap number
    return:
        str: the converted cipher text
    """
    def leap_character(character: str, leap: int):
            lowers = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", 
                "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
            uppers = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", 
                    "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
            if character.isalpha() and character.islower():
                i = get_looped_index(lowers.index(character), leap)
                return lowers[i]
            elif character.isalpha() and character.isupper():
                i = get_looped_index(uppers.index(character), leap)
                return uppers[i]
            else:
                return character

    def get_looped_index(index, leap):
        return (index + leap) % 26   

    with open(file_name, "r") as f:
        text = f.read()

    ciphered_text = ""
    for character in text:
        ciphered_text += leap_character(character, leap)
    
    with open ("encoded_message.txt", "w") as file:
         file.write(ciphered_text)
    return ciphered_text

caesar_cipher_codeYou_toFile("message.txt", 3)

import math

def is_prime(number: int):
    """Check if a given number is primer or not
    Args:
        number (int): the given number
    Return:
        True | False
    """
    is_num_a_prime = True
    if number <= 1:
        is_num_a_prime = False
        return is_num_a_prime
    
    # Efficiency - find the coeficient up to the sqrt of a given number
    range_limit = int(math.sqrt(number)) 
    numbers = list(range(2, range_limit + 1))
    for n in numbers:
        if number % n == 0:
            is_num_a_prime = False
            break
    
    return is_num_a_prime

print(is_prime(19))     #Output: True 
print(is_prime(11))  #Output: True  
print(is_prime(17))  #Output: False  
print(is_prime(1))  #Output:  False  
print(is_prime(0)) #Output:  False 
print(is_prime(8)) #Output:  False

# Streach ideas: Write a second function that returns all prime numbers up to a given number.
def get_all_primes(number: int):
    """Returns all prime numbers up to a given number
    Args:
        number (int): the given number
    Return:
        True | False
    """
    def is_prime(number: int):
        is_num_a_prime = True
        if number <= 1:
            is_num_a_prime = False
            return is_num_a_prime
        
        range_limit = int(math.sqrt(number)) 
        numbers = list(range(2, range_limit + 1))
        for n in numbers:
            if number % n == 0:
                is_num_a_prime = False
                break
        return is_num_a_prime
    
    primes = []
    for n in list(range(2, number + 1)):
        if is_prime(n):
            primes.append(n)
    return primes

print(get_all_primes(20))
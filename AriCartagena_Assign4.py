"""
Name: Ari Cartagena
Date: 10/19/25
Assignment 4
"""
import math


def test(passed):

    if passed:
        message = "Test Passed"
    else:
        message = "Test Failed"
    print(message)

def print_triangular_num(n):
    """
    A triangular number is the sum of all positive integers up to k.
    """
    print(f"Printing the first {n} triangular numbers:")
    sum = 0
    for i in range(1, n + 1):
        sum += i
        print(i, sum)
    print("\n")

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
    
    # My birthday is December 22, 2006 --> 12222006 which is not prime
    # Id say there about 70 prime students in a group of 200 
    
def num_digits(n):
    """
    Returns the number of digits in n.
    For n= 0: The code returns 1.
    For n= -24: This would not be an infinite loop because I did the absolute value of n.
    """
    if n == 0:
        return 1
    n = abs(n)
    count = 0
    
    while n > 0:
        n = n // 10
        count += 1
    return count

def num_even_digits(n):
    if n == 0:
        return 1
    n = abs(n)
    count = 0
    
    while n > 0:
        digit = n % 10
        if digit % 2 == 0:
            count += 1
        n = n // 10
    return count

def run_aliasing_test():
    this = ["I", " am", "not", "a", "crook"]
    that = ["I", " am", "not", "a", "crook"]
    print("Test 1: {0}".format(this is that))
    
    that = this
    print("Test 2: {0}".format(this is that))

    """
    Test 1 is False because this and that are two separate lists with different memory addresses. and The is operator checks for two variables that point to the same memory address.
    Test 2 is True since that = this makes the that variable point to the same memory address that this points to. This means They are aliases for the same object.
    """
def main():
    
    print("Testing print_triangular_num")
    print_triangular_num(5)

    print("\n Testing is_prime")
    test(is_prime(11) == True)
    test(not is_prime(35) == True)
    test(is_prime(19911121) == True)
    test(is_prime(1) == False)
    test(is_prime(2) == True)
    test(is_prime(8) == False)

    print("\n Testing num_digits")
    test(num_digits(0) == 1)
    test(num_digits(12345) == 5)
    test(num_digits(-12345) == 5)
    
    print("\n Testing num_even_digits")
    test(num_even_digits(123456) == 3)
    test(num_even_digits(2468) == 4)
    test(num_even_digits(1357) == 0)
    test(num_even_digits(0) == 1)

    print("\n Testing Aliasing")
    run_aliasing_test()

if __name__ == '__main__':
    main()
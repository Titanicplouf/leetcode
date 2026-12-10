def isPalindrome(x: int) -> bool:
    r = 0
    list_digit = []

    # If x is negative, it cannot be a palindrome.
    if x < 0:
        return False

    # Store all the digits in a list. The digits are stored in reverse order but it doesn't matter for this test.
    while x > 0:
        r = x%10
        x = x//10
        list_digit.append(r)

    # Check the value of the digits to see if x is a palindrome.
    for pos in range(len(list_digit)//2 + 1):
            
        if list_digit[pos] != list_digit[-1 - pos]:
            return False
        
    return True

print(isPalindrome(-121))
def myAtoi(s: str) -> int:
    result = 0
    sign = 1
    MIN = -2147483648 # -2^31,
    MAX = 2147483647  # 2^31 - 1

    # If s is empty:
    if s == "":
        return result

    # Removing empty spaces:
    i = 0

    while s[i] == " " and i < len(s) - 1:
        i += 1

    # Finding sign:
    if s[i] == "-" and i < len(s) - 1:
        sign = -1
        i += 1  

    elif s[i] == "+" and i < len(s) - 1:
        sign = 1
        i += 1

    elif i >= len(s): # out of range
        return result
        
    else:
        sign = 1

    # Reading number:
    for char in s[i:]:
            
        if ord(char) in range(48, 58):
            result = result*10 + (ord(char) - 48)

        else:
            break

    # Assigning result:
    result = sign*result

    # Rounding up:
    if result >= 2**31:
        result = 2**31 - 1

    elif result < -2**31:
        result = -2**31

    return result

print(myAtoi("   -000123bonjour"))
import math

# Accepted solution but need to look for a more elegant approach
def reverse(x: int) -> int:
    rev_num = 0 # Initialize result
        
    # creating a list containing the digits of x in reverse order
    abs_num = abs(x)
    abs_list = [int(y) for y in str(abs_num)]
    rev_abs_list = list(reversed(abs_list))

    # Special case where x has only digit
    if len(rev_abs_list) == 1:
            
        if x < 0:
            rev_num = -rev_abs_list[0]
            
        else:
            rev_num = rev_abs_list[0]
        
    # Checking the size of the result 
    else:
        last_digit = rev_abs_list[-1]
        rev_abs_no_last = int(''.join([str(n) for n in rev_abs_list[:-1]]))
        
        # If the number formed by all the digits but the last is larger than 214748364, then the result can't be stored in a 32 bit integer.
        if rev_abs_no_last > 214748364:
            rev_num = 0
            
        # If x is negative:
        elif x < 0:

            # If the number formed by all the digits but the last is equal to 214748364 and the last_digit is larger than 8, then the result can't be stored in a 32 bit integer.
            if rev_abs_no_last == 214748364 and last_digit >= 8:
                rev_num = 0
                
            # Adding back the "-" sign and store the result in rev_num.
            else:
                rev_num_list = rev_abs_list.insert(0, '-')
                rev_num = int(''.join([str(n) for n in rev_abs_list]))
            
        # If x is postive:
        else:
                
            # If the number formed by all the digits but the last is equal to 214748364 and the last_digit is larger than 7, then the result can't be stored in a 32 bit integer.
            if rev_abs_no_last == 214748364 and last_digit >= 7:
                rev_num = 0

            # Store the result in rev_num.
            else:
                rev_num = int(''.join([str(n) for n in rev_abs_list]))

    return rev_num

# More efficient version:
def reverse_better(x: int) -> int:
    MIN = -2147483648 # -2^31,
    MAX = 2147483647  # 2^31 - 1

    res = 0
    while x:
        digit = int(math.fmod(x, 10)) # (python dumb) -1%10 = 9
        x = int(x/10)                 # (python dumb) 9//10 = -1

        if (res > MAX//10 or 
            res == MAX//10 and digit >= MAX%10):
            return 0
        
        if (res < MIN//10 or 
            res == MIN//10 and digit <= MIN%10):
            return 0
        
        res = (res*10) + digit

    return res

print(reverse(-12345))
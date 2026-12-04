# Accepted solution but need to look for a more elegant approach
def convert(s: str, numRows: int) -> str:
    map = {} # mapping (x, y) coordinates to the character
    char_count = 0
    x = 0 # x coordinate of the character
    y = 0 # y coordinate of the character
    dir = "down"
    result = ""

    # Special case when numRows = 1 => no zigzag
    if numRows == 1:
        result = s
        return result

    # Build the zigzag map for the characters
    while char_count < len(s):
        if dir == "down":

            # Going down the zigzag in a straight line
            while y < numRows and char_count < len(s):
                map[(x, y)] = s[char_count]
                y += 1
                char_count += 1

            dir = "up"
            y -= 2
            x += 1
            
        elif dir == "up":

            # Going up the zigzag in a diagonal line
            while y >= 0 and char_count < len(s):
                map[(x, y)] = s[char_count]
                y -= 1
                x += 1
                char_count += 1

            dir = "down"
            y += 2
            x -= 1
        
    # Forming the resulting string
    for y in range(numRows):
        for x in range(len(s)):
            if (x, y) in map:
                result = result + map[(x, y)]           

    return result

print(convert("PAYPALISHIRING", 3))
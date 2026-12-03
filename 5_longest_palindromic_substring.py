def longestPalindrome(s: str) -> str:
    max_pal = s[0]
    max_length = 1

    # Iterate through the string s by index and character
    for index in range(len(s)):
        length = 1
        pal = s[index]
        i = 1
        j = 1
        index1 = index
        index2 = index

        # Find simple palindrome (same character is repeated)
        while (index + i) < len(s):
            if s[index] == s[index + i]:
                pal = pal + s[index + i]
                length = len(pal)
                index2 = index + i
                i += 1
            else:
                break

        # Find if the characters at the extremity of the palindrome are the same. If yes, update the palindrome
        while (index1 - j) >= 0 and (index2 + j) < len(s):
            if s[index1 - j] == s[index2 + j]:
                pal = s[index1 - j] + pal + s[index2 + j]
                length = len(pal)
                j += 1
            else:
                break

        # Update the max_length and max_pal values
        if length > max_length:
            max_length = length
            max_pal = pal

    return max_pal

print(longestPalindrome('aabbbb'))
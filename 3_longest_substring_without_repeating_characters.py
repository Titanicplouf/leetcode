# Brute force apporach to find the length of the longest substring without repeating characters

def lengthOfLongestSubstringBrute(s: str) -> int:
    max_length = 0

    # Iterates through the whole string by character index
    for index in range(0, len(s)):
        list_char = []
        length = 0
            
        # From index, iterates through the remaining string by character
        for character in s[index:]:
                
            # If the character is already in list_char, break the loop, else, adds character to the list_char
            if character in list_char:
                break
            else:
                list_char.append(character)
                length = len(list_char)
            
        # Updates max_length
        if length > max_length:
            max_length = length

    return max_length

def lengthOfLongestSubstring(s: str) -> int:
    max_length = 0
    prev_char = []

    # Iterate through the string per character
    for char in s:

        # If char is already in prev_char, remove all the elements preceeding the first occurence of char from prev_char
        if char in prev_char:
            index_split = prev_char.index(char) + 1
            prev_char = prev_char[index_split:]
            prev_char.append(char)
        # Otherwise, char is added to the list
        else:
            prev_char.append(char)

        # Updates max_length
        if len(prev_char) > max_length:
            max_length = len(prev_char)

    return max_length


print(lengthOfLongestSubstring("abcabcabc"))  # Output: 3
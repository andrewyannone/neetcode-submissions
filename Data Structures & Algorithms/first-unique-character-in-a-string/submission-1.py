class Solution:
    def firstUniqChar(self, s: str) -> int:
        unique_dict = {}
        for letter in s:
            if letter not in unique_dict:
                unique_dict[letter] = 1
            else:
                unique_dict[letter] += 1
        
        for index, letter_check in enumerate(s):
            if unique_dict[letter_check] == 1:
                return index
        return -1



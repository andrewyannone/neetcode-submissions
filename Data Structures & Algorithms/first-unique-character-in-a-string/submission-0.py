class Solution:
    def firstUniqChar(self, s: str) -> int:
        for index,letter in enumerate(s):
            if s.count(letter) == 1:
                return index
        return -1
        



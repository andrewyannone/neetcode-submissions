class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s.strip()) == 0:
            return True
        count = 0
        spot = 0
        for letter in t:
            if letter == s[spot]:
                spot += 1
                count += 1
            if count == len(s):
                return True
        return count == len(s)

       

        
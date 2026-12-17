class Solution:
    def isPalindrome(self, s: str) -> bool:
        stripped = s.replace(" ","").replace("'","")
        left = 0
        right = len(stripped)-1
        while left < right:
            if not stripped[left].isalnum():
                left += 1
                continue
            elif not stripped[right].isalnum():
                right -=1
                continue
            if stripped[left].lower() == stripped[right].lower():
                print(stripped[left].lower(),stripped[right].lower())
                left += 1
                right -= 1
            else:
                print(stripped[left].lower(),stripped[right].lower())
                return False
        return True
        
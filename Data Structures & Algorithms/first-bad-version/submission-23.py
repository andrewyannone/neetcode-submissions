# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        while low <= high:
            version = (low + high) // 2
            bad_version = isBadVersion(version)
            if bad_version:
                high = version - 1
            else:
                low = version + 1
        return low


   

                

                
            
            
        

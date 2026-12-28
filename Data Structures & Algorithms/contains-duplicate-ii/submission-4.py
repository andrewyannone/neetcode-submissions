class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:   
        dupe_dict = {}
        for index, num in enumerate(nums):
            if num in dupe_dict:
                if index - dupe_dict[num] <= k:
                    return True
            dupe_dict[num] = index                   
        return False
            
        
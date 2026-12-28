class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:   
        dupe_dict = {}
        for index, num in enumerate(nums):
            if num not in dupe_dict:
                 dupe_dict[num] = index
            else:
                if index - dupe_dict[num] <= k:
                    return True
                else:
                    dupe_dict[num] = index
        return False
            
        
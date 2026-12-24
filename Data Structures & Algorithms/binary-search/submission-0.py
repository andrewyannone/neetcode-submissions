class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        while low <= high:
            middle = (low + high) // 2
            result = nums[middle]
            if result == target:
                return middle
            elif result > target:
                high = middle - 1
            else:
                low = middle + 1
        return -1


        
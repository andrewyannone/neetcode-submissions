class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        if target > nums[high]:
            return high + 1
        if target <= nums[low]:
            return low
        while low <= high:
            mid = (low + high) // 2
            result = nums[mid]
            if nums[mid] == target:
                return mid
            elif nums[low] == target:
                return low
            elif nums[high] == target:
                return high
            elif target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        return low

       




        
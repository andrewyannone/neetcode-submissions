class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_dict = {}
        for index, num in enumerate(nums):
            diff = target - num
            if num in sum_dict:
                return [sum_dict[num], index]
            else:
                sum_dict[diff] = index
    






        
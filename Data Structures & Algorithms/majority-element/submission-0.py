class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        major_dict = {}
        for num in nums:
            if num not in major_dict:
                major_dict[num] = 1
            else:
                major_dict[num] += 1
        return max(major_dict, key=major_dict.get)

        
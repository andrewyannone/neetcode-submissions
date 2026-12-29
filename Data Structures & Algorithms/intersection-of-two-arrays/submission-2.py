class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        intersect = []
        exists1 = set(nums1)
        exists2 = set(nums2)
        for num in exists1:
            if num in exists2:
                intersect.append(num)
        return intersect
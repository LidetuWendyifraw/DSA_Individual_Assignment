class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        num_1=set(nums1)
        num_2=set(nums2)
        return [list(num_1-num_2), list(num_2-num_1)]
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:

        left = 0
        maximum = 0
        zero = 0

        for i in range(len(nums)):

            if nums[i] == 0:
                zero += 1

            while zero > 1:

                if nums[left] == 0:
                    zero -= 1

                left += 1

            maximum = max(maximum, i-left+1)

        return maximum - 1
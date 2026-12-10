class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        l = 0
        r = n - 1

        maxWater = 0

        while l < r:
            water = 0

            if height[l] < height[r]:
                water = height[l] * (r - l)
                l += 1
            else:
                water = height[r] * (r - l)
                r -= 1

            maxWater = max(water, maxWater)

        return maxWater
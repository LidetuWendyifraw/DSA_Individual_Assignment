class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        first, second = 0, 0

        for i in range(2, len(cost) + 1):
            current = min(
                first + cost[i - 2],
                second + cost[i - 1]
            )
            first, second = second, current

        return second
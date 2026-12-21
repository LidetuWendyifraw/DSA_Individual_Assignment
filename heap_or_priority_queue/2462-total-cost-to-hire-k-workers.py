class Solution:
    def totalCost(self, costs: List[int], k: int, candidates: int) -> int:
        import heapq

        left = []
        right = []

        i, j = 0, len(costs) - 1

        for _ in range(candidates):
            if i <= j:
                heapq.heappush(left, costs[i])
                i += 1

            if i <= j:
                heapq.heappush(right, costs[j])
                j -= 1

        total = 0

        for _ in range(k):
            if not right or (left and left[0] <= right[0]):
                total += heapq.heappop(left)

                if i <= j:
                    heapq.heappush(left, costs[i])
                    i += 1
            else:
                total += heapq.heappop(right)

                if i <= j:
                    heapq.heappush(right, costs[j])
                    j -= 1

        return total
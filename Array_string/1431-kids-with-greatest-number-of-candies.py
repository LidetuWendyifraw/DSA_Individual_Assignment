class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res=[True]*len(candies)
        const=max(candies)
        for i in range(len(candies)):
            current=candies[i]+extraCandies
            if current>=const:
                res[i]=True
            else:
                res[i]=False
        return res

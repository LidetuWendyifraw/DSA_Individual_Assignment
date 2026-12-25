LeetCode 2300 — Successful Pairs of Spells and Potions (Medium)

class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        potions.sort()
        n = len(potions)
        result = []

        for spell in spells:
            left, right = 0, n - 1

            while left <= right:
                mid = (left + right) // 2

                if spell * potions[mid] >= success:
                    right = mid - 1
                else:
                    left = mid + 1

            result.append(n - left)

        return result

https://leetcode.com/problems/successful-pairs-of-spells-and-potions/submissions/2224768040

1. Problem in my own words
I need to count how many potions can form a successful pair with each spell, meaning their product must be at least success.

2. Key idea / pattern
I use sorting + binary search to find the first potion that makes a successful pair.

3. Step-by-step approach
1. I sort potions in ascending order.
2. For each spell, I perform binary search.
3. If the product is successful, I search for an earlier successful potion.
4. Otherwise, I search to the right.
5. I calculate successful potions using n - left.

4. Walkthrough
- left represents the first possible successful potion.
- When the loop finishes, left points to the first potion that works.
- n - left gives the number of successful potions.

5. Complexities
- Time: O(mlog m+nlog m), where m is the number of potions and n is the number of spells.
- Space: O(1) auxiliary space for sorting, excluding the output list. Python's sorting may use O(m) temporary space.

6. Edge cases
- No potion is successful: result is 0.
- Every potion is successful: result is n.
- Only one potion exists.

7. Mistakes
- I must use n - left, not just left, because I need the number of successful potions, not their starting index.
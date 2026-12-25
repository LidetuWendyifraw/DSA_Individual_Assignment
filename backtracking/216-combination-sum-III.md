LeetCode 216 — Combination Sum III (Medium)

class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        result = []

        def backtrack(start, path, remaining):
            if len(path) == k:
                if remaining == 0:
                    result.append(path[:])
                return

            for num in range(start, 10):
                if num > remaining:
                    break

                path.append(num)
                backtrack(num + 1, path, remaining - num)
                path.pop()

        backtrack(1, [], n)
        return result

https://leetcode.com/problems/combination-sum-iii/submissions/2224773156

1. Problem in my own words
I need to find combinations of k different numbers from 1 to 9 that add up to n.

2. Key idea / pattern
I use backtracking to explore possible combinations without repeating numbers.

3. Step-by-step approach
1. I create an empty result list.
2. I define a recursive function backtrack.
3. If the path contains k numbers, I check whether remaining == 0.
4. I loop through numbers starting from start.
5. I add a number, recursively explore, then remove it.
6. I start the process with backtrack(1, [], n).

4. Walkthrough
- start prevents reusing numbers and avoids duplicate combinations.
- path stores the current combination.
- remaining tracks the sum still needed.
- path[:] saves a copy of the combination.
- path.pop() undoes the previous choice.

5. Complexities
- Time: Oleft(binom{9}{k}cdot kright) as an upper bound.
- Space: O(k) auxiliary space for recursion and the current path, excluding the result.

6. Edge cases
- No valid combination exists.
- The target is too small or too large.
- Exactly k numbers are required.

7. Mistakes
- I must use num + 1 to avoid reusing the same number.
- I must use path[:] instead of path to save an independent copy.
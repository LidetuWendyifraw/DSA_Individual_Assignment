11. container with most water medium: Two pointers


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

https://leetcode.com/problems/container-with-most-water/submissions/2214063000


1. The problem in my own words
This problem gives us an array of heights representing vertical lines and asks us to find two lines that can hold the maximum amount of water between them.

The amount of water depends on the shorter line and the distance between the two lines.

We need to return the maximum possible area.

2. Key idea / pattern
For this problem, I used the Two Pointers technique.

I initialized two pointers:
- l: Starts from the beginning of the array.
- r: Starts from the end of the array.
The idea is to calculate the water between the two pointers and move the pointer pointing to the shorter line.

3. Step-by-step approach
1. First, I initialize two pointers at opposite ends of the array.
2. I initialize maxWater to store the maximum area found.
3. I use a while loop that continues as long as l < r.
4. I calculate the water area by multiplying the shorter height by the distance between the pointers.
5. If the left height is smaller, I move the left pointer forward.
6. Otherwise, I move the right pointer backward.
7. After each calculation, I update maxWater if the current area is greater.
8. Finally, I return maxWater.


4. Walkthrough
Let's take:
height = [1, 8, 6, 2, 5, 4, 8, 3, 7]



Initially, l = 0 and r = 8.
- First, the heights are 1 and 7. The area is 1 * 8 = 8. Since the left height is smaller, I move l forward.
- Next, the heights are 8 and 7. The area is 7 * 7 = 49. Since the right height is smaller, I move r backward.
- I continue calculating the area and moving the pointer with the smaller height.
- The maximum area found is 49.
Therefore, the answer is 49.


5. Complexities
- Time complexity: O(n) because both pointers move toward each other, and each element is visited at most once.
- Space complexity: O(1) because I only use a few variables without creating another data structure.


6. Edge cases
- Array with only two heights: [1, 2].
- All heights are equal: [5, 5, 5, 5].
- Array with zeros: [0, 2, 0, 4].
- Strictly increasing heights.
- Strictly decreasing heights.


7. Mistakes

I actually made a lot of mistakes in this problem, they are may to mention but the main was trying to sove it without two pointers approach.
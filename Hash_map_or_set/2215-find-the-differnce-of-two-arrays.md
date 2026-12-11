2215. find the difference of two arrays: easy Hash map/ set

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        num_1=set(nums1)
        num_2=set(nums2)
        return [list(num_1-num_2), list(num_2-num_1)]

https://leetcode.com/problems/find-the-difference-of-two-arrays/submissions/2214701082

1. The problem in my own words

I need to find the distinct elements that exist in nums1 but not in nums2, and the distinct elements that exist in nums2 but not in nums1.

I return both results as a list containing two lists.

2. Key idea / pattern
I use the Set data structure and Set Difference operation.

A set automatically removes duplicates, and the difference operator (-) returns elements that exist in the first set but not in the second.

For example:
set1 = {1, 2, 3}set2 = {2, 4, 5}set1 - set2 = {1, 3}set2 - set1 = {4, 5}



3. Step-by-step approach
1. I convert nums1 into a set called num_1.
2. I convert nums2 into a set called num_2.
3. I calculate num_1 - num_2 to get elements that exist only in the first set.
4. I calculate num_2 - num_1 to get elements that exist only in the second set.
5. I convert both sets into lists because the problem requires a list of lists.
6. I return both lists together.


4. Walkthrough
I use this example:
nums1 = [1, 2, 3]nums2 = [2, 4, 6]
First, I convert both arrays into sets:
num_1 = {1, 2, 3}num_2 = {2, 4, 6}
Now I calculate the differences:
num_1 - num_2 = {1, 3}num_2 - num_1 = {4, 6}
Finally, I convert them into lists and return:
[[1, 3], [4, 6]]



5. Complexities
Time Complexity: O(n + m)
- Converting both lists into sets takes O(n + m) on average.
- Performing the set differences also takes O(n + m) in the worst case.
Space Complexity: O(n + m)

I create two sets to store the distinct elements from both arrays, along with the resulting lists.


6. Edge cases
- If both arrays contain the same elements, I return [[], []].
- If one array is empty, all distinct elements from the other array appear in the result.
- If an array contains duplicates, converting it into a set automatically removes them.
- If both arrays are empty, I return [[], []].


7. Mistakes
One important detail is the direction of the set difference:
num_1 - num_2
This returns elements that exist in num_1 but not in num_2.
283. move zeros easy Two pointers

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        insert_pos = 0

        for i in range(len(nums)):
            if nums[i] != 0:
                nums[insert_pos], nums[i] = nums[i], nums[insert_pos]
                insert_pos += 1
        
    
https://leetcode.com/problems/move-zeroes/submissions/2214057690




1. The problem in my own words
This problem gives us an array of integers and asks us to move all zeros to the end of the array while maintaining the original order of the non-zero elements.

We must modify the original array without creating another array.


2. Key idea / pattern
For this problem, I used the Two Pointers technique.

I used two pointers:
- i: To traverse the entire array.
- insert_pos: To track the position where the next non-zero element should be placed.
3. Step-by-step approach
1. First, I initialize insert_pos to zero.
2. I use a for loop to traverse the array.
3. If the current element is not zero, I swap it with the element at insert_pos.
4. I increment insert_pos to move to the next available position.
5. I continue until I finish traversing the array.


4. Walkthrough
Let's take:
nums = [0, 1, 0, 3, 12]



Initially, insert_pos = 0.
- When i = 0, the element is zero, so I skip it.
- When i = 1, the element is 1, so I swap it with the element at position 0. The array becomes [1, 0, 0, 3, 12].
- When i = 2, the element is zero, so I skip it.
- When i = 3, the element is 3, so I swap it with the element at position 1. The array becomes [1, 3, 0, 0, 12].
- When i = 4, the element is 12, so I swap it with the element at position 2.
Finally, the array becomes:
[1, 3, 12, 0, 0]



5. Complexities
- Time complexity: O(n) because I traverse the array only once, and each iteration performs constant-time operations.
- Space complexity: O(1) because I modify the original array without creating another data structure.

6. Edge cases
- Empty array: []
- Array containing only zeros: [0, 0, 0]
- Array containing no zeros: [1, 2, 3]
- Array containing only one non-zero element: [0, 0, 5]
- Array with zeros at the end: [1, 2, 0, 0]

7. Mistakes
I didn't encounter any mistakes in this solution. The swapping approach allows me to move non-zero elements to their correct positions while maintaining their original order.


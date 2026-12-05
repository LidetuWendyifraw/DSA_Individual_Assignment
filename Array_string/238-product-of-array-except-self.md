238. product of array except self: medium (Array/string)

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [1] * n       
        left_product = 1
        for i in range(n):
            result[i] = left_product
            left_product *= nums[i]    
        right_product = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right_product
            right_product *= nums[i]
        return result

https://leetcode.com/problems/product-of-array-except-self/submissions/2210317761

1. the problem in my own words

this problem gives a list of numbers and for every number, return a product of the elements of the list except the number it self.

2. key pattern

the key idea I used to solve this problem is the prefix sum and suffix sum topics.

3. step by step approach

1. the product of elements to the right of the element will be calculated first
2. the right will be done the same
3. and the resulting list will be the product of both.

4. walk-through

let's take [1,2,3,4] as an example

the first loop (the left product one) makes the list [1,1,2,6]
and the second loop makes the result the product of the element to the right and to the left also. then the answer [24,12,8,6]  will be returned.

5. complexities.

both the time and space complexities of this problem will be o(n). when 

6. edge cases

when the list is empty and had one element

7. mistakes

I have made a mistake by trying it using nested loop

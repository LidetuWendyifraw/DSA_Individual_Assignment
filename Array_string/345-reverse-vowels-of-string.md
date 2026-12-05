345. reverese vowels of string: easy (Array/string)

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = "aeiouAEIOU"
        s = list(s)

        left = 0
        right = len(s) - 1

        while left < right:

            if s[left] not in vowels:
                left += 1

            elif s[right] not in vowels:
                right -= 1

            else:
                s[left], s[right] = s[right], s[left]
                left += 1
                right -= 1

        return "".join(s)

https://leetcode.com/problems/reverse-vowels-of-a-string/submissions/2210298500

1. the problem in my own words

the question demands accepting a string and reversing only the vowels in string, where other characters remain as they were.

2. key idea or pattern

the key idea of this problem lies on using two pointer as using two loops to trace the whole characters and the vowels will take a lot of runtime.

3. step by step approach

   1. converting a string to a list with each characters at single index and set left and right controllers
   2. walking through opposite directions of the code toward the center, the loop will check the presence of vowels and swap them.
   3. return a string back in the required form by converting them from list using the python built in .join() function

4. walk-through

let's take "neat" as simple example
the list will make it like ["n","e","a","t"] and the left and right pointer will initially represent n and t.
as soon s the pointers encounter e and a and swap them. since we are done, the answer will be returned as "naet".

5. complexitites

both time and space complexities will be O(n)

6. edge-cases,
when a string is all of vowels (we will do a lot of swap), when a string is empty and it has only one element

7. mistakes

during my first try, I made an optimization mistake by making the loop nested.


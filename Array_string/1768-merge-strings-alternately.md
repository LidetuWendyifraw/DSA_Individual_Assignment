1768-merge-strings-alternately.py  easy:Array/string

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        result = []
        n = max(len(word1), len(word2))
        for i in range(n):
            if i < len(word1):
                result.append(word1[i])
            if i < len(word2):
                result.append(word2[i])
        return "".join(result)

https://leetcode.com/problems/merge-strings-alternately/submissions/2209336759


1, The problem explained in my own words
This problem accepts two strings named as word1 and word2, and starting from word1, it tries to insert the string value of word two besides each consecutive characters in word1, maintaining their order. And if each anyone of those strings have more length than the other, the rest of the string characters will be inserted at the end of word1 according to their order.

2, key idea or pattern
Here I used the loop to iterate over the length of the string having maximum length. Since a string is immutable data structure and costs a lot of memory space, I used a list to collect the insertion of the characters and after finishing the loop, I used the “.join()” function to join the characters in a list.

3, step by step approach
   1. creating a result list to collect our string.
   2. I find the maximum length of the two strings.
   3. using the length of the maximum string, I itrated over the strings using loop and append the characters one after the other.
   4. returned a string data using .join() function to join the characters to string.

4, walk-through

word1="ab"   word2="dpcr"
n becomes 4 because the max length of the two is 4
when i become 1,  the result list will be updated to ['a','d']  and this continues till n become 2 because after that, it is word2's character only which will be added
then the string "adbpcr" will be returned.

5, Complexity
time complexity O(n+m) = when n=length of maximum string and m is length of the other
space complexity O(n+m) because the newly created list has to contain the characters of both strings

6, edge cases
those including "when both strings are equal length", "when both are or one of them is empty" and "one of them having greater length" I think are edge cases.

7, mistakes

when I start the problem solving, honeslty I was making index out of bound erros and I was trying to create a new string to collect which slowed my first solution.

151. Reverse words in a string: medium (Array/String)

class Solution:
    def reverseWords(self, s: str) -> str:
        arr=s.split()
        rev=arr[::-1]
        return " ".join(rev)

https://leetcode.com/problems/reverse-words-in-a-string/submissions/2210308513

1. the problem in my own words

this problem a string of words separated by white space and wants a solver to return a string with the reversed form of the previous and don't need any extra space between the reversed form of the word.

2. key idea/ pattern

for this problem specially I used a built in function of python split(), .join() and slicing

3. step by step approach

 1. the string will be converted to a list by removing any space
 2. the list will be reversed using the [::-1] reversing slicing
 3. the reversed list of words will be joined by to string with " ".join()

4. walk-through

let's take " good by  brother "
the split function will change this to ["good","by","brother"]
and the[::-1] slicing will make this ["brother", "by","good"]
finally the " ".join will return a reversed form of the string "brother by good"

5. complexities

in my opinion, as we have seen in class, the complexity of this solution is mainly from the hidden cost of the built in functions. hence, the solution will have o(n) 
time and space complexities

6. edge-cases

when a string is empty and the string is made up of only one word

7. mistakes

not encountered yet in this problem and it almost beat 100% runtime on leetcode.

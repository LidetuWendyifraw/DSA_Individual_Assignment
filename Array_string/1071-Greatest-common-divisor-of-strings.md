1071-Greatest-common-divisor-of-strings.py easy:Array/string
from math import gcd

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        n = gcd(len(str1), len(str2))
        return str1[:n]

https://leetcode.com/problems/greatest-common-divisor-of-strings/submissions/2209378354

1, the problem in my own words

 this problem asks to find the gcf string of two strings, like a string common for both and both string are built by summing it up iteratively.
 
2, key idea

for this problem I used the gcf built in function provided by python from math module. then all I needed to check was if the reverse combination of the two string wasn't equal.

3, step by step approach 

    1. first I imported the gcf function from math module
    2. then I checked if the reverse combination of the two strings was equal. if not it will automatically return ""
    3. then if the it passes the above check, it will return the string up to the gcf length of the two strings. which will be the gcf of both.

4, walk through

take str1="ABAB" str2="AB" 
we will check if "ABAB"+"AB"=="AB"+"ABAB". as we can see it is true so we will take n=2 since it is the gcf of 4 and 2
and str1[:n]  will return "AB" which obviously is the gcf string of both.

5, complexities

both time and space  complexity will be 0(n+m) and all this is mostly because of the concatenation of the strings and the immutable nature of strings.

6, edge cases

two string which are the same and both strings being empty

7, mistakes

in my first solution, I forgot to check the reverse combination condition first which made my program complicated and made me not to cut the problem earlier.

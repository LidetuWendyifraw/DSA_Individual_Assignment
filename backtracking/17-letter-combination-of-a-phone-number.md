LeetCode 17 — Letter Combinations of a Phone Number (Medium)

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:

        digitsMapping = {
            '2': "abc",
            '3': "def",
            '4': "ghi",
            '5': "jkl",
            '6': "mno",
            '7': "pqrs",
            '8': "tuv",
            '9': "wxyz"
        }

        if len(digits) == 0:
            return [""]

        res = []

        firstDigit = digits[0]
        stringMapping = digitsMapping[firstDigit]

        nextCombinations = self.letterCombinations(digits[1:])

        for c in stringMapping:
            for nextStr in nextCombinations:
                res.append(c + nextStr)

        return res

https://leetcode.com/problems/letter-combinations-of-a-phone-number/submissions/2224772263


1. Problem in my own words
I need to generate all possible letter combinations represented by the digits on a phone keypad.

2. Key idea / pattern
I use recursion to generate combinations by processing one digit at a time.

3. Step-by-step approach
1. I create a dictionary mapping digits to letters.
2. If digits is empty, I return [""].
3. I get the letters mapped to the first digit.
4. I recursively generate combinations for the remaining digits.
5. I combine each current letter with every remaining combination.

4. Walkthrough
- firstDigit gets the current digit.
- stringMapping gets its letters.
- nextCombinations stores the recursive results.
- The nested loops build all possible combinations.

5. Complexities
Let n be the number of digits and K the total number of generated combinations.
- Time: O(nK), including string concatenation.
- Space: O(nK) for stored combinations and intermediate results, plus recursion stack space.

6. Edge cases
- Empty input returns [""].
- A single digit produces its mapped letters.

7. Mistakes
- I must use digits[1:] to process the remaining digits.
- I must combine every current letter with every recursive combination.
1431-kids-with-greates-number-of-candies.py easy (Array/string)

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res=[True]*len(c)
        const=max(candies)
        for i in range(len(candies)):
            current=candies[i]+extraCandies
            if current>=const:
                res[i]=True
            else:
                res[i]=False
        return res


https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/submissions/2209396435

1, The problem in my own words

This program accepts the list of amount of candies each student has and number of extra candies I will give to them. the program returns 
a list of booleans representing the possibility of each kids to have the greatest candies among them if I gave them the extra candies I got.

2, key pattern I used

I used the two main logics here. first I created a list containing true value booleans equivalent with the length of candies list. (the list to be updated later).
after finding the maximum value of the list, compare each value by adding the extra to them and updated the res list according the result.

3, step by step approach 

  1. creating res list
  2. finding the maximum value of the candies list
  3. comparing each item by adding extra to them with the maximum value and if true, the true boolean will be added to the res list at that position.
  4. the res list get returned

4, walk through

take candies: [1,2,5]  extracandies=3
maximum=5
1+3<5  so the res value at index 0= false
2+3>=5 so the res value at index 1= true
5+3>5 so the res value at index 2= true,  I should already give the value true when I got the maximum value tho.

5, complexities

both time and space complexities will be O(n) when n is the length of the candies list.

6, edge cases

having all the values of the candies could be the edge case for this problem

7, mistakes

honestly I beat 100% runtime on the first submission, tho it had a big trade off between the space and time.

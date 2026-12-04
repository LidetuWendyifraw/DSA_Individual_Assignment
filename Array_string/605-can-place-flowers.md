605. can place flowers: easy (Array/string)

class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        count = 0
        for i in range(len(flowerbed)):
            if flowerbed[i] == 0:
                if i == 0:
                    if len(flowerbed) == 1 or flowerbed[i+1] == 0:
                        flowerbed[i] = 1
                        count += 1
                elif i == len(flowerbed)-1:
                    if flowerbed[i-1] == 0:
                        flowerbed[i] = 1
                        count += 1
                elif flowerbed[i-1] == 0 and flowerbed[i+1] == 0:
                    flowerbed[i] = 1
                    count += 1
            if count >= n:
                return True
        return False

https://leetcode.com/problems/can-place-flowers/submissions/2209592672

1. problem explained in my own words

This problem accepts a list of 0's and 1's which represent the presence of the plotted plants on the area. with in the restriction that trees can't be plotted besides each other,
it asks if the number of trees provided can be plotted or not.

2. key idea or pattern

the biggest logic behind my problem solving is the greedy algorithm. the loop allows trees to be planted only by considering what is possible in-front of it.

3. step by step approach
   
   1. setting a counter variable to track the number of trees being plantted
   2. checking each edge cases. the start and end of the list, and if the place right and left to them is open respectively.
   3. checking the place at any position if it fulfills all the three criteria
   4. counting every time when a tree is plantted
   5. returning a boolean value

4. walk through

[1,0,0,0,1] n= 1

the first element is 1 and it is skipped. then the second element's left side is 1 so it won't be plotted there.
the third element is 0 and both of it's left and right side is 0 it will be plotted there. count=1. since count is already >= 1. it will be returned True.

5. complexity

time complexity will be O(n) when n is length of the list. and since it is only the counter which is constant number, the space complexity will be O(1)

6. edge cases

when the list becomes empty, a flower bed containing only one element are some of the edge cases I think which made me think more.

7. mistakes and flaws

in my first try I have encounter index out of bound error when I checked the last element of the list. I should have used the advantage of the last element having nothing to it's right like I did now.

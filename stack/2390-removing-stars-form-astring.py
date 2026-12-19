class Solution:
    def removeStars(self, s: str) -> str:
        stack=[]
        li=s.split()
        for i in s:

            if i=="*": 

                stack.pop()
            else:
                stack.append(i)

            
               
        return "".join(stack)
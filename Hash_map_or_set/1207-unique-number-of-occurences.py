from collections import Counter
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        checker=Counter(arr)
        freq=[]
        for v in checker.values():
            if v not in freq:
               
                freq.append(v)
            else:
                return False
        return True
        
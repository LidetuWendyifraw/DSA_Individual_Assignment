class Solution:
    def reverseWords(self, s: str) -> str:
        arr=s.split()
        rev=arr[::-1]
        return " ".join(rev)

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
         s_track=0
         t_track=0
         while s_track<len(s) and t_track<len(t):
            if s[s_track]==t[t_track]:
                s_track+=1
            t_track+=1

         return len(s)==s_track
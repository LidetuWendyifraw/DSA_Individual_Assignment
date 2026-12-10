class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        result=[0]*(len(gain)+1)
        maximum=float(-'inf')
        for i in range(0,len(gain)+1):
            if i==0:
                result[i]=0
            else:                
                result[i]=result[i-1]+gain[i-1]
            maximum=max(maximum,result[i])
        return maximum 
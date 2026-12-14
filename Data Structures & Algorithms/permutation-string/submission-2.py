class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m=len(s1)
        n=len(s2)
        if m>n:
            return False
        target={}
        for i in range(m):
            target[s1[i]]=target.get(s1[i],0)+1
        for i in range(len(s2)-m+1):
            window_freq={}
            for j in range(i,i+m):
                window_freq[s2[j]]=window_freq.get(s2[j],0)+1
            if window_freq==target:
                return True
        return False
                




        
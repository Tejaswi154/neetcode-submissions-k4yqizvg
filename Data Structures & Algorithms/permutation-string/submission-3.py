class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m=len(s1)
        n=len(s2)
        if m>n:
            return False
        target={}
        window_freq={}
        for i in range(m):
            target[s1[i]]=target.get(s1[i],0)+1
            window_freq[s2[i]]=window_freq.get(s2[i],0)+1
        if window_freq==target:
            return True
        for i in range(m,n):
            window_freq[s2[i]]=window_freq.get(s2[i],0)+1
            left_char=s2[i-m]
            window_freq[left_char]-=1
            if window_freq[left_char]==0:
                del window_freq[left_char]
            if window_freq==target:
                return True
        return False
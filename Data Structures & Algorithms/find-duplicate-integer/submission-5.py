class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hm={}
        for num in nums:
            if num in hm:
                return num
            hm[num]=1
        

        
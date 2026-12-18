class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        hm={}
        for num in nums:
            hm[num]=hm.get(num,0)+1
        for num,count in hm.items():
            if count>1:
                return num

            
        

        
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm={}
        for i,num in enumerate(nums):
            need=target-num
            if need in hm:
                return [hm[need],i]
            hm[num]=i



            
        

        




        
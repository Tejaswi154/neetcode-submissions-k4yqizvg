class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums.sort()
        for i in range(len(nums)):
            target = -nums[i]
            j, k = i + 1, len(nums) - 1
            while j < k:
                if nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1
                else:
                    aa=tuple(sorted([nums[i],nums[j],nums[k]]))
                    ans.add(aa)
                    j += 1
                    k -= 1
        return [list(x) for x in ans]

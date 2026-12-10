class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        new=[]
        new.extend(nums1)
        new.extend(nums2)
        new.sort()
        n = len(new)
        if n % 2 == 1:
            return float(new[n // 2])
        else:
            return (new[n // 2 - 1] + new[n // 2]) / 2
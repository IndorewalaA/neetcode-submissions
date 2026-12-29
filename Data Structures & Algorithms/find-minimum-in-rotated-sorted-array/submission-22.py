class Solution:
    def findMin(self, nums: List[int]) -> int:
        # find min in rotated sorted array
        # array length nums
        # sorted in ascending order
        # has been rotated between 1 and n times
        # return min element
        lo, hi = 0, len(nums) - 1
        if len(nums) == 1:
            return nums[0]
        if nums[lo] < nums[hi]:
            return nums[lo]
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[lo]            
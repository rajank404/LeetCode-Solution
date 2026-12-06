class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        l = 0
        h = len(nums) - 1
        temp = (len(nums))
        while l <= h:
            mid = l + (h-l)//2
            if nums[mid] >= target:
                temp = mid
                h = mid - 1              
            else:
                l = mid + 1
        return temp
        
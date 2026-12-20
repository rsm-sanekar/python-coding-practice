class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        r = 0
        for l in range(len(nums)):
            if nums[l] != val:
                nums[r], nums[l] = nums[l], nums[r]
                r += 1
        return r